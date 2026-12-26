"""
TestQAbstractProxyModel asks each function of QAbstractProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractProxyModel, QByteArray, QHash
from cutienator.QtCore import QIdentityProxyModel, QItemSelection, QList
from cutienator.QtCore import QMap, QMimeData, QModelIndex, QSize
from cutienator.QtCore import QStringList, QStringListModel, QVariant, Qt

from tests.charon_test import CharonTest


class TestQAbstractProxyModel(CharonTest):
  """The functions of QAbstractProxyModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIdentityProxyModel()
    self.other = QIdentityProxyModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractProxyModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractProxyModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractProxyModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractProxyModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractProxyModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractProxyModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_model(self) -> None:
    """What 'sourceModel' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QAbstractProxyModel::sourceModel() const
    self.assertIsNone(one.sourceModel())
    self.assertIsNone(other.sourceModel())

  def test_map_to_source(self) -> None:
    """What 'mapToSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractProxyModel::mapToSource(const QModelIndex
    #      &proxyIndex) const
    self.assertAnswer(one.mapToSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapToSource(QModelIndex()), QModelIndex())

  def test_map_from_source(self) -> None:
    """What 'mapFromSource' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractProxyModel::mapFromSource(const QModelIndex
    #      &sourceIndex) const
    self.assertAnswer(one.mapFromSource(QModelIndex()), QModelIndex())
    self.assertAnswer(other.mapFromSource(QModelIndex()), QModelIndex())

  def test_map_selection_to_source(self) -> None:
    """What 'mapSelectionToSource' answers."""
    one, other = self.one, self.other
    #  QItemSelection QAbstractProxyModel::mapSelectionToSource(const
    #      QItemSelection &selection) const
    given = one.mapSelectionToSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)
    given = other.mapSelectionToSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)

  def test_map_selection_from_source(self) -> None:
    """What 'mapSelectionFromSource' answers."""
    one, other = self.one, self.other
    #  QItemSelection QAbstractProxyModel::mapSelectionFromSource(const
    #      QItemSelection &selection) const
    given = one.mapSelectionFromSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)
    given = other.mapSelectionFromSource(
        QItemSelection(QModelIndex(), QModelIndex()))
    self.assertIs(type(given), QItemSelection)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QAbstractProxyModel::data(const QModelIndex &proxyIndex, int
    #      role) const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())
    self.assertAnswer(one.data(QModelIndex()), QVariant())

  def test_header_data(self) -> None:
    """What 'headerData' answers."""
    one, other = self.one, self.other
    #  QVariant QAbstractProxyModel::headerData(int section, Qt::Orientation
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
    #  QMap<int, QVariant> QAbstractProxyModel::itemData(const QModelIndex
    #      &index) const
    self.assertAnswer(one.itemData(QModelIndex()), QMap[int, QVariant]({}))
    self.assertAnswer(other.itemData(QModelIndex()), QMap[int, QVariant]({}))

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex &index)
    #      const
    self.assertAnswer(one.flags(QModelIndex()), Qt.ItemFlags.NoItemFlags)
    self.assertAnswer(other.flags(QModelIndex()), Qt.ItemFlags.NoItemFlags)

  def test_buddy(self) -> None:
    """What 'buddy' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractProxyModel::buddy(const QModelIndex &index) const
    self.assertAnswer(one.buddy(QModelIndex()), QModelIndex())
    self.assertAnswer(other.buddy(QModelIndex()), QModelIndex())

  def test_can_fetch_more(self) -> None:
    """What 'canFetchMore' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::canFetchMore(const QModelIndex &parent)
    #      const
    self.assertAnswer(one.canFetchMore(QModelIndex()), False)
    self.assertAnswer(other.canFetchMore(QModelIndex()), False)
    self.assertAnswer(one.canFetchMore(QModelIndex()), False)
    self.assertAnswer(other.canFetchMore(QModelIndex()), False)

  def test_span(self) -> None:
    """What 'span' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractProxyModel::span(const QModelIndex &index) const
    self.assertAnswer(one.span(QModelIndex()), QSize(1, 1))
    self.assertAnswer(other.span(QModelIndex()), QSize(1, 1))

  def test_has_children(self) -> None:
    """What 'hasChildren' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::hasChildren(const QModelIndex &parent) const
    self.assertAnswer(one.hasChildren(QModelIndex()), False)
    self.assertAnswer(other.hasChildren(QModelIndex()), False)
    self.assertAnswer(one.hasChildren(QModelIndex()), False)
    self.assertAnswer(other.hasChildren(QModelIndex()), False)
    self.assertAnswer(one.hasChildren(), False)

  def test_sibling(self) -> None:
    """What 'sibling' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractProxyModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    self.assertAnswer(one.sibling(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.sibling(3, 5, QModelIndex()), QModelIndex())

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QAbstractProxyModel::mimeData(const QModelIndexList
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
    #  bool QAbstractProxyModel::canDropMimeData(const QMimeData *data,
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

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QAbstractProxyModel::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_supported_drag_actions(self) -> None:
    """What 'supportedDragActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QAbstractProxyModel::supportedDragActions() const
    self.assertAnswer(one.supportedDragActions(), Qt.DropActions.CopyAction)
    self.assertAnswer(
        other.supportedDragActions(), Qt.DropActions.CopyAction)

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QAbstractProxyModel::supportedDropActions() const
    self.assertAnswer(one.supportedDropActions(), Qt.DropActions.CopyAction)
    self.assertAnswer(
        other.supportedDropActions(), Qt.DropActions.CopyAction)

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QAbstractProxyModel::roleNames() const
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

  def test_set_source_model(self) -> None:
    """What 'setSourceModel' answers."""
    one, other = self.one, self.other
    #  void QAbstractProxyModel::setSourceModel(QAbstractItemModel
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

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5), 2), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant('12'), 3), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(2.5), 5), False)
    self.assertAnswer(other.setData(QModelIndex(), QVariant(5), 7), False)
    self.assertAnswer(one.setData(QModelIndex(), QVariant(5)), False)

  def test_set_item_data(self) -> None:
    """What 'setItemData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::setItemData(const QModelIndex &index, const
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

  def test_set_header_data(self) -> None:
    """What 'setHeaderData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::setHeaderData(int section, Qt::Orientation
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

  def test_submit(self) -> None:
    """What 'submit' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::submit()
    self.assertAnswer(one.submit(), True)
    self.assertAnswer(other.submit(), True)

  def test_revert(self) -> None:
    """What 'revert' answers."""
    one, other = self.one, self.other
    #  void QAbstractProxyModel::revert()
    one.revert()
    other.revert()

  def test_clear_item_data(self) -> None:
    """What 'clearItemData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::clearItemData(const QModelIndex &index)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)
    self.assertAnswer(one.clearItemData(QModelIndex()), False)
    self.assertAnswer(other.clearItemData(QModelIndex()), False)

  def test_fetch_more(self) -> None:
    """What 'fetchMore' answers."""
    one, other = self.one, self.other
    #  void QAbstractProxyModel::fetchMore(const QModelIndex &parent)
    one.fetchMore(QModelIndex())
    other.fetchMore(QModelIndex())

  def test_sort(self) -> None:
    """What 'sort' answers."""
    one, other = self.one, self.other
    #  void QAbstractProxyModel::sort(int column, Qt::SortOrder order)
    one.sort(2, Qt.SortOrder.DescendingOrder)
    other.sort(3, Qt.SortOrder.DescendingOrder)
    one.sort(2)

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QAbstractProxyModel::dropMimeData(const QMimeData *data,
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

class TestQAbstractProxyModelOfQt(TestQAbstractProxyModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
