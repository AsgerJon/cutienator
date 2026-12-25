"""
TestQEventLoop asks each function of QEventLoop what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDeadlineTimer, QEventLoop

from tests.charon_test import CharonTest


class TestQEventLoop(CharonTest):
  """The functions of QEventLoop."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEventLoop()
    self.other = QEventLoop()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QEventLoop::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QEventLoop.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QEventLoop.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QEventLoop.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QEventLoop.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QEventLoop::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_process_events(self) -> None:
    """What 'processEvents' answers."""
    one, other = self.one, self.other
    #  bool QEventLoop::processEvents(ProcessEventsFlags flags)
    self.assertAnswer(
        one.processEvents(
            QEventLoop.ProcessEventsFlags.ExcludeUserInputEvents),
        False)
    self.assertAnswer(
        other.processEvents(QEventLoop.ProcessEventsFlags.ApplicationExec),
        False)
    self.assertAnswer(
        one.processEvents(
            QEventLoop.ProcessEventsFlags.ExcludeUserInputEvents),
        False)
    self.assertAnswer(
        other.processEvents(QEventLoop.ProcessEventsFlags.ApplicationExec),
        False)
    self.assertAnswer(one.processEvents(), False)
    #  void QEventLoop::processEvents(ProcessEventsFlags flags, int
    #      maximumTime)
    one.processEvents(
        QEventLoop.ProcessEventsFlags.ExcludeUserInputEvents, 2)
    other.processEvents(QEventLoop.ProcessEventsFlags.ApplicationExec, 3)
    #  void QEventLoop::processEvents(ProcessEventsFlags flags,
    #      QDeadlineTimer deadline)
    one.processEvents(
        QEventLoop.ProcessEventsFlags.ExcludeUserInputEvents,
        QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever))
    other.processEvents(
        QEventLoop.ProcessEventsFlags.ApplicationExec,
        QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever))

  def test_wake_up(self) -> None:
    """What 'wakeUp' answers."""
    one, other = self.one, self.other
    #  void QEventLoop::wakeUp()
    one.wakeUp()
    other.wakeUp()

  def test_exit(self) -> None:
    """What 'exit' answers."""
    one, other = self.one, self.other
    #  void QEventLoop::exit(int returnCode)
    one.exit(2)
    other.exit(3)
    one.exit()

  def test_quit(self) -> None:
    """What 'quit' answers."""
    one, other = self.one, self.other
    #  void QEventLoop::quit()
    one.quit()
    other.quit()
