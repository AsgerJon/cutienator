"""
TestQModelIndex asks each function of QModelIndex what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelIndex, QModelRoleDataSpan, QVariant, Qt

from tests.charon_test import CharonTest


class TestQModelIndex(CharonTest):
  """The functions of QModelIndex."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModelIndex()
    self.other = QModelIndex()

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other = self.one, self.other
    #  int QModelIndex::row() const
    self.assertAnswer(one.row(), -1)
    self.assertAnswer(other.row(), -1)

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  int QModelIndex::column() const
    self.assertAnswer(one.column(), -1)
    self.assertAnswer(other.column(), -1)

  def test_internal_id(self) -> None:
    """What 'internalId' answers."""
    one, other = self.one, self.other
    #  quintptr QModelIndex::internalId() const
    self.assertAnswer(one.internalId(), 0)
    self.assertAnswer(other.internalId(), 0)

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QModelIndex::parent() const
    self.assertAnswer(one.parent(), QModelIndex())
    self.assertAnswer(other.parent(), QModelIndex())

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QModelIndex::sibling(int row, int column) const
    self.assertAnswer(one.sibling(2, 3), QModelIndex())
    self.assertAnswer(other.sibling(3, 5), QModelIndex())

  def test_sibling_at_column(self) -> None:
    """What 'siblingAtColumn' answers."""
    one, other = self.one, self.other
    #  QModelIndex QModelIndex::siblingAtColumn(int column) const
    self.assertAnswer(one.siblingAtColumn(2), QModelIndex())
    self.assertAnswer(other.siblingAtColumn(3), QModelIndex())

  def test_sibling_at_row(self) -> None:
    """What 'siblingAtRow' answers."""
    one, other = self.one, self.other
    #  QModelIndex QModelIndex::siblingAtRow(int row) const
    self.assertAnswer(one.siblingAtRow(2), QModelIndex())
    self.assertAnswer(other.siblingAtRow(3), QModelIndex())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QModelIndex::data(int role) const
    self.assertAnswer(one.data(Qt.ItemDataRole.DecorationRole), QVariant())
    self.assertAnswer(
        other.data(Qt.ItemDataRole.RemoteObjectsCacheRole), QVariant())
    self.assertAnswer(one.data(), QVariant())
    self.assertAnswer(one.data(2), QVariant())
    self.assertAnswer(other.data(3), QVariant())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QModelIndex::flags() const
    self.assertAnswer(one.flags(), Qt.ItemFlags.NoItemFlags)
    self.assertAnswer(other.flags(), Qt.ItemFlags.NoItemFlags)

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  const QAbstractItemModel *QModelIndex::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QModelIndex::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QModelIndex &lhs, const QModelIndex &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QModelIndex(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QModelIndex &lhs, const QModelIndex &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QModelIndex(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QModelIndex &lhs, const QModelIndex &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QModelIndex(), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QModelIndex &lhs, const QModelIndex &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QModelIndex(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QModelIndex &lhs, const QModelIndex &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QModelIndex(), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QModelIndex &lhs, const QModelIndex &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QModelIndex(), True)

  def test_made(self) -> None:
    """What a new QModelIndex answers."""
    one, other = self.one, self.other
    #  QModelIndex::QModelIndex()
    made = QModelIndex()
    #  QModelIndex::QModelIndex(const QModelIndex &other)
    made = QModelIndex(other)
    made = QModelIndex(one)

  def test_multi_data(self) -> None:
    """What 'multiData' answers."""
    one, other = self.one, self.other
    #  void QModelIndex::multiData(QModelRoleDataSpan roleDataSpan) const
    one.multiData(QModelRoleDataSpan())
    other.multiData(QModelRoleDataSpan())
