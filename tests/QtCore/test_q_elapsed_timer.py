"""
TestQElapsedTimer asks each function of QElapsedTimer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QElapsedTimer

from tests.charon_test import CharonTest


class TestQElapsedTimer(CharonTest):
  """The functions of QElapsedTimer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QElapsedTimer()
    self.other = QElapsedTimer()

  def test_clock_type(self) -> None:
    """What 'clockType' answers."""
    #  ClockType QElapsedTimer::clockType()
    self.assertAnswer(
        QElapsedTimer.clockType(), QElapsedTimer.ClockType.MonotonicClock)

  def test_is_monotonic(self) -> None:
    """What 'isMonotonic' answers."""
    #  bool QElapsedTimer::isMonotonic()
    self.assertAnswer(QElapsedTimer.isMonotonic(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QElapsedTimer::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_has_expired(self) -> None:
    """What 'hasExpired' answers."""
    one, other = self.one, self.other
    #  bool QElapsedTimer::hasExpired(qint64 timeout) const
    self.assertAnswer(one.hasExpired(2), True)
    self.assertAnswer(other.hasExpired(3), True)
    self.assertAnswer(one.hasExpired(5), True)
    self.assertAnswer(other.hasExpired(7), True)

  def test_msecs_since_reference(self) -> None:
    """What 'msecsSinceReference' answers."""
    one, other = self.one, self.other
    #  qint64 QElapsedTimer::msecsSinceReference() const
    self.assertAnswer(one.msecsSinceReference(), -9223372036854)
    self.assertAnswer(other.msecsSinceReference(), -9223372036854)

  def test_msecs_to(self) -> None:
    """What 'msecsTo' answers."""
    one, other = self.one, self.other
    #  qint64 QElapsedTimer::msecsTo(const QElapsedTimer &other) const
    self.assertAnswer(one.msecsTo(other), 0)
    self.assertAnswer(other.msecsTo(one), 0)

  def test_secs_to(self) -> None:
    """What 'secsTo' answers."""
    one, other = self.one, self.other
    #  qint64 QElapsedTimer::secsTo(const QElapsedTimer &other) const
    self.assertAnswer(one.secsTo(other), 0)
    self.assertAnswer(other.secsTo(one), 0)

  def test_made(self) -> None:
    """What a new QElapsedTimer answers."""
    one, other = self.one, self.other
    #  QElapsedTimer::QElapsedTimer()
    made = QElapsedTimer()
    #  QElapsedTimer::QElapsedTimer(const QElapsedTimer &other)
    made = QElapsedTimer(other)
    made = QElapsedTimer(one)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QElapsedTimer::start()
    one.start()
    self.assertAnswer(one.isValid(), True)
    other.start()
    self.assertAnswer(other.isValid(), True)

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QElapsedTimer::invalidate()
    one.invalidate()
    other.invalidate()
