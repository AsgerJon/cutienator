"""
TestQOpcUaGenericStructValue asks each function of QOpcUaGenericStructValue
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHash, QVariant
from cutienator.QtOpcUa import QOpcUaGenericStructValue
from cutienator.QtOpcUa import QOpcUaStructureDefinition

from tests.charon_test import CharonTest


class TestQOpcUaGenericStructValue(CharonTest):
  """The functions of QOpcUaGenericStructValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaGenericStructValue()
    self.other = QOpcUaGenericStructValue()

  def test_type_name(self) -> None:
    """What 'typeName' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaGenericStructValue::typeName() const
    self.assertAnswer(one.typeName(), '')
    self.assertAnswer(other.typeName(), '')

  def test_type_id(self) -> None:
    """What 'typeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaGenericStructValue::typeId() const
    self.assertAnswer(one.typeId(), '')
    self.assertAnswer(other.typeId(), '')

  def test_structure_definition(self) -> None:
    """What 'structureDefinition' answers."""
    one, other = self.one, self.other
    #  QOpcUaStructureDefinition
    #      QOpcUaGenericStructValue::structureDefinition() const
    given = one.structureDefinition()
    self.assertIs(type(given), QOpcUaStructureDefinition)
    given = other.structureDefinition()
    self.assertIs(type(given), QOpcUaStructureDefinition)

  def test_fields(self) -> None:
    """What 'fields' answers."""
    one, other = self.one, self.other
    #  QHash<QString, QVariant> QOpcUaGenericStructValue::fields() const
    self.assertAnswer(one.fields(), QHash[str, QVariant]({}))
    self.assertAnswer(other.fields(), QHash[str, QVariant]({}))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaGenericStructValue::toString() const
    self.assertAnswer(one.toString(), 'Struct  ()')
    self.assertAnswer(other.toString(), 'Struct  ()')

  def test_set_type_name(self) -> None:
    """What 'setTypeName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGenericStructValue::setTypeName(const QString &typeName)
    one.setTypeName('Hello World')
    self.assertAnswer(one.typeName(), 'Hello World')
    self.assertAnswer(one.toString(), 'Struct Hello World ()')
    other.setTypeName('abcdefgh')
    self.assertAnswer(other.typeName(), 'abcdefgh')
    self.assertAnswer(other.toString(), 'Struct abcdefgh ()')

  def test_set_type_id(self) -> None:
    """What 'setTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGenericStructValue::setTypeId(const QString &typeId)
    one.setTypeId('Hello World')
    self.assertAnswer(one.typeId(), 'Hello World')
    other.setTypeId('abcdefgh')
    self.assertAnswer(other.typeId(), 'abcdefgh')

  def test_set_structure_definition(self) -> None:
    """What 'setStructureDefinition' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGenericStructValue::setStructureDefinition(const
    #      QOpcUaStructureDefinition &structureDefinition)
    one.setStructureDefinition(QOpcUaStructureDefinition())
    other.setStructureDefinition(QOpcUaStructureDefinition())

  def test_set_fields(self) -> None:
    """What 'setFields' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGenericStructValue::setFields(const QHash<QString,
    #      QVariant> &fields)
    one.setFields(
        QHash[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.fields(),
        QHash[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.setFields(
        QHash[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.fields(),
        QHash[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QOpcUaGenericStructValue &s)
    self.assertAnswer(self.debugged(one), 'Struct  () ')
    self.assertAnswer(self.debugged(other), 'Struct  () ')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaGenericStructValue &lhs, const
    #      QOpcUaGenericStructValue &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaGenericStructValue(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaGenericStructValue &lhs, const
    #      QOpcUaGenericStructValue &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaGenericStructValue(), False)

  def test_made(self) -> None:
    """What a new QOpcUaGenericStructValue answers."""
    one, other = self.one, self.other
    #  QOpcUaGenericStructValue::QOpcUaGenericStructValue()
    made = QOpcUaGenericStructValue()
    #  QOpcUaGenericStructValue::QOpcUaGenericStructValue(const QString
    #      &typeName, const QString &typeId, const QOpcUaStructureDefinition
    #      &definition)
    made = QOpcUaGenericStructValue(
        'Hello World', 'abcdefgh', QOpcUaStructureDefinition())
    self.assertAnswer(made.typeName(), 'Hello World')
    self.assertAnswer(made.typeId(), 'abcdefgh')
    self.assertAnswer(made.toString(), 'Struct Hello World ()')
    made = QOpcUaGenericStructValue(
        'abcdefgh', 'x=1; y=2', QOpcUaStructureDefinition())
    self.assertAnswer(made.typeName(), 'abcdefgh')
    self.assertAnswer(made.typeId(), 'x=1; y=2')
    self.assertAnswer(made.toString(), 'Struct abcdefgh ()')
    #  QOpcUaGenericStructValue::QOpcUaGenericStructValue(const QString
    #      &typeName, const QString &typeId, const QOpcUaStructureDefinition
    #      &definition, const QHash<QString, QVariant> &fields)
    made = QOpcUaGenericStructValue(
        'Hello World',
        'abcdefgh',
        QOpcUaStructureDefinition(),
        QHash[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(made.typeName(), 'Hello World')
    self.assertAnswer(made.typeId(), 'abcdefgh')
    self.assertAnswer(
        made.fields(),
        QHash[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    made = QOpcUaGenericStructValue(
        'abcdefgh',
        'x=1; y=2',
        QOpcUaStructureDefinition(),
        QHash[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(made.typeName(), 'abcdefgh')
    self.assertAnswer(made.typeId(), 'x=1; y=2')
    self.assertAnswer(
        made.fields(),
        QHash[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    #  QOpcUaGenericStructValue::QOpcUaGenericStructValue(const
    #      QOpcUaGenericStructValue &other)
    made = QOpcUaGenericStructValue(other)
    made = QOpcUaGenericStructValue(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaGenericStructValue::swap(QOpcUaGenericStructValue &other)
    one.swap(other)
    other.swap(one)

  def test_fields_ref(self) -> None:
    """What 'fieldsRef' answers."""
    one, other = self.one, self.other
    #  QHash<QString, QVariant> &QOpcUaGenericStructValue::fieldsRef()
    self.assertAnswer(one.fieldsRef(), QHash[str, QVariant]({}))
    self.assertAnswer(other.fieldsRef(), QHash[str, QVariant]({}))
