"""
TestQOpcUaLiteralOperand asks each function of QOpcUaLiteralOperand what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaLiteralOperand

from tests.charon_test import CharonTest


class TestQOpcUaLiteralOperand(CharonTest):
  """The functions of QOpcUaLiteralOperand."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaLiteralOperand(QVariant(5), QOpcUa.Types.Int32)
    self.other = QOpcUaLiteralOperand()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaLiteralOperand::value() const
    self.assertAnswer(one.value(), QVariant(5))
    self.assertAnswer(other.value(), QVariant())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QOpcUa::Types QOpcUaLiteralOperand::type() const
    self.assertAnswer(one.type(), QOpcUa.Types.Int32)
    self.assertAnswer(other.type(), QOpcUa.Types.Undefined)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaLiteralOperand::setValue(const QVariant &value)
    one.setValue(QVariant(5))
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaLiteralOperand::setType(QOpcUa::Types type)
    one.setType(QOpcUa.Types.Int32)
    other.setType(QOpcUa.Types.Undefined)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaLiteralOperand &lhs, const
    #      QOpcUaLiteralOperand &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaLiteralOperand(QVariant(5), QOpcUa.Types.Int32),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaLiteralOperand &lhs, const
    #      QOpcUaLiteralOperand &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QOpcUaLiteralOperand(QVariant(5), QOpcUa.Types.Int32), True)

  def test_made(self) -> None:
    """What a new QOpcUaLiteralOperand answers."""
    one, other = self.one, self.other
    #  QOpcUaLiteralOperand::QOpcUaLiteralOperand()
    made = QOpcUaLiteralOperand()
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    #  QOpcUaLiteralOperand::QOpcUaLiteralOperand(const QOpcUaLiteralOperand
    #      &a0)
    made = QOpcUaLiteralOperand(other)
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    made = QOpcUaLiteralOperand(one)
    #  QOpcUaLiteralOperand::QOpcUaLiteralOperand(const QVariant &value,
    #      QOpcUa::Types type)
    made = QOpcUaLiteralOperand(QVariant(5), QOpcUa.Types.Int32)
    made = QOpcUaLiteralOperand(QVariant('12'), QOpcUa.Types.Undefined)
    self.assertAnswer(made.value(), QVariant('12'))
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
    made = QOpcUaLiteralOperand(QVariant(5))
    self.assertAnswer(made.type(), QOpcUa.Types.Undefined)
