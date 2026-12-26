"""
TestQOpcUaStructureDefinition asks each function of QOpcUaStructureDefinition
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUaStructureDefinition
from cutienator.QtOpcUa import QOpcUaStructureField

from tests.charon_test import CharonTest


class TestQOpcUaStructureDefinition(CharonTest):
  """The functions of QOpcUaStructureDefinition."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaStructureDefinition()
    self.other = QOpcUaStructureDefinition()

  def test_default_encoding_id(self) -> None:
    """What 'defaultEncodingId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaStructureDefinition::defaultEncodingId() const
    self.assertAnswer(one.defaultEncodingId(), '')
    self.assertAnswer(other.defaultEncodingId(), '')

  def test_base_data_type(self) -> None:
    """What 'baseDataType' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaStructureDefinition::baseDataType() const
    self.assertAnswer(one.baseDataType(), '')
    self.assertAnswer(other.baseDataType(), '')

  def test_structure_type(self) -> None:
    """What 'structureType' answers."""
    one, other = self.one, self.other
    #  QOpcUaStructureDefinition::StructureType
    #      QOpcUaStructureDefinition::structureType() const
    self.assertAnswer(
        one.structureType(),
        QOpcUaStructureDefinition.StructureType.Structure)
    self.assertAnswer(
        other.structureType(),
        QOpcUaStructureDefinition.StructureType.Structure)

  def test_fields(self) -> None:
    """What 'fields' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaStructureField> QOpcUaStructureDefinition::fields() const
    self.assertEqual(len(one.fields()), 0)
    self.assertEqual(len(other.fields()), 0)

  def test_set_default_encoding_id(self) -> None:
    """What 'setDefaultEncodingId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureDefinition::setDefaultEncodingId(const QString
    #      &defaultEncodingId)
    one.setDefaultEncodingId('Hello World')
    self.assertAnswer(one.defaultEncodingId(), 'Hello World')
    other.setDefaultEncodingId('abcdefgh')
    self.assertAnswer(other.defaultEncodingId(), 'abcdefgh')

  def test_set_base_data_type(self) -> None:
    """What 'setBaseDataType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureDefinition::setBaseDataType(const QString
    #      &baseDataType)
    one.setBaseDataType('Hello World')
    self.assertAnswer(one.baseDataType(), 'Hello World')
    other.setBaseDataType('abcdefgh')
    self.assertAnswer(other.baseDataType(), 'abcdefgh')

  def test_set_fields(self) -> None:
    """What 'setFields' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureDefinition::setFields(const
    #      QList<QOpcUaStructureField> &fields)
    one.setFields(
        QList[QOpcUaStructureField](
            [
                QOpcUaStructureField(2),
                QOpcUaStructureField(),
                QOpcUaStructureField(2)]))
    self.assertEqual(len(one.fields()), 3)
    other.setFields(
        QList[QOpcUaStructureField](
            [
                QOpcUaStructureField(),
                QOpcUaStructureField(2),
                QOpcUaStructureField()]))
    self.assertEqual(len(other.fields()), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaStructureDefinition &lhs, const
    #      QOpcUaStructureDefinition &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaStructureDefinition(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaStructureDefinition &lhs, const
    #      QOpcUaStructureDefinition &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaStructureDefinition(), False)

  def test_made(self) -> None:
    """What a new QOpcUaStructureDefinition answers."""
    one, other = self.one, self.other
    #  QOpcUaStructureDefinition::QOpcUaStructureDefinition()
    made = QOpcUaStructureDefinition()
    #  QOpcUaStructureDefinition::QOpcUaStructureDefinition(const
    #      QOpcUaStructureDefinition &a0)
    made = QOpcUaStructureDefinition(other)
    made = QOpcUaStructureDefinition(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureDefinition::swap(QOpcUaStructureDefinition &other)
    one.swap(other)
    other.swap(one)

  def test_set_structure_type(self) -> None:
    """What 'setStructureType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaStructureDefinition::setStructureType(const
    #      QOpcUaStructureDefinition::StructureType &structureType)
    one.setStructureType(
        QOpcUaStructureDefinition.StructureType.StructureWithOptionalFields)
    self.assertAnswer(
        one.structureType(),
        QOpcUaStructureDefinition.StructureType.StructureWithOptionalFields)
    other.setStructureType(QOpcUaStructureDefinition.StructureType.Union)
    self.assertAnswer(
        other.structureType(), QOpcUaStructureDefinition.StructureType.Union)
