"""
TestQOpcUaRange asks each function of QOpcUaRange what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaRange

from tests.charon_test import CharonTest


class TestQOpcUaRange(CharonTest):
  """The functions of QOpcUaRange."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaRange(1.5, 0.25)
    self.other = QOpcUaRange()

  def test_low(self) -> None:
    """What 'low' answers."""
    one, other = self.one, self.other
    #  double QOpcUaRange::low() const
    self.assertAnswer(one.low(), 1.5)
    self.assertAnswer(other.low(), 0.0)

  def test_high(self) -> None:
    """What 'high' answers."""
    one, other = self.one, self.other
    #  double QOpcUaRange::high() const
    self.assertAnswer(one.high(), 0.25)
    self.assertAnswer(other.high(), 0.0)

  def test_set_low(self) -> None:
    """What 'setLow' answers."""
    one, other = self.one, self.other
    #  void QOpcUaRange::setLow(double low)
    one.setLow(1.5)
    other.setLow(0.25)
    self.assertAnswer(other.low(), 0.25)

  def test_set_high(self) -> None:
    """What 'setHigh' answers."""
    one, other = self.one, self.other
    #  void QOpcUaRange::setHigh(double high)
    one.setHigh(1.5)
    self.assertAnswer(one.high(), 1.5)
    other.setHigh(0.25)
    self.assertAnswer(other.high(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaRange::operator==(const QOpcUaRange &rhs) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaRange(1.5, 0.25), False)

  def test_made(self) -> None:
    """What a new QOpcUaRange answers."""
    one, other = self.one, self.other
    #  QOpcUaRange::QOpcUaRange()
    made = QOpcUaRange()
    self.assertAnswer(made.low(), 0.0)
    self.assertAnswer(made.high(), 0.0)
    #  QOpcUaRange::QOpcUaRange(const QOpcUaRange &a0)
    made = QOpcUaRange(other)
    self.assertAnswer(made.low(), 0.0)
    self.assertAnswer(made.high(), 0.0)
    made = QOpcUaRange(one)
    #  QOpcUaRange::QOpcUaRange(double low, double high)
    made = QOpcUaRange(1.5, 0.25)
    made = QOpcUaRange(0.25, 3.0)
    self.assertAnswer(made.low(), 0.25)
    self.assertAnswer(made.high(), 3.0)
