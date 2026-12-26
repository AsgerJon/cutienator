"""
TestQSqlIndex asks each function of QSqlIndex what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType
from cutienator.QtSql import QSqlField, QSqlIndex

from tests.charon_test import CharonTest


class TestQSqlIndex(CharonTest):
  """The functions of QSqlIndex."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlIndex('Hello World', 'abcdefgh')
    self.other = QSqlIndex()

  def test_cursor_name(self) -> None:
    """What 'cursorName' answers."""
    one, other = self.one, self.other
    #  QString QSqlIndex::cursorName() const
    self.assertAnswer(one.cursorName(), 'Hello World')
    self.assertAnswer(other.cursorName(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QSqlIndex::name() const
    self.assertAnswer(one.name(), 'abcdefgh')
    self.assertAnswer(other.name(), '')

  def test_is_descending(self) -> None:
    """What 'isDescending' answers."""
    one, other = self.one, self.other
    #  bool QSqlIndex::isDescending(int i) const
    self.assertAnswer(one.isDescending(2), False)
    self.assertAnswer(other.isDescending(3), False)
    self.assertAnswer(one.isDescending(5), False)
    self.assertAnswer(other.isDescending(7), False)

  def test_set_cursor_name(self) -> None:
    """What 'setCursorName' answers."""
    one, other = self.one, self.other
    #  void QSqlIndex::setCursorName(const QString &cursorName)
    one.setCursorName('Hello World')
    other.setCursorName('abcdefgh')
    self.assertAnswer(other.cursorName(), 'abcdefgh')

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QSqlIndex::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_descending(self) -> None:
    """What 'setDescending' answers."""
    one, other = self.one, self.other
    #  void QSqlIndex::setDescending(int i, bool desc)
    one.setDescending(2, True)
    other.setDescending(3, False)

  def test_made(self) -> None:
    """What a new QSqlIndex answers."""
    one, other = self.one, self.other
    #  QSqlIndex::QSqlIndex(const QString &cursorName, const QString &name)
    made = QSqlIndex('Hello World', 'abcdefgh')
    made = QSqlIndex('abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.cursorName(), 'abcdefgh')
    self.assertAnswer(made.name(), 'x=1; y=2')
    made = QSqlIndex()
    self.assertAnswer(made.cursorName(), '')
    self.assertAnswer(made.name(), '')
    made = QSqlIndex('Hello World')
    self.assertAnswer(made.name(), '')
    #  QSqlIndex::QSqlIndex(const QSqlIndex &other)
    made = QSqlIndex(other)
    self.assertAnswer(made.cursorName(), '')
    self.assertAnswer(made.name(), '')
    made = QSqlIndex(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSqlIndex::swap(QSqlIndex &other)
    one.swap(other)
    self.assertAnswer(one.cursorName(), '')
    self.assertAnswer(one.name(), '')
    other.swap(one)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QSqlIndex::append(const QSqlField &field)
    one.append(
        QSqlField('Hello World', QMetaType.fromName(b'QString'), 'abcdefgh'))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.count(), 1)
    other.append(QSqlField())
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.count(), 1)
    #  void QSqlIndex::append(const QSqlField &field, bool desc)
    one.append(
        QSqlField('Hello World', QMetaType.fromName(b'QString'), 'abcdefgh'),
        True)
    self.assertAnswer(one.count(), 2)
    other.append(QSqlField(), False)
    self.assertAnswer(other.count(), 2)
