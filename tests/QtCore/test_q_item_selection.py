"""
TestQItemSelection asks each function of QItemSelection what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QItemSelection, QItemSelectionModel, QList
from cutienator.QtCore import QModelIndex

from tests.charon_test import CharonTest


class TestQItemSelection(CharonTest):
  """The functions of QItemSelection."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemSelection(QModelIndex(), QModelIndex())
    self.other = QItemSelection(QModelIndex(), QModelIndex())

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QItemSelection::contains(const QModelIndex &index) const
    self.assertAnswer(one.contains(QModelIndex()), False)
    self.assertAnswer(other.contains(QModelIndex()), False)
    self.assertAnswer(one.contains(QModelIndex()), False)
    self.assertAnswer(other.contains(QModelIndex()), False)

  def test_indexes(self) -> None:
    """What 'indexes' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QItemSelection::indexes() const
    self.assertAnswer(one.indexes(), QList[QModelIndex]([]))
    self.assertAnswer(other.indexes(), QList[QModelIndex]([]))

  def test_made(self) -> None:
    """What a new QItemSelection answers."""
    one, other = self.one, self.other
    #  QItemSelection::QItemSelection(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight)
    made = QItemSelection(QModelIndex(), QModelIndex())
    made = QItemSelection(QModelIndex(), QModelIndex())
    #  QItemSelection::QItemSelection(const QItemSelection &other)
    made = QItemSelection(other)
    made = QItemSelection(one)

  def test_select(self) -> None:
    """What 'select' answers."""
    one, other = self.one, self.other
    #  void QItemSelection::select(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight)
    one.select(QModelIndex(), QModelIndex())
    other.select(QModelIndex(), QModelIndex())

  def test_merge(self) -> None:
    """What 'merge' answers."""
    one, other = self.one, self.other
    #  void QItemSelection::merge(const QItemSelection &other,
    #      QItemSelectionModel::SelectionFlags command)
    one.merge(other, QItemSelectionModel.SelectionFlags.Clear)
    other.merge(one, QItemSelectionModel.SelectionFlags.ClearAndSelect)
