"""
TestQChronoTimer asks each function of QChronoTimer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChronoTimer, QObject, QTimerEvent, Qt

from tests.charon_test import CharonTest


class TestQChronoTimer(CharonTest):
  """The functions of QChronoTimer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChronoTimer()
    self.other = QChronoTimer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QChronoTimer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QChronoTimer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QChronoTimer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QChronoTimer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QChronoTimer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QChronoTimer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QChronoTimer::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  Qt::TimerId QChronoTimer::id() const
    self.assertAnswer(one.id(), Qt.TimerId.Invalid)
    self.assertAnswer(other.id(), Qt.TimerId.Invalid)

  def test_interval(self) -> None:
    """What 'interval' answers."""
    one, other = self.one, self.other
    #  std::chrono::nanoseconds QChronoTimer::interval() const
    self.assertAnswer(one.interval(), 0)
    self.assertAnswer(other.interval(), 0)

  def test_remaining_time(self) -> None:
    """What 'remainingTime' answers."""
    one, other = self.one, self.other
    #  std::chrono::nanoseconds QChronoTimer::remainingTime() const
    self.assertAnswer(one.remainingTime(), -9223372036854775808)
    self.assertAnswer(other.remainingTime(), -9223372036854775808)

  def test_timer_type(self) -> None:
    """What 'timerType' answers."""
    one, other = self.one, self.other
    #  Qt::TimerType QChronoTimer::timerType() const
    self.assertAnswer(one.timerType(), Qt.TimerType.CoarseTimer)
    self.assertAnswer(other.timerType(), Qt.TimerType.CoarseTimer)

  def test_is_single_shot(self) -> None:
    """What 'isSingleShot' answers."""
    one, other = self.one, self.other
    #  bool QChronoTimer::isSingleShot() const
    self.assertAnswer(one.isSingleShot(), False)
    self.assertAnswer(other.isSingleShot(), False)

  def test_set_interval(self) -> None:
    """What 'setInterval' answers."""
    one, other = self.one, self.other
    #  void QChronoTimer::setInterval(std::chrono::nanoseconds nsec)
    one.setInterval(2)
    self.assertAnswer(one.interval(), 2)
    other.setInterval(3)
    self.assertAnswer(other.interval(), 3)

  def test_set_timer_type(self) -> None:
    """What 'setTimerType' answers."""
    one, other = self.one, self.other
    #  void QChronoTimer::setTimerType(Qt::TimerType atype)
    one.setTimerType(Qt.TimerType.CoarseTimer)
    other.setTimerType(Qt.TimerType.VeryCoarseTimer)
    self.assertAnswer(other.timerType(), Qt.TimerType.VeryCoarseTimer)

  def test_set_single_shot(self) -> None:
    """What 'setSingleShot' answers."""
    one, other = self.one, self.other
    #  void QChronoTimer::setSingleShot(bool singleShot)
    one.setSingleShot(True)
    self.assertAnswer(one.isSingleShot(), True)
    other.setSingleShot(False)

  def test_made(self) -> None:
    """What a new QChronoTimer answers."""
    #  QChronoTimer::QChronoTimer(std::chrono::nanoseconds nsec, QObject
    #      *parent)
    parent = QObject()
    made = QChronoTimer(2, parent)
    self.assertAnswer(made.interval(), 2)
    parent2 = QObject()
    made = QChronoTimer(3, parent2)
    self.assertAnswer(made.interval(), 3)
    made = QChronoTimer(2)
    self.assertAnswer(made.interval(), 2)
    #  QChronoTimer::QChronoTimer(QObject *parent)
    parent3 = QObject()
    made = QChronoTimer(parent3)
    parent4 = QObject()
    made = QChronoTimer(parent4)
    made = QChronoTimer()

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QChronoTimer::start()
    one.start()
    other.start()

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QChronoTimer::stop()
    one.stop()
    other.stop()

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QChronoTimer::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

class TestQChronoTimerOfQt(TestQChronoTimer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
