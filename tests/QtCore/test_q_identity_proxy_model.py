"""
TestQIdentityProxyModel asks each function of QIdentityProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QIdentityProxyModel, QItemSelection, QList
from cutienator.QtCore import QMimeData, QModelIndex, QObject, QStringList
from cutienator.QtCore import QStringListModel, QVariant, Qt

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

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QIdentityProxyModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QIdentityProxyModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 0)
    self.assertAnswer(other.columnCount(QModelIndex()), 0)
    self.assertAnswer(one.columnCount(), 0)

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QIdentityProxyModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_map_from_source(self) -> None:
    """What 'mapFromSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QIdentityProxyModel::mapFromSource(const QModelIndex
    #      &sourceIndex) const
    self.assertAnswer(one.mapFromSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapFromSource(QModelIndex()), QModelIndex())

  def test_map_to_source(self) -> None:
    """What 'mapToSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QIdentityProxyModel::mapToSource(const QModelIndex
    #      &proxyIndex) const
    self.assertAnswer(one.mapToSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapToSource(QModelIndex()), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QIdentityProxyModel::parent(const QModelIndex &child)
    #      const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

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

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QIdentityProxyModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self.assertAnswer(one.sibling(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.sibling(3, 5, QModelIndex()), QModelIndex())

  def test_map_selection_from_source(self) -> None:
    """What 'mapSelectionFromSource' answers."""
    one, other = self.one, self.other
    #  QItemSelection QIdentityProxyModel::mapSelectionFromSource(const
    #      QItemSelection &selection) const
    given = one.mapSelectionFromSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)
    given = other.mapSelectionFromSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)

  def test_map_selection_to_source(self) -> None:
    """What 'mapSelectionToSource' answers."""
    one, other = self.one, self.other
    #  QItemSelection QIdentityProxyModel::mapSelectionToSource(const
    #      QItemSelection &selection) const
    given = one.mapSelectionToSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)
    given = other.mapSelectionToSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)

  def test_match(self) -> None:
    """What 'match' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QIdentityProxyModel::match(const QModelIndex &start,
    #      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    #      const
    self.assertAnswer(
        one.match(
            QModelIndex(), 2, QVariant(5), 3, Qt.MatchFlags.MatchContains),
        QList[QModelIndex]([]))
    self.assertAnswer(
        other.match(
            QModelIndex(),
            3,
            QVariant('12'),
            5,
            Qt.MatchFlags.MatchRecursive),
        QList[QModelIndex]([]))
    self.assertAnswer(
        one.match(QModelIndex(), 2, QVariant(5)), QList[QModelIndex]([]))
    self.assertAnswer(
        one.match(QModelIndex(), 2, QVariant(5), 3), QList[QModelIndex]([]))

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

  def test_set_source_model(self) -> None:
    """What 'setSourceModel' answers."""
    one, other = self.one, self.other
    #  void QIdentityProxyModel::setSourceModel(QAbstractItemModel
    #      *sourceModel)
    sourceModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setSourceModel(sourceModel)
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    sourceModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.setSourceModel(sourceModel2)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_set_handle_source_layout_changes(self) -> None:
    """What 'setHandleSourceLayoutChanges' answers."""
    one, other = self.one, self.other
    #  void QIdentityProxyModel::setHandleSourceLayoutChanges(bool a0)
    one.setHandleSourceLayoutChanges(True)
    other.setHandleSourceLayoutChanges(False)
    self.assertAnswer(other.handleSourceLayoutChanges(), False)

  def test_set_handle_source_data_changes(self) -> None:
    """What 'setHandleSourceDataChanges' answers."""
    one, other = self.one, self.other
    #  void QIdentityProxyModel::setHandleSourceDataChanges(bool a0)
    one.setHandleSourceDataChanges(True)
    other.setHandleSourceDataChanges(False)
    self.assertAnswer(other.handleSourceDataChanges(), False)

  def test_made(self) -> None:
    """What a new QIdentityProxyModel answers."""
    #  QIdentityProxyModel::QIdentityProxyModel(QObject *parent)
    parent = QObject()
    made = QIdentityProxyModel(parent)
    parent2 = QObject()
    made = QIdentityProxyModel(parent2)
    made = QIdentityProxyModel()

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QIdentityProxyModel::dropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent)
    data = QMimeData()
    self.assertAnswer(
        one.dropMimeData(
            data, Qt.DropAction.CopyAction, 2, 3, QModelIndex()),
        False)
    data2 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(
            data2, Qt.DropAction.TargetMoveAction, 3, 5, QModelIndex()),
        False)
    data3 = QMimeData()
    self.assertAnswer(
        one.dropMimeData(
            data3, Qt.DropAction.LinkAction, 5, 7, QModelIndex()),
        False)
    data4 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(
            data4, Qt.DropAction.MoveAction, 7, 2, QModelIndex()),
        False)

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

class TestQIdentityProxyModelOfQt(TestQIdentityProxyModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
