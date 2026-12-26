"""
TestQTimer asks each function of QTimer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QTimer, QTimerEvent, Qt

from tests.charon_test import CharonTest


class TestQTimer(CharonTest):
  """The functions of QTimer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTimer()
    self.other = QTimer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTimer::tr(const char *s, const char *c, int n)
    self.assertAnswer(QTimer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTimer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTimer.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTimer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTimer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QTimer::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_timer_id(self) -> None:
    """What 'timerId' answers."""
    one, other = self.one, self.other
    #  int QTimer::timerId() const
    self.assertAnswer(one.timerId(), -1)
    self.assertAnswer(other.timerId(), -1)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  Qt::TimerId QTimer::id() const
    self.assertAnswer(one.id(), Qt.TimerId.Invalid)
    self.assertAnswer(other.id(), Qt.TimerId.Invalid)

  def test_interval(self) -> None:
    """What 'interval' answers."""
    one, other = self.one, self.other
    #  int QTimer::interval() const
    self.assertAnswer(one.interval(), 0)
    self.assertAnswer(other.interval(), 0)

  def test_remaining_time(self) -> None:
    """What 'remainingTime' answers."""
    one, other = self.one, self.other
    #  int QTimer::remainingTime() const
    self.assertAnswer(one.remainingTime(), -1)
    self.assertAnswer(other.remainingTime(), -1)

  def test_timer_type(self) -> None:
    """What 'timerType' answers."""
    one, other = self.one, self.other
    #  Qt::TimerType QTimer::timerType() const
    self.assertAnswer(one.timerType(), Qt.TimerType.CoarseTimer)
    self.assertAnswer(other.timerType(), Qt.TimerType.CoarseTimer)

  def test_is_single_shot(self) -> None:
    """What 'isSingleShot' answers."""
    one, other = self.one, self.other
    #  bool QTimer::isSingleShot() const
    self.assertAnswer(one.isSingleShot(), False)
    self.assertAnswer(other.isSingleShot(), False)

  def test_interval_as_duration(self) -> None:
    """What 'intervalAsDuration' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QTimer::intervalAsDuration() const
    self.assertAnswer(one.intervalAsDuration(), 0)
    self.assertAnswer(other.intervalAsDuration(), 0)

  def test_remaining_time_as_duration(self) -> None:
    """What 'remainingTimeAsDuration' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QTimer::remainingTimeAsDuration() const
    self.assertAnswer(one.remainingTimeAsDuration(), -1)
    self.assertAnswer(other.remainingTimeAsDuration(), -1)

  def test_set_interval(self) -> None:
    """What 'setInterval' answers."""
    one, other = self.one, self.other
    #  void QTimer::setInterval(int msec)
    one.setInterval(2)
    self.assertAnswer(one.interval(), 2)
    self.assertAnswer(one.intervalAsDuration(), 2)
    other.setInterval(3)
    self.assertAnswer(other.interval(), 3)
    self.assertAnswer(other.intervalAsDuration(), 3)

  def test_set_timer_type(self) -> None:
    """What 'setTimerType' answers."""
    one, other = self.one, self.other
    #  void QTimer::setTimerType(Qt::TimerType atype)
    one.setTimerType(Qt.TimerType.CoarseTimer)
    other.setTimerType(Qt.TimerType.VeryCoarseTimer)
    self.assertAnswer(other.timerType(), Qt.TimerType.VeryCoarseTimer)

  def test_set_single_shot(self) -> None:
    """What 'setSingleShot' answers."""
    one, other = self.one, self.other
    #  void QTimer::setSingleShot(bool singleShot)
    one.setSingleShot(True)
    self.assertAnswer(one.isSingleShot(), True)
    other.setSingleShot(False)

  def test_made(self) -> None:
    """What a new QTimer answers."""
    #  QTimer::QTimer(QObject *parent)
    parent = QObject()
    made = QTimer(parent)
    parent2 = QObject()
    made = QTimer(parent2)
    made = QTimer()

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QTimer::start(int msec)
    one.start(2)
    self.assertAnswer(one.interval(), 2)
    self.assertAnswer(one.intervalAsDuration(), 2)
    other.start(3)
    self.assertAnswer(other.interval(), 3)
    self.assertAnswer(other.intervalAsDuration(), 3)
    #  void QTimer::start()
    one.start()
    other.start()

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QTimer::stop()
    one.stop()
    other.stop()

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QTimer::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

class TestQTimerOfQt(TestQTimer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
