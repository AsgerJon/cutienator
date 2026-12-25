"""
TestQSqlRelation asks each function of QSqlRelation what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSql import QSqlRelation

from tests.charon_test import CharonTest


class TestQSqlRelation(CharonTest):
  """The functions of QSqlRelation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlRelation()
    self.other = QSqlRelation()

  def test_table_name(self) -> None:
    """What 'tableName' answers."""
    one, other = self.one, self.other
    #  QString QSqlRelation::tableName() const
    self.assertAnswer(one.tableName(), '')
    self.assertAnswer(other.tableName(), '')

  def test_index_column(self) -> None:
    """What 'indexColumn' answers."""
    one, other = self.one, self.other
    #  QString QSqlRelation::indexColumn() const
    self.assertAnswer(one.indexColumn(), '')
    self.assertAnswer(other.indexColumn(), '')

  def test_display_column(self) -> None:
    """What 'displayColumn' answers."""
    one, other = self.one, self.other
    #  QString QSqlRelation::displayColumn() const
    self.assertAnswer(one.displayColumn(), '')
    self.assertAnswer(other.displayColumn(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSqlRelation::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QSqlRelation answers."""
    one, other = self.one, self.other
    #  QSqlRelation::QSqlRelation()
    made = QSqlRelation()
    #  QSqlRelation::QSqlRelation(const QString &aTableName, const QString
    #      &indexCol, const QString &displayCol)
    made = QSqlRelation('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.tableName(), 'Hello World')
    self.assertAnswer(made.indexColumn(), 'abcdefgh')
    self.assertAnswer(made.displayColumn(), 'x=1; y=2')
    self.assertAnswer(made.isValid(), True)
    made = QSqlRelation('abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.tableName(), 'abcdefgh')
    self.assertAnswer(made.indexColumn(), 'x=1; y=2')
    self.assertAnswer(made.displayColumn(), 'Hello World')
    self.assertAnswer(made.isValid(), True)
    #  QSqlRelation::QSqlRelation(const QSqlRelation &other)
    made = QSqlRelation(other)
    made = QSqlRelation(one)
