"""ServerGuard stops llama-server when CutiePy ends, however it ends, or
stops giving it leave to run. It runs as a program of its own:
'python -I _server_guard.py PID SECONDS'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import signal
import sys
import threading
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List


class ServerGuard:
  """
  Stops llama-server when CutiePy ends, however it ends (closed, a
  crash, or killed), and when CutiePy stops giving it leave to run, as
  a dead hand. 'AiRuntime' starts it beside each server, as a program of
  its own with Python's standard library alone, given the number of the
  server's process and the seconds of silence it allows, and holds the
  pipe of its input open, writing 'BEAT' on a line into it every 2
  seconds from a thread of its own.

  The guard stops the server, asked first and killed after 5 seconds,
  when the pipe closes, as the system closes it when CutiePy ends, or
  when no 'BEAT' came for the seconds allowed, as when CutiePy hangs or
  is paused. Where CutiePy stopped the server itself, it writes 'DONE'
  first, and the guard ends without touching the number, which the
  system may have given to another program since.

  Ctrl+C in the terminal reaches the guard too; it leaves that to
  CutiePy and waits for the pipe.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isRunning(pid: int) -> bool:
    """Tells whether the process of a number runs still; on Windows,
    where asking is stopping, it is taken as stopped."""
    if sys.platform in ('win32', 'cygwin'):
      return False
    try:
      os.kill(pid, 0)
    except ProcessLookupError:
      return False
    except PermissionError:
      return True
    return True

  @classmethod
  def stopServer(cls, pid: int) -> None:
    """Stops the process of a number: asked first, killed after 5
    seconds; on Windows, where both are one, at once."""
    try:
      os.kill(pid, signal.SIGTERM)
    except (ProcessLookupError, OSError):
      return
    waited = time.monotonic() + cls.WAIT
    while time.monotonic() < waited:
      if not cls.isRunning(pid):
        return
      time.sleep(0.1)
    try:
      os.kill(pid, getattr(signal, 'SIGKILL', signal.SIGTERM))
    except (ProcessLookupError, OSError):
      pass

  @classmethod
  def readPipe(cls, heard: List[float], ended: threading.Event,
               done: threading.Event) -> None:
    """Reads the lines from CutiePy: the time of each 'BEAT' into
    'heard', 'DONE' sets 'done', and the pipe closed sets 'ended'."""
    for line in sys.stdin.buffer:
      word = line.strip()
      if word == cls.DONE:
        done.set()
        break
      if word == cls.BEAT:
        heard[0] = time.monotonic()
    ended.set()

  @classmethod
  def main(cls, arguments: List[str]) -> int:
    """Stops the server when the pipe from CutiePy closes or falls silent
    for the seconds allowed, unless CutiePy wrote 'DONE' first."""
    if len(arguments) != 2 or not arguments[0].isdigit():
      sys.stderr.write('Usage: _server_guard.py PID SECONDS\n')
      return 2
    pid, silence = int(arguments[0]), float(arguments[1])
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    heard, ended, done = [time.monotonic()], threading.Event(), (
        threading.Event())
    reader = threading.Thread(target=cls.readPipe,
                              args=(heard, ended, done), daemon=True)
    reader.start()
    while not ended.wait(0.25):
      if time.monotonic() - heard[0] > silence:
        break
    if not done.is_set():
      cls.stopServer(pid)
    return 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What CutiePy writes when it stopped the server itself.
  DONE = b'DONE'
  #  What CutiePy writes every 2 seconds: leave to run on.
  BEAT = b'BEAT'
  #  The seconds the server is given to stop when asked.
  WAIT = 5.0

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables


if __name__ == '__main__':
  sys.exit(ServerGuard.main(sys.argv[1:]))
