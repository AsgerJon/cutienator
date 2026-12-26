"""
TestQAbstractItemModel asks each function of QAbstractItemModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractItemModel, QByteArray, QHash, QList
from cutienator.QtCore import QMap, QMimeData, QModelIndex
from cutienator.QtCore import QModelRoleDataSpan, QSize, QStringList
from cutienator.QtCore import QStringListModel, QVariant, Qt

from tests.charon_test import CharonTest


class TestQAbstractItemModel(CharonTest):
  """The functions of QAbstractItemModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.other = QStringListModel(QStringList(['x', 'gh']))

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractItemModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractItemModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractItemModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractItemModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractItemModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractItemModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_has_index(self) -> None:
    """What 'hasIndex' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::hasIndex(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.hasIndex(2, 3, QModelIndex()), False)
    self.assertAnswer(other.hasIndex(3, 5, QModelIndex()), False)
    self.assertAnswer(one.hasIndex(5, 7, QModelIndex()), False)
    self.assertAnswer(other.hasIndex(7, 2, QModelIndex()), False)
    self.assertAnswer(one.hasIndex(2, 3), False)

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemModel::parent(const QModelIndex &child) const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())
    #  QObject *QObject::parent() const
    self.assertIsNone(one.parent())
    self.assertIsNone(other.parent())

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self.assertAnswer(one.sibling(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.sibling(3, 5, QModelIndex()), QModelIndex())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 3)
    self.assertAnswer(other.rowCount(QModelIndex()), 2)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 1)
    self.assertAnswer(other.columnCount(QModelIndex()), 1)

  def test_has_children(self) -> None:
    """What 'hasChildren' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
    self.assertAnswer(one.hasChildren(QModelIndex()), True)
    self.assertAnswer(other.hasChildren(QModelIndex()), True)
    self.assertAnswer(one.hasChildren(QModelIndex()), True)
    self.assertAnswer(other.hasChildren(QModelIndex()), True)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QAbstractItemModel::data(const QModelIndex &index, int role)
    #      const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal, 3), QVariant())
    self.assertAnswer(
        other.headerData(3, Qt.Orientation.Vertical, 5), QVariant())
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal), QVariant(3))

  def test_item_data(self) -> None:
    """What 'itemData' answers."""
    one, other = self.one, self.other
    #  QMap<int, QVariant> QAbstractItemModel::itemData(const QModelIndex
    #      &index) const
    self.assertAnswer(one.itemData(QModelIndex()), QMap[int, QVariant]({}))
    self.assertAnswer(other.itemData(QModelIndex()), QMap[int, QVariant]({}))

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QAbstractItemModel::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QAbstractItemModel::mimeData(const QModelIndexList
    #      &indexes) const
    self.assertIs(
        type(
            one.mimeData(
                QList[QModelIndex](
                    [
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex()]))),
        QMimeData)
    self.assertIs(
        type(
            other.mimeData(
                QList[QModelIndex](
                    [
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex(),
                        QModelIndex()]))),
        QMimeData)

  def test_can_drop_mime_data(self) -> None:
    """What 'canDropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::canDropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent) const
    data = QMimeData()
    self.assertAnswer(
        one.canDropMimeData(
            data, Qt.DropAction.CopyAction, 2, 3, QModelIndex()),
        False)
    data2 = QMimeData()
    self.assertAnswer(
        other.canDropMimeData(
            data2, Qt.DropAction.TargetMoveAction, 3, 5, QModelIndex()),
        False)
    data3 = QMimeData()
    self.assertAnswer(
        one.canDropMimeData(
            data3, Qt.DropAction.LinkAction, 5, 7, QModelIndex()),
        False)
    data4 = QMimeData()
    self.assertAnswer(
        other.canDropMimeData(
            data4, Qt.DropAction.MoveAction, 7, 2, QModelIndex()),
        False)

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QAbstractItemModel::supportedDropActions() const
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_supported_drag_actions(self) -> None:
    """What 'supportedDragActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QAbstractItemModel::supportedDragActions() const
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_can_fetch_more(self) -> None:
    """What 'canFetchMore' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::canFetchMore(const QModelIndex &parent) const
    self.assertAnswer(one.canFetchMore(QModelIndex()), False)
    self.assertAnswer(other.canFetchMore(QModelIndex()), False)
    self.assertAnswer(one.canFetchMore(QModelIndex()), False)
    self.assertAnswer(other.canFetchMore(QModelIndex()), False)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QAbstractItemModel::flags(const QModelIndex &index)
    #      const
    self.assertAnswer(
        one.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(
        other.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)

  def test_buddy(self) -> None:
    """What 'buddy' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
    self.assertAnswer(one.buddy(QModelIndex()), QModelIndex())
    self.assertAnswer(other.buddy(QModelIndex()), QModelIndex())

  def test_match(self) -> None:
    """What 'match' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QAbstractItemModel::match(const QModelIndex &start,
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

  def test_span(self) -> None:
    """What 'span' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractItemModel::span(const QModelIndex &index) const
    self.assertAnswer(one.span(QModelIndex()), QSize(1, 1))
    self.assertAnswer(other.span(QModelIndex()), QSize(1, 1))

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                1: QByteArray(b'decoration'),
                2: QByteArray(b'edit'),
                3: QByteArray(b'toolTip'),
                4: QByteArray(b'statusTip'),
                5: QByteArray(b'whatsThis')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                1: QByteArray(b'decoration'),
                2: QByteArray(b'edit'),
                3: QByteArray(b'toolTip'),
                4: QByteArray(b'statusTip'),
                5: QByteArray(b'whatsThis')}))

  def test_check_index(self) -> None:
    """What 'checkIndex' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::checkIndex(const QModelIndex &index,
    #      CheckIndexOptions options) const
    self.assertAnswer(
        one.checkIndex(
            QModelIndex(),
            QAbstractItemModel.CheckIndexOptions.IndexIsValid),
        False)
    self.assertAnswer(
        other.checkIndex(
            QModelIndex(),
            QAbstractItemModel.CheckIndexOptions.ParentIsInvalid),
        True)
    self.assertAnswer(
        one.checkIndex(
            QModelIndex(),
            QAbstractItemModel.CheckIndexOptions.DoNotUseParent),
        True)
    self.assertAnswer(
        other.checkIndex(
            QModelIndex(),
            QAbstractItemModel.CheckIndexOptions.IndexIsValid),
        False)
    self.assertAnswer(one.checkIndex(QModelIndex()), True)

  def test_persistent_index_list(self) -> None:
    """What 'persistentIndexList' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QAbstractItemModel::persistentIndexList() const
    self.assertAnswer(one.persistentIndexList(), QList[QModelIndex]([]))
    self.assertAnswer(other.persistentIndexList(), QList[QModelIndex]([]))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5), 2), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant('12'), 3), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(2.5), 5), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant(5), 7), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5)), False)

  def test_set_header_data(self) -> None:
    """What 'setHeaderData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::setHeaderData(int section, Qt::Orientation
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
    #  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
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

  def test_clear_item_data(self) -> None:
    """What 'clearItemData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::dropMimeData(const QMimeData *data,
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

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertRows(2, 3, QModelIndex()), True)
    self.assertAnswer(other.insertRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertRows(5, 7, QModelIndex()), True)
    self.assertAnswer(other.insertRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertRows(2, 3), True)

  def test_insert_columns(self) -> None:
    """What 'insertColumns' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(2, 3), False)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeRows(2, 3), False)

  def test_remove_columns(self) -> None:
    """What 'removeColumns' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(2, 3), False)

  def test_move_rows(self) -> None:
    """What 'moveRows' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::moveRows(const QModelIndex &sourceParent, int
    #      sourceRow, int count, const QModelIndex &destinationParent, int
    #      destinationChild)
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
    #  bool QAbstractItemModel::moveColumns(const QModelIndex &sourceParent,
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

  def test_insert_row(self) -> None:
    """What 'insertRow' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::insertRow(int row, const QModelIndex &parent)
    self.assertAnswer(one.insertRow(2, QModelIndex()), True)
    self.assertAnswer(other.insertRow(3, QModelIndex()), False)
    self.assertAnswer(one.insertRow(5, QModelIndex()), False)
    self.assertAnswer(other.insertRow(7, QModelIndex()), False)
    self.assertAnswer(one.insertRow(2), True)

  def test_insert_column(self) -> None:
    """What 'insertColumn' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::insertColumn(int column, const QModelIndex
    #      &parent)
    self.assertAnswer(one.insertColumn(2, QModelIndex()), False)
    self.assertAnswer(other.insertColumn(3, QModelIndex()), False)
    self.assertAnswer(one.insertColumn(5, QModelIndex()), False)
    self.assertAnswer(other.insertColumn(7, QModelIndex()), False)
    self.assertAnswer(one.insertColumn(2), False)

  def test_remove_row(self) -> None:
    """What 'removeRow' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::removeRow(int row, const QModelIndex &parent)
    self.assertAnswer(one.removeRow(2, QModelIndex()), True)
    self.assertAnswer(other.removeRow(3, QModelIndex()), False)
    self.assertAnswer(one.removeRow(5, QModelIndex()), False)
    self.assertAnswer(other.removeRow(7, QModelIndex()), False)
    self.assertAnswer(one.removeRow(2), False)

  def test_remove_column(self) -> None:
    """What 'removeColumn' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::removeColumn(int column, const QModelIndex
    #      &parent)
    self.assertAnswer(one.removeColumn(2, QModelIndex()), False)
    self.assertAnswer(other.removeColumn(3, QModelIndex()), False)
    self.assertAnswer(one.removeColumn(5, QModelIndex()), False)
    self.assertAnswer(other.removeColumn(7, QModelIndex()), False)
    self.assertAnswer(one.removeColumn(2), False)

  def test_move_row(self) -> None:
    """What 'moveRow' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::moveRow(const QModelIndex &sourceParent, int
    #      sourceRow, const QModelIndex &destinationParent, int
    #      destinationChild)
    self.assertAnswer(one.moveRow(QModelIndex(), 2, QModelIndex(), 3), False)
    self.assertAnswer(
        other.moveRow(QModelIndex(), 3, QModelIndex(), 5), False)
    self.assertAnswer(one.moveRow(QModelIndex(), 5, QModelIndex(), 7), False)
    self.assertAnswer(
        other.moveRow(QModelIndex(), 7, QModelIndex(), 2), False)

  def test_move_column(self) -> None:
    """What 'moveColumn' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::moveColumn(const QModelIndex &sourceParent,
    #      int sourceColumn, const QModelIndex &destinationParent, int
    #      destinationChild)
    self.assertAnswer(
        one.moveColumn(QModelIndex(), 2, QModelIndex(), 3), False)
    self.assertAnswer(
        other.moveColumn(QModelIndex(), 3, QModelIndex(), 5), False)
    self.assertAnswer(
        one.moveColumn(QModelIndex(), 5, QModelIndex(), 7), False)
    self.assertAnswer(
        other.moveColumn(QModelIndex(), 7, QModelIndex(), 2), False)

  def test_fetch_more(self) -> None:
    """What 'fetchMore' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
    one.fetchMore(QModelIndex())
    other.fetchMore(QModelIndex())

  def test_sort(self) -> None:
    """What 'sort' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
    one.sort(2, Qt.SortOrder.DescendingOrder)
    other.sort(3, Qt.SortOrder.DescendingOrder)
    one.sort(2)

  def test_multi_data(self) -> None:
    """What 'multiData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::multiData(const QModelIndex &index,
    #      QModelRoleDataSpan roleDataSpan) const
    one.multiData(QModelIndex(), QModelRoleDataSpan())
    other.multiData(QModelIndex(), QModelRoleDataSpan())

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    self.assertEmits(
        one.dataChanged,
        (QModelIndex(), QModelIndex(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7])),
        (QModelIndex(), QModelIndex(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7])))
    self.assertEmits(
        other.dataChanged,
        (QModelIndex(), QModelIndex(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2])),
        (QModelIndex(), QModelIndex(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2])))
    self.assertEmits(
        one.dataChanged,
        (QModelIndex(), QModelIndex()),
        (QModelIndex(), QModelIndex(), QList[int]([])))

  def test_submit(self) -> None:
    """What 'submit' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemModel::submit()
    self.assertAnswer(one.submit(), True)
    self.assertAnswer(other.submit(), True)

  def test_revert(self) -> None:
    """What 'revert' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::revert()
    one.revert()
    other.revert()

  def test_reset_internal_data(self) -> None:
    """What 'resetInternalData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::resetInternalData()
    one.resetInternalData()
    other.resetInternalData()

  def test_begin_insert_rows(self) -> None:
    """What 'beginInsertRows' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::beginInsertRows(const QModelIndex &parent,
    #      int first, int last)
    one.beginInsertRows(QModelIndex(), 2, 3)
    other.beginInsertRows(QModelIndex(), 3, 5)

  def test_begin_remove_rows(self) -> None:
    """What 'beginRemoveRows' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::beginRemoveRows(const QModelIndex &parent,
    #      int first, int last)
    one.beginRemoveRows(QModelIndex(), 2, 3)
    other.beginRemoveRows(QModelIndex(), 3, 5)

  def test_begin_insert_columns(self) -> None:
    """What 'beginInsertColumns' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::beginInsertColumns(const QModelIndex &parent,
    #      int first, int last)
    one.beginInsertColumns(QModelIndex(), 2, 3)
    other.beginInsertColumns(QModelIndex(), 3, 5)

  def test_begin_remove_columns(self) -> None:
    """What 'beginRemoveColumns' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::beginRemoveColumns(const QModelIndex &parent,
    #      int first, int last)
    one.beginRemoveColumns(QModelIndex(), 2, 3)
    other.beginRemoveColumns(QModelIndex(), 3, 5)

  def test_begin_reset_model(self) -> None:
    """What 'beginResetModel' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::beginResetModel()
    one.beginResetModel()
    other.beginResetModel()

  def test_end_reset_model(self) -> None:
    """What 'endResetModel' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::endResetModel()
    one.endResetModel()
    other.endResetModel()

  def test_change_persistent_index(self) -> None:
    """What 'changePersistentIndex' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::changePersistentIndex(const QModelIndex
    #      &from, const QModelIndex &to)
    one.changePersistentIndex(QModelIndex(), QModelIndex())
    other.changePersistentIndex(QModelIndex(), QModelIndex())

  def test_change_persistent_index_list(self) -> None:
    """What 'changePersistentIndexList' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemModel::changePersistentIndexList(const
    #      QModelIndexList &from, const QModelIndexList &to)
    one.changePersistentIndexList(
        QList[QModelIndex](
            [
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex()]),
        QList[QModelIndex](
            [
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex()]))
    other.changePersistentIndexList(
        QList[QModelIndex](
            [
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex()]),
        QList[QModelIndex](
            [
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex(),
                QModelIndex()]))

class TestQAbstractItemModelOfQt(TestQAbstractItemModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
