"""ScriptRunner runs a program for Cute IDE and passes on what it
writes."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import codecs
import time
from typing import TYPE_CHECKING

from cutienator.QtCore import QObject, QProcess

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List

  from cutienator.QtCore import QTimerEvent

  Output = Callable[[str, str], None]
  Finish = Callable[[int, bool, float], None]


class ScriptRunner(QObject):
  """
  Runs a program in a 'QProcess' and passes on what it writes, as text,
  to the function of output, with the kind 'output' or 'error', and
  tells the function of the end the exit code, whether it crashed or was
  stopped, and how long it ran. Text is read as UTF-8 and may be cut
  anywhere, so a decoder of its own is kept for each channel.

  Qt tells of new output by the signals 'readyReadStandardOutput' and
  'readyReadStandardError', and of the end by 'finished'; the runner
  asks the process on a timer instead, every 'TICK' milliseconds while
  it runs.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  TICK = 30

  #  Fallback Variables

  #  Private Variables
  __runner_process__ = None
  __timer_id__ = None
  __output_action__ = None
  __finish_action__ = None
  __started_at__ = None
  __runner_decoders__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProcess(self) -> QProcess:
    """Gives the process, made once and used for every run."""
    if self.__runner_process__ is None:
      self.__runner_process__ = QProcess(self)
    return self.__runner_process__

  def isRunning(self) -> bool:
    """Tells whether a program runs, or its end is not told yet."""
    return self.__timer_id__ is not None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setOutputAction(self, action: Output) -> None:
    """Sets the function given what the program writes, and its
    kind."""
    self.__output_action__ = action

  def setFinishAction(self, action: Finish) -> None:
    """Sets the function told the end of a run."""
    self.__finish_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _pump(self) -> None:
    """Passes on what the program wrote since the last time."""
    process = self.getProcess()
    for kind, read in (('output', process.readAllStandardOutput),
                       ('error', process.readAllStandardError)):
      data = read()
      if not data.size():
        continue
      text = self.__runner_decoders__[kind].decode(bytes(data))
      if text and self.__output_action__ is not None:
        self.__output_action__(text, kind)

  def _finish(self) -> None:
    """Stops asking, and tells the end."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    process = self.getProcess()
    crashed = process.exitStatus() is QProcess.ExitStatus.CrashExit
    seconds = time.perf_counter() - self.__started_at__
    if self.__finish_action__ is not None:
      self.__finish_action__(process.exitCode(), crashed, seconds)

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
    """Passes on what was written, and tells the end once it came."""
    self._pump()
    if self.getProcess().state() is QProcess.ProcessState.NotRunning:
      self._pump()
      self._finish()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def start(self, program: str, arguments: List[str], folder: str,
            environment: Dict[str, str]) -> None:
    """
    Runs a program with arguments in a folder, with an environment,
    stopping the one running first.

    Raises
    ------

    OSError
      The program did not start.
    """
    if self.isRunning():
      self.stop()
    process = self.getProcess()
    process.setWorkingDirectory(folder)
    process.setEnvironment(['%s=%s' % pair for pair in environment.items()])
    process.setProcessChannelMode(
        QProcess.ProcessChannelMode.SeparateChannels)
    self.__runner_decoders__ = {
        kind: codecs.getincrementaldecoder('utf-8')('replace')
        for kind in ('output', 'error')}
    process.start(program, list(arguments))
    if not process.waitForStarted(5000):
      raise OSError('%s did not start: %s' % (program,
                                              process.errorString()))
    self.__started_at__ = time.perf_counter()
    self.__timer_id__ = self.startTimer(self.TICK)

  def write(self, text: str) -> None:
    """Gives the program text to read, as typed."""
    if self.isRunning():
      self.getProcess().write(text)

  def stop(self) -> None:
    """Kills the program, and tells the end."""
    if not self.isRunning():
      return
    process = self.getProcess()
    process.kill()
    process.waitForFinished(3000)
    self._pump()
    self._finish()
