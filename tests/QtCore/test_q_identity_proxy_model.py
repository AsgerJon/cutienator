"""
TestQIdentityProxyModel asks each function of QIdentityProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QIdentityProxyModel, QModelIndex, QVariant, Qt

from tests.charon_test import CharonTest


class TestQIdentityProxyModel(CharonTest):
  """The functions of QIdentityProxyModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIdentityProxyModel()
    self.other = QIdentityProxyModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QIdentityProxyModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QIdentityProxyModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QIdentityProxyModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QIdentityProxyModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QIdentityProxyModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QIdentityProxyModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 0)
    self.assertAnswer(other.columnCount(QModelIndex()), 0)
    self.assertAnswer(one.columnCount(), 0)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QIdentityProxyModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QIdentityProxyModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal, 3), QVariant())
    self.assertAnswer(
        other.headerData(3, Qt.Orientation.Vertical, 5), QVariant())
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal), QVariant(3))

  def test_handle_source_layout_changes(self) -> None:
    """What 'handleSourceLayoutChanges' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::handleSourceLayoutChanges() const
    self.assertAnswer(one.handleSourceLayoutChanges(), True)
    self.assertAnswer(other.handleSourceLayoutChanges(), True)

  def test_handle_source_data_changes(self) -> None:
    """What 'handleSourceDataChanges' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::handleSourceDataChanges() const
    self.assertAnswer(one.handleSourceDataChanges(), True)
    self.assertAnswer(other.handleSourceDataChanges(), True)

  def test_insert_columns(self) -> None:
    """What 'insertColumns' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(2, 3), False)

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertRows(2, 3), False)

  def test_remove_columns(self) -> None:
    """What 'removeColumns' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(2, 3), False)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeRows(2, 3), False)

  def test_move_rows(self) -> None:
    """What 'moveRows' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::moveRows(const QModelIndex &sourceParent,
    #      int sourceRow, int count, const QModelIndex &destinationParent,
    #      int destinationChild)
    self.assertAnswer(
        one.moveRows(QModelIndex(), 2, 3, QModelIndex(), 5), False)
    self.assertAnswer(
        other.moveRows(QModelIndex(), 3, 5, QModelIndex(), 7), False)
    self.assertAnswer(
        one.moveRows(QModelIndex(), 5, 7, QModelIndex(), 2), False)
    self.assertAnswer(
        other.moveRows(QModelIndex(), 7, 2, QModelIndex(), 3), False)

  def test_move_columns(self) -> None:
    """What 'moveColumns' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::moveColumns(const QModelIndex &sourceParent,
    #      int sourceColumn, int count, const QModelIndex &destinationParent,
    #      int destinationChild)
    self.assertAnswer(
        one.moveColumns(QModelIndex(), 2, 3, QModelIndex(), 5), False)
    self.assertAnswer(
        other.moveColumns(QModelIndex(), 3, 5, QModelIndex(), 7), False)
    self.assertAnswer(
        one.moveColumns(QModelIndex(), 5, 7, QModelIndex(), 2), False)
    self.assertAnswer(
        other.moveColumns(QModelIndex(), 7, 2, QModelIndex(), 3), False)
