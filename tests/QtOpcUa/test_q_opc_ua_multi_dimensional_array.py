"""
TestQOpcUaMultiDimensionalArray asks each function of
QOpcUaMultiDimensionalArray what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtOpcUa import QOpcUaMultiDimensionalArray

from tests.charon_test import CharonTest


class TestQOpcUaMultiDimensionalArray(CharonTest):
  """The functions of QOpcUaMultiDimensionalArray."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaMultiDimensionalArray()
    self.other = QOpcUaMultiDimensionalArray()

  def test_value_array(self) -> None:
    """What 'valueArray' answers."""
    one, other = self.one, self.other
    #  QVariantList QOpcUaMultiDimensionalArray::valueArray() const
    self.assertAnswer(one.valueArray(), QList[QVariant]([]))
    self.assertAnswer(other.valueArray(), QList[QVariant]([]))

  def test_array_index(self) -> None:
    """What 'arrayIndex' answers."""
    one, other = self.one, self.other
    #  int QOpcUaMultiDimensionalArray::arrayIndex(const QList<quint32>
    #      &indices) const
    self.assertAnswer(
        one.arrayIndex(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7])), -1)
    self.assertAnswer(
        other.arrayIndex(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2])), -1)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaMultiDimensionalArray::value(const QList<quint32>
    #      &indices) const
    self.assertAnswer(
        one.value(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7])), QVariant())
    self.assertAnswer(
        other.value(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2])), QVariant())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaMultiDimensionalArray::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_array_dimensions(self) -> None:
    """What 'arrayDimensions' answers."""
    one, other = self.one, self.other
    #  QList<quint32> QOpcUaMultiDimensionalArray::arrayDimensions() const
    self.assertAnswer(one.arrayDimensions(), QList['quint32']([]))
    self.assertAnswer(other.arrayDimensions(), QList['quint32']([]))

  def test_set_value_array(self) -> None:
    """What 'setValueArray' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMultiDimensionalArray::setValueArray(const QVariantList
    #      &valueArray)
    one.setValueArray(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertAnswer(
        one.valueArray(),
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertAnswer(one.isValid(), False)
    other.setValueArray(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertAnswer(
        other.valueArray(),
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertAnswer(other.isValid(), False)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaMultiDimensionalArray::setValue(const QList<quint32>
    #      &indices, const QVariant &value)
    self.assertAnswer(
        one.setValue(
            QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]), QVariant(5)),
        False)
    self.assertAnswer(
        other.setValue(
            QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]), QVariant('12')),
        False)
    self.assertAnswer(
        one.setValue(
            QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]), QVariant(2.5)),
        False)
    self.assertAnswer(
        other.setValue(
            QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]), QVariant(5)),
        False)

  def test_set_array_dimensions(self) -> None:
    """What 'setArrayDimensions' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMultiDimensionalArray::setArrayDimensions(const
    #      QList<quint32> &arrayDimensions)
    one.setArrayDimensions(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(
        one.arrayDimensions(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setArrayDimensions(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.isValid(), False)
    self.assertAnswer(
        other.arrayDimensions(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaMultiDimensionalArray::operator==(const
    #      QOpcUaMultiDimensionalArray &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaMultiDimensionalArray(), True)

  def test_made(self) -> None:
    """What a new QOpcUaMultiDimensionalArray answers."""
    one, other = self.one, self.other
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray()
    made = QOpcUaMultiDimensionalArray()
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    #      QOpcUaMultiDimensionalArray &other)
    made = QOpcUaMultiDimensionalArray(other)
    made = QOpcUaMultiDimensionalArray(one)
    #  QOpcUaMultiDimensionalArray::QOpcUaMultiDimensionalArray(const
    #      QVariantList &valueArray, const QList<quint32> &arrayDimensions)
    made = QOpcUaMultiDimensionalArray(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]),
        QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        made.valueArray(),
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.arrayDimensions(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    made = QOpcUaMultiDimensionalArray(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]),
        QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        made.valueArray(),
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.arrayDimensions(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_value_array_ref(self) -> None:
    """What 'valueArrayRef' answers."""
    one, other = self.one, self.other
    #  QVariantList &QOpcUaMultiDimensionalArray::valueArrayRef()
    self.assertAnswer(one.valueArrayRef(), QList[QVariant]([]))
    self.assertAnswer(other.valueArrayRef(), QList[QVariant]([]))
