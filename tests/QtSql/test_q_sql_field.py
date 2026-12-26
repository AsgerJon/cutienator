"""
TestQSqlField asks each function of QSqlField what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QVariant
from cutienator.QtSql import QSqlField

from tests.charon_test import CharonTest


class TestQSqlField(CharonTest):
  """The functions of QSqlField."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlField(
        'Hello World', QMetaType.fromName(b'QString'), 'abcdefgh')
    self.other = QSqlField()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QSqlField::value() const
    self.assertAnswer(one.value(), QVariant(''))
    self.assertAnswer(other.value(), QVariant())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QSqlField::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), '')

  def test_table_name(self) -> None:
    """What 'tableName' answers."""
    one, other = self.one, self.other
    #  QString QSqlField::tableName() const
    self.assertAnswer(one.tableName(), 'abcdefgh')
    self.assertAnswer(other.tableName(), '')

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_is_auto_value(self) -> None:
    """What 'isAutoValue' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::isAutoValue() const
    self.assertAnswer(one.isAutoValue(), False)
    self.assertAnswer(other.isAutoValue(), False)

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QSqlField::metaType() const
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(other.metaType(), QMetaType())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QVariant::Type QSqlField::type() const
    self.assertAnswer(one.type(), QVariant.Type.String)
    self.assertAnswer(other.type(), QVariant.Type.Invalid)

  def test_required_status(self) -> None:
    """What 'requiredStatus' answers."""
    one, other = self.one, self.other
    #  RequiredStatus QSqlField::requiredStatus() const
    self.assertAnswer(one.requiredStatus(), QSqlField.RequiredStatus.Unknown)
    self.assertAnswer(
        other.requiredStatus(), QSqlField.RequiredStatus.Unknown)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QSqlField::length() const
    self.assertAnswer(one.length(), -1)
    self.assertAnswer(other.length(), -1)

  def test_precision(self) -> None:
    """What 'precision' answers."""
    one, other = self.one, self.other
    #  int QSqlField::precision() const
    self.assertAnswer(one.precision(), -1)
    self.assertAnswer(other.precision(), -1)

  def test_default_value(self) -> None:
    """What 'defaultValue' answers."""
    one, other = self.one, self.other
    #  QVariant QSqlField::defaultValue() const
    self.assertAnswer(one.defaultValue(), QVariant())
    self.assertAnswer(other.defaultValue(), QVariant())

  def test_type_id(self) -> None:
    """What 'typeID' answers."""
    one, other = self.one, self.other
    #  int QSqlField::typeID() const
    self.assertAnswer(one.typeID(), -1)
    self.assertAnswer(other.typeID(), -1)

  def test_is_generated(self) -> None:
    """What 'isGenerated' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::isGenerated() const
    self.assertAnswer(one.isGenerated(), True)
    self.assertAnswer(other.isGenerated(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setValue(const QVariant &value)
    one.setValue(QVariant(5))
    self.assertAnswer(one.value(), QVariant(5))
    self.assertAnswer(one.isNull(), False)
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))
    self.assertAnswer(other.isNull(), False)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setName(const QString &name)
    one.setName('Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_table_name(self) -> None:
    """What 'setTableName' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setTableName(const QString &tableName)
    one.setTableName('Hello World')
    self.assertAnswer(one.tableName(), 'Hello World')
    other.setTableName('abcdefgh')
    self.assertAnswer(other.tableName(), 'abcdefgh')

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setReadOnly(bool readOnly)
    one.setReadOnly(True)
    self.assertAnswer(one.isReadOnly(), True)
    other.setReadOnly(False)

  def test_set_meta_type(self) -> None:
    """What 'setMetaType' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setMetaType(QMetaType type)
    one.setMetaType(QMetaType.fromName(b'QString'))
    other.setMetaType(QMetaType.fromName(b'int'))
    self.assertAnswer(other.value(), QVariant(0))
    self.assertAnswer(other.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(other.type(), QVariant.Type.Int)
    self.assertAnswer(other.isValid(), True)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setType(QVariant::Type type)
    one.setType(QVariant.Type.Bool)
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'bool'))
    self.assertAnswer(one.type(), QVariant.Type.Bool)
    other.setType(QVariant.Type.UserType)

  def test_set_required_status(self) -> None:
    """What 'setRequiredStatus' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setRequiredStatus(RequiredStatus status)
    one.setRequiredStatus(QSqlField.RequiredStatus.Unknown)
    other.setRequiredStatus(QSqlField.RequiredStatus.Required)
    self.assertAnswer(
        other.requiredStatus(), QSqlField.RequiredStatus.Required)

  def test_set_required(self) -> None:
    """What 'setRequired' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setRequired(bool required)
    one.setRequired(True)
    self.assertAnswer(
        one.requiredStatus(), QSqlField.RequiredStatus.Required)
    other.setRequired(False)
    self.assertAnswer(
        other.requiredStatus(), QSqlField.RequiredStatus.Optional)

  def test_set_length(self) -> None:
    """What 'setLength' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setLength(int fieldLength)
    one.setLength(2)
    self.assertAnswer(one.length(), 2)
    other.setLength(3)
    self.assertAnswer(other.length(), 3)

  def test_set_precision(self) -> None:
    """What 'setPrecision' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setPrecision(int precision)
    one.setPrecision(2)
    self.assertAnswer(one.precision(), 2)
    other.setPrecision(3)
    self.assertAnswer(other.precision(), 3)

  def test_set_default_value(self) -> None:
    """What 'setDefaultValue' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setDefaultValue(const QVariant &value)
    one.setDefaultValue(QVariant(5))
    self.assertAnswer(one.defaultValue(), QVariant(5))
    other.setDefaultValue(QVariant('12'))
    self.assertAnswer(other.defaultValue(), QVariant('12'))

  def test_set_sql_type(self) -> None:
    """What 'setSqlType' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setSqlType(int type)
    one.setSqlType(2)
    self.assertAnswer(one.typeID(), 2)
    other.setSqlType(3)
    self.assertAnswer(other.typeID(), 3)

  def test_set_generated(self) -> None:
    """What 'setGenerated' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setGenerated(bool gen)
    one.setGenerated(True)
    other.setGenerated(False)
    self.assertAnswer(other.isGenerated(), False)

  def test_set_auto_value(self) -> None:
    """What 'setAutoValue' answers."""
    one, other = self.one, self.other
    #  void QSqlField::setAutoValue(bool autoVal)
    one.setAutoValue(True)
    self.assertAnswer(one.isAutoValue(), True)
    other.setAutoValue(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::operator==(const QSqlField &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSqlField(
            'Hello World', QMetaType.fromName(b'QString'), 'abcdefgh'),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSqlField::operator!=(const QSqlField &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSqlField(
            'Hello World', QMetaType.fromName(b'QString'), 'abcdefgh'),
        True)

  def test_made(self) -> None:
    """What a new QSqlField answers."""
    one, other = self.one, self.other
    #  QSqlField::QSqlField(const QString &fieldName, QMetaType type, const
    #      QString &tableName)
    made = QSqlField(
        'Hello World', QMetaType.fromName(b'QString'), 'abcdefgh')
    made = QSqlField('abcdefgh', QMetaType.fromName(b'int'), 'x=1; y=2')
    self.assertAnswer(made.value(), QVariant(0))
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.tableName(), 'x=1; y=2')
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(made.type(), QVariant.Type.Int)
    made = QSqlField()
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.tableName(), '')
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.type(), QVariant.Type.Invalid)
    self.assertAnswer(made.isValid(), False)
    made = QSqlField('Hello World')
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.tableName(), '')
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.type(), QVariant.Type.Invalid)
    self.assertAnswer(made.isValid(), False)
    made = QSqlField('Hello World', QMetaType.fromName(b'QString'))
    self.assertAnswer(made.tableName(), '')
    #  QSqlField::QSqlField(const QSqlField &other)
    made = QSqlField(other)
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.tableName(), '')
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.type(), QVariant.Type.Invalid)
    self.assertAnswer(made.isValid(), False)
    made = QSqlField(one)
    #  QSqlField::QSqlField(const QString &fieldName, QVariant::Type type,
    #      const QString &tableName)
    made = QSqlField('Hello World', QVariant.Type.Bool, 'abcdefgh')
    self.assertAnswer(made.value(), QVariant(False))
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'bool'))
    self.assertAnswer(made.type(), QVariant.Type.Bool)
    made = QSqlField('abcdefgh', QVariant.Type.UserType, 'x=1; y=2')
    self.assertAnswer(made.value(), QVariant())
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.tableName(), 'x=1; y=2')
    self.assertAnswer(made.metaType(), QMetaType())
    self.assertAnswer(made.type(), QVariant.Type.Invalid)
    self.assertAnswer(made.isValid(), False)
    made = QSqlField('Hello World', QVariant.Type.Bool)
    self.assertAnswer(made.value(), QVariant(False))
    self.assertAnswer(made.tableName(), '')
    self.assertAnswer(made.metaType(), QMetaType.fromName(b'bool'))
    self.assertAnswer(made.type(), QVariant.Type.Bool)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSqlField::swap(QSqlField &other)
    one.swap(other)
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(one.name(), '')
    self.assertAnswer(one.tableName(), '')
    self.assertAnswer(one.metaType(), QMetaType())
    self.assertAnswer(one.type(), QVariant.Type.Invalid)
    self.assertAnswer(one.isValid(), False)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QSqlField::clear()
    one.clear()
    other.clear()
