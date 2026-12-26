"""
TestQListView asks each function of QListView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QItemSelection, QItemSelectionModel
from cutienator.QtCore import QList, QMimeData, QModelIndex, QPoint, QPointF
from cutienator.QtCore import QRect, QSize, QTimerEvent, Qt
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QMouseEvent, QPaintEvent, QRegion, QResizeEvent
from cutienator.QtGui import QWheelEvent
from cutienator.QtWidgets import QAbstractItemView, QApplication, QListView
from cutienator.QtWidgets import QStyleOptionViewItem, QWidget

from tests.charon_test import CharonTest


class TestQListView(CharonTest):
  """The functions of QListView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QListView()
    self.other = QListView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QListView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QListView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QListView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QListView.tr('Hello World'), 'Hello World')
    self.assertAnswer(QListView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QListView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_movement(self) -> None:
    """What 'movement' answers."""
    one, other = self.one, self.other
    #  Movement QListView::movement() const
    self.assertAnswer(one.movement(), QListView.Movement.Static)
    self.assertAnswer(other.movement(), QListView.Movement.Static)

  def test_flow(self) -> None:
    """What 'flow' answers."""
    one, other = self.one, self.other
    #  Flow QListView::flow() const
    self.assertAnswer(one.flow(), QListView.Flow.TopToBottom)
    self.assertAnswer(other.flow(), QListView.Flow.TopToBottom)

  def test_is_wrapping(self) -> None:
    """What 'isWrapping' answers."""
    one, other = self.one, self.other
    #  bool QListView::isWrapping() const
    self.assertAnswer(one.isWrapping(), False)
    self.assertAnswer(other.isWrapping(), False)

  def test_resize_mode(self) -> None:
    """What 'resizeMode' answers."""
    one, other = self.one, self.other
    #  ResizeMode QListView::resizeMode() const
    self.assertAnswer(one.resizeMode(), QListView.ResizeMode.Fixed)
    self.assertAnswer(other.resizeMode(), QListView.ResizeMode.Fixed)

  def test_layout_mode(self) -> None:
    """What 'layoutMode' answers."""
    one, other = self.one, self.other
    #  LayoutMode QListView::layoutMode() const
    self.assertAnswer(one.layoutMode(), QListView.LayoutMode.SinglePass)
    self.assertAnswer(other.layoutMode(), QListView.LayoutMode.SinglePass)

  def test_spacing(self) -> None:
    """What 'spacing' answers."""
    one, other = self.one, self.other
    #  int QListView::spacing() const
    self.assertAnswer(one.spacing(), 0)
    self.assertAnswer(other.spacing(), 0)

  def test_batch_size(self) -> None:
    """What 'batchSize' answers."""
    one, other = self.one, self.other
    #  int QListView::batchSize() const
    self.assertAnswer(one.batchSize(), 100)
    self.assertAnswer(other.batchSize(), 100)

  def test_grid_size(self) -> None:
    """What 'gridSize' answers."""
    one, other = self.one, self.other
    #  QSize QListView::gridSize() const
    self.assertAnswer(one.gridSize(), QSize(-1, -1))
    self.assertAnswer(other.gridSize(), QSize(-1, -1))

  def test_view_mode(self) -> None:
    """What 'viewMode' answers."""
    one, other = self.one, self.other
    #  ViewMode QListView::viewMode() const
    self.assertAnswer(one.viewMode(), QListView.ViewMode.ListMode)
    self.assertAnswer(other.viewMode(), QListView.ViewMode.ListMode)

  def test_is_row_hidden(self) -> None:
    """What 'isRowHidden' answers."""
    one, other = self.one, self.other
    #  bool QListView::isRowHidden(int row) const
    self.assertAnswer(one.isRowHidden(2), False)
    self.assertAnswer(other.isRowHidden(3), False)
    self.assertAnswer(one.isRowHidden(5), False)
    self.assertAnswer(other.isRowHidden(7), False)

  def test_model_column(self) -> None:
    """What 'modelColumn' answers."""
    one, other = self.one, self.other
    #  int QListView::modelColumn() const
    self.assertAnswer(one.modelColumn(), 0)
    self.assertAnswer(other.modelColumn(), 0)

  def test_uniform_item_sizes(self) -> None:
    """What 'uniformItemSizes' answers."""
    one, other = self.one, self.other
    #  bool QListView::uniformItemSizes() const
    self.assertAnswer(one.uniformItemSizes(), False)
    self.assertAnswer(other.uniformItemSizes(), False)

  def test_word_wrap(self) -> None:
    """What 'wordWrap' answers."""
    one, other = self.one, self.other
    #  bool QListView::wordWrap() const
    self.assertAnswer(one.wordWrap(), False)
    self.assertAnswer(other.wordWrap(), False)

  def test_is_selection_rect_visible(self) -> None:
    """What 'isSelectionRectVisible' answers."""
    one, other = self.one, self.other
    #  bool QListView::isSelectionRectVisible() const
    self.assertAnswer(one.isSelectionRectVisible(), False)
    self.assertAnswer(other.isSelectionRectVisible(), False)

  def test_item_alignment(self) -> None:
    """What 'itemAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QListView::itemAlignment() const
    self.assertAnswer(one.itemAlignment(), Qt.Alignment(0))
    self.assertAnswer(other.itemAlignment(), Qt.Alignment(0))

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    one, other = self.one, self.other
    #  QRect QListView::visualRect(const QModelIndex &index) const
    self.assertAnswer(one.visualRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.visualRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_index_at(self) -> None:
    """What 'indexAt' answers."""
    one, other = self.one, self.other
    #  QModelIndex QListView::indexAt(const QPoint &p) const
    self.assertAnswer(one.indexAt(QPoint(3, -4)), QModelIndex())
    self.assertAnswer(other.indexAt(QPoint(-7, 5)), QModelIndex())

  def test_contents_size(self) -> None:
    """What 'contentsSize' answers."""
    one, other = self.one, self.other
    #  QSize QListView::contentsSize() const
    self.assertAnswer(one.contentsSize(), QSize(-1, -1))
    self.assertAnswer(other.contentsSize(), QSize(-1, -1))

  def test_horizontal_offset(self) -> None:
    """What 'horizontalOffset' answers."""
    one, other = self.one, self.other
    #  int QListView::horizontalOffset() const
    self.assertAnswer(one.horizontalOffset(), 0)
    self.assertAnswer(other.horizontalOffset(), 0)

  def test_vertical_offset(self) -> None:
    """What 'verticalOffset' answers."""
    one, other = self.one, self.other
    #  int QListView::verticalOffset() const
    self.assertAnswer(one.verticalOffset(), 0)
    self.assertAnswer(other.verticalOffset(), 0)

  def test_rect_for_index(self) -> None:
    """What 'rectForIndex' answers."""
    one, other = self.one, self.other
    #  QRect QListView::rectForIndex(const QModelIndex &index) const
    self.assertAnswer(one.rectForIndex(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.rectForIndex(QModelIndex()), QRect(0, 0, 0, 0))

  def test_visual_region_for_selection(self) -> None:
    """What 'visualRegionForSelection' answers."""
    one, other = self.one, self.other
    #  QRegion QListView::visualRegionForSelection(const QItemSelection
    #      &selection) const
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
    #  QModelIndexList QListView::selectedIndexes() const
    self.assertAnswer(one.selectedIndexes(), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedIndexes(), QList[QModelIndex]([]))

  def test_is_index_hidden(self) -> None:
    """What 'isIndexHidden' answers."""
    one, other = self.one, self.other
    #  bool QListView::isIndexHidden(const QModelIndex &index) const
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)

  def test_viewport_size_hint(self) -> None:
    """What 'viewportSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QListView::viewportSizeHint() const
    self.assertAnswer(one.viewportSizeHint(), QSize(72, 48))
    self.assertAnswer(other.viewportSizeHint(), QSize(72, 48))

  def test_set_movement(self) -> None:
    """What 'setMovement' answers."""
    one, other = self.one, self.other
    #  void QListView::setMovement(Movement movement)
    one.setMovement(QListView.Movement.Free)
    self.assertAnswer(one.movement(), QListView.Movement.Free)
    self.assertAnswer(one.dragEnabled(), True)
    self.assertAnswer(
        one.dragDropMode(), QAbstractItemView.DragDropMode.DragOnly)
    other.setMovement(QListView.Movement.Snap)
    self.assertAnswer(other.movement(), QListView.Movement.Snap)
    self.assertAnswer(other.dragEnabled(), True)
    self.assertAnswer(
        other.dragDropMode(), QAbstractItemView.DragDropMode.DragOnly)

  def test_set_flow(self) -> None:
    """What 'setFlow' answers."""
    one, other = self.one, self.other
    #  void QListView::setFlow(Flow flow)
    one.setFlow(QListView.Flow.TopToBottom)
    other.setFlow(QListView.Flow.TopToBottom)

  def test_set_wrapping(self) -> None:
    """What 'setWrapping' answers."""
    one, other = self.one, self.other
    #  void QListView::setWrapping(bool enable)
    one.setWrapping(True)
    self.assertAnswer(one.isWrapping(), True)
    other.setWrapping(False)

  def test_set_resize_mode(self) -> None:
    """What 'setResizeMode' answers."""
    one, other = self.one, self.other
    #  void QListView::setResizeMode(ResizeMode mode)
    one.setResizeMode(QListView.ResizeMode.Adjust)
    self.assertAnswer(one.resizeMode(), QListView.ResizeMode.Adjust)
    other.setResizeMode(QListView.ResizeMode.Adjust)
    self.assertAnswer(other.resizeMode(), QListView.ResizeMode.Adjust)

  def test_set_layout_mode(self) -> None:
    """What 'setLayoutMode' answers."""
    one, other = self.one, self.other
    #  void QListView::setLayoutMode(LayoutMode mode)
    one.setLayoutMode(QListView.LayoutMode.Batched)
    self.assertAnswer(one.layoutMode(), QListView.LayoutMode.Batched)
    other.setLayoutMode(QListView.LayoutMode.Batched)
    self.assertAnswer(other.layoutMode(), QListView.LayoutMode.Batched)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QListView::setSpacing(int space)
    one.setSpacing(2)
    self.assertAnswer(one.spacing(), 2)
    other.setSpacing(3)
    self.assertAnswer(other.spacing(), 3)

  def test_set_batch_size(self) -> None:
    """What 'setBatchSize' answers."""
    one, other = self.one, self.other
    #  void QListView::setBatchSize(int batchSize)
    one.setBatchSize(2)
    self.assertAnswer(one.batchSize(), 2)
    other.setBatchSize(3)
    self.assertAnswer(other.batchSize(), 3)

  def test_set_grid_size(self) -> None:
    """What 'setGridSize' answers."""
    one, other = self.one, self.other
    #  void QListView::setGridSize(const QSize &size)
    one.setGridSize(QSize(30, 20))
    self.assertAnswer(one.gridSize(), QSize(30, 20))
    other.setGridSize(QSize(7, 45))
    self.assertAnswer(other.gridSize(), QSize(7, 45))

  def test_set_view_mode(self) -> None:
    """What 'setViewMode' answers."""
    one, other = self.one, self.other
    #  void QListView::setViewMode(ViewMode mode)
    one.setViewMode(QListView.ViewMode.IconMode)
    self.assertAnswer(one.movement(), QListView.Movement.Free)
    self.assertAnswer(one.flow(), QListView.Flow.LeftToRight)
    self.assertAnswer(one.isWrapping(), True)
    self.assertAnswer(one.viewMode(), QListView.ViewMode.IconMode)
    self.assertAnswer(one.isSelectionRectVisible(), True)
    self.assertAnswer(one.dragEnabled(), True)
    self.assertAnswer(
        one.dragDropMode(), QAbstractItemView.DragDropMode.DragDrop)
    self.assertAnswer(one.acceptDrops(), True)
    other.setViewMode(QListView.ViewMode.IconMode)
    self.assertAnswer(other.movement(), QListView.Movement.Free)
    self.assertAnswer(other.flow(), QListView.Flow.LeftToRight)
    self.assertAnswer(other.isWrapping(), True)
    self.assertAnswer(other.viewMode(), QListView.ViewMode.IconMode)
    self.assertAnswer(other.isSelectionRectVisible(), True)
    self.assertAnswer(other.dragEnabled(), True)
    self.assertAnswer(
        other.dragDropMode(), QAbstractItemView.DragDropMode.DragDrop)
    self.assertAnswer(other.acceptDrops(), True)

  def test_set_row_hidden(self) -> None:
    """What 'setRowHidden' answers."""
    one, other = self.one, self.other
    #  void QListView::setRowHidden(int row, bool hide)
    one.setRowHidden(2, True)
    other.setRowHidden(3, False)

  def test_set_model_column(self) -> None:
    """What 'setModelColumn' answers."""
    one, other = self.one, self.other
    #  void QListView::setModelColumn(int column)
    one.setModelColumn(2)
    other.setModelColumn(3)

  def test_set_uniform_item_sizes(self) -> None:
    """What 'setUniformItemSizes' answers."""
    one, other = self.one, self.other
    #  void QListView::setUniformItemSizes(bool enable)
    one.setUniformItemSizes(True)
    self.assertAnswer(one.uniformItemSizes(), True)
    other.setUniformItemSizes(False)

  def test_set_word_wrap(self) -> None:
    """What 'setWordWrap' answers."""
    one, other = self.one, self.other
    #  void QListView::setWordWrap(bool on)
    one.setWordWrap(True)
    self.assertAnswer(one.wordWrap(), True)
    other.setWordWrap(False)

  def test_set_selection_rect_visible(self) -> None:
    """What 'setSelectionRectVisible' answers."""
    one, other = self.one, self.other
    #  void QListView::setSelectionRectVisible(bool show)
    one.setSelectionRectVisible(True)
    self.assertAnswer(one.isSelectionRectVisible(), True)
    other.setSelectionRectVisible(False)

  def test_set_item_alignment(self) -> None:
    """What 'setItemAlignment' answers."""
    one, other = self.one, self.other
    #  void QListView::setItemAlignment(Qt::Alignment alignment)
    one.setItemAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.itemAlignment(), Qt.Alignment.AlignLeft)
    other.setItemAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.itemAlignment(), Qt.Alignment.AlignCenter)

  def test_set_root_index(self) -> None:
    """What 'setRootIndex' answers."""
    one, other = self.one, self.other
    #  void QListView::setRootIndex(const QModelIndex &index)
    one.setRootIndex(QModelIndex())
    other.setRootIndex(QModelIndex())

  def test_set_position_for_index(self) -> None:
    """What 'setPositionForIndex' answers."""
    one, other = self.one, self.other
    #  void QListView::setPositionForIndex(const QPoint &position, const
    #      QModelIndex &index)
    one.setPositionForIndex(QPoint(3, -4), QModelIndex())
    other.setPositionForIndex(QPoint(-7, 5), QModelIndex())

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QListView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags command)
    one.setSelection(
        QRect(2, 3, 40, 30), QItemSelectionModel.SelectionFlags.Clear)
    other.setSelection(
        QRect(-5, 10, 25, 15),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_made(self) -> None:
    """What a new QListView answers."""
    #  QListView::QListView(QWidget *parent)
    parent = QWidget()
    made = QListView(parent)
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
    made = QListView(parent2)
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
    made = QListView()

  def test_clear_property_flags(self) -> None:
    """What 'clearPropertyFlags' answers."""
    one, other = self.one, self.other
    #  void QListView::clearPropertyFlags()
    one.clearPropertyFlags()
    other.clearPropertyFlags()

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QListView::scrollTo(const QModelIndex &index, ScrollHint hint)
    one.scrollTo(QModelIndex(), QAbstractItemView.ScrollHint.PositionAtTop)
    other.scrollTo(
        QModelIndex(), QAbstractItemView.ScrollHint.PositionAtCenter)
    one.scrollTo(QModelIndex())

  def test_do_items_layout(self) -> None:
    """What 'doItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QListView::doItemsLayout()
    one.doItemsLayout()
    other.doItemsLayout()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QListView::reset()
    one.reset()
    other.reset()

  def test_indexes_moved(self) -> None:
    """What 'indexesMoved' answers."""
    one, other = self.one, self.other
    #  void QListView::indexesMoved(const QModelIndexList &indexes)
    self.assertEmits(
        one.indexesMoved,
        (
            QList[QModelIndex](
                [
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex()]),),
        (
            QList[QModelIndex](
                [
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex()]),))
    self.assertEmits(
        other.indexesMoved,
        (
            QList[QModelIndex](
                [
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex()]),),
        (
            QList[QModelIndex](
                [
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex(),
                    QModelIndex()]),))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QListView::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QListView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_resize_contents(self) -> None:
    """What 'resizeContents' answers."""
    one, other = self.one, self.other
    #  void QListView::resizeContents(int width, int height)
    one.resizeContents(2, 3)
    self.assertAnswer(one.contentsSize(), QSize(2, 3))
    other.resizeContents(3, 5)
    self.assertAnswer(other.contentsSize(), QSize(3, 5))

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QListView::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    one.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    one.dataChanged(QModelIndex(), QModelIndex())

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QListView::rowsInserted(const QModelIndex &parent, int start, int
    #      end)
    one.rowsInserted(QModelIndex(), 2, 3)
    other.rowsInserted(QModelIndex(), 3, 5)

  def test_rows_about_to_be_removed(self) -> None:
    """What 'rowsAboutToBeRemoved' answers."""
    one, other = self.one, self.other
    #  void QListView::rowsAboutToBeRemoved(const QModelIndex &parent, int
    #      start, int end)
    one.rowsAboutToBeRemoved(QModelIndex(), 2, 3)
    self.assertAnswer(one.state(), QAbstractItemView.State.CollapsingState)
    other.rowsAboutToBeRemoved(QModelIndex(), 3, 5)
    self.assertAnswer(other.state(), QAbstractItemView.State.CollapsingState)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::mouseMoveEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(e)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::mouseReleaseEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(e)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::wheelEvent(QWheelEvent *e)
    e = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(e)
    e = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(e)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::timerEvent(QTimerEvent *e)
    e = QTimerEvent(3)
    one.timerEvent(e)
    e = QTimerEvent(5)
    other.timerEvent(e)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::resizeEvent(QResizeEvent *e)
    e = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(e)
    e = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(e)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::dragMoveEvent(QDragMoveEvent *e)
    e = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(e)
    self.assertAnswer(
        one.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)
    e = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(e)
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::dragLeaveEvent(QDragLeaveEvent *e)
    e = QDragLeaveEvent()
    one.dragLeaveEvent(e)
    e = QDragLeaveEvent()
    other.dragLeaveEvent(e)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::dropEvent(QDropEvent *e)
    e = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(e)
    self.assertAnswer(
        one.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)
    e = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(e)
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)

  def test_start_drag(self) -> None:
    """What 'startDrag' answers."""
    one, other = self.one, self.other
    #  void QListView::startDrag(Qt::DropActions supportedActions)
    one.startDrag(Qt.DropActions.CopyAction)
    other.startDrag(Qt.DropActions.TargetMoveAction)

  def test_init_view_item_option(self) -> None:
    """What 'initViewItemOption' answers."""
    one, other = self.one, self.other
    #  void QListView::initViewItemOption(QStyleOptionViewItem *option) const
    option = QStyleOptionViewItem()
    one.initViewItemOption(option)
    option = QStyleOptionViewItem()
    other.initViewItemOption(option)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QListView::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  QModelIndex QListView::moveCursor(CursorAction cursorAction,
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

  def test_update_geometries(self) -> None:
    """What 'updateGeometries' answers."""
    one, other = self.one, self.other
    #  void QListView::updateGeometries()
    one.updateGeometries()
    other.updateGeometries()

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QListView::selectionChanged(const QItemSelection &selected, const
    #      QItemSelection &deselected)
    one.selectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))
    other.selectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QListView::currentChanged(const QModelIndex &current, const
    #      QModelIndex &previous)
    one.currentChanged(QModelIndex(), QModelIndex())
    other.currentChanged(QModelIndex(), QModelIndex())

class TestQListViewOfQt(TestQListView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
