"""DebugAgent runs a program of Python under the debugger of CutiePy.
Python runs this file itself, as a script, in the process of the program;
CutiePy never imports it, and it uses nothing of cutienator:

  python -u _debug_agent.py PORT FILE [ARGUMENTS...]
  python -u _debug_agent.py PORT -m MODULE [ARGUMENTS...]
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import bdb
import json
import os
import queue
import reprlib
import runpy
import socket
import sys
import threading
import traceback
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from types import FrameType
  from typing import Any, Dict, List, Optional


class DebugAgent(bdb.Bdb):
  """
  The debugger in the process of the program: Python's own 'bdb' stops
  it at the breakpoints and steps it, and the agent tells CutiePy over
  a socket, one JSON object a line each way.

  The agent tells, as 'event': 'stopped', with the reason, the frames,
  innermost first, each its function, file and line, the variables of
  the innermost and what each watch gives there; 'running' when it goes
  on; 'frame' with the variables and the watches of a frame asked for;
  'value' with what an expression gave; 'exception' with the text of an
  exception the program did not catch, and stops there to be looked
  at.

  The IDE tells, as 'do': 'continue', 'next', 'step', 'return' (out of
  the function) and 'quit'; 'frame' and 'evaluate', each with the index
  of a frame; 'breaks', the breakpoints of a file, with the condition
  and the message of those that have them, 'watches', the expressions
  watched, and 'pause', taken at once, while the program runs, by a
  thread reading the socket. A pause sets the trace of every frame of
  the program, so it stops at the next line even in a loop no
  breakpoint was in.

  A breakpoint with a condition stops only where the condition holds,
  as 'bdb' decides; one whose condition raises stops, as in 'pdb'. A
  breakpoint with a message to log does not stop: the message is
  written to the output of the program, in its order with the rest, its
  braces filled in as an f-string's in the frame, and the program goes
  on.

  The program runs with its own path of imports, as if Python ran it:
  the folder of the file first, or the folder Python runs in for a
  module. The frames of the agent, of 'bdb' and of 'runpy' are not the
  program's, and are never stopped in.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def describeValue(value: Any) -> str:
    """Gives a short text of a value, or why it has none."""
    try:
      return DebugAgent.__value_repr__.repr(value)
    except Exception as refusal:
      return '<repr raised %s>' % type(refusal).__name__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SHOWN = 300
  BREAKS = 'CUTE_IDE_BREAKS'
  SETTINGS = 'CUTE_IDE_BREAK_SETTINGS'
  WATCHES = 'CUTE_IDE_WATCHES'

  #  Fallback Variables

  #  Private Variables
  __value_repr__ = reprlib.Repr()
  __value_repr__.maxstring = 160
  __value_repr__.maxother = 160
  __value_repr__.maxlist = 12
  __value_repr__.maxdict = 12
  __agent_socket__ = None
  __agent_lock__ = None
  __agent_commands__ = None
  __agent_frames__ = None
  __agent_mode__ = 'run'
  __agent_paused__ = False
  __main_thread__ = None
  __own_files__ = None
  #  The message of each breakpoint that logs, by its file and line, and
  #  the expressions watched.
  __break_logs__ = None
  __agent_watches__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isOwn(self, frame: FrameType) -> bool:
    """Tells whether a frame is the agent's, not the program's."""
    name = frame.f_code.co_filename
    return name.startswith('<frozen') or self.canonic(name) in (
        self.__own_files__)

  def _findFrames(self, frame: FrameType) -> List[FrameType]:
    """Gives the frames of the program from one out, innermost first."""
    frames = []
    while frame is not None:
      if not self.isOwn(frame):
        frames.append(frame)
      frame = frame.f_back
    return frames

  def _describeFrame(self, index: int) -> List[List[str]]:
    """Gives the variables of a frame stopped in, by its index: each its
    name, the name of its type and a short text of it."""
    frames = self.__agent_frames__ or []
    if not 0 <= index < len(frames):
      return []
    rows = []
    for name, value in sorted(frames[index].f_locals.items()):
      if name.startswith('__') and name.endswith('__'):
        continue
      rows.append([name, type(value).__name__, self.describeValue(value)])
      if len(rows) >= self.SHOWN:
        break
    return rows

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setBreaks(self, path: str, lines: List[int],
                settings: Optional[Dict[str, Any]] = None) -> None:
    """Sets the breakpoints of a file, the lines from 1, in the place of
    those it had, with the condition and the message to log of those
    that have them, by their lines."""
    path = self.canonic(path)
    self.clear_all_file_breaks(path)
    for key in [key for key in self.__break_logs__ if key[0] == path]:
      del self.__break_logs__[key]
    for line in lines:
      setting = (settings or {}).get(str(line)) or (settings or {}).get(
          int(line)) or {}
      self.set_break(path, int(line), cond=setting.get('condition') or None)
      if setting.get('log'):
        self.__break_logs__[(path, int(line))] = setting['log']

  def setWatches(self, texts: List[str]) -> None:
    """Sets the expressions watched."""
    self.__agent_watches__ = [str(text) for text in texts]

  def _goOn(self) -> None:
    """Runs on to the next breakpoint, the trace kept, so breakpoints set
    while the program runs still stop it; 'bdb's own 'set_continue'
    takes the trace away when there are none."""
    self.__agent_mode__ = 'run'
    self._set_stopinfo(self.botframe, None, -1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, connection: socket.socket) -> None:
    """The agent of a socket connected to CutiePy, the thread reading
    it started."""
    super().__init__()
    self.__agent_socket__ = connection
    self.__agent_lock__ = threading.Lock()
    self.__agent_commands__ = queue.Queue()
    self.__main_thread__ = threading.get_ident()
    self.__break_logs__ = {}
    self.__agent_watches__ = []
    self.__own_files__ = {self.canonic(name) for name in (
        __file__, bdb.__file__, runpy.__file__, threading.__file__)}
    reader = threading.Thread(target=self._read, daemon=True)
    reader.start()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def send(self, record: Dict[str, Any]) -> None:
    """Tells CutiePy something, as one line of JSON."""
    line = json.dumps(record, ensure_ascii=True) + '\n'
    with self.__agent_lock__:
      try:
        self.__agent_socket__.sendall(line.encode('ascii'))
      except OSError:
        pass

  def _read(self) -> None:
    """Reads what CutiePy tells, in a thread of its own: breakpoints
    and pauses are taken at once, the rest kept for the program stopped;
    the end of the socket quits."""
    reader = self.__agent_socket__.makefile('r', encoding='utf-8')
    try:
      for line in reader:
        if not line.strip():
          continue
        record = json.loads(line)
        if record.get('do') == 'breaks':
          self.setBreaks(record['file'], record['lines'],
                         record.get('settings'))
        elif record.get('do') == 'watches':
          self.setWatches(record.get('texts', []))
        elif record.get('do') == 'pause':
          self._pause()
        else:
          self.__agent_commands__.put(record)
    except (OSError, ValueError):
      pass
    self.__agent_commands__.put({'do': 'quit'})

  def _pause(self) -> None:
    """Stops the program at its next line: every frame of it traced, and
    the next line wanted."""
    self.__agent_paused__ = True
    frame = sys._current_frames().get(self.__main_thread__)
    while frame is not None:
      frame.f_trace = self.trace_dispatch
      frame = frame.f_back
    self.set_step()

  def _interact(self, frame: FrameType, reason: str, text: str = '') -> None:
    """Tells where the program stopped, and does what CutiePy tells
    until it says how to go on."""
    frames = self._findFrames(frame)
    self.__agent_frames__ = frames
    self.send({
        'event': 'stopped', 'reason': reason, 'text': text,
        'frames': [[f.f_code.co_name, self.canonic(f.f_code.co_filename),
                    f.f_lineno] for f in frames],
        'variables': self._describeFrame(0),
        'watches': self._watch(0)})
    while True:
      record = self.__agent_commands__.get()
      do = record.get('do')
      if do == 'frame':
        index = int(record.get('index', 0))
        self.send({'event': 'frame', 'index': index,
                   'variables': self._describeFrame(index),
                   'watches': self._watch(index)})
        continue
      if do == 'evaluate':
        self._evaluate(record.get('text', ''), int(record.get('index', 0)))
        continue
      break
    self.__agent_frames__ = None
    self.__agent_paused__ = False
    if do == 'next':
      self.__agent_mode__ = 'run'
      self.set_next(frame)
    elif do == 'step':
      self.__agent_mode__ = 'step'
      self.set_step()
    elif do == 'return':
      self.__agent_mode__ = 'run'
      self.set_return(frame)
    elif do == 'quit':
      self.set_quit()
    else:
      self._goOn()
    self.send({'event': 'running'})

  def _watch(self, index: int) -> List[List[str]]:
    """Gives what each expression watched gives in a frame, or what it
    raised."""
    frames = self.__agent_frames__ or []
    if not 0 <= index < len(frames):
      return []
    frame, found = frames[index], []
    for text in list(self.__agent_watches__):
      try:
        value = self.describeValue(eval(text, frame.f_globals,
                                        frame.f_locals))
      except Exception as refusal:
        value = '%s: %s' % (type(refusal).__name__, refusal)
      found.append([text, value])
    return found

  @staticmethod
  def _log(frame: FrameType, message: str) -> None:
    """Writes the message of a breakpoint that logs to the output of
    the program, its braces filled in as an f-string's in a frame, or
    with why they could not be."""
    try:
      text = str(eval('f' + repr(message), frame.f_globals,
                      frame.f_locals))
    except Exception as refusal:
      text = '%s (%s: %s)' % (message, type(refusal).__name__, refusal)
    sys.stdout.write(text + '\n')
    sys.stdout.flush()

  def _evaluate(self, text: str, index: int) -> None:
    """Runs a line of Python in a frame stopped in, and tells what it
    gave, or what it raised."""
    frames = self.__agent_frames__ or []
    if not 0 <= index < len(frames):
      self.send({'event': 'value', 'text': text, 'value': 'no frame'})
      return
    frame = frames[index]
    try:
      try:
        code = compile(text, '<evaluate>', 'eval')
      except SyntaxError:
        exec(compile(text, '<evaluate>', 'exec'), frame.f_globals,
             frame.f_locals)
        value = 'done'
      else:
        value = self.describeValue(eval(code, frame.f_globals,
                                        frame.f_locals))
    except Exception as refusal:
      value = '%s: %s' % (type(refusal).__name__, refusal)
    self.send({'event': 'value', 'text': text, 'value': value})

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def user_line(self, frame: FrameType) -> None:
    """Python stopped at a line: in a frame of the agent it goes on, or
    steps on to the program's; in the program's it tells why."""
    if self.isOwn(frame):
      if self.__agent_mode__ == 'step' or self.__agent_paused__:
        self.set_step()
      else:
        self._goOn()
      return
    if self.__agent_paused__:
      reason = 'pause'
    elif self.__agent_mode__ == 'step' or self.stopframe is not (
        self.botframe):
      reason = 'step'
    else:
      reason = 'breakpoint'
      message = self.__break_logs__.get((self.canonic(
          frame.f_code.co_filename), frame.f_lineno))
      if message is not None:
        self._log(frame, message)
        self._goOn()
        return
    self._interact(frame, reason)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def runProgram(self, module: Optional[str], path: Optional[str],
                 arguments: List[str]) -> int:
    """Runs the program, a module or a file, with its arguments, and
    gives its exit code. An exception it does not catch is told, and the
    program stopped where it was raised, before it ends."""
    if module is not None:
      sys.argv = ['-m'] + arguments
      sys.path[0] = os.getcwd()
      call, target = runpy.run_module, module
      options = {'run_name': '__main__', 'alter_sys': True}
    else:
      sys.argv = [path] + arguments
      sys.path[0] = os.path.dirname(os.path.abspath(path))
      call, target, options = runpy.run_path, path, {'run_name': '__main__'}
    try:
      self.runcall(call, target, **options)
    except bdb.BdbQuit:
      return 1
    except SystemExit as leaving:
      code = leaving.code
      if code is None or isinstance(code, int):
        return code or 0
      sys.stderr.write('%s\n' % code)
      return 1
    except BaseException as raised:
      text = ''.join(traceback.format_exception(type(raised), raised,
                                                raised.__traceback__))
      sys.stderr.write(text)
      sys.stderr.flush()
      frame = None
      place = raised.__traceback__
      while place is not None:
        if not self.isOwn(place.tb_frame):
          frame = place.tb_frame
        place = place.tb_next
      if frame is not None:
        self._interact(frame, 'exception', '%s: %s' % (
            type(raised).__name__, raised))
      return 1
    return 0


def main(arguments: List[str]) -> int:
  """Connects to CutiePy at the port given, sets the breakpoints it
  put in the environment, and runs the program."""
  port, rest = int(arguments[0]), list(arguments[1:])
  module = path = None
  if rest[:1] == ['-m']:
    module, rest = rest[1], rest[2:]
  else:
    path, rest = rest[0], rest[1:]
  connection = socket.create_connection(('127.0.0.1', port), timeout=10)
  connection.settimeout(None)
  agent = DebugAgent(connection)
  breaks = json.loads(os.environ.pop(DebugAgent.BREAKS, '{}'))
  settings = json.loads(os.environ.pop(DebugAgent.SETTINGS, '{}'))
  for file, lines in breaks.items():
    agent.setBreaks(file, lines, settings.get(file))
  agent.setWatches(json.loads(os.environ.pop(DebugAgent.WATCHES, '[]')))
  return agent.runProgram(module, path, rest)


if __name__ == '__main__':
  sys.exit(main(sys.argv[1:]))
