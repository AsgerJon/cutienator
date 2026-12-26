"""
TestQSqlTableModel asks each function of QSqlTableModel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSql import QSqlIndex, QSqlRecord, QSqlTableModel

from tests.charon_test import CharonTest


class TestQSqlTableModel(CharonTest):
  """The functions of QSqlTableModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlTableModel()
    self.other = QSqlTableModel()

  def test_record(self) -> None:
    """What 'record' answers."""
    one, other = self.one, self.other
    #  QSqlRecord QSqlTableModel::record() const
    given = one.record()
    self.assertIs(type(given), QSqlRecord)
    given = other.record()
    self.assertIs(type(given), QSqlRecord)
    #  QSqlRecord QSqlTableModel::record(int row) const
    given = one.record(2)
    self.assertIs(type(given), QSqlRecord)
    given = other.record(3)
    self.assertIs(type(given), QSqlRecord)

  def test_edit_strategy(self) -> None:
    """What 'editStrategy' answers."""
    one, other = self.one, self.other
    #  EditStrategy QSqlTableModel::editStrategy() const
    self.assertAnswer(
        one.editStrategy(), QSqlTableModel.EditStrategy.OnRowChange)
    self.assertAnswer(
        other.editStrategy(), QSqlTableModel.EditStrategy.OnRowChange)

  def test_primary_key(self) -> None:
    """What 'primaryKey' answers."""
    one, other = self.one, self.other
    #  QSqlIndex QSqlTableModel::primaryKey() const
    given = one.primaryKey()
    self.assertIs(type(given), QSqlIndex)
    given = other.primaryKey()
    self.assertIs(type(given), QSqlIndex)

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  QString QSqlTableModel::filter() const
    self.assertAnswer(one.filter(), '')
    self.assertAnswer(other.filter(), '')

  def test_set_edit_strategy(self) -> None:
    """What 'setEditStrategy' answers."""
    one, other = self.one, self.other
    #  void QSqlTableModel::setEditStrategy(EditStrategy strategy)
    one.setEditStrategy(QSqlTableModel.EditStrategy.OnRowChange)
    other.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
    self.assertAnswer(
        other.editStrategy(), QSqlTableModel.EditStrategy.OnManualSubmit)

  def test_set_filter(self) -> None:
    """What 'setFilter' answers."""
    one, other = self.one, self.other
    #  void QSqlTableModel::setFilter(const QString &filter)
    one.setFilter('Hello World')
    self.assertAnswer(one.filter(), 'Hello World')
    other.setFilter('abcdefgh')
    self.assertAnswer(other.filter(), 'abcdefgh')

  def test_set_record(self) -> None:
    """What 'setRecord' answers."""
    one, other = self.one, self.other
    #  bool QSqlTableModel::setRecord(int row, const QSqlRecord &record)
    self.assertAnswer(one.setRecord(2, QSqlRecord()), False)
    self.assertAnswer(other.setRecord(3, QSqlRecord()), False)
    self.assertAnswer(one.setRecord(5, QSqlRecord()), False)
    self.assertAnswer(other.setRecord(7, QSqlRecord()), False)

  def test_set_primary_key(self) -> None:
    """What 'setPrimaryKey' answers."""
    one, other = self.one, self.other
    #  void QSqlTableModel::setPrimaryKey(const QSqlIndex &key)
    one.setPrimaryKey(QSqlIndex('Hello World', 'abcdefgh'))
    other.setPrimaryKey(QSqlIndex())

  def test_before_delete(self) -> None:
    """What 'beforeDelete' answers."""
    one, other = self.one, self.other
    #  void QSqlTableModel::beforeDelete(int row)
    self.assertEmits(one.beforeDelete, (2,), (2,))
    self.assertEmits(other.beforeDelete, (3,), (3,))

class TestQSqlTableModelOfQt(TestQSqlTableModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
