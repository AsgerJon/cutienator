"""
TestQTransposeProxyModel asks each function of QTransposeProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QModelIndex, QObject, QSize, QStringList
from cutienator.QtCore import QStringListModel, QTransposeProxyModel
from cutienator.QtCore import QVariant, Qt

from tests.charon_test import CharonTest


class TestQTransposeProxyModel(CharonTest):
  """The functions of QTransposeProxyModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTransposeProxyModel()
    self.other = QTransposeProxyModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTransposeProxyModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTransposeProxyModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTransposeProxyModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTransposeProxyModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTransposeProxyModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTransposeProxyModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QTransposeProxyModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QTransposeProxyModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 0)
    self.assertAnswer(other.columnCount(QModelIndex()), 0)
    self.assertAnswer(one.columnCount(), 0)

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QTransposeProxyModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal, 3), QVariant())
    self.assertAnswer(
        other.headerData(3, Qt.Orientation.Vertical, 5), QVariant())
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal), QVariant(3))

  def test_span(self) -> None:
    """What 'span' answers."""
    one, other = self.one, self.other
    #  QSize QTransposeProxyModel::span(const QModelIndex &index) const
    self.assertAnswer(one.span(QModelIndex()), QSize(-1, -1))
    self.assertAnswer(other.span(QModelIndex()), QSize(-1, -1))

  def test_item_data(self) -> None:
    """What 'itemData' answers."""
    one, other = self.one, self.other
    #  QMap<int, QVariant> QTransposeProxyModel::itemData(const QModelIndex
    #      &index) const
    self.assertAnswer(one.itemData(QModelIndex()), QMap[int, QVariant]({}))
    self.assertAnswer(other.itemData(QModelIndex()), QMap[int, QVariant]({}))

  def test_map_from_source(self) -> None:
    """What 'mapFromSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTransposeProxyModel::mapFromSource(const QModelIndex
    #      &sourceIndex) const
    self.assertAnswer(one.mapFromSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapFromSource(QModelIndex()), QModelIndex())

  def test_map_to_source(self) -> None:
    """What 'mapToSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTransposeProxyModel::mapToSource(const QModelIndex
    #      &proxyIndex) const
    self.assertAnswer(one.mapToSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapToSource(QModelIndex()), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTransposeProxyModel::parent(const QModelIndex &index)
    #      const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTransposeProxyModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_set_source_model(self) -> None:
    """What 'setSourceModel' answers."""
    one, other = self.one, self.other
    #  void QTransposeProxyModel::setSourceModel(QAbstractItemModel
    #      *newSourceModel)
    newSourceModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setSourceModel(newSourceModel)
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    newSourceModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.setSourceModel(newSourceModel2)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_set_header_data(self) -> None:
    """What 'setHeaderData' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::setHeaderData(int section, Qt::Orientation
    #      orientation, const QVariant &value, int role)
    self.assertAnswer(
        one.setHeaderData(2, Qt.Orientation.Horizontal, QVariant(5), 3),
        False)
    self.assertAnswer(
        other.setHeaderData(3, Qt.Orientation.Vertical, QVariant('12'), 5),
        False)
    self.assertAnswer(
        one.setHeaderData(5, Qt.Orientation.Horizontal, QVariant(2.5), 7),
        False)
    self.assertAnswer(
        other.setHeaderData(7, Qt.Orientation.Vertical, QVariant(5), 2),
        False)
    self.assertAnswer(
        one.setHeaderData(2, Qt.Orientation.Horizontal, QVariant(5)), False)

  def test_set_item_data(self) -> None:
    """What 'setItemData' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::setItemData(const QModelIndex &index, const
    #      QMap<int, QVariant> &roles)
    self.assertAnswer(
        one.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant(5), 3: QVariant('12')})),
        False)
    self.assertAnswer(
        other.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant('12'), 3: QVariant(2.5)})),
        False)
    self.assertAnswer(
        one.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant(5), 3: QVariant('12')})),
        False)
    self.assertAnswer(
        other.setItemData(
            QModelIndex(),
            QMap[int, QVariant]({2: QVariant('12'), 3: QVariant(2.5)})),
        False)

  def test_made(self) -> None:
    """What a new QTransposeProxyModel answers."""
    #  QTransposeProxyModel::QTransposeProxyModel(QObject *parent)
    parent = QObject()
    made = QTransposeProxyModel(parent)
    parent2 = QObject()
    made = QTransposeProxyModel(parent2)
    made = QTransposeProxyModel()

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertRows(2, 3), False)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeRows(2, 3), False)

  def test_move_rows(self) -> None:
    """What 'moveRows' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::moveRows(const QModelIndex &sourceParent,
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

  def test_insert_columns(self) -> None:
    """What 'insertColumns' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(2, 3), False)

  def test_remove_columns(self) -> None:
    """What 'removeColumns' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(2, 3), False)

  def test_move_columns(self) -> None:
    """What 'moveColumns' answers."""
    one, other = self.one, self.other
    #  bool QTransposeProxyModel::moveColumns(const QModelIndex
    #      &sourceParent, int sourceColumn, int count, const QModelIndex
    #      &destinationParent, int destinationChild)
    self.assertAnswer(
        one.moveColumns(QModelIndex(), 2, 3, QModelIndex(), 5), False)
    self.assertAnswer(
        other.moveColumns(QModelIndex(), 3, 5, QModelIndex(), 7), False)
    self.assertAnswer(
        one.moveColumns(QModelIndex(), 5, 7, QModelIndex(), 2), False)
    self.assertAnswer(
        other.moveColumns(QModelIndex(), 7, 2, QModelIndex(), 3), False)

  def test_sort(self) -> None:
    """What 'sort' answers."""
    one, other = self.one, self.other
    #  void QTransposeProxyModel::sort(int column, Qt::SortOrder order)
    one.sort(2, Qt.SortOrder.DescendingOrder)
    other.sort(3, Qt.SortOrder.DescendingOrder)
    one.sort(2)

class TestQTransposeProxyModelOfQt(TestQTransposeProxyModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
