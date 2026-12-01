"""TerminalSession runs the shell of the terminal of CutiePy, on a
terminal of its own where the system has them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import queue
import signal
import subprocess
import sys
import threading
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional


class TerminalSession:
  """
  One shell: on Linux and macOS on a pseudo-terminal, Python's 'pty',
  so the shell edits its own lines, keeps its history and completes on
  Tab, and Ctrl+C reaches the program running in it; on Windows, where
  Python has no such terminal, through pipes.

  'read' gives what the shell wrote since the last read, never
  waiting; 'write' gives it what is typed, as the bytes of the keys;
  'isRunning' tells whether it still runs; 'stop' ends it and what it
  runs.

  The shell is the user's, '$SHELL', else 'bash' or 'sh', or
  'cmd.exe' on Windows. It is told 'TERM=dumb', and to page with
  'cat', so programs keep to what 'TerminalScreen' shows.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findShell() -> List[str]:
    """Gives the shell to run and its arguments."""
    if sys.platform == 'win32':
      return [os.environ.get('COMSPEC', 'cmd.exe'), '/Q']
    shell = os.environ.get('SHELL', '')
    for candidate in (shell, '/bin/bash', '/bin/sh'):
      if candidate and os.path.isfile(candidate):
        return [candidate, '-i']
    return ['sh', '-i']

  @staticmethod
  def _takeTerminal() -> None:
    """Makes the terminal of the shell, its input, the controlling
    terminal of its new session, in the child before the shell runs:
    else the shell may have none, and Ctrl+C reaches nothing."""
    import fcntl
    import termios
    fcntl.ioctl(0, termios.TIOCSCTTY, 0)

  @staticmethod
  def hasTerminal() -> bool:
    """Tells whether the system gives pseudo-terminals."""
    try:
      import pty  # noqa: F401
    except ImportError:
      return False
    return sys.platform != 'win32'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  CHUNK = 65536

  #  Fallback Variables

  #  Private Variables
  __session_process__ = None
  __session_master__ = None
  __pipe_queue__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isRunning(self) -> bool:
    """Tells whether the shell runs."""
    process = self.__session_process__
    return process is not None and process.poll() is None

  def getExitCode(self) -> Optional[int]:
    """Gives how the shell ended, or None while it runs or before it
    started."""
    process = self.__session_process__
    return None if process is None else process.poll()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def start(self, folder: str, environment: Dict[str, str],
            shell: Optional[List[str]] = None) -> None:
    """
    Starts the shell in a folder, with an environment, the shell of
    'findShell' unless one is given; one running is stopped first.

    Raises
    ------

    OSError
      The shell did not start.
    """
    self.stop()
    command = list(shell or self.findShell())
    environment = dict(environment)
    environment.update({'TERM': 'dumb', 'PAGER': 'cat', 'GIT_PAGER': 'cat',
                        'COLUMNS': '160', 'LINES': '40'})
    if self.hasTerminal():
      import pty
      master, slave = pty.openpty()
      try:
        self.__session_process__ = subprocess.Popen(
            command, cwd=folder, env=environment, stdin=slave,
            stdout=slave, stderr=slave, start_new_session=True,
            close_fds=True, preexec_fn=self._takeTerminal)
      finally:
        os.close(slave)
      os.set_blocking(master, False)
      self.__session_master__ = master
      return
    process = subprocess.Popen(
        command, cwd=folder, env=environment, stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, bufsize=0)
    self.__session_process__ = process
    self.__pipe_queue__ = queue.Queue()
    reader = threading.Thread(target=self._readPipe, args=(
        process, self.__pipe_queue__), daemon=True)
    reader.start()

  @classmethod
  def _readPipe(cls, process: subprocess.Popen, waiting: queue.Queue
                ) -> None:
    """Reads the pipe of a shell, in a thread of its own, until it
    ends."""
    while True:
      try:
        chunk = os.read(process.stdout.fileno(), cls.CHUNK)
      except OSError:
        break
      if not chunk:
        break
      waiting.put(chunk)

  def read(self) -> bytes:
    """Gives what the shell wrote since the last read, b'' where it
    wrote nothing, never waiting."""
    process = self.__session_process__
    if process is None:
      return b''
    chunks = []
    descriptor = self.__session_master__
    if descriptor is None:
      while True:
        try:
          chunks.append(self.__pipe_queue__.get_nowait())
        except queue.Empty:
          return b''.join(chunks)
    while True:
      try:
        chunk = os.read(descriptor, self.CHUNK)
      except (BlockingIOError, InterruptedError):
        break
      except OSError:
        break
      if not chunk:
        break
      chunks.append(chunk)
    return b''.join(chunks)

  def write(self, data: bytes) -> None:
    """Gives the shell the bytes of keys typed; nothing where it does
    not run."""
    if not self.isRunning():
      return
    if self.__session_master__ is not None:
      os.write(self.__session_master__, data)
      return
    self.__session_process__.stdin.write(data.replace(b'\r', b'\r\n'))
    self.__session_process__.stdin.flush()

  def interrupt(self) -> None:
    """Interrupts what runs in the shell, as Ctrl+C does."""
    if self.__session_master__ is not None:
      self.write(b'\x03')
    elif self.isRunning():
      self.__session_process__.send_signal(signal.SIGINT)

  def stop(self) -> None:
    """Ends the shell and what runs in it."""
    process = self.__session_process__
    if process is not None and process.poll() is None:
      try:
        if self.__session_master__ is not None:
          os.killpg(process.pid, signal.SIGHUP)
        else:
          process.terminate()
        process.wait(2)
      except (OSError, subprocess.TimeoutExpired):
        process.kill()
        process.wait(2)
    if self.__session_master__ is not None:
      try:
        os.close(self.__session_master__)
      except OSError:
        pass
    self.__session_master__ = None
    self.__session_process__ = None
