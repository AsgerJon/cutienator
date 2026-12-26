"""
TestQAbstractItemView asks each function of QAbstractItemView what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QItemSelection, QItemSelectionModel
from cutienator.QtCore import QList, QMimeData, QModelIndex, QObject, QPoint
from cutienator.QtCore import QPointF, QRect, QSize, QStringList
from cutienator.QtCore import QStringListModel, QTimerEvent, QVariant, Qt
from cutienator.QtGui import QDragEnterEvent, QDragLeaveEvent, QDragMoveEvent
from cutienator.QtGui import QDropEvent, QFocusEvent, QInputMethodEvent
from cutienator.QtGui import QKeyEvent, QMouseEvent, QRegion, QResizeEvent
from cutienator.QtWidgets import QAbstractItemDelegate, QAbstractItemView
from cutienator.QtWidgets import QApplication, QListView
from cutienator.QtWidgets import QStyleOptionViewItem, QStyledItemDelegate
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQAbstractItemView(CharonTest):
  """The functions of QAbstractItemView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QListView()
    self.other = QListView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractItemView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractItemView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractItemView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractItemView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractItemView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractItemView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QAbstractItemView::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_selection_model(self) -> None:
    """What 'selectionModel' answers."""
    one, other = self.one, self.other
    #  QItemSelectionModel *QAbstractItemView::selectionModel() const
    self.assertIsNone(one.selectionModel())
    self.assertIsNone(other.selectionModel())

  def test_item_delegate(self) -> None:
    """What 'itemDelegate' answers."""
    one, other = self.one, self.other
    #  QAbstractItemDelegate *QAbstractItemView::itemDelegate() const
    self.assertIs(type(one.itemDelegate()), QStyledItemDelegate)
    self.assertIs(type(other.itemDelegate()), QStyledItemDelegate)
    #  QAbstractItemDelegate *QAbstractItemView::itemDelegate(const
    #      QModelIndex &index) const
    self.assertIs(type(one.itemDelegate(QModelIndex())), QStyledItemDelegate)
    self.assertIs(
        type(other.itemDelegate(QModelIndex())), QStyledItemDelegate)

  def test_selection_mode(self) -> None:
    """What 'selectionMode' answers."""
    one, other = self.one, self.other
    #  QAbstractItemView::SelectionMode QAbstractItemView::selectionMode()
    #      const
    self.assertAnswer(
        one.selectionMode(), QAbstractItemView.SelectionMode.SingleSelection)
    self.assertAnswer(
        other.selectionMode(),
        QAbstractItemView.SelectionMode.SingleSelection)

  def test_selection_behavior(self) -> None:
    """What 'selectionBehavior' answers."""
    one, other = self.one, self.other
    #  QAbstractItemView::SelectionBehavior
    #      QAbstractItemView::selectionBehavior() const
    self.assertAnswer(
        one.selectionBehavior(),
        QAbstractItemView.SelectionBehavior.SelectItems)
    self.assertAnswer(
        other.selectionBehavior(),
        QAbstractItemView.SelectionBehavior.SelectItems)

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemView::currentIndex() const
    self.assertAnswer(one.currentIndex(), QModelIndex())
    self.assertAnswer(other.currentIndex(), QModelIndex())

  def test_root_index(self) -> None:
    """What 'rootIndex' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemView::rootIndex() const
    self.assertAnswer(one.rootIndex(), QModelIndex())
    self.assertAnswer(other.rootIndex(), QModelIndex())

  def test_edit_triggers(self) -> None:
    """What 'editTriggers' answers."""
    one, other = self.one, self.other
    #  EditTriggers QAbstractItemView::editTriggers() const
    self.assertAnswer(
        one.editTriggers(),
        QAbstractItemView.EditTriggers.DoubleClicked |
        QAbstractItemView.EditTriggers.EditKeyPressed)
    self.assertAnswer(
        other.editTriggers(),
        QAbstractItemView.EditTriggers.DoubleClicked |
        QAbstractItemView.EditTriggers.EditKeyPressed)

  def test_vertical_scroll_mode(self) -> None:
    """What 'verticalScrollMode' answers."""
    one, other = self.one, self.other
    #  ScrollMode QAbstractItemView::verticalScrollMode() const
    self.assertAnswer(
        one.verticalScrollMode(), QAbstractItemView.ScrollMode.ScrollPerItem)
    self.assertAnswer(
        other.verticalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerItem)

  def test_horizontal_scroll_mode(self) -> None:
    """What 'horizontalScrollMode' answers."""
    one, other = self.one, self.other
    #  ScrollMode QAbstractItemView::horizontalScrollMode() const
    self.assertAnswer(
        one.horizontalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerItem)
    self.assertAnswer(
        other.horizontalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerItem)

  def test_has_auto_scroll(self) -> None:
    """What 'hasAutoScroll' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::hasAutoScroll() const
    self.assertAnswer(one.hasAutoScroll(), True)
    self.assertAnswer(other.hasAutoScroll(), True)

  def test_auto_scroll_margin(self) -> None:
    """What 'autoScrollMargin' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemView::autoScrollMargin() const
    self.assertAnswer(one.autoScrollMargin(), 16)
    self.assertAnswer(other.autoScrollMargin(), 16)

  def test_tab_key_navigation(self) -> None:
    """What 'tabKeyNavigation' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::tabKeyNavigation() const
    self.assertAnswer(one.tabKeyNavigation(), False)
    self.assertAnswer(other.tabKeyNavigation(), False)

  def test_show_drop_indicator(self) -> None:
    """What 'showDropIndicator' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::showDropIndicator() const
    self.assertAnswer(one.showDropIndicator(), True)
    self.assertAnswer(other.showDropIndicator(), True)

  def test_drag_enabled(self) -> None:
    """What 'dragEnabled' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::dragEnabled() const
    self.assertAnswer(one.dragEnabled(), False)
    self.assertAnswer(other.dragEnabled(), False)

  def test_drag_drop_overwrite_mode(self) -> None:
    """What 'dragDropOverwriteMode' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::dragDropOverwriteMode() const
    self.assertAnswer(one.dragDropOverwriteMode(), False)
    self.assertAnswer(other.dragDropOverwriteMode(), False)

  def test_drag_drop_mode(self) -> None:
    """What 'dragDropMode' answers."""
    one, other = self.one, self.other
    #  DragDropMode QAbstractItemView::dragDropMode() const
    self.assertAnswer(
        one.dragDropMode(), QAbstractItemView.DragDropMode.NoDragDrop)
    self.assertAnswer(
        other.dragDropMode(), QAbstractItemView.DragDropMode.NoDragDrop)

  def test_default_drop_action(self) -> None:
    """What 'defaultDropAction' answers."""
    one, other = self.one, self.other
    #  Qt::DropAction QAbstractItemView::defaultDropAction() const
    self.assertAnswer(one.defaultDropAction(), Qt.DropAction.CopyAction)
    self.assertAnswer(other.defaultDropAction(), Qt.DropAction.CopyAction)

  def test_alternating_row_colors(self) -> None:
    """What 'alternatingRowColors' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::alternatingRowColors() const
    self.assertAnswer(one.alternatingRowColors(), False)
    self.assertAnswer(other.alternatingRowColors(), False)

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractItemView::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(-1, -1))
    self.assertAnswer(other.iconSize(), QSize(-1, -1))

  def test_text_elide_mode(self) -> None:
    """What 'textElideMode' answers."""
    one, other = self.one, self.other
    #  Qt::TextElideMode QAbstractItemView::textElideMode() const
    self.assertAnswer(one.textElideMode(), Qt.TextElideMode.ElideRight)
    self.assertAnswer(other.textElideMode(), Qt.TextElideMode.ElideRight)

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    one, other = self.one, self.other
    #  QRect QAbstractItemView::visualRect(const QModelIndex &index) const
    self.assertAnswer(one.visualRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.visualRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_index_at(self) -> None:
    """What 'indexAt' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemView::indexAt(const QPoint &point) const
    self.assertAnswer(one.indexAt(QPoint(3, -4)), QModelIndex())
    self.assertAnswer(other.indexAt(QPoint(-7, 5)), QModelIndex())

  def test_size_hint_for_index(self) -> None:
    """What 'sizeHintForIndex' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractItemView::sizeHintForIndex(const QModelIndex &index)
    #      const
    self.assertAnswer(one.sizeHintForIndex(QModelIndex()), QSize(-1, -1))
    self.assertAnswer(other.sizeHintForIndex(QModelIndex()), QSize(-1, -1))

  def test_size_hint_for_row(self) -> None:
    """What 'sizeHintForRow' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemView::sizeHintForRow(int row) const
    self.assertAnswer(one.sizeHintForRow(2), -1)
    self.assertAnswer(other.sizeHintForRow(3), -1)

  def test_size_hint_for_column(self) -> None:
    """What 'sizeHintForColumn' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemView::sizeHintForColumn(int column) const
    self.assertAnswer(one.sizeHintForColumn(2), -1)
    self.assertAnswer(other.sizeHintForColumn(3), -1)

  def test_update_threshold(self) -> None:
    """What 'updateThreshold' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemView::updateThreshold() const
    self.assertAnswer(one.updateThreshold(), 200)
    self.assertAnswer(other.updateThreshold(), 200)

  def test_keyboard_search_flags(self) -> None:
    """What 'keyboardSearchFlags' answers."""
    one, other = self.one, self.other
    #  Qt::MatchFlags QAbstractItemView::keyboardSearchFlags() const
    self.assertAnswer(
        one.keyboardSearchFlags(),
        Qt.MatchFlags.MatchStartsWith | Qt.MatchFlags.MatchWrap)
    self.assertAnswer(
        other.keyboardSearchFlags(),
        Qt.MatchFlags.MatchStartsWith | Qt.MatchFlags.MatchWrap)

  def test_is_persistent_editor_open(self) -> None:
    """What 'isPersistentEditorOpen' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::isPersistentEditorOpen(const QModelIndex
    #      &index) const
    self.assertAnswer(one.isPersistentEditorOpen(QModelIndex()), False)
    self.assertAnswer(other.isPersistentEditorOpen(QModelIndex()), False)
    self.assertAnswer(one.isPersistentEditorOpen(QModelIndex()), False)
    self.assertAnswer(other.isPersistentEditorOpen(QModelIndex()), False)

  def test_index_widget(self) -> None:
    """What 'indexWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QAbstractItemView::indexWidget(const QModelIndex &index)
    #      const
    self.assertIsNone(one.indexWidget(QModelIndex()))
    self.assertIsNone(other.indexWidget(QModelIndex()))

  def test_item_delegate_for_row(self) -> None:
    """What 'itemDelegateForRow' answers."""
    one, other = self.one, self.other
    #  QAbstractItemDelegate *QAbstractItemView::itemDelegateForRow(int row)
    #      const
    self.assertIsNone(one.itemDelegateForRow(2))
    self.assertIsNone(other.itemDelegateForRow(3))

  def test_item_delegate_for_column(self) -> None:
    """What 'itemDelegateForColumn' answers."""
    one, other = self.one, self.other
    #  QAbstractItemDelegate *QAbstractItemView::itemDelegateForColumn(int
    #      column) const
    self.assertIsNone(one.itemDelegateForColumn(2))
    self.assertIsNone(other.itemDelegateForColumn(3))

  def test_item_delegate_for_index(self) -> None:
    """What 'itemDelegateForIndex' answers."""
    one, other = self.one, self.other
    #  QAbstractItemDelegate *QAbstractItemView::itemDelegateForIndex(const
    #      QModelIndex &index) const
    self.assertIs(
        type(one.itemDelegateForIndex(QModelIndex())), QStyledItemDelegate)
    self.assertIs(
        type(other.itemDelegateForIndex(QModelIndex())), QStyledItemDelegate)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QAbstractItemView::inputMethodQuery(Qt::InputMethodQuery
    #      query) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_horizontal_offset(self) -> None:
    """What 'horizontalOffset' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemView::horizontalOffset() const
    self.assertAnswer(one.horizontalOffset(), 0)
    self.assertAnswer(other.horizontalOffset(), 0)

  def test_vertical_offset(self) -> None:
    """What 'verticalOffset' answers."""
    one, other = self.one, self.other
    #  int QAbstractItemView::verticalOffset() const
    self.assertAnswer(one.verticalOffset(), 0)
    self.assertAnswer(other.verticalOffset(), 0)

  def test_is_index_hidden(self) -> None:
    """What 'isIndexHidden' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::isIndexHidden(const QModelIndex &index) const
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)

  def test_visual_region_for_selection(self) -> None:
    """What 'visualRegionForSelection' answers."""
    one, other = self.one, self.other
    #  QRegion QAbstractItemView::visualRegionForSelection(const
    #      QItemSelection &selection) const
    self.assertAnswer(
        one.visualRegionForSelection(
            QItemSelection(QModelIndex(), QModelIndex())),
        QRegion())
    self.assertAnswer(
        other.visualRegionForSelection(
            QItemSelection(QModelIndex(), QModelIndex())),
        QRegion())

  def test_selected_indexes(self) -> None:
    """What 'selectedIndexes' answers."""
    one, other = self.one, self.other
    #  QModelIndexList QAbstractItemView::selectedIndexes() const
    self.assertAnswer(one.selectedIndexes(), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedIndexes(), QList[QModelIndex]([]))

  def test_selection_command(self) -> None:
    """What 'selectionCommand' answers."""
    one, other = self.one, self.other
    #  QItemSelectionModel::SelectionFlags
    #      QAbstractItemView::selectionCommand(const QModelIndex &index,
    #      const QEvent *event) const
    self.assertAnswer(
        one.selectionCommand(
            QModelIndex(), QEvent(QEvent.Type.EnabledChange)),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)
    self.assertAnswer(
        other.selectionCommand(QModelIndex(), QEvent(QEvent.Type.Leave)),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)
    self.assertAnswer(
        one.selectionCommand(QModelIndex()),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QAbstractItemView::state() const
    self.assertAnswer(one.state(), QAbstractItemView.State.NoState)
    self.assertAnswer(other.state(), QAbstractItemView.State.NoState)

  def test_dirty_region_offset(self) -> None:
    """What 'dirtyRegionOffset' answers."""
    one, other = self.one, self.other
    #  QPoint QAbstractItemView::dirtyRegionOffset() const
    self.assertAnswer(one.dirtyRegionOffset(), QPoint(0, 0))
    self.assertAnswer(other.dirtyRegionOffset(), QPoint(0, 0))

  def test_drop_indicator_position(self) -> None:
    """What 'dropIndicatorPosition' answers."""
    one, other = self.one, self.other
    #  DropIndicatorPosition QAbstractItemView::dropIndicatorPosition() const
    self.assertAnswer(
        one.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnItem)
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnItem)

  def test_viewport_size_hint(self) -> None:
    """What 'viewportSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractItemView::viewportSizeHint() const
    self.assertAnswer(one.viewportSizeHint(), QSize(72, 48))
    self.assertAnswer(other.viewportSizeHint(), QSize(72, 48))

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    self.assertEqual(len(one.children()), 5)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)
    self.assertEqual(len(other.children()), 5)

  def test_set_selection_model(self) -> None:
    """What 'setSelectionModel' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setSelectionModel(QItemSelectionModel
    #      *selectionModel)
    selectionModel = QItemSelectionModel()
    one.setSelectionModel(selectionModel)
    selectionModel2 = QItemSelectionModel()
    other.setSelectionModel(selectionModel2)

  def test_set_item_delegate(self) -> None:
    """What 'setItemDelegate' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setItemDelegate(QAbstractItemDelegate
    #      *delegate)
    delegate = QStyledItemDelegate()
    one.setItemDelegate(delegate)
    delegate2 = QStyledItemDelegate()
    other.setItemDelegate(delegate2)

  def test_set_selection_mode(self) -> None:
    """What 'setSelectionMode' answers."""
    one, other = self.one, self.other
    #  void
    #      QAbstractItemView::setSelectionMode(QAbstractItemView::SelectionMo
    #      de mode)
    one.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    other.setSelectionMode(
        QAbstractItemView.SelectionMode.ContiguousSelection)
    self.assertAnswer(
        other.selectionMode(),
        QAbstractItemView.SelectionMode.ContiguousSelection)

  def test_set_selection_behavior(self) -> None:
    """What 'setSelectionBehavior' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setSelectionBehavior(QAbstractItemView::Select
    #      ionBehavior behavior)
    one.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    self.assertAnswer(
        one.selectionBehavior(),
        QAbstractItemView.SelectionBehavior.SelectRows)
    other.setSelectionBehavior(
        QAbstractItemView.SelectionBehavior.SelectColumns)
    self.assertAnswer(
        other.selectionBehavior(),
        QAbstractItemView.SelectionBehavior.SelectColumns)

  def test_set_edit_triggers(self) -> None:
    """What 'setEditTriggers' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setEditTriggers(EditTriggers triggers)
    one.setEditTriggers(QAbstractItemView.EditTriggers.CurrentChanged)
    self.assertAnswer(
        one.editTriggers(), QAbstractItemView.EditTriggers.CurrentChanged)
    other.setEditTriggers(QAbstractItemView.EditTriggers.AllEditTriggers)
    self.assertAnswer(
        other.editTriggers(), QAbstractItemView.EditTriggers.AllEditTriggers)

  def test_set_vertical_scroll_mode(self) -> None:
    """What 'setVerticalScrollMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setVerticalScrollMode(ScrollMode mode)
    one.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
    self.assertAnswer(
        one.verticalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerPixel)
    other.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
    self.assertAnswer(
        other.verticalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerPixel)

  def test_set_horizontal_scroll_mode(self) -> None:
    """What 'setHorizontalScrollMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setHorizontalScrollMode(ScrollMode mode)
    one.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
    self.assertAnswer(
        one.horizontalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerPixel)
    other.setHorizontalScrollMode(
        QAbstractItemView.ScrollMode.ScrollPerPixel)
    self.assertAnswer(
        other.horizontalScrollMode(),
        QAbstractItemView.ScrollMode.ScrollPerPixel)

  def test_set_auto_scroll(self) -> None:
    """What 'setAutoScroll' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setAutoScroll(bool enable)
    one.setAutoScroll(True)
    other.setAutoScroll(False)
    self.assertAnswer(other.hasAutoScroll(), False)

  def test_set_auto_scroll_margin(self) -> None:
    """What 'setAutoScrollMargin' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setAutoScrollMargin(int margin)
    one.setAutoScrollMargin(2)
    self.assertAnswer(one.autoScrollMargin(), 2)
    other.setAutoScrollMargin(3)
    self.assertAnswer(other.autoScrollMargin(), 3)

  def test_set_tab_key_navigation(self) -> None:
    """What 'setTabKeyNavigation' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setTabKeyNavigation(bool enable)
    one.setTabKeyNavigation(True)
    self.assertAnswer(one.tabKeyNavigation(), True)
    other.setTabKeyNavigation(False)

  def test_set_drop_indicator_shown(self) -> None:
    """What 'setDropIndicatorShown' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setDropIndicatorShown(bool enable)
    one.setDropIndicatorShown(True)
    other.setDropIndicatorShown(False)
    self.assertAnswer(other.showDropIndicator(), False)

  def test_set_drag_enabled(self) -> None:
    """What 'setDragEnabled' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setDragEnabled(bool enable)
    one.setDragEnabled(True)
    self.assertAnswer(one.dragEnabled(), True)
    self.assertAnswer(
        one.dragDropMode(), QAbstractItemView.DragDropMode.DragOnly)
    other.setDragEnabled(False)

  def test_set_drag_drop_overwrite_mode(self) -> None:
    """What 'setDragDropOverwriteMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setDragDropOverwriteMode(bool overwrite)
    one.setDragDropOverwriteMode(True)
    self.assertAnswer(one.dragDropOverwriteMode(), True)
    other.setDragDropOverwriteMode(False)

  def test_set_drag_drop_mode(self) -> None:
    """What 'setDragDropMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setDragDropMode(DragDropMode behavior)
    one.setDragDropMode(QAbstractItemView.DragDropMode.DragOnly)
    self.assertAnswer(one.dragEnabled(), True)
    self.assertAnswer(
        one.dragDropMode(), QAbstractItemView.DragDropMode.DragOnly)
    other.setDragDropMode(QAbstractItemView.DragDropMode.InternalMove)
    self.assertAnswer(other.dragEnabled(), True)
    self.assertAnswer(
        other.dragDropMode(), QAbstractItemView.DragDropMode.InternalMove)
    self.assertAnswer(other.acceptDrops(), True)

  def test_set_default_drop_action(self) -> None:
    """What 'setDefaultDropAction' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setDefaultDropAction(Qt::DropAction
    #      dropAction)
    one.setDefaultDropAction(Qt.DropAction.CopyAction)
    other.setDefaultDropAction(Qt.DropAction.TargetMoveAction)
    self.assertAnswer(
        other.defaultDropAction(), Qt.DropAction.TargetMoveAction)

  def test_set_alternating_row_colors(self) -> None:
    """What 'setAlternatingRowColors' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setAlternatingRowColors(bool enable)
    one.setAlternatingRowColors(True)
    self.assertAnswer(one.alternatingRowColors(), True)
    other.setAlternatingRowColors(False)

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setIconSize(const QSize &size)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))

  def test_set_text_elide_mode(self) -> None:
    """What 'setTextElideMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setTextElideMode(Qt::TextElideMode mode)
    one.setTextElideMode(Qt.TextElideMode.ElideRight)
    other.setTextElideMode(Qt.TextElideMode.ElideNone)
    self.assertAnswer(other.textElideMode(), Qt.TextElideMode.ElideNone)

  def test_set_update_threshold(self) -> None:
    """What 'setUpdateThreshold' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setUpdateThreshold(int threshold)
    one.setUpdateThreshold(2)
    self.assertAnswer(one.updateThreshold(), 2)
    other.setUpdateThreshold(3)
    self.assertAnswer(other.updateThreshold(), 3)

  def test_set_keyboard_search_flags(self) -> None:
    """What 'setKeyboardSearchFlags' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setKeyboardSearchFlags(Qt::MatchFlags
    #      searchFlags)
    one.setKeyboardSearchFlags(Qt.MatchFlags.MatchContains)
    self.assertAnswer(one.keyboardSearchFlags(), Qt.MatchFlags.MatchContains)
    other.setKeyboardSearchFlags(Qt.MatchFlags.MatchRecursive)
    self.assertAnswer(
        other.keyboardSearchFlags(), Qt.MatchFlags.MatchRecursive)

  def test_set_index_widget(self) -> None:
    """What 'setIndexWidget' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setIndexWidget(const QModelIndex &index,
    #      QWidget *widget)
    widget = QWidget()
    one.setIndexWidget(QModelIndex(), widget)
    widget2 = QWidget()
    other.setIndexWidget(QModelIndex(), widget2)

  def test_set_item_delegate_for_row(self) -> None:
    """What 'setItemDelegateForRow' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setItemDelegateForRow(int row,
    #      QAbstractItemDelegate *delegate)
    delegate = QStyledItemDelegate()
    one.setItemDelegateForRow(2, delegate)
    delegate2 = QStyledItemDelegate()
    other.setItemDelegateForRow(3, delegate2)

  def test_set_item_delegate_for_column(self) -> None:
    """What 'setItemDelegateForColumn' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setItemDelegateForColumn(int column,
    #      QAbstractItemDelegate *delegate)
    delegate = QStyledItemDelegate()
    one.setItemDelegateForColumn(2, delegate)
    delegate2 = QStyledItemDelegate()
    other.setItemDelegateForColumn(3, delegate2)

  def test_set_root_index(self) -> None:
    """What 'setRootIndex' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setRootIndex(const QModelIndex &index)
    one.setRootIndex(QModelIndex())
    other.setRootIndex(QModelIndex())

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setCurrentIndex(const QModelIndex &index)
    one.setCurrentIndex(QModelIndex())
    other.setCurrentIndex(QModelIndex())

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags command)
    one.setSelection(
        QRect(2, 3, 40, 30), QItemSelectionModel.SelectionFlags.Clear)
    other.setSelection(
        QRect(-5, 10, 25, 15),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_set_state(self) -> None:
    """What 'setState' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setState(State state)
    one.setState(QAbstractItemView.State.DraggingState)
    self.assertAnswer(one.state(), QAbstractItemView.State.DraggingState)
    other.setState(QAbstractItemView.State.AnimatingState)
    self.assertAnswer(other.state(), QAbstractItemView.State.AnimatingState)

  def test_set_dirty_region(self) -> None:
    """What 'setDirtyRegion' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::setDirtyRegion(const QRegion &region)
    one.setDirtyRegion(QRegion(QRect(2, 3, 40, 30)))
    other.setDirtyRegion(QRegion(QRect(-5, 10, 25, 15)))

  def test_reset_vertical_scroll_mode(self) -> None:
    """What 'resetVerticalScrollMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::resetVerticalScrollMode()
    one.resetVerticalScrollMode()
    other.resetVerticalScrollMode()

  def test_reset_horizontal_scroll_mode(self) -> None:
    """What 'resetHorizontalScrollMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::resetHorizontalScrollMode()
    one.resetHorizontalScrollMode()
    other.resetHorizontalScrollMode()

  def test_keyboard_search(self) -> None:
    """What 'keyboardSearch' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::keyboardSearch(const QString &search)
    one.keyboardSearch('Hello World')
    other.keyboardSearch('abcdefgh')

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::scrollTo(const QModelIndex &index, ScrollHint
    #      hint)
    one.scrollTo(QModelIndex(), QAbstractItemView.ScrollHint.PositionAtTop)
    other.scrollTo(
        QModelIndex(), QAbstractItemView.ScrollHint.PositionAtCenter)

  def test_open_persistent_editor(self) -> None:
    """What 'openPersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::openPersistentEditor(const QModelIndex &index)
    one.openPersistentEditor(QModelIndex())
    other.openPersistentEditor(QModelIndex())

  def test_close_persistent_editor(self) -> None:
    """What 'closePersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::closePersistentEditor(const QModelIndex
    #      &index)
    one.closePersistentEditor(QModelIndex())
    other.closePersistentEditor(QModelIndex())

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::reset()
    one.reset()
    other.reset()

  def test_do_items_layout(self) -> None:
    """What 'doItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::doItemsLayout()
    one.doItemsLayout()
    other.doItemsLayout()

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::selectAll()
    one.selectAll()
    other.selectAll()

  def test_edit(self) -> None:
    """What 'edit' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::edit(const QModelIndex &index)
    one.edit(QModelIndex())
    other.edit(QModelIndex())
    #  bool QAbstractItemView::edit(const QModelIndex &index, EditTrigger
    #      trigger, QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(
        one.edit(
            QModelIndex(),
            QAbstractItemView.EditTrigger.CurrentChanged,
            event),
        False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(
        other.edit(
            QModelIndex(),
            QAbstractItemView.EditTrigger.AllEditTriggers,
            event),
        False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(
        one.edit(
            QModelIndex(),
            QAbstractItemView.EditTrigger.EditKeyPressed,
            event),
        False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(
        other.edit(
            QModelIndex(),
            QAbstractItemView.EditTrigger.SelectedClicked,
            event),
        False)

  def test_clear_selection(self) -> None:
    """What 'clearSelection' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::clearSelection()
    one.clearSelection()
    other.clearSelection()

  def test_scroll_to_top(self) -> None:
    """What 'scrollToTop' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::scrollToTop()
    one.scrollToTop()
    other.scrollToTop()

  def test_scroll_to_bottom(self) -> None:
    """What 'scrollToBottom' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::scrollToBottom()
    one.scrollToBottom()
    other.scrollToBottom()

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::update(const QModelIndex &index)
    one.update(QModelIndex())
    other.update(QModelIndex())

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    one.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    one.dataChanged(QModelIndex(), QModelIndex())

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::rowsInserted(const QModelIndex &parent, int
    #      start, int end)
    one.rowsInserted(QModelIndex(), 2, 3)
    other.rowsInserted(QModelIndex(), 3, 5)

  def test_rows_about_to_be_removed(self) -> None:
    """What 'rowsAboutToBeRemoved' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::rowsAboutToBeRemoved(const QModelIndex
    #      &parent, int start, int end)
    one.rowsAboutToBeRemoved(QModelIndex(), 2, 3)
    self.assertAnswer(one.state(), QAbstractItemView.State.CollapsingState)
    other.rowsAboutToBeRemoved(QModelIndex(), 3, 5)
    self.assertAnswer(other.state(), QAbstractItemView.State.CollapsingState)

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::selectionChanged(const QItemSelection
    #      &selected, const QItemSelection &deselected)
    one.selectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))
    other.selectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::currentChanged(const QModelIndex &current,
    #      const QModelIndex &previous)
    one.currentChanged(QModelIndex(), QModelIndex())
    other.currentChanged(QModelIndex(), QModelIndex())

  def test_update_editor_data(self) -> None:
    """What 'updateEditorData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::updateEditorData()
    one.updateEditorData()
    other.updateEditorData()

  def test_update_editor_geometries(self) -> None:
    """What 'updateEditorGeometries' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::updateEditorGeometries()
    one.updateEditorGeometries()
    other.updateEditorGeometries()

  def test_update_geometries(self) -> None:
    """What 'updateGeometries' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::updateGeometries()
    one.updateGeometries()
    other.updateGeometries()

  def test_vertical_scrollbar_action(self) -> None:
    """What 'verticalScrollbarAction' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::verticalScrollbarAction(int action)
    one.verticalScrollbarAction(2)
    other.verticalScrollbarAction(3)

  def test_horizontal_scrollbar_action(self) -> None:
    """What 'horizontalScrollbarAction' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::horizontalScrollbarAction(int action)
    one.horizontalScrollbarAction(2)
    other.horizontalScrollbarAction(3)

  def test_vertical_scrollbar_value_changed(self) -> None:
    """What 'verticalScrollbarValueChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::verticalScrollbarValueChanged(int value)
    one.verticalScrollbarValueChanged(2)
    other.verticalScrollbarValueChanged(3)

  def test_horizontal_scrollbar_value_changed(self) -> None:
    """What 'horizontalScrollbarValueChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::horizontalScrollbarValueChanged(int value)
    one.horizontalScrollbarValueChanged(2)
    other.horizontalScrollbarValueChanged(3)

  def test_close_editor(self) -> None:
    """What 'closeEditor' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::closeEditor(QWidget *editor,
    #      QAbstractItemDelegate::EndEditHint hint)
    editor = QWidget()
    one.closeEditor(editor, QAbstractItemDelegate.EndEditHint.EditNextItem)
    editor2 = QWidget()
    other.closeEditor(
        editor2, QAbstractItemDelegate.EndEditHint.RevertModelCache)

  def test_commit_data(self) -> None:
    """What 'commitData' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::commitData(QWidget *editor)
    editor = QWidget()
    one.commitData(editor)
    editor2 = QWidget()
    other.commitData(editor2)

  def test_editor_destroyed(self) -> None:
    """What 'editorDestroyed' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::editorDestroyed(QObject *editor)
    editor = QObject()
    one.editorDestroyed(editor)
    editor2 = QObject()
    other.editorDestroyed(editor2)

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::pressed(const QModelIndex &index)
    self.assertEmits(one.pressed, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.pressed, (QModelIndex(),), (QModelIndex(),))

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::clicked(const QModelIndex &index)
    self.assertEmits(one.clicked, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.clicked, (QModelIndex(),), (QModelIndex(),))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::doubleClicked(const QModelIndex &index)
    self.assertEmits(one.doubleClicked, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.doubleClicked, (QModelIndex(),), (QModelIndex(),))

  def test_activated(self) -> None:
    """What 'activated' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::activated(const QModelIndex &index)
    self.assertEmits(one.activated, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.activated, (QModelIndex(),), (QModelIndex(),))

  def test_entered(self) -> None:
    """What 'entered' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::entered(const QModelIndex &index)
    self.assertEmits(one.entered, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.entered, (QModelIndex(),), (QModelIndex(),))

  def test_viewport_entered(self) -> None:
    """What 'viewportEntered' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::viewportEntered()
    self.assertEmits(one.viewportEntered, (), ())
    self.assertEmits(other.viewportEntered, (), ())

  def test_icon_size_changed(self) -> None:
    """What 'iconSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::iconSizeChanged(const QSize &size)
    self.assertEmits(one.iconSizeChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(other.iconSizeChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  QModelIndex QAbstractItemView::moveCursor(CursorAction cursorAction,
    #      Qt::KeyboardModifiers modifiers)
    self.assertAnswer(
        one.moveCursor(
            QAbstractItemView.CursorAction.MoveDown,
            Qt.KeyboardModifiers.ShiftModifier),
        QModelIndex())
    self.assertAnswer(
        other.moveCursor(
            QAbstractItemView.CursorAction.MovePrevious,
            Qt.KeyboardModifiers.KeyboardModifierMask),
        QModelIndex())

  def test_start_drag(self) -> None:
    """What 'startDrag' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::startDrag(Qt::DropActions supportedActions)
    one.startDrag(Qt.DropActions.CopyAction)
    other.startDrag(Qt.DropActions.TargetMoveAction)

  def test_init_view_item_option(self) -> None:
    """What 'initViewItemOption' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::initViewItemOption(QStyleOptionViewItem
    #      *option) const
    option = QStyleOptionViewItem()
    one.initViewItemOption(option)
    option = QStyleOptionViewItem()
    other.initViewItemOption(option)

  def test_schedule_delayed_items_layout(self) -> None:
    """What 'scheduleDelayedItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::scheduleDelayedItemsLayout()
    one.scheduleDelayedItemsLayout()
    other.scheduleDelayedItemsLayout()

  def test_execute_delayed_items_layout(self) -> None:
    """What 'executeDelayedItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::executeDelayedItemsLayout()
    one.executeDelayedItemsLayout()
    other.executeDelayedItemsLayout()

  def test_scroll_dirty_region(self) -> None:
    """What 'scrollDirtyRegion' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::scrollDirtyRegion(int dx, int dy)
    one.scrollDirtyRegion(2, 3)
    other.scrollDirtyRegion(3, 5)

  def test_start_auto_scroll(self) -> None:
    """What 'startAutoScroll' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::startAutoScroll()
    one.startAutoScroll()
    other.startAutoScroll()

  def test_stop_auto_scroll(self) -> None:
    """What 'stopAutoScroll' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::stopAutoScroll()
    one.stopAutoScroll()
    other.stopAutoScroll()

  def test_do_auto_scroll(self) -> None:
    """What 'doAutoScroll' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::doAutoScroll()
    one.doAutoScroll()
    other.doAutoScroll()

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_viewport_event(self) -> None:
    """What 'viewportEvent' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::viewportEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::mouseDoubleClickEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::dragEnterEvent(QDragEnterEvent *event)
    event = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragEnterEvent(event)
    self.assertAnswer(
        one.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)
    event = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragEnterEvent(event)
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::dragMoveEvent(QDragMoveEvent *event)
    event = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(event)
    self.assertAnswer(
        one.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)
    event = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(event)
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::dragLeaveEvent(QDragLeaveEvent *event)
    event = QDragLeaveEvent()
    one.dragLeaveEvent(event)
    event = QDragLeaveEvent()
    other.dragLeaveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::dropEvent(QDropEvent *event)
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

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractItemView::inputMethodEvent(QInputMethodEvent *event)
    event = QInputMethodEvent()
    one.inputMethodEvent(event)
    event = QInputMethodEvent()
    other.inputMethodEvent(event)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QAbstractItemView::eventFilter(QObject *object, QEvent *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object4, event), False)

class TestQAbstractItemViewOfQt(TestQAbstractItemView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
