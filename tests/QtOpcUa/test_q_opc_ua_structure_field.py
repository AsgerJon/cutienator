"""
TestQOpcUaStructureField asks each function of QOpcUaStructureField what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUaLocalizedText, QOpcUaStructureField

from tests.charon_test import CharonTest


class TestQOpcUaStructureField(CharonTest):
  """The functions of QOpcUaStructureField."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaStructureField(2)
    self.other = QOpcUaStructureField()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaStructureField::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaStructureField::description() const
    given = one.description()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.description()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_data_type(self) -> None:
    """What 'dataType' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaStructureField::dataType() const
    self.assertAnswer(one.dataType(), '')
    self.assertAnswer(other.dataType(), '')

  def test_value_rank(self) -> None:
    """What 'valueRank' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaStructureField::valueRank() const
    self.assertAnswer(one.valueRank(), 2)
    self.assertAnswer(other.valueRank(), -1)

  def test_array_dimensions(self) -> None:
    """What 'arrayDimensions' answers."""
    one, other = self.one, self.other
    #  QList<quint32> QOpcUaStructureField::arrayDimensions() const
    self.assertAnswer(one.arrayDimensions(), QList['quint32']([]))
    self.assertAnswer(other.arrayDimensions(), QList['quint32']([]))

  def test_max_string_length(self) -> None:
    """What 'maxStringLength' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaStructureField::maxStringLength() const
    self.assertAnswer(one.maxStringLength(), 0)
    self.assertAnswer(other.maxStringLength(), 0)

  def test_is_optional(self) -> None:
    """What 'isOptional' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaStructureField::isOptional() const
    self.assertAnswer(one.isOptional(), False)
    self.assertAnswer(other.isOptional(), False)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setDescription(const QOpcUaLocalizedText
    #      &description)
    one.setDescription(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDescription(QOpcUaLocalizedText())

  def test_set_data_type(self) -> None:
    """What 'setDataType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setDataType(const QString &dataTypeId)
    one.setDataType('Hello World')
    self.assertAnswer(one.dataType(), 'Hello World')
    other.setDataType('abcdefgh')
    self.assertAnswer(other.dataType(), 'abcdefgh')

  def test_set_value_rank(self) -> None:
    """What 'setValueRank' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setValueRank(qint32 valueRank)
    one.setValueRank(2)
    other.setValueRank(3)
    self.assertAnswer(other.valueRank(), 3)

  def test_set_array_dimensions(self) -> None:
    """What 'setArrayDimensions' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setArrayDimensions(const QList<quint32>
    #      &arrayDimensions)
    one.setArrayDimensions(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.arrayDimensions(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setArrayDimensions(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.arrayDimensions(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_max_string_length(self) -> None:
    """What 'setMaxStringLength' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setMaxStringLength(quint32 maxStringLength)
    one.setMaxStringLength(2)
    self.assertAnswer(one.maxStringLength(), 2)
    other.setMaxStringLength(3)
    self.assertAnswer(other.maxStringLength(), 3)

  def test_set_is_optional(self) -> None:
    """What 'setIsOptional' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::setIsOptional(bool isOptional)
    one.setIsOptional(True)
    self.assertAnswer(one.isOptional(), True)
    other.setIsOptional(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaStructureField &lhs, const
    #      QOpcUaStructureField &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaStructureField(2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaStructureField &lhs, const
    #      QOpcUaStructureField &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaStructureField(2), True)

  def test_made(self) -> None:
    """What a new QOpcUaStructureField answers."""
    one, other = self.one, self.other
    #  QOpcUaStructureField::QOpcUaStructureField(qint32 valueRank)
    made = QOpcUaStructureField(2)
    made = QOpcUaStructureField(3)
    self.assertAnswer(made.valueRank(), 3)
    made = QOpcUaStructureField()
    self.assertAnswer(made.valueRank(), -1)
    #  QOpcUaStructureField::QOpcUaStructureField(const QOpcUaStructureField
    #      &other)
    made = QOpcUaStructureField(other)
    self.assertAnswer(made.valueRank(), -1)
    made = QOpcUaStructureField(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureField::swap(QOpcUaStructureField &other)
    one.swap(other)
    self.assertAnswer(one.valueRank(), -1)
    other.swap(one)
