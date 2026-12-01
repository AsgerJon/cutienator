"""DebugSession is a program of Python run under the debugger of Cute
IDE: the program's process and the socket its agent talks over."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QHostAddress, QTcpServer

from ._script_runner import ScriptRunner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Sequence

  from cutienator.QtCore import QTimerEvent

  Event = Callable[[Dict[str, Any]], None]
  Output = Callable[[str, str], None]
  Finish = Callable[[int, bool, float], None]


class DebugSession(QObject):
  """
  Runs a program under '_debug_agent.py', the debugger that Python runs
  in the program's own process, and talks with it: a 'QTcpServer' on
  this computer alone, at a port the system picks, which the agent
  connects to; one JSON object a line each way, as the agent tells.

  What the agent tells goes to the function of events, a dict each;
  what the program writes, and its end, go as for a 'ScriptRunner',
  which runs the process. What is sent before the agent connected is
  kept and sent once it has.

  Qt tells of a connection by the signal 'newConnection' and of what
  came by 'readyRead'; the session asks on a timer instead, every
  'TICK' milliseconds while the program runs.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getAgentPath() -> str:
    """Gives the path of the agent, the file Python runs the program
    with."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        '_debug_agent.py')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  TICK = 30
  BREAKS = 'CUTE_IDE_BREAKS'
  SETTINGS = 'CUTE_IDE_BREAK_SETTINGS'
  WATCHES = 'CUTE_IDE_WATCHES'

  #  Fallback Variables

  #  Private Variables
  __session_server__ = None
  __session_socket__ = None
  __session_runner__ = None
  __session_buffer__ = b''
  __session_waiting__ = None
  __event_action__ = None
  __finish_action__ = None
  __timer_id__ = None
  __session_stopped__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRunner(self) -> ScriptRunner:
    """Gives the runner of the program's process."""
    return self.__session_runner__

  def isRunning(self) -> bool:
    """Tells whether a program runs under the debugger."""
    return self.__session_runner__.isRunning()

  def isConnected(self) -> bool:
    """Tells whether the agent connected."""
    return self.__session_socket__ is not None

  def getStopped(self) -> Optional[Dict[str, Any]]:
    """Gives what the agent told when the program last stopped, while it
    is stopped, or None while it runs."""
    return self.__session_stopped__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setEventAction(self, action: Event) -> None:
    """Sets the function given each thing the agent tells."""
    self.__event_action__ = action

  def setOutputAction(self, action: Output) -> None:
    """Sets the function given what the program writes, and its kind."""
    self.__session_runner__.setOutputAction(action)

  def setFinishAction(self, action: Finish) -> None:
    """Sets the function told the end of the program."""
    self.__finish_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteFinish(self, code: int, crashed: bool, seconds: float) -> None:
    """The program ended: what the agent told last is read, the server
    closed, and the end told."""
    self._readAgent()
    self._close()
    if self.__finish_action__ is not None:
      self.__finish_action__(code, crashed, seconds)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QObject] = None) -> None:
    """A session with no program run yet."""
    super().__init__(parent)
    self.__session_runner__ = ScriptRunner(self)
    self.__session_runner__.setFinishAction(self._noteFinish)
    self.__session_waiting__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readAgent(self) -> None:
    """Takes the connection of the agent when it came, sends what waits,
    and passes on each line it told."""
    server = self.__session_server__
    if self.__session_socket__ is None and server is not None and (
        server.hasPendingConnections()):
      self.__session_socket__ = server.nextPendingConnection()
      for line in self.__session_waiting__:
        self.__session_socket__.write(line)
      self.__session_waiting__ = []
    connection = self.__session_socket__
    if connection is None:
      return
    data = connection.readAll()
    if not data.size():
      return
    self.__session_buffer__ += bytes(data)
    *lines, self.__session_buffer__ = self.__session_buffer__.split(b'\n')
    for line in lines:
      if not line.strip():
        continue
      record = json.loads(line.decode('utf-8'))
      if record.get('event') == 'stopped':
        self.__session_stopped__ = record
      elif record.get('event') == 'running':
        self.__session_stopped__ = None
      if self.__event_action__ is not None:
        self.__event_action__(record)

  def _close(self) -> None:
    """Stops asking, and closes the socket and the server."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    if self.__session_socket__ is not None:
      self.__session_socket__.abort()
      self.__session_socket__ = None
    if self.__session_server__ is not None:
      self.__session_server__.close()
      self.__session_server__.deleteLater()
      self.__session_server__ = None
    self.__session_stopped__ = None
    self.__session_waiting__ = []
    self.__session_buffer__ = b''

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: QTimerEvent) -> None:
    """Asks the agent what it told."""
    self._readAgent()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def start(self, program: str, arguments: List[str], folder: str,
            environment: Dict[str, str], breaks: Dict[str, List[int]],
            settings: Optional[Dict[str, Dict[int, Dict[str, str]]]] = None,
            watches: Sequence[str] = ()) -> None:
    """
    Runs a program under the agent: Python, the arguments that name the
    program, a file or '-m' and a module, and its own, in a folder, with
    an environment and the breakpoints of each file, its lines from 1,
    the condition and the message to log of those that have them, by
    file and line, and the expressions watched. A program running under
    the debugger is stopped first.

    Raises
    ------

    OSError
      The server could not listen, or the program did not start.
    """
    self.stop()
    server = QTcpServer(self)
    if not server.listen(QHostAddress('127.0.0.1'), 0):
      raise OSError('The debugger cannot listen: %s' % server.errorString())
    self.__session_server__ = server
    environment = dict(environment)
    environment[self.BREAKS] = json.dumps(breaks)
    environment[self.SETTINGS] = json.dumps({
        path: {str(line): setting for line, setting in lines.items()}
        for path, lines in (settings or {}).items()})
    environment[self.WATCHES] = json.dumps(list(watches))
    agent = ['-u', self.getAgentPath(), str(server.serverPort())]
    try:
      self.__session_runner__.start(program, agent + list(arguments),
                                    folder, environment)
    except OSError:
      self._close()
      raise
    self.__timer_id__ = self.startTimer(self.TICK)

  def send(self, record: Dict[str, Any]) -> None:
    """Tells the agent something, now or once it connected."""
    line = json.dumps(record, ensure_ascii=True) + '\n'
    if self.__session_socket__ is None:
      self.__session_waiting__.append(line)
      return
    self.__session_socket__.write(line)

  def sendBreaks(self, path: str, lines: List[int],
                 settings: Optional[Dict[int, Dict[str, str]]] = None
                 ) -> None:
    """Tells the agent the breakpoints of a file, its lines from 1, and
    the condition and the message of those that have them, while a
    program runs."""
    if self.isRunning():
      self.send({'do': 'breaks', 'file': path, 'lines': list(lines),
                 'settings': {str(line): setting for line, setting in (
                     settings or {}).items()}})

  def sendWatches(self, watches: Sequence[str]) -> None:
    """Tells the agent the expressions watched, while a program
    runs."""
    if self.isRunning():
      self.send({'do': 'watches', 'texts': list(watches)})

  def write(self, text: str) -> None:
    """Gives the program text to read, as typed."""
    self.__session_runner__.write(text)

  def stop(self) -> None:
    """Kills the program, and tells the end."""
    self.__session_runner__.stop()
    self._close()
