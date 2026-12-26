"""
TestQListWidget asks each function of QListWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QItemSelectionModel, QList, QMimeData
from cutienator.QtCore import QModelIndex, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QStringList, Qt
from cutienator.QtGui import QDropEvent
from cutienator.QtWidgets import QAbstractItemView, QApplication, QListWidget
from cutienator.QtWidgets import QListWidgetItem, QWidget

from tests.charon_test import CharonTest


class TestQListWidget(CharonTest):
  """The functions of QListWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QListWidget()
    self.other = QListWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QListWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QListWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QListWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QListWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QListWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QListWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QListWidgetItem *QListWidget::item(int row) const
    self.assertIsNone(one.item(2))
    self.assertIsNone(other.item(3))

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other = self.one, self.other
    #  int QListWidget::row(const QListWidgetItem *item) const
    item = QListWidgetItem('Hello World')
    self.assertAnswer(one.row(item), -1)
    item2 = QListWidgetItem('abcdefgh')
    self.assertAnswer(other.row(item2), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QListWidget::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_current_item(self) -> None:
    """What 'currentItem' answers."""
    one, other = self.one, self.other
    #  QListWidgetItem *QListWidget::currentItem() const
    self.assertIsNone(one.currentItem())
    self.assertIsNone(other.currentItem())

  def test_current_row(self) -> None:
    """What 'currentRow' answers."""
    one, other = self.one, self.other
    #  int QListWidget::currentRow() const
    self.assertAnswer(one.currentRow(), -1)
    self.assertAnswer(other.currentRow(), -1)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QListWidgetItem *QListWidget::itemAt(const QPoint &p) const
    self.assertIsNone(one.itemAt(QPoint(3, -4)))
    self.assertIsNone(other.itemAt(QPoint(-7, 5)))
    #  QListWidgetItem *QListWidget::itemAt(int x, int y) const
    self.assertIsNone(one.itemAt(2, 3))
    self.assertIsNone(other.itemAt(3, 5))

  def test_visual_item_rect(self) -> None:
    """What 'visualItemRect' answers."""
    one, other = self.one, self.other
    #  QRect QListWidget::visualItemRect(const QListWidgetItem *item) const
    item = QListWidgetItem('Hello World')
    self.assertAnswer(one.visualItemRect(item), QRect(0, 0, 0, 0))
    item2 = QListWidgetItem('abcdefgh')
    self.assertAnswer(other.visualItemRect(item2), QRect(0, 0, 0, 0))

  def test_is_sorting_enabled(self) -> None:
    """What 'isSortingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QListWidget::isSortingEnabled() const
    self.assertAnswer(one.isSortingEnabled(), False)
    self.assertAnswer(other.isSortingEnabled(), False)

  def test_is_persistent_editor_open(self) -> None:
    """What 'isPersistentEditorOpen' answers."""
    one, other = self.one, self.other
    #  bool QListWidget::isPersistentEditorOpen(QListWidgetItem *item) const
    item = QListWidgetItem('Hello World')
    self.assertAnswer(one.isPersistentEditorOpen(item), False)
    item2 = QListWidgetItem('abcdefgh')
    self.assertAnswer(other.isPersistentEditorOpen(item2), False)
    item3 = QListWidgetItem('Hello World')
    self.assertAnswer(one.isPersistentEditorOpen(item3), False)
    item4 = QListWidgetItem('abcdefgh')
    self.assertAnswer(other.isPersistentEditorOpen(item4), False)

  def test_item_widget(self) -> None:
    """What 'itemWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QListWidget::itemWidget(QListWidgetItem *item) const
    item = QListWidgetItem('Hello World')
    self.assertIsNone(one.itemWidget(item))
    item2 = QListWidgetItem('abcdefgh')
    self.assertIsNone(other.itemWidget(item2))

  def test_selected_items(self) -> None:
    """What 'selectedItems' answers."""
    one, other = self.one, self.other
    #  QList<QListWidgetItem *> QListWidget::selectedItems() const
    self.assertEqual(len(one.selectedItems()), 0)
    self.assertEqual(len(other.selectedItems()), 0)

  def test_find_items(self) -> None:
    """What 'findItems' answers."""
    one, other = self.one, self.other
    #  QList<QListWidgetItem *> QListWidget::findItems(const QString &text,
    #      Qt::MatchFlags flags) const
    self.assertEqual(
        len(one.findItems('Hello World', Qt.MatchFlags.MatchContains)), 0)
    self.assertEqual(
        len(other.findItems('abcdefgh', Qt.MatchFlags.MatchRecursive)), 0)

  def test_items(self) -> None:
    """What 'items' answers."""
    one, other = self.one, self.other
    #  QList<QListWidgetItem *> QListWidget::items(const QMimeData *data)
    #      const
    data = QMimeData()
    self.assertEqual(len(one.items(data)), 0)
    data2 = QMimeData()
    self.assertEqual(len(other.items(data2)), 0)

  def test_index_from_item(self) -> None:
    """What 'indexFromItem' answers."""
    one, other = self.one, self.other
    #  QModelIndex QListWidget::indexFromItem(const QListWidgetItem *item)
    #      const
    item = QListWidgetItem('Hello World')
    self.assertAnswer(one.indexFromItem(item), QModelIndex())
    item2 = QListWidgetItem('abcdefgh')
    self.assertAnswer(other.indexFromItem(item2), QModelIndex())

  def test_item_from_index(self) -> None:
    """What 'itemFromIndex' answers."""
    one, other = self.one, self.other
    #  QListWidgetItem *QListWidget::itemFromIndex(const QModelIndex &index)
    #      const
    self.assertIsNone(one.itemFromIndex(QModelIndex()))
    self.assertIsNone(other.itemFromIndex(QModelIndex()))

  def test_supported_drag_actions(self) -> None:
    """What 'supportedDragActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QListWidget::supportedDragActions() const
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QListWidget::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QListWidget::mimeData(const QList<QListWidgetItem *>
    #      &items) const
    self.assertIs(
        type(
            one.mimeData(
                QList[QListWidgetItem](
                    [QListWidgetItem(), QListWidgetItem()]))),
        QMimeData)
    self.assertIs(
        type(
            other.mimeData(
                QList[QListWidgetItem](
                    [QListWidgetItem(), QListWidgetItem()]))),
        QMimeData)

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QListWidget::supportedDropActions() const
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_set_selection_model(self) -> None:
    """What 'setSelectionModel' answers."""
    one, other = self.one, self.other
    #  void QListWidget::setSelectionModel(QItemSelectionModel
    #      *selectionModel)
    selectionModel = QItemSelectionModel()
    one.setSelectionModel(selectionModel)
    selectionModel2 = QItemSelectionModel()
    other.setSelectionModel(selectionModel2)

  def test_set_current_item(self) -> None:
    """What 'setCurrentItem' answers."""
    one, other = self.one, self.other
    #  void QListWidget::setCurrentItem(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.setCurrentItem(item)
    item2 = QListWidgetItem('abcdefgh')
    other.setCurrentItem(item2)
    #  void QListWidget::setCurrentItem(QListWidgetItem *item,
    #      QItemSelectionModel::SelectionFlags command)
    item3 = QListWidgetItem('Hello World')
    one.setCurrentItem(item3, QItemSelectionModel.SelectionFlags.Clear)
    item4 = QListWidgetItem('abcdefgh')
    other.setCurrentItem(
        item4, QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_set_current_row(self) -> None:
    """What 'setCurrentRow' answers."""
    one, other = self.one, self.other
    #  void QListWidget::setCurrentRow(int row)
    one.setCurrentRow(2)
    other.setCurrentRow(3)
    #  void QListWidget::setCurrentRow(int row,
    #      QItemSelectionModel::SelectionFlags command)
    one.setCurrentRow(2, QItemSelectionModel.SelectionFlags.Clear)
    other.setCurrentRow(3, QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_set_sorting_enabled(self) -> None:
    """What 'setSortingEnabled' answers."""
    one, other = self.one, self.other
    #  void QListWidget::setSortingEnabled(bool enable)
    one.setSortingEnabled(True)
    self.assertAnswer(one.isSortingEnabled(), True)
    other.setSortingEnabled(False)

  def test_set_item_widget(self) -> None:
    """What 'setItemWidget' answers."""
    one, other = self.one, self.other
    #  void QListWidget::setItemWidget(QListWidgetItem *item, QWidget
    #      *widget)
    item = QListWidgetItem('Hello World')
    widget = QWidget()
    one.setItemWidget(item, widget)
    item2 = QListWidgetItem('abcdefgh')
    widget2 = QWidget()
    other.setItemWidget(item2, widget2)

  def test_set_supported_drag_actions(self) -> None:
    """What 'setSupportedDragActions' answers."""
    one, other = self.one, self.other
    #  void QListWidget::setSupportedDragActions(Qt::DropActions actions)
    one.setSupportedDragActions(Qt.DropActions.CopyAction)
    self.assertAnswer(one.supportedDragActions(), Qt.DropActions.CopyAction)
    other.setSupportedDragActions(Qt.DropActions.TargetMoveAction)
    self.assertAnswer(
        other.supportedDragActions(), Qt.DropActions.TargetMoveAction)

  def test_made(self) -> None:
    """What a new QListWidget answers."""
    #  QListWidget::QListWidget(QWidget *parent)
    parent = QWidget()
    made = QListWidget(parent)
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
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QListWidget(parent2)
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
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QListWidget()

  def test_insert_item(self) -> None:
    """What 'insertItem' answers."""
    one, other = self.one, self.other
    #  void QListWidget::insertItem(int row, QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.insertItem(2, item)
    self.assertAnswer(one.count(), 1)
    item2 = QListWidgetItem('abcdefgh')
    other.insertItem(3, item2)
    self.assertAnswer(other.count(), 1)
    #  void QListWidget::insertItem(int row, const QString &label)
    one.insertItem(2, 'Hello World')
    self.assertAnswer(one.count(), 2)
    other.insertItem(3, 'abcdefgh')
    self.assertAnswer(other.count(), 2)

  def test_insert_items(self) -> None:
    """What 'insertItems' answers."""
    one, other = self.one, self.other
    #  void QListWidget::insertItems(int row, const QStringList &labels)
    one.insertItems(
        2, QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.count(), 8)
    other.insertItems(
        3, QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.count(), 8)

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QListWidget::addItem(const QString &label)
    one.addItem('Hello World')
    self.assertAnswer(one.count(), 1)
    other.addItem('abcdefgh')
    self.assertAnswer(other.count(), 1)
    #  void QListWidget::addItem(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.addItem(item)
    self.assertAnswer(one.count(), 2)
    item2 = QListWidgetItem('abcdefgh')
    other.addItem(item2)
    self.assertAnswer(other.count(), 2)

  def test_add_items(self) -> None:
    """What 'addItems' answers."""
    one, other = self.one, self.other
    #  void QListWidget::addItems(const QStringList &labels)
    one.addItems(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.count(), 8)
    other.addItems(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.count(), 8)

  def test_take_item(self) -> None:
    """What 'takeItem' answers."""
    one, other = self.one, self.other
    #  QListWidgetItem *QListWidget::takeItem(int row)
    self.assertIsNone(one.takeItem(2))
    self.assertIsNone(other.takeItem(3))

  def test_sort_items(self) -> None:
    """What 'sortItems' answers."""
    one, other = self.one, self.other
    #  void QListWidget::sortItems(Qt::SortOrder order)
    one.sortItems(Qt.SortOrder.DescendingOrder)
    other.sortItems(Qt.SortOrder.DescendingOrder)
    one.sortItems()

  def test_edit_item(self) -> None:
    """What 'editItem' answers."""
    one, other = self.one, self.other
    #  void QListWidget::editItem(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.editItem(item)
    item2 = QListWidgetItem('abcdefgh')
    other.editItem(item2)

  def test_open_persistent_editor(self) -> None:
    """What 'openPersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QListWidget::openPersistentEditor(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.openPersistentEditor(item)
    item2 = QListWidgetItem('abcdefgh')
    other.openPersistentEditor(item2)

  def test_close_persistent_editor(self) -> None:
    """What 'closePersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QListWidget::closePersistentEditor(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.closePersistentEditor(item)
    item2 = QListWidgetItem('abcdefgh')
    other.closePersistentEditor(item2)

  def test_remove_item_widget(self) -> None:
    """What 'removeItemWidget' answers."""
    one, other = self.one, self.other
    #  void QListWidget::removeItemWidget(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    one.removeItemWidget(item)
    item2 = QListWidgetItem('abcdefgh')
    other.removeItemWidget(item2)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QListWidget::dropEvent(QDropEvent *event)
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

  def test_scroll_to_item(self) -> None:
    """What 'scrollToItem' answers."""
    one, other = self.one, self.other
    #  void QListWidget::scrollToItem(const QListWidgetItem *item,
    #      QAbstractItemView::ScrollHint hint)
    item = QListWidgetItem('Hello World')
    one.scrollToItem(item, QAbstractItemView.ScrollHint.PositionAtTop)
    item2 = QListWidgetItem('abcdefgh')
    other.scrollToItem(item2, QAbstractItemView.ScrollHint.PositionAtCenter)
    item3 = QListWidgetItem('Hello World')
    one.scrollToItem(item3)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QListWidget::clear()
    one.clear()
    other.clear()

  def test_item_pressed(self) -> None:
    """What 'itemPressed' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemPressed(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    self.assertEmits(one.itemPressed, (item,), (item,))
    item2 = QListWidgetItem('abcdefgh')
    self.assertEmits(other.itemPressed, (item2,), (item2,))

  def test_item_clicked(self) -> None:
    """What 'itemClicked' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemClicked(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    self.assertEmits(one.itemClicked, (item,), (item,))
    item2 = QListWidgetItem('abcdefgh')
    self.assertEmits(other.itemClicked, (item2,), (item2,))

  def test_item_double_clicked(self) -> None:
    """What 'itemDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemDoubleClicked(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    self.assertEmits(one.itemDoubleClicked, (item,), (item,))
    item2 = QListWidgetItem('abcdefgh')
    self.assertEmits(other.itemDoubleClicked, (item2,), (item2,))

  def test_item_activated(self) -> None:
    """What 'itemActivated' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemActivated(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    self.assertEmits(one.itemActivated, (item,), (item,))
    item2 = QListWidgetItem('abcdefgh')
    self.assertEmits(other.itemActivated, (item2,), (item2,))

  def test_item_entered(self) -> None:
    """What 'itemEntered' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemEntered(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    self.assertEmits(one.itemEntered, (item,), (item,))
    item2 = QListWidgetItem('abcdefgh')
    self.assertEmits(other.itemEntered, (item2,), (item2,))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemChanged(QListWidgetItem *item)
    item = QListWidgetItem('Hello World')
    self.assertEmits(one.itemChanged, (item,), (item,))
    item2 = QListWidgetItem('abcdefgh')
    self.assertEmits(other.itemChanged, (item2,), (item2,))

  def test_current_item_changed(self) -> None:
    """What 'currentItemChanged' answers."""
    one, other = self.one, self.other
    #  void QListWidget::currentItemChanged(QListWidgetItem *current,
    #      QListWidgetItem *previous)
    current = QListWidgetItem('Hello World')
    previous = QListWidgetItem('Hello World')
    self.assertEmits(
        one.currentItemChanged, (current, previous), (current, previous))
    current2 = QListWidgetItem('abcdefgh')
    previous2 = QListWidgetItem('abcdefgh')
    self.assertEmits(
        other.currentItemChanged,
        (current2, previous2),
        (current2, previous2))

  def test_current_text_changed(self) -> None:
    """What 'currentTextChanged' answers."""
    one, other = self.one, self.other
    #  void QListWidget::currentTextChanged(const QString &currentText)
    self.assertEmits(
        one.currentTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.currentTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_current_row_changed(self) -> None:
    """What 'currentRowChanged' answers."""
    one, other = self.one, self.other
    #  void QListWidget::currentRowChanged(int currentRow)
    self.assertEmits(one.currentRowChanged, (2,), (2,))
    self.assertEmits(other.currentRowChanged, (3,), (3,))

  def test_item_selection_changed(self) -> None:
    """What 'itemSelectionChanged' answers."""
    one, other = self.one, self.other
    #  void QListWidget::itemSelectionChanged()
    self.assertEmits(one.itemSelectionChanged, (), ())
    self.assertEmits(other.itemSelectionChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QListWidget::event(QEvent *e)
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
    #  bool QListWidget::dropMimeData(int index, const QMimeData *data,
    #      Qt::DropAction action)
    data = QMimeData()
    self.assertAnswer(
        one.dropMimeData(2, data, Qt.DropAction.CopyAction), False)
    data2 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(3, data2, Qt.DropAction.TargetMoveAction), False)
    data3 = QMimeData()
    self.assertAnswer(
        one.dropMimeData(5, data3, Qt.DropAction.LinkAction), False)
    data4 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(7, data4, Qt.DropAction.MoveAction), False)

class TestQListWidgetOfQt(TestQListWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
