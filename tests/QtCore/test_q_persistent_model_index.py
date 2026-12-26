"""
TestQPersistentModelIndex asks each function of QPersistentModelIndex what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelIndex, QModelRoleDataSpan
from cutienator.QtCore import QPersistentModelIndex, QVariant, Qt

from tests.charon_test import CharonTest


class TestQPersistentModelIndex(CharonTest):
  """The functions of QPersistentModelIndex."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPersistentModelIndex()
    self.other = QPersistentModelIndex()

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other = self.one, self.other
    #  int QPersistentModelIndex::row() const
    self.assertAnswer(one.row(), -1)
    self.assertAnswer(other.row(), -1)

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  int QPersistentModelIndex::column() const
    self.assertAnswer(one.column(), -1)
    self.assertAnswer(other.column(), -1)

  def test_internal_id(self) -> None:
    """What 'internalId' answers."""
    one, other = self.one, self.other
    #  quintptr QPersistentModelIndex::internalId() const
    self.assertAnswer(one.internalId(), 0)
    self.assertAnswer(other.internalId(), 0)

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QPersistentModelIndex::parent() const
    self.assertAnswer(one.parent(), QModelIndex())
    self.assertAnswer(other.parent(), QModelIndex())

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QPersistentModelIndex::sibling(int row, int column) const
    self.assertAnswer(one.sibling(2, 3), QModelIndex())
    self.assertAnswer(other.sibling(3, 5), QModelIndex())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QPersistentModelIndex::data(int role) const
    self.assertAnswer(one.data(Qt.ItemDataRole.DecorationRole), QVariant())
    self.assertAnswer(
        other.data(Qt.ItemDataRole.RemoteObjectsCacheRole), QVariant())
    self.assertAnswer(one.data(), QVariant())
    self.assertAnswer(one.data(2), QVariant())
    self.assertAnswer(other.data(3), QVariant())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QPersistentModelIndex::flags() const
    self.assertAnswer(one.flags(), Qt.ItemFlags.NoItemFlags)
    self.assertAnswer(other.flags(), Qt.ItemFlags.NoItemFlags)

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  const QAbstractItemModel *QPersistentModelIndex::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QPersistentModelIndex::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPersistentModelIndex(), True)
    #  bool operator==(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    self.assertAnswer(one == QModelIndex(), True)
    self.assertAnswer(other == QModelIndex(), True)
    self.assertAnswer(one == QModelIndex(), True)
    self.assertAnswer(other == QModelIndex(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPersistentModelIndex(), False)
    #  bool operator!=(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    self.assertAnswer(one != QModelIndex(), False)
    self.assertAnswer(other != QModelIndex(), False)
    self.assertAnswer(one != QModelIndex(), False)
    self.assertAnswer(other != QModelIndex(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QPersistentModelIndex(), False)
    #  bool operator<(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    self.assertAnswer(one < QModelIndex(), False)
    self.assertAnswer(other < QModelIndex(), False)
    self.assertAnswer(one < QModelIndex(), False)
    self.assertAnswer(other < QModelIndex(), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QPersistentModelIndex(), False)
    #  bool operator>(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    self.assertAnswer(one > QModelIndex(), False)
    self.assertAnswer(other > QModelIndex(), False)
    self.assertAnswer(one > QModelIndex(), False)
    self.assertAnswer(other > QModelIndex(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QPersistentModelIndex(), True)
    #  bool operator<=(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    self.assertAnswer(one <= QModelIndex(), True)
    self.assertAnswer(other <= QModelIndex(), True)
    self.assertAnswer(one <= QModelIndex(), True)
    self.assertAnswer(other <= QModelIndex(), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QPersistentModelIndex(), True)
    #  bool operator>=(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    self.assertAnswer(one >= QModelIndex(), True)
    self.assertAnswer(other >= QModelIndex(), True)
    self.assertAnswer(one >= QModelIndex(), True)
    self.assertAnswer(other >= QModelIndex(), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QPersistentModelIndex &a1)
    self.assertAnswer(
        self.debugged(one), 'QModelIndex(-1,-1,0x0,QObject(0x0)) ')
    self.assertAnswer(
        self.debugged(other), 'QModelIndex(-1,-1,0x0,QObject(0x0)) ')

  def test_made(self) -> None:
    """What a new QPersistentModelIndex answers."""
    one, other = self.one, self.other
    #  QPersistentModelIndex::QPersistentModelIndex()
    made = QPersistentModelIndex()
    #  QPersistentModelIndex::QPersistentModelIndex(const QModelIndex &index)
    made = QPersistentModelIndex(QModelIndex())
    made = QPersistentModelIndex(QModelIndex())
    #  QPersistentModelIndex::QPersistentModelIndex(const
    #      QPersistentModelIndex &other)
    made = QPersistentModelIndex(other)
    made = QPersistentModelIndex(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPersistentModelIndex::swap(QPersistentModelIndex &other)
    one.swap(other)
    other.swap(one)

  def test_multi_data(self) -> None:
    """What 'multiData' answers."""
    one, other = self.one, self.other
    #  void QPersistentModelIndex::multiData(QModelRoleDataSpan roleDataSpan)
    #      const
    one.multiData(QModelRoleDataSpan())
    other.multiData(QModelRoleDataSpan())
