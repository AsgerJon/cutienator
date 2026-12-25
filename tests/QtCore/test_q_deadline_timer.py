"""
TestQDeadlineTimer asks each function of QDeadlineTimer what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDeadlineTimer, Qt

from tests.charon_test import CharonTest


class TestQDeadlineTimer(CharonTest):
  """The functions of QDeadlineTimer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)
    self.other = QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)

  def test_is_forever(self) -> None:
    """What 'isForever' answers."""
    one, other = self.one, self.other
    #  bool QDeadlineTimer::isForever() const
    self.assertAnswer(one.isForever(), True)
    self.assertAnswer(other.isForever(), True)

  def test_has_expired(self) -> None:
    """What 'hasExpired' answers."""
    one, other = self.one, self.other
    #  bool QDeadlineTimer::hasExpired() const
    self.assertAnswer(one.hasExpired(), False)
    self.assertAnswer(other.hasExpired(), False)

  def test_timer_type(self) -> None:
    """What 'timerType' answers."""
    one, other = self.one, self.other
    #  Qt::TimerType QDeadlineTimer::timerType() const
    self.assertAnswer(one.timerType(), Qt.TimerType.CoarseTimer)
    self.assertAnswer(other.timerType(), Qt.TimerType.CoarseTimer)

  def test_remaining_time(self) -> None:
    """What 'remainingTime' answers."""
    one, other = self.one, self.other
    #  qint64 QDeadlineTimer::remainingTime() const
    self.assertAnswer(one.remainingTime(), -1)
    self.assertAnswer(other.remainingTime(), -1)

  def test_remaining_time_nsecs(self) -> None:
    """What 'remainingTimeNSecs' answers."""
    one, other = self.one, self.other
    #  qint64 QDeadlineTimer::remainingTimeNSecs() const
    self.assertAnswer(one.remainingTimeNSecs(), -1)
    self.assertAnswer(other.remainingTimeNSecs(), -1)

  def test_deadline(self) -> None:
    """What 'deadline' answers."""
    one, other = self.one, self.other
    #  qint64 QDeadlineTimer::deadline() const
    self.assertAnswer(one.deadline(), 9223372036854775807)
    self.assertAnswer(other.deadline(), 9223372036854775807)

  def test_deadline_nsecs(self) -> None:
    """What 'deadlineNSecs' answers."""
    one, other = self.one, self.other
    #  qint64 QDeadlineTimer::deadlineNSecs() const
    self.assertAnswer(one.deadlineNSecs(), 9223372036854775807)
    self.assertAnswer(other.deadlineNSecs(), 9223372036854775807)

  def test_set_timer_type(self) -> None:
    """What 'setTimerType' answers."""
    one, other = self.one, self.other
    #  void QDeadlineTimer::setTimerType(Qt::TimerType type)
    one.setTimerType(Qt.TimerType.CoarseTimer)
    other.setTimerType(Qt.TimerType.VeryCoarseTimer)

  def test_set_remaining_time(self) -> None:
    """What 'setRemainingTime' answers."""
    one, other = self.one, self.other
    #  void QDeadlineTimer::setRemainingTime(qint64 msecs, Qt::TimerType
    #      type)
    one.setRemainingTime(2, Qt.TimerType.CoarseTimer)
    other.setRemainingTime(3, Qt.TimerType.VeryCoarseTimer)
    one.setRemainingTime(2)

  def test_set_precise_remaining_time(self) -> None:
    """What 'setPreciseRemainingTime' answers."""
    one, other = self.one, self.other
    #  void QDeadlineTimer::setPreciseRemainingTime(qint64 secs, qint64
    #      nsecs, Qt::TimerType type)
    one.setPreciseRemainingTime(2, 3, Qt.TimerType.CoarseTimer)
    other.setPreciseRemainingTime(3, 5, Qt.TimerType.VeryCoarseTimer)
    one.setPreciseRemainingTime(2)
    one.setPreciseRemainingTime(2, 3)

  def test_set_deadline(self) -> None:
    """What 'setDeadline' answers."""
    one, other = self.one, self.other
    #  void QDeadlineTimer::setDeadline(qint64 msecs, Qt::TimerType
    #      timerType)
    one.setDeadline(2, Qt.TimerType.CoarseTimer)
    other.setDeadline(3, Qt.TimerType.VeryCoarseTimer)
    one.setDeadline(2)

  def test_set_precise_deadline(self) -> None:
    """What 'setPreciseDeadline' answers."""
    one, other = self.one, self.other
    #  void QDeadlineTimer::setPreciseDeadline(qint64 secs, qint64 nsecs,
    #      Qt::TimerType type)
    one.setPreciseDeadline(2, 3, Qt.TimerType.CoarseTimer)
    other.setPreciseDeadline(3, 5, Qt.TimerType.VeryCoarseTimer)
    one.setPreciseDeadline(2)
    one.setPreciseDeadline(2, 3)

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  qint64 operator-(QDeadlineTimer dt1, QDeadlineTimer dt2)
    self.assertAnswer(one - other, 0)
    self.assertAnswer(other - one, 0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(
        other > QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(
        other <= QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QDeadlineTimer &lhs, const QDeadlineTimer &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(
        other >= QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        True)

  def test_made(self) -> None:
    """What a new QDeadlineTimer answers."""
    one, other = self.one, self.other
    #  QDeadlineTimer::QDeadlineTimer()
    made = QDeadlineTimer()
    #  QDeadlineTimer::QDeadlineTimer(Qt::TimerType type_)
    made = QDeadlineTimer(Qt.TimerType.CoarseTimer)
    made = QDeadlineTimer(Qt.TimerType.VeryCoarseTimer)
    #  QDeadlineTimer::QDeadlineTimer(ForeverConstant a0, Qt::TimerType
    #      type_)
    made = QDeadlineTimer(
        QDeadlineTimer.ForeverConstant(3), Qt.TimerType.CoarseTimer)
    made = QDeadlineTimer(
        QDeadlineTimer.ForeverConstant(5), Qt.TimerType.VeryCoarseTimer)
    made = QDeadlineTimer(QDeadlineTimer.ForeverConstant(3))
    #  QDeadlineTimer::QDeadlineTimer(qint64 msecs, Qt::TimerType type)
    made = QDeadlineTimer(2, Qt.TimerType.CoarseTimer)
    made = QDeadlineTimer(3, Qt.TimerType.VeryCoarseTimer)
    made = QDeadlineTimer(2)
    #  QDeadlineTimer::QDeadlineTimer(const QDeadlineTimer &other)
    made = QDeadlineTimer(other)
    made = QDeadlineTimer(one)
