"""
TestQTreeWidget asks each function of QTreeWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QItemSelectionModel, QList, QMimeData
from cutienator.QtCore import QModelIndex, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QStringList, Qt
from cutienator.QtGui import QDropEvent, QRegion
from cutienator.QtWidgets import QAbstractItemView, QApplication, QTreeWidget
from cutienator.QtWidgets import QTreeWidgetItem, QWidget

from tests.charon_test import CharonTest


class TestQTreeWidget(CharonTest):
  """The functions of QTreeWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTreeWidget()
    self.other = QTreeWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTreeWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTreeWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTreeWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTreeWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTreeWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTreeWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QTreeWidget::columnCount() const
    self.assertAnswer(one.columnCount(), 1)
    self.assertAnswer(other.columnCount(), 1)

  def test_invisible_root_item(self) -> None:
    """What 'invisibleRootItem' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::invisibleRootItem() const
    self.assertIsNotNone(one.invisibleRootItem())
    self.assertIsNotNone(other.invisibleRootItem())

  def test_top_level_item(self) -> None:
    """What 'topLevelItem' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::topLevelItem(int index) const
    self.assertIsNone(one.topLevelItem(2))
    self.assertIsNone(other.topLevelItem(3))

  def test_top_level_item_count(self) -> None:
    """What 'topLevelItemCount' answers."""
    one, other = self.one, self.other
    #  int QTreeWidget::topLevelItemCount() const
    self.assertAnswer(one.topLevelItemCount(), 0)
    self.assertAnswer(other.topLevelItemCount(), 0)

  def test_index_of_top_level_item(self) -> None:
    """What 'indexOfTopLevelItem' answers."""
    one, other = self.one, self.other
    #  int QTreeWidget::indexOfTopLevelItem(QTreeWidgetItem *item) const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertAnswer(one.indexOfTopLevelItem(item), -1)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertAnswer(other.indexOfTopLevelItem(item2), -1)

  def test_header_item(self) -> None:
    """What 'headerItem' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::headerItem() const
    self.assertIsNotNone(one.headerItem())
    self.assertIsNotNone(other.headerItem())

  def test_current_item(self) -> None:
    """What 'currentItem' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::currentItem() const
    self.assertIsNone(one.currentItem())
    self.assertIsNone(other.currentItem())

  def test_current_column(self) -> None:
    """What 'currentColumn' answers."""
    one, other = self.one, self.other
    #  int QTreeWidget::currentColumn() const
    self.assertAnswer(one.currentColumn(), -1)
    self.assertAnswer(other.currentColumn(), -1)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::itemAt(const QPoint &p) const
    self.assertIsNone(one.itemAt(QPoint(3, -4)))
    self.assertIsNone(other.itemAt(QPoint(-7, 5)))
    #  QTreeWidgetItem *QTreeWidget::itemAt(int x, int y) const
    self.assertIsNone(one.itemAt(2, 3))
    self.assertIsNone(other.itemAt(3, 5))

  def test_visual_item_rect(self) -> None:
    """What 'visualItemRect' answers."""
    one, other = self.one, self.other
    #  QRect QTreeWidget::visualItemRect(const QTreeWidgetItem *item) const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertAnswer(one.visualItemRect(item), QRect(0, 0, 0, 0))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertAnswer(other.visualItemRect(item2), QRect(0, 0, 0, 0))

  def test_sort_column(self) -> None:
    """What 'sortColumn' answers."""
    one, other = self.one, self.other
    #  int QTreeWidget::sortColumn() const
    self.assertAnswer(one.sortColumn(), 0)
    self.assertAnswer(other.sortColumn(), 0)

  def test_is_persistent_editor_open(self) -> None:
    """What 'isPersistentEditorOpen' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidget::isPersistentEditorOpen(QTreeWidgetItem *item, int
    #      column) const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertAnswer(one.isPersistentEditorOpen(item, 2), False)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertAnswer(other.isPersistentEditorOpen(item2, 3), False)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertAnswer(one.isPersistentEditorOpen(item3, 5), False)
    item4 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertAnswer(other.isPersistentEditorOpen(item4, 7), False)
    item5 = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertAnswer(one.isPersistentEditorOpen(item5), False)

  def test_item_widget(self) -> None:
    """What 'itemWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QTreeWidget::itemWidget(QTreeWidgetItem *item, int column)
    #      const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertIsNone(one.itemWidget(item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertIsNone(other.itemWidget(item2, 3))

  def test_selected_items(self) -> None:
    """What 'selectedItems' answers."""
    one, other = self.one, self.other
    #  QList<QTreeWidgetItem *> QTreeWidget::selectedItems() const
    self.assertEqual(len(one.selectedItems()), 0)
    self.assertEqual(len(other.selectedItems()), 0)

  def test_find_items(self) -> None:
    """What 'findItems' answers."""
    one, other = self.one, self.other
    #  QList<QTreeWidgetItem *> QTreeWidget::findItems(const QString &text,
    #      Qt::MatchFlags flags, int column) const
    self.assertEqual(
        len(one.findItems('Hello World', Qt.MatchFlags.MatchContains, 2)), 0)
    self.assertEqual(
        len(other.findItems('abcdefgh', Qt.MatchFlags.MatchRecursive, 3)), 0)
    self.assertEqual(
        len(one.findItems('Hello World', Qt.MatchFlags.MatchContains)), 0)

  def test_item_above(self) -> None:
    """What 'itemAbove' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::itemAbove(const QTreeWidgetItem *item)
    #      const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertIsNone(one.itemAbove(item))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertIsNone(other.itemAbove(item2))

  def test_item_below(self) -> None:
    """What 'itemBelow' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::itemBelow(const QTreeWidgetItem *item)
    #      const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertIsNone(one.itemBelow(item))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertIsNone(other.itemBelow(item2))

  def test_index_from_item(self) -> None:
    """What 'indexFromItem' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTreeWidget::indexFromItem(const QTreeWidgetItem *item,
    #      int column) const
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.indexFromItem(item, 2)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.indexFromItem(item2, 3)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.indexFromItem(item3)

  def test_item_from_index(self) -> None:
    """What 'itemFromIndex' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::itemFromIndex(const QModelIndex &index)
    #      const
    self.assertIsNone(one.itemFromIndex(QModelIndex()))
    self.assertIsNone(other.itemFromIndex(QModelIndex()))

  def test_supported_drag_actions(self) -> None:
    """What 'supportedDragActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QTreeWidget::supportedDragActions() const
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QTreeWidget::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QTreeWidget::mimeData(const QList<QTreeWidgetItem *>
    #      &items) const
    self.assertIsNone(
        one.mimeData(
            QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()])))
    self.assertIsNone(
        other.mimeData(
            QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()])))

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QTreeWidget::supportedDropActions() const
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setColumnCount(int columns)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)

  def test_set_header_item(self) -> None:
    """What 'setHeaderItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setHeaderItem(QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.setHeaderItem(item)
    self.assertAnswer(one.columnCount(), 2)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.setHeaderItem(item2)
    self.assertAnswer(other.columnCount(), 2)

  def test_set_header_labels(self) -> None:
    """What 'setHeaderLabels' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setHeaderLabels(const QStringList &labels)
    one.setHeaderLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.columnCount(), 8)
    other.setHeaderLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.columnCount(), 8)

  def test_set_header_label(self) -> None:
    """What 'setHeaderLabel' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setHeaderLabel(const QString &label)
    one.setHeaderLabel('Hello World')
    other.setHeaderLabel('abcdefgh')

  def test_set_current_item(self) -> None:
    """What 'setCurrentItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setCurrentItem(QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.setCurrentItem(item)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.setCurrentItem(item2)
    #  void QTreeWidget::setCurrentItem(QTreeWidgetItem *item, int column)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.setCurrentItem(item3, 2)
    item4 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.setCurrentItem(item4, 3)
    #  void QTreeWidget::setCurrentItem(QTreeWidgetItem *item, int column,
    #      QItemSelectionModel::SelectionFlags command)
    item5 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.setCurrentItem(item5, 2, QItemSelectionModel.SelectionFlags.Clear)
    item6 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.setCurrentItem(
        item6, 3, QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_set_item_widget(self) -> None:
    """What 'setItemWidget' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setItemWidget(QTreeWidgetItem *item, int column,
    #      QWidget *widget)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    widget = QWidget()
    one.setItemWidget(item, 2, widget)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    widget2 = QWidget()
    other.setItemWidget(item2, 3, widget2)

  def test_set_supported_drag_actions(self) -> None:
    """What 'setSupportedDragActions' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::setSupportedDragActions(Qt::DropActions actions)
    one.setSupportedDragActions(Qt.DropActions.CopyAction)
    self.assertAnswer(one.supportedDragActions(), Qt.DropActions.CopyAction)
    other.setSupportedDragActions(Qt.DropActions.TargetMoveAction)
    self.assertAnswer(
        other.supportedDragActions(), Qt.DropActions.TargetMoveAction)

  def test_made(self) -> None:
    """What a new QTreeWidget answers."""
    #  QTreeWidget::QTreeWidget(QWidget *parent)
    parent = QWidget()
    made = QTreeWidget(parent)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QTreeWidget(parent2)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QTreeWidget()

  def test_insert_top_level_item(self) -> None:
    """What 'insertTopLevelItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::insertTopLevelItem(int index, QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.insertTopLevelItem(2, item)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.insertTopLevelItem(3, item2)

  def test_add_top_level_item(self) -> None:
    """What 'addTopLevelItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::addTopLevelItem(QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.addTopLevelItem(item)
    self.assertAnswer(one.topLevelItemCount(), 1)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.addTopLevelItem(item2)
    self.assertAnswer(other.topLevelItemCount(), 1)

  def test_take_top_level_item(self) -> None:
    """What 'takeTopLevelItem' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidget::takeTopLevelItem(int index)
    self.assertIsNone(one.takeTopLevelItem(2))
    self.assertIsNone(other.takeTopLevelItem(3))

  def test_insert_top_level_items(self) -> None:
    """What 'insertTopLevelItems' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::insertTopLevelItems(int index, const
    #      QList<QTreeWidgetItem *> &items)
    one.insertTopLevelItems(
        2, QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))
    other.insertTopLevelItems(
        3, QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))

  def test_add_top_level_items(self) -> None:
    """What 'addTopLevelItems' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::addTopLevelItems(const QList<QTreeWidgetItem *>
    #      &items)
    one.addTopLevelItems(
        QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))
    self.assertAnswer(one.topLevelItemCount(), 2)
    other.addTopLevelItems(
        QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))
    self.assertAnswer(other.topLevelItemCount(), 2)

  def test_sort_items(self) -> None:
    """What 'sortItems' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::sortItems(int column, Qt::SortOrder order)
    one.sortItems(2, Qt.SortOrder.DescendingOrder)
    self.assertAnswer(one.sortColumn(), 2)
    other.sortItems(3, Qt.SortOrder.DescendingOrder)
    self.assertAnswer(other.sortColumn(), 3)

  def test_edit_item(self) -> None:
    """What 'editItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::editItem(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.editItem(item, 2)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.editItem(item2, 3)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.editItem(item3)

  def test_open_persistent_editor(self) -> None:
    """What 'openPersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::openPersistentEditor(QTreeWidgetItem *item, int
    #      column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.openPersistentEditor(item, 2)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.openPersistentEditor(item2, 3)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.openPersistentEditor(item3)

  def test_close_persistent_editor(self) -> None:
    """What 'closePersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::closePersistentEditor(QTreeWidgetItem *item, int
    #      column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.closePersistentEditor(item, 2)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.closePersistentEditor(item2, 3)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.closePersistentEditor(item3)

  def test_remove_item_widget(self) -> None:
    """What 'removeItemWidget' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::removeItemWidget(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.removeItemWidget(item, 2)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.removeItemWidget(item2, 3)

  def test_scroll_to_item(self) -> None:
    """What 'scrollToItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::scrollToItem(const QTreeWidgetItem *item,
    #      QAbstractItemView::ScrollHint hint)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.scrollToItem(item, QAbstractItemView.ScrollHint.PositionAtTop)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.scrollToItem(item2, QAbstractItemView.ScrollHint.PositionAtCenter)
    item3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.scrollToItem(item3)

  def test_expand_item(self) -> None:
    """What 'expandItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::expandItem(const QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.expandItem(item)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.expandItem(item2)

  def test_collapse_item(self) -> None:
    """What 'collapseItem' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::collapseItem(const QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.collapseItem(item)
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.collapseItem(item2)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::clear()
    one.clear()
    other.clear()

  def test_item_pressed(self) -> None:
    """What 'itemPressed' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemPressed(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemPressed, (item, 2), (item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemPressed, (item2, 3), (item2, 3))

  def test_item_clicked(self) -> None:
    """What 'itemClicked' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemClicked(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemClicked, (item, 2), (item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemClicked, (item2, 3), (item2, 3))

  def test_item_double_clicked(self) -> None:
    """What 'itemDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemDoubleClicked(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemDoubleClicked, (item, 2), (item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemDoubleClicked, (item2, 3), (item2, 3))

  def test_item_activated(self) -> None:
    """What 'itemActivated' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemActivated(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemActivated, (item, 2), (item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemActivated, (item2, 3), (item2, 3))

  def test_item_entered(self) -> None:
    """What 'itemEntered' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemEntered(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemEntered, (item, 2), (item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemEntered, (item2, 3), (item2, 3))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemChanged(QTreeWidgetItem *item, int column)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemChanged, (item, 2), (item, 2))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemChanged, (item2, 3), (item2, 3))

  def test_item_expanded(self) -> None:
    """What 'itemExpanded' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemExpanded(QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemExpanded, (item,), (item,))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemExpanded, (item2,), (item2,))

  def test_item_collapsed(self) -> None:
    """What 'itemCollapsed' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemCollapsed(QTreeWidgetItem *item)
    item = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(one.itemCollapsed, (item,), (item,))
    item2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(other.itemCollapsed, (item2,), (item2,))

  def test_current_item_changed(self) -> None:
    """What 'currentItemChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::currentItemChanged(QTreeWidgetItem *current,
    #      QTreeWidgetItem *previous)
    current = QTreeWidgetItem(QStringList(['a', 'bc']))
    previous = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertEmits(
        one.currentItemChanged, (current, previous), (current, previous))
    current2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    previous2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertEmits(
        other.currentItemChanged,
        (current2, previous2),
        (current2, previous2))

  def test_item_selection_changed(self) -> None:
    """What 'itemSelectionChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::itemSelectionChanged()
    self.assertEmits(one.itemSelectionChanged, (), ())
    self.assertEmits(other.itemSelectionChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidget::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_drop_mime_data(self) -> None:
    """What 'dropMimeData' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidget::dropMimeData(QTreeWidgetItem *parent, int index,
    #      const QMimeData *data, Qt::DropAction action)
    parent = QTreeWidgetItem(QStringList(['a', 'bc']))
    data = QMimeData()
    self.assertAnswer(
        one.dropMimeData(parent, 2, data, Qt.DropAction.CopyAction), False)
    parent2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    data2 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(
            parent2, 3, data2, Qt.DropAction.TargetMoveAction),
        False)
    parent3 = QTreeWidgetItem(QStringList(['a', 'bc']))
    data3 = QMimeData()
    self.assertAnswer(
        one.dropMimeData(parent3, 5, data3, Qt.DropAction.LinkAction), False)
    parent4 = QTreeWidgetItem(QStringList(['x', 'gh']))
    data4 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(parent4, 7, data4, Qt.DropAction.MoveAction),
        False)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeWidget::dropEvent(QDropEvent *event)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(event)
    self.assertAnswer(
        one.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(event)
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)

class TestQTreeWidgetOfQt(TestQTreeWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
