"""
TestQOpcUaArgument asks each function of QOpcUaArgument what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUaArgument, QOpcUaLocalizedText

from tests.charon_test import CharonTest


class TestQOpcUaArgument(CharonTest):
  """The functions of QOpcUaArgument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaArgument()
    self.other = QOpcUaArgument()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaArgument::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_data_type_id(self) -> None:
    """What 'dataTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaArgument::dataTypeId() const
    self.assertAnswer(one.dataTypeId(), '')
    self.assertAnswer(other.dataTypeId(), '')

  def test_value_rank(self) -> None:
    """What 'valueRank' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaArgument::valueRank() const
    self.assertAnswer(one.valueRank(), -2)
    self.assertAnswer(other.valueRank(), -2)

  def test_array_dimensions(self) -> None:
    """What 'arrayDimensions' answers."""
    one, other = self.one, self.other
    #  QList<quint32> QOpcUaArgument::arrayDimensions() const
    self.assertAnswer(one.arrayDimensions(), QList['quint32']([]))
    self.assertAnswer(other.arrayDimensions(), QList['quint32']([]))

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaArgument::description() const
    given = one.description()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.description()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaArgument::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_data_type_id(self) -> None:
    """What 'setDataTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaArgument::setDataTypeId(const QString &dataTypeId)
    one.setDataTypeId('Hello World')
    self.assertAnswer(one.dataTypeId(), 'Hello World')
    other.setDataTypeId('abcdefgh')
    self.assertAnswer(other.dataTypeId(), 'abcdefgh')

  def test_set_value_rank(self) -> None:
    """What 'setValueRank' answers."""
    one, other = self.one, self.other
    #  void QOpcUaArgument::setValueRank(qint32 valueRank)
    one.setValueRank(2)
    self.assertAnswer(one.valueRank(), 2)
    other.setValueRank(3)
    self.assertAnswer(other.valueRank(), 3)

  def test_set_array_dimensions(self) -> None:
    """What 'setArrayDimensions' answers."""
    one, other = self.one, self.other
    #  void QOpcUaArgument::setArrayDimensions(const QList<quint32>
    #      &arrayDimensions)
    one.setArrayDimensions(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.arrayDimensions(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setArrayDimensions(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.arrayDimensions(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QOpcUaArgument::setDescription(const QOpcUaLocalizedText
    #      &description)
    one.setDescription(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDescription(QOpcUaLocalizedText())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaArgument::operator==(const QOpcUaArgument &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaArgument(), True)

  def test_made(self) -> None:
    """What a new QOpcUaArgument answers."""
    one, other = self.one, self.other
    #  QOpcUaArgument::QOpcUaArgument()
    made = QOpcUaArgument()
    #  QOpcUaArgument::QOpcUaArgument(const QOpcUaArgument &rhs)
    made = QOpcUaArgument(other)
    made = QOpcUaArgument(one)
    #  QOpcUaArgument::QOpcUaArgument(const QString &name, const QString
    #      &dataTypeId, qint32 valueRank, const QList<quint32>
    #      &arrayDimensions, const QOpcUaLocalizedText &description)
    made = QOpcUaArgument(
        'Hello World',
        'abcdefgh',
        2,
        QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]),
        QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.dataTypeId(), 'abcdefgh')
    self.assertAnswer(made.valueRank(), 2)
    self.assertAnswer(
        made.arrayDimensions(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    made = QOpcUaArgument(
        'abcdefgh',
        'x=1; y=2',
        3,
        QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]),
        QOpcUaLocalizedText())
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.dataTypeId(), 'x=1; y=2')
    self.assertAnswer(made.valueRank(), 3)
    self.assertAnswer(
        made.arrayDimensions(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_array_dimensions_ref(self) -> None:
    """What 'arrayDimensionsRef' answers."""
    one, other = self.one, self.other
    #  QList<quint32> &QOpcUaArgument::arrayDimensionsRef()
    self.assertAnswer(one.arrayDimensionsRef(), QList['quint32']([]))
    self.assertAnswer(other.arrayDimensionsRef(), QList['quint32']([]))
