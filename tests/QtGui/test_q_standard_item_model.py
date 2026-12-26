"""
TestQStandardItemModel asks each function of QStandardItemModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QList, QMap, QMimeData
from cutienator.QtCore import QModelIndex, QModelRoleDataSpan, QObject
from cutienator.QtCore import QStringList, QVariant, Qt
from cutienator.QtGui import QGuiApplication, QStandardItem
from cutienator.QtGui import QStandardItemModel

from tests.charon_test import CharonTest


class TestQStandardItemModel(CharonTest):
  """The functions of QStandardItemModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStandardItemModel()
    self.other = QStandardItemModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStandardItemModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStandardItemModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStandardItemModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStandardItemModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStandardItemModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStandardItemModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QStandardItemModel::roleNames() const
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

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QStandardItemModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QStandardItemModel::parent(const QModelIndex &child) const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QStandardItemModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QStandardItemModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 0)
    self.assertAnswer(other.columnCount(QModelIndex()), 0)
    self.assertAnswer(one.columnCount(), 0)

  def test_has_children(self) -> None:
    """What 'hasChildren' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::hasChildren(const QModelIndex &parent) const
    self.assertAnswer(one.hasChildren(QModelIndex()), False)
    self.assertAnswer(other.hasChildren(QModelIndex()), False)
    self.assertAnswer(one.hasChildren(QModelIndex()), False)
    self.assertAnswer(other.hasChildren(QModelIndex()), False)
    self.assertAnswer(one.hasChildren(), False)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QStandardItemModel::data(const QModelIndex &index, int role)
    #      const
    self.assertAnswer(
        one.data(QModelIndex(), Qt.ItemDataRole.DecorationRole), QVariant())
    self.assertAnswer(
        other.data(QModelIndex(), Qt.ItemDataRole.RemoteObjectsCacheRole),
        QVariant(8))
    self.assertAnswer(one.data(QModelIndex()), QVariant())
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QStandardItemModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal, 3), QVariant())
    self.assertAnswer(
        other.headerData(3, Qt.Orientation.Vertical, 5), QVariant())
    self.assertAnswer(
        one.headerData(2, Qt.Orientation.Horizontal), QVariant())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QStandardItemModel::flags(const QModelIndex &index)
    #      const
    self.assertAnswer(
        one.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(
        other.flags(QModelIndex()), Qt.ItemFlags.ItemIsDropEnabled)

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QStandardItemModel::supportedDropActions() const
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_item_data(self) -> None:
    """What 'itemData' answers."""
    one, other = self.one, self.other
    #  QMap<int, QVariant> QStandardItemModel::itemData(const QModelIndex
    #      &index) const
    self.assertAnswer(one.itemData(QModelIndex()), QMap[int, QVariant]({}))
    self.assertAnswer(other.itemData(QModelIndex()), QMap[int, QVariant]({}))

  def test_item_from_index(self) -> None:
    """What 'itemFromIndex' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::itemFromIndex(const QModelIndex
    #      &index) const
    self.assertIsNone(one.itemFromIndex(QModelIndex()))
    self.assertIsNone(other.itemFromIndex(QModelIndex()))

  def test_index_from_item(self) -> None:
    """What 'indexFromItem' answers."""
    one, other = self.one, self.other
    #  QModelIndex QStandardItemModel::indexFromItem(const QStandardItem
    #      *item) const
    item = QStandardItem('Hello World')
    self.assertAnswer(one.indexFromItem(item), QModelIndex())
    item2 = QStandardItem('abcdefgh')
    self.assertAnswer(other.indexFromItem(item2), QModelIndex())

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::item(int row, int column) const
    self.assertIsNone(one.item(2, 3))
    self.assertIsNone(other.item(3, 5))
    self.assertIsNone(one.item(2))

  def test_invisible_root_item(self) -> None:
    """What 'invisibleRootItem' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::invisibleRootItem() const
    self.assertIsNotNone(one.invisibleRootItem())
    self.assertIsNotNone(other.invisibleRootItem())

  def test_horizontal_header_item(self) -> None:
    """What 'horizontalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::horizontalHeaderItem(int column)
    #      const
    self.assertIsNone(one.horizontalHeaderItem(2))
    self.assertIsNone(other.horizontalHeaderItem(3))

  def test_vertical_header_item(self) -> None:
    """What 'verticalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::verticalHeaderItem(int row) const
    self.assertIsNone(one.verticalHeaderItem(2))
    self.assertIsNone(other.verticalHeaderItem(3))

  def test_item_prototype(self) -> None:
    """What 'itemPrototype' answers."""
    one, other = self.one, self.other
    #  const QStandardItem *QStandardItemModel::itemPrototype() const
    self.assertIsNone(one.itemPrototype())
    self.assertIsNone(other.itemPrototype())

  def test_find_items(self) -> None:
    """What 'findItems' answers."""
    one, other = self.one, self.other
    #  QList<QStandardItem *> QStandardItemModel::findItems(const QString
    #      &text, Qt::MatchFlags flags, int column) const
    self.assertEqual(
        len(one.findItems('Hello World', Qt.MatchFlags.MatchContains, 2)), 0)
    self.assertEqual(
        len(other.findItems('abcdefgh', Qt.MatchFlags.MatchRecursive, 3)), 0)
    self.assertEqual(len(one.findItems('Hello World')), 0)
    self.assertEqual(
        len(one.findItems('Hello World', Qt.MatchFlags.MatchContains)), 0)

  def test_sort_role(self) -> None:
    """What 'sortRole' answers."""
    one, other = self.one, self.other
    #  int QStandardItemModel::sortRole() const
    self.assertAnswer(one.sortRole(), 0)
    self.assertAnswer(other.sortRole(), 0)

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QStandardItemModel::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(
            [
                'application/x-qabstractitemmodeldatalist',
                'application/x-qstandarditemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(
            [
                'application/x-qabstractitemmodeldatalist',
                'application/x-qstandarditemmodeldatalist']))

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QStandardItemModel::mimeData(const QModelIndexList
    #      &indexes) const
    self.assertIsNone(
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
                    QModelIndex()])))
    self.assertIsNone(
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
                    QModelIndex()])))

  def test_set_item_role_names(self) -> None:
    """What 'setItemRoleNames' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setItemRoleNames(const QHash<int, QByteArray>
    #      &roleNames)
    one.setItemRoleNames(
        QHash[int, QByteArray](
            {2: QByteArray(b'Hello World'), 3: QByteArray(b'abcdefgh')}))
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {2: QByteArray(b'Hello World'), 3: QByteArray(b'abcdefgh')}))
    other.setItemRoleNames(
        QHash[int, QByteArray](
            {2: QByteArray(b'abcdefgh'), 3: QByteArray(b'x=1; y=2')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {2: QByteArray(b'abcdefgh'), 3: QByteArray(b'x=1; y=2')}))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5), 2), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant('12'), 3), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(2.5), 5), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant(5), 7), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5)), False)

  def test_set_header_data(self) -> None:
    """What 'setHeaderData' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::setHeaderData(int section, Qt::Orientation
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
    #  bool QStandardItemModel::setItemData(const QModelIndex &index, const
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

  def test_set_item(self) -> None:
    """What 'setItem' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setItem(int row, int column, QStandardItem
    #      *item)
    item = QStandardItem('Hello World')
    one.setItem(2, 3, item)
    item2 = QStandardItem('abcdefgh')
    other.setItem(3, 5, item2)
    #  void QStandardItemModel::setItem(int row, QStandardItem *item)
    item3 = QStandardItem('Hello World')
    one.setItem(2, item3)
    item4 = QStandardItem('abcdefgh')
    other.setItem(3, item4)

  def test_set_horizontal_header_item(self) -> None:
    """What 'setHorizontalHeaderItem' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setHorizontalHeaderItem(int column,
    #      QStandardItem *item)
    item = QStandardItem('Hello World')
    one.setHorizontalHeaderItem(2, item)
    item2 = QStandardItem('abcdefgh')
    other.setHorizontalHeaderItem(3, item2)

  def test_set_vertical_header_item(self) -> None:
    """What 'setVerticalHeaderItem' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setVerticalHeaderItem(int row, QStandardItem
    #      *item)
    item = QStandardItem('Hello World')
    one.setVerticalHeaderItem(2, item)
    item2 = QStandardItem('abcdefgh')
    other.setVerticalHeaderItem(3, item2)

  def test_set_horizontal_header_labels(self) -> None:
    """What 'setHorizontalHeaderLabels' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setHorizontalHeaderLabels(const QStringList
    #      &labels)
    one.setHorizontalHeaderLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setHorizontalHeaderLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_vertical_header_labels(self) -> None:
    """What 'setVerticalHeaderLabels' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setVerticalHeaderLabels(const QStringList
    #      &labels)
    one.setVerticalHeaderLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setVerticalHeaderLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setRowCount(int rows)
    one.setRowCount(2)
    other.setRowCount(3)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setColumnCount(int columns)
    one.setColumnCount(2)
    other.setColumnCount(3)

  def test_set_item_prototype(self) -> None:
    """What 'setItemPrototype' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setItemPrototype(const QStandardItem *item)
    item = QStandardItem('Hello World')
    one.setItemPrototype(item)
    item2 = QStandardItem('abcdefgh')
    other.setItemPrototype(item2)

  def test_set_sort_role(self) -> None:
    """What 'setSortRole' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::setSortRole(int role)
    one.setSortRole(Qt.ItemDataRole.DecorationRole)
    self.assertAnswer(one.sortRole(), 1)
    other.setSortRole(Qt.ItemDataRole.RemoteObjectsCacheRole)
    self.assertAnswer(other.sortRole(), 255)
    one.setSortRole(2)
    self.assertAnswer(one.sortRole(), 2)
    other.setSortRole(3)
    self.assertAnswer(other.sortRole(), 3)

  def test_made(self) -> None:
    """What a new QStandardItemModel answers."""
    #  QStandardItemModel::QStandardItemModel(QObject *parent)
    parent = QObject()
    made = QStandardItemModel(parent)
    parent2 = QObject()
    made = QStandardItemModel(parent2)
    made = QStandardItemModel()
    #  QStandardItemModel::QStandardItemModel(int rows, int columns, QObject
    #      *parent)
    parent3 = QObject()
    made = QStandardItemModel(2, 3, parent3)
    parent4 = QObject()
    made = QStandardItemModel(3, 5, parent4)
    made = QStandardItemModel(2, 3)

  def test_multi_data(self) -> None:
    """What 'multiData' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::multiData(const QModelIndex &index,
    #      QModelRoleDataSpan roleDataSpan) const
    one.multiData(QModelIndex(), QModelRoleDataSpan())
    other.multiData(QModelIndex(), QModelRoleDataSpan())

  def test_clear_item_data(self) -> None:
    """What 'clearItemData' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::clearItemData(const QModelIndex &index)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertRows(2, 3), False)

  def test_insert_columns(self) -> None:
    """What 'insertColumns' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.insertColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.insertColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.insertColumns(2, 3), False)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeRows(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeRows(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeRows(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeRows(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeRows(2, 3), False)

  def test_remove_columns(self) -> None:
    """What 'removeColumns' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    self.assertAnswer(one.removeColumns(2, 3, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(3, 5, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(5, 7, QModelIndex()), False)
    self.assertAnswer(other.removeColumns(7, 2, QModelIndex()), False)
    self.assertAnswer(one.removeColumns(2, 3), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::clear()
    one.clear()
    other.clear()

  def test_sort(self) -> None:
    """What 'sort' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::sort(int column, Qt::SortOrder order)
    one.sort(2, Qt.SortOrder.DescendingOrder)
    other.sort(3, Qt.SortOrder.DescendingOrder)
    one.sort(2)

  def test_append_row(self) -> None:
    """What 'appendRow' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::appendRow(const QList<QStandardItem *>
    #      &items)
    one.appendRow(QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    other.appendRow(QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    #  void QStandardItemModel::appendRow(QStandardItem *item)
    item = QStandardItem('Hello World')
    one.appendRow(item)
    item2 = QStandardItem('abcdefgh')
    other.appendRow(item2)

  def test_append_column(self) -> None:
    """What 'appendColumn' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::appendColumn(const QList<QStandardItem *>
    #      &items)
    one.appendColumn(
        QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    other.appendColumn(
        QList[QStandardItem]([QStandardItem(), QStandardItem()]))

  def test_insert_row(self) -> None:
    """What 'insertRow' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::insertRow(int row, const QList<QStandardItem
    #      *> &items)
    one.insertRow(
        2, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    other.insertRow(
        3, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    #  void QStandardItemModel::insertRow(int row, QStandardItem *item)
    item = QStandardItem('Hello World')
    one.insertRow(2, item)
    item2 = QStandardItem('abcdefgh')
    other.insertRow(3, item2)
    #  bool QStandardItemModel::insertRow(int row, const QModelIndex &parent)
    self.assertAnswer(one.insertRow(2, QModelIndex()), False)
    self.assertAnswer(other.insertRow(3, QModelIndex()), False)
    self.assertAnswer(one.insertRow(5, QModelIndex()), False)
    self.assertAnswer(other.insertRow(7, QModelIndex()), False)
    self.assertAnswer(one.insertRow(2), False)

  def test_insert_column(self) -> None:
    """What 'insertColumn' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::insertColumn(int column, const
    #      QList<QStandardItem *> &items)
    one.insertColumn(
        2, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    other.insertColumn(
        3, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    #  bool QStandardItemModel::insertColumn(int column, const QModelIndex
    #      &parent)
    self.assertAnswer(one.insertColumn(2, QModelIndex()), False)
    self.assertAnswer(other.insertColumn(3, QModelIndex()), False)
    self.assertAnswer(one.insertColumn(5, QModelIndex()), False)
    self.assertAnswer(other.insertColumn(7, QModelIndex()), False)
    self.assertAnswer(one.insertColumn(2), False)

  def test_take_item(self) -> None:
    """What 'takeItem' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::takeItem(int row, int column)
    self.assertIsNone(one.takeItem(2, 3))
    self.assertIsNone(other.takeItem(3, 5))
    self.assertIsNone(one.takeItem(2))

  def test_take_row(self) -> None:
    """What 'takeRow' answers."""
    one, other = self.one, self.other
    #  QList<QStandardItem *> QStandardItemModel::takeRow(int row)
    self.assertEqual(len(one.takeRow(2)), 0)
    self.assertEqual(len(other.takeRow(3)), 0)

  def test_take_column(self) -> None:
    """What 'takeColumn' answers."""
    one, other = self.one, self.other
    #  QList<QStandardItem *> QStandardItemModel::takeColumn(int column)
    self.assertEqual(len(one.takeColumn(2)), 0)
    self.assertEqual(len(other.takeColumn(3)), 0)

  def test_take_horizontal_header_item(self) -> None:
    """What 'takeHorizontalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::takeHorizontalHeaderItem(int
    #      column)
    self.assertIsNone(one.takeHorizontalHeaderItem(2))
    self.assertIsNone(other.takeHorizontalHeaderItem(3))

  def test_take_vertical_header_item(self) -> None:
    """What 'takeVerticalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItemModel::takeVerticalHeaderItem(int row)
    self.assertIsNone(one.takeVerticalHeaderItem(2))
    self.assertIsNone(other.takeVerticalHeaderItem(3))

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QStandardItemModel::dropMimeData(const QMimeData *data,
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

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QStandardItemModel::itemChanged(QStandardItem *item)
    item = QStandardItem('Hello World')
    self.assertEmits(one.itemChanged, (item,), (item,))
    item2 = QStandardItem('abcdefgh')
    self.assertEmits(other.itemChanged, (item2,), (item2,))

class TestQStandardItemModelOfQt(TestQStandardItemModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
