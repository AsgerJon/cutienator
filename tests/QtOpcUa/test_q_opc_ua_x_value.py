"""
TestQOpcUaXValue asks each function of QOpcUaXValue what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaXValue

from tests.charon_test import CharonTest


class TestQOpcUaXValue(CharonTest):
  """The functions of QOpcUaXValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaXValue(1.5, 1.5)
    self.other = QOpcUaXValue()

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  double QOpcUaXValue::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), 0.0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  float QOpcUaXValue::value() const
    self.assertAnswer(one.value(), 1.5)
    self.assertAnswer(other.value(), 0.0)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QOpcUaXValue::setX(double x)
    one.setX(1.5)
    other.setX(0.25)
    self.assertAnswer(other.x(), 0.25)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaXValue::setValue(float value)
    one.setValue(1.5)
    other.setValue(0.25)
    self.assertAnswer(other.value(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaXValue::operator==(const QOpcUaXValue &rhs) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaXValue(1.5, 1.5), False)

  def test_made(self) -> None:
    """What a new QOpcUaXValue answers."""
    one, other = self.one, self.other
    #  QOpcUaXValue::QOpcUaXValue()
    made = QOpcUaXValue()
    self.assertAnswer(made.x(), 0.0)
    self.assertAnswer(made.value(), 0.0)
    #  QOpcUaXValue::QOpcUaXValue(const QOpcUaXValue &a0)
    made = QOpcUaXValue(other)
    self.assertAnswer(made.x(), 0.0)
    self.assertAnswer(made.value(), 0.0)
    made = QOpcUaXValue(one)
    #  QOpcUaXValue::QOpcUaXValue(double x, float value)
    made = QOpcUaXValue(1.5, 1.5)
    made = QOpcUaXValue(0.25, 0.25)
    self.assertAnswer(made.x(), 0.25)
    self.assertAnswer(made.value(), 0.25)
