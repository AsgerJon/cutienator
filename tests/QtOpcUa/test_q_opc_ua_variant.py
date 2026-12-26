"""
TestQOpcUaVariant asks each function of QOpcUaVariant what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtOpcUa import QOpcUaVariant

from tests.charon_test import CharonTest


class TestQOpcUaVariant(CharonTest):
  """The functions of QOpcUaVariant."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaVariant(QOpcUaVariant.ValueType.Boolean, QVariant(5))
    self.other = QOpcUaVariant()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaVariant::value() const
    self.assertAnswer(one.value(), QVariant(5))
    self.assertAnswer(other.value(), QVariant())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ValueType QOpcUaVariant::type() const
    self.assertAnswer(one.type(), QOpcUaVariant.ValueType.Boolean)
    self.assertAnswer(other.type(), QOpcUaVariant.ValueType.Unknown)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaVariant::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), False)

  def test_array_dimensions(self) -> None:
    """What 'arrayDimensions' answers."""
    one, other = self.one, self.other
    #  QList<qint32> QOpcUaVariant::arrayDimensions() const
    self.assertAnswer(one.arrayDimensions(), QList[int]([]))
    self.assertAnswer(other.arrayDimensions(), QList[int]([]))

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaVariant::setValue(ValueType type, const QVariant &value)
    one.setValue(QOpcUaVariant.ValueType.Boolean, QVariant(5))
    other.setValue(QOpcUaVariant.ValueType.DiagnosticInfo, QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))
    self.assertAnswer(other.type(), QOpcUaVariant.ValueType.DiagnosticInfo)
    #  void QOpcUaVariant::setValue(ValueType type, const QVariant &value,
    #      const QList<qint32> &arrayDimensions)
    one.setValue(
        QOpcUaVariant.ValueType.Boolean,
        QVariant(5),
        QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.arrayDimensions(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setValue(
        QOpcUaVariant.ValueType.DiagnosticInfo,
        QVariant('12'),
        QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.arrayDimensions(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_array_dimensions(self) -> None:
    """What 'setArrayDimensions' answers."""
    one, other = self.one, self.other
    #  void QOpcUaVariant::setArrayDimensions(const QList<qint32>
    #      &arrayDimensions)
    one.setArrayDimensions(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.arrayDimensions(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setArrayDimensions(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.arrayDimensions(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaVariant &lhs, const QOpcUaVariant &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaVariant(QOpcUaVariant.ValueType.Boolean, QVariant(5)),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaVariant &lhs, const QOpcUaVariant &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QOpcUaVariant(QOpcUaVariant.ValueType.Boolean, QVariant(5)),
        True)

  def test_made(self) -> None:
    """What a new QOpcUaVariant answers."""
    one, other = self.one, self.other
    #  QOpcUaVariant::QOpcUaVariant()
    made = QOpcUaVariant()
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.type(), QOpcUaVariant.ValueType.Unknown)
    #  QOpcUaVariant::QOpcUaVariant(ValueType type, const QVariant &value)
    made = QOpcUaVariant(QOpcUaVariant.ValueType.Boolean, QVariant(5))
    made = QOpcUaVariant(
        QOpcUaVariant.ValueType.DiagnosticInfo, QVariant('12'))
    self.assertAnswer(made.value(), QVariant('12'))
    self.assertAnswer(made.type(), QOpcUaVariant.ValueType.DiagnosticInfo)
    #  QOpcUaVariant::QOpcUaVariant(ValueType type, const QVariant &value,
    #      const QList<qint32> arrayDimensions)
    made = QOpcUaVariant(
        QOpcUaVariant.ValueType.Boolean,
        QVariant(5),
        QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        made.arrayDimensions(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    made = QOpcUaVariant(
        QOpcUaVariant.ValueType.DiagnosticInfo,
        QVariant('12'),
        QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(made.value(), QVariant('12'))
    self.assertAnswer(made.type(), QOpcUaVariant.ValueType.DiagnosticInfo)
    self.assertAnswer(
        made.arrayDimensions(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    #  QOpcUaVariant::QOpcUaVariant(const QOpcUaVariant &other)
    made = QOpcUaVariant(other)
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.type(), QOpcUaVariant.ValueType.Unknown)
    made = QOpcUaVariant(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaVariant::swap(QOpcUaVariant &other)
    one.swap(other)
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(one.type(), QOpcUaVariant.ValueType.Unknown)
    other.swap(one)
