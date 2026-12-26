"""
TestQEventLoop asks each function of QEventLoop what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDeadlineTimer, QEvent, QEventLoop, QObject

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

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QEventLoop::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QEventLoop::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_made(self) -> None:
    """What a new QEventLoop answers."""
    #  QEventLoop::QEventLoop(QObject *parent)
    parent = QObject()
    made = QEventLoop(parent)
    parent2 = QObject()
    made = QEventLoop(parent2)
    made = QEventLoop()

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
        one.processEvents(QEventLoop.ProcessEventsFlags.X11ExcludeTimers),
        False)
    self.assertAnswer(
        other.processEvents(QEventLoop.ProcessEventsFlags.WaitForMoreEvents),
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

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QEventLoop::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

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

class TestQEventLoopOfQt(TestQEventLoop):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
