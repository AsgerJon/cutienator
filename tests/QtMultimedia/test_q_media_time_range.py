"""
TestQMediaTimeRange asks each function of QMediaTimeRange what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QMediaTimeRange

from tests.charon_test import CharonTest


class TestQMediaTimeRange(CharonTest):
  """The functions of QMediaTimeRange."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaTimeRange(2, 3)
    self.other = QMediaTimeRange()

  def test_earliest_time(self) -> None:
    """What 'earliestTime' answers."""
    one, other = self.one, self.other
    #  qint64 QMediaTimeRange::earliestTime() const
    self.assertAnswer(one.earliestTime(), 2)
    self.assertAnswer(other.earliestTime(), 0)

  def test_latest_time(self) -> None:
    """What 'latestTime' answers."""
    one, other = self.one, self.other
    #  qint64 QMediaTimeRange::latestTime() const
    self.assertAnswer(one.latestTime(), 3)
    self.assertAnswer(other.latestTime(), 0)

  def test_intervals(self) -> None:
    """What 'intervals' answers."""
    one, other = self.one, self.other
    #  QList<QMediaTimeRange::Interval> QMediaTimeRange::intervals() const
    self.assertEqual(len(one.intervals()), 1)
    self.assertEqual(len(other.intervals()), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QMediaTimeRange::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_continuous(self) -> None:
    """What 'isContinuous' answers."""
    one, other = self.one, self.other
    #  bool QMediaTimeRange::isContinuous() const
    self.assertAnswer(one.isContinuous(), True)
    self.assertAnswer(other.isContinuous(), True)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QMediaTimeRange::contains(qint64 time) const
    self.assertAnswer(one.contains(2), True)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), False)
    self.assertAnswer(other.contains(7), False)

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QMediaTimeRange &QMediaTimeRange::operator+=(const QMediaTimeRange
    #      &a0)
    one += other
    other += one
    self.assertAnswer(other.earliestTime(), 2)
    self.assertAnswer(other.latestTime(), 3)
    self.assertEqual(len(other.intervals()), 1)
    self.assertAnswer(other.isEmpty(), False)

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QMediaTimeRange &QMediaTimeRange::operator-=(const QMediaTimeRange
    #      &a0)
    one -= other
    other -= one

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMediaTimeRange &lhs, const QMediaTimeRange
    #      &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMediaTimeRange(2, 3), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMediaTimeRange &lhs, const QMediaTimeRange
    #      &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMediaTimeRange(2, 3), True)

  def test_made(self) -> None:
    """What a new QMediaTimeRange answers."""
    one, other = self.one, self.other
    #  QMediaTimeRange::QMediaTimeRange()
    made = QMediaTimeRange()
    self.assertAnswer(made.earliestTime(), 0)
    self.assertAnswer(made.latestTime(), 0)
    self.assertEqual(len(made.intervals()), 0)
    self.assertAnswer(made.isEmpty(), True)
    #  QMediaTimeRange::QMediaTimeRange(qint64 start, qint64 end)
    made = QMediaTimeRange(2, 3)
    made = QMediaTimeRange(3, 5)
    self.assertAnswer(made.earliestTime(), 3)
    self.assertAnswer(made.latestTime(), 5)
    #  QMediaTimeRange::QMediaTimeRange(const QMediaTimeRange &range)
    made = QMediaTimeRange(other)
    self.assertAnswer(made.earliestTime(), 0)
    self.assertAnswer(made.latestTime(), 0)
    self.assertEqual(len(made.intervals()), 0)
    self.assertAnswer(made.isEmpty(), True)
    made = QMediaTimeRange(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::swap(QMediaTimeRange &other)
    one.swap(other)
    self.assertAnswer(one.earliestTime(), 0)
    self.assertAnswer(one.latestTime(), 0)
    self.assertEqual(len(one.intervals()), 0)
    self.assertAnswer(one.isEmpty(), True)
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::detach()
    one.detach()
    other.detach()

  def test_add_interval(self) -> None:
    """What 'addInterval' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::addInterval(qint64 start, qint64 end)
    one.addInterval(2, 3)
    other.addInterval(3, 5)
    self.assertAnswer(other.earliestTime(), 3)
    self.assertAnswer(other.latestTime(), 5)
    self.assertEqual(len(other.intervals()), 1)
    self.assertAnswer(other.isEmpty(), False)

  def test_add_time_range(self) -> None:
    """What 'addTimeRange' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::addTimeRange(const QMediaTimeRange &a0)
    one.addTimeRange(other)
    other.addTimeRange(one)
    self.assertAnswer(other.earliestTime(), 2)
    self.assertAnswer(other.latestTime(), 3)
    self.assertEqual(len(other.intervals()), 1)
    self.assertAnswer(other.isEmpty(), False)

  def test_remove_interval(self) -> None:
    """What 'removeInterval' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::removeInterval(qint64 start, qint64 end)
    one.removeInterval(2, 3)
    self.assertAnswer(one.earliestTime(), 0)
    self.assertAnswer(one.latestTime(), 0)
    self.assertEqual(len(one.intervals()), 0)
    self.assertAnswer(one.isEmpty(), True)
    other.removeInterval(3, 5)

  def test_remove_time_range(self) -> None:
    """What 'removeTimeRange' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::removeTimeRange(const QMediaTimeRange &a0)
    one.removeTimeRange(other)
    other.removeTimeRange(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QMediaTimeRange::clear()
    one.clear()
    self.assertAnswer(one.earliestTime(), 0)
    self.assertAnswer(one.latestTime(), 0)
    self.assertEqual(len(one.intervals()), 0)
    self.assertAnswer(one.isEmpty(), True)
    other.clear()
