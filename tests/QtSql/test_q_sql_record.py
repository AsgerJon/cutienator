"""
TestQSqlRecord asks each function of QSqlRecord what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QVariant
from cutienator.QtSql import QSqlField, QSqlRecord

from tests.charon_test import CharonTest


class TestQSqlRecord(CharonTest):
  """The functions of QSqlRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlRecord()
    self.other = QSqlRecord()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QSqlRecord::value(int i) const
    self.assertAnswer(one.value(2), QVariant())
    self.assertAnswer(other.value(3), QVariant())
    #  QVariant QSqlRecord::value(QAnyStringView name) const
    self.assertAnswer(one.value('Hello World'), QVariant())
    self.assertAnswer(other.value('abcdefgh'), QVariant())

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QSqlRecord::isNull(int i) const
    self.assertAnswer(one.isNull(2), True)
    self.assertAnswer(other.isNull(3), True)
    self.assertAnswer(one.isNull(5), True)
    self.assertAnswer(other.isNull(7), True)
    #  bool QSqlRecord::isNull(QAnyStringView name) const
    self.assertAnswer(one.isNull('Hello World'), True)
    self.assertAnswer(other.isNull('abcdefgh'), True)
    self.assertAnswer(one.isNull('x=1; y=2'), True)
    self.assertAnswer(other.isNull('Hello World'), True)

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QSqlRecord::indexOf(QAnyStringView name) const
    self.assertAnswer(one.indexOf('Hello World'), -1)
    self.assertAnswer(other.indexOf('abcdefgh'), -1)

  def test_field_name(self) -> None:
    """What 'fieldName' answers."""
    one, other = self.one, self.other
    #  QString QSqlRecord::fieldName(int i) const
    self.assertAnswer(one.fieldName(2), '')
    self.assertAnswer(other.fieldName(3), '')

  def test_field(self) -> None:
    """What 'field' answers."""
    one, other = self.one, self.other
    #  QSqlField QSqlRecord::field(int i) const
    given = one.field(2)
    self.assertIs(type(given), QSqlField)
    given = other.field(3)
    self.assertIs(type(given), QSqlField)
    #  QSqlField QSqlRecord::field(QAnyStringView name) const
    given = one.field('Hello World')
    self.assertIs(type(given), QSqlField)
    given = other.field('abcdefgh')
    self.assertIs(type(given), QSqlField)

  def test_is_generated(self) -> None:
    """What 'isGenerated' answers."""
    one, other = self.one, self.other
    #  bool QSqlRecord::isGenerated(int i) const
    self.assertAnswer(one.isGenerated(2), True)
    self.assertAnswer(other.isGenerated(3), True)
    self.assertAnswer(one.isGenerated(5), True)
    self.assertAnswer(other.isGenerated(7), True)
    #  bool QSqlRecord::isGenerated(QAnyStringView name) const
    self.assertAnswer(one.isGenerated('Hello World'), True)
    self.assertAnswer(other.isGenerated('abcdefgh'), True)
    self.assertAnswer(one.isGenerated('x=1; y=2'), True)
    self.assertAnswer(other.isGenerated('Hello World'), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QSqlRecord::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QSqlRecord::contains(QAnyStringView name) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), False)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QSqlRecord::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_key_values(self) -> None:
    """What 'keyValues' answers."""
    one, other = self.one, self.other
    #  QSqlRecord QSqlRecord::keyValues(const QSqlRecord &keyFields) const
    given = one.keyValues(other)
    self.assertIs(type(given), QSqlRecord)
    given = other.keyValues(one)
    self.assertIs(type(given), QSqlRecord)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::setValue(int i, const QVariant &val)
    one.setValue(2, QVariant(5))
    other.setValue(3, QVariant('12'))
    #  void QSqlRecord::setValue(QAnyStringView name, const QVariant &val)
    one.setValue('Hello World', QVariant(5))
    other.setValue('abcdefgh', QVariant('12'))

  def test_set_null(self) -> None:
    """What 'setNull' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::setNull(int i)
    one.setNull(2)
    other.setNull(3)
    #  void QSqlRecord::setNull(QAnyStringView name)
    one.setNull('Hello World')
    other.setNull('abcdefgh')

  def test_set_generated(self) -> None:
    """What 'setGenerated' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::setGenerated(QAnyStringView name, bool generated)
    one.setGenerated('Hello World', True)
    other.setGenerated('abcdefgh', False)
    #  void QSqlRecord::setGenerated(int i, bool generated)
    one.setGenerated(2, True)
    other.setGenerated(3, False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSqlRecord::operator==(const QSqlRecord &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSqlRecord(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSqlRecord::operator!=(const QSqlRecord &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSqlRecord(), False)

  def test_made(self) -> None:
    """What a new QSqlRecord answers."""
    one, other = self.one, self.other
    #  QSqlRecord::QSqlRecord()
    made = QSqlRecord()
    #  QSqlRecord::QSqlRecord(const QSqlRecord &other)
    made = QSqlRecord(other)
    made = QSqlRecord(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::swap(QSqlRecord &other)
    one.swap(other)
    other.swap(one)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::append(const QSqlField &field)
    one.append(
        QSqlField('Hello World', QMetaType.fromName(b'QString'), 'abcdefgh'))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.count(), 1)
    other.append(QSqlField())
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.count(), 1)

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::replace(int pos, const QSqlField &field)
    one.replace(
        2,
        QSqlField('Hello World', QMetaType.fromName(b'QString'), 'abcdefgh'))
    other.replace(3, QSqlField())

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::remove(int pos)
    one.remove(2)
    other.remove(3)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::clear()
    one.clear()
    other.clear()

  def test_clear_values(self) -> None:
    """What 'clearValues' answers."""
    one, other = self.one, self.other
    #  void QSqlRecord::clearValues()
    one.clearValues()
    other.clearValues()
