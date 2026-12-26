"""
TestQTableView asks each function of QTableView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QItemSelection, QItemSelectionModel, QList
from cutienator.QtCore import QMimeData, QModelIndex, QPoint, QPointF, QRect
from cutienator.QtCore import QSize, QStringList, QStringListModel
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QDropEvent, QPaintEvent, QRegion
from cutienator.QtWidgets import QAbstractItemView, QApplication, QHeaderView
from cutienator.QtWidgets import QStyleOptionViewItem, QTableView, QWidget

from tests.charon_test import CharonTest


class TestQTableView(CharonTest):
  """The functions of QTableView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTableView()
    self.other = QTableView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTableView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTableView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTableView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTableView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTableView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTableView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_horizontal_header(self) -> None:
    """What 'horizontalHeader' answers."""
    one, other = self.one, self.other
    #  QHeaderView *QTableView::horizontalHeader() const
    self.assertIs(type(one.horizontalHeader()), QHeaderView)
    self.assertIs(type(other.horizontalHeader()), QHeaderView)

  def test_vertical_header(self) -> None:
    """What 'verticalHeader' answers."""
    one, other = self.one, self.other
    #  QHeaderView *QTableView::verticalHeader() const
    self.assertIs(type(one.verticalHeader()), QHeaderView)
    self.assertIs(type(other.verticalHeader()), QHeaderView)

  def test_row_viewport_position(self) -> None:
    """What 'rowViewportPosition' answers."""
    one, other = self.one, self.other
    #  int QTableView::rowViewportPosition(int row) const
    self.assertAnswer(one.rowViewportPosition(2), -1)
    self.assertAnswer(other.rowViewportPosition(3), -1)

  def test_row_at(self) -> None:
    """What 'rowAt' answers."""
    one, other = self.one, self.other
    #  int QTableView::rowAt(int y) const
    self.assertAnswer(one.rowAt(2), -1)
    self.assertAnswer(other.rowAt(3), -1)

  def test_row_height(self) -> None:
    """What 'rowHeight' answers."""
    one, other = self.one, self.other
    #  int QTableView::rowHeight(int row) const
    self.assertAnswer(one.rowHeight(2), 0)
    self.assertAnswer(other.rowHeight(3), 0)

  def test_column_viewport_position(self) -> None:
    """What 'columnViewportPosition' answers."""
    one, other = self.one, self.other
    #  int QTableView::columnViewportPosition(int column) const
    self.assertAnswer(one.columnViewportPosition(2), -1)
    self.assertAnswer(other.columnViewportPosition(3), -1)

  def test_column_at(self) -> None:
    """What 'columnAt' answers."""
    one, other = self.one, self.other
    #  int QTableView::columnAt(int x) const
    self.assertAnswer(one.columnAt(2), -1)
    self.assertAnswer(other.columnAt(3), -1)

  def test_column_width(self) -> None:
    """What 'columnWidth' answers."""
    one, other = self.one, self.other
    #  int QTableView::columnWidth(int column) const
    self.assertAnswer(one.columnWidth(2), 0)
    self.assertAnswer(other.columnWidth(3), 0)

  def test_is_row_hidden(self) -> None:
    """What 'isRowHidden' answers."""
    one, other = self.one, self.other
    #  bool QTableView::isRowHidden(int row) const
    self.assertAnswer(one.isRowHidden(2), False)
    self.assertAnswer(other.isRowHidden(3), False)
    self.assertAnswer(one.isRowHidden(5), False)
    self.assertAnswer(other.isRowHidden(7), False)

  def test_is_column_hidden(self) -> None:
    """What 'isColumnHidden' answers."""
    one, other = self.one, self.other
    #  bool QTableView::isColumnHidden(int column) const
    self.assertAnswer(one.isColumnHidden(2), False)
    self.assertAnswer(other.isColumnHidden(3), False)
    self.assertAnswer(one.isColumnHidden(5), False)
    self.assertAnswer(other.isColumnHidden(7), False)

  def test_is_sorting_enabled(self) -> None:
    """What 'isSortingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTableView::isSortingEnabled() const
    self.assertAnswer(one.isSortingEnabled(), False)
    self.assertAnswer(other.isSortingEnabled(), False)

  def test_show_grid(self) -> None:
    """What 'showGrid' answers."""
    one, other = self.one, self.other
    #  bool QTableView::showGrid() const
    self.assertAnswer(one.showGrid(), True)
    self.assertAnswer(other.showGrid(), True)

  def test_grid_style(self) -> None:
    """What 'gridStyle' answers."""
    one, other = self.one, self.other
    #  Qt::PenStyle QTableView::gridStyle() const
    self.assertAnswer(one.gridStyle(), Qt.PenStyle.SolidLine)
    self.assertAnswer(other.gridStyle(), Qt.PenStyle.SolidLine)

  def test_word_wrap(self) -> None:
    """What 'wordWrap' answers."""
    one, other = self.one, self.other
    #  bool QTableView::wordWrap() const
    self.assertAnswer(one.wordWrap(), True)
    self.assertAnswer(other.wordWrap(), True)

  def test_is_corner_button_enabled(self) -> None:
    """What 'isCornerButtonEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTableView::isCornerButtonEnabled() const
    self.assertAnswer(one.isCornerButtonEnabled(), True)
    self.assertAnswer(other.isCornerButtonEnabled(), True)

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    one, other = self.one, self.other
    #  QRect QTableView::visualRect(const QModelIndex &index) const
    self.assertAnswer(one.visualRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.visualRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_index_at(self) -> None:
    """What 'indexAt' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTableView::indexAt(const QPoint &p) const
    self.assertAnswer(one.indexAt(QPoint(3, -4)), QModelIndex())
    self.assertAnswer(other.indexAt(QPoint(-7, 5)), QModelIndex())

  def test_row_span(self) -> None:
    """What 'rowSpan' answers."""
    one, other = self.one, self.other
    #  int QTableView::rowSpan(int row, int column) const
    self.assertAnswer(one.rowSpan(2, 3), 1)
    self.assertAnswer(other.rowSpan(3, 5), 1)

  def test_column_span(self) -> None:
    """What 'columnSpan' answers."""
    one, other = self.one, self.other
    #  int QTableView::columnSpan(int row, int column) const
    self.assertAnswer(one.columnSpan(2, 3), 1)
    self.assertAnswer(other.columnSpan(3, 5), 1)

  def test_horizontal_offset(self) -> None:
    """What 'horizontalOffset' answers."""
    one, other = self.one, self.other
    #  int QTableView::horizontalOffset() const
    self.assertAnswer(one.horizontalOffset(), 0)
    self.assertAnswer(other.horizontalOffset(), 0)

  def test_vertical_offset(self) -> None:
    """What 'verticalOffset' answers."""
    one, other = self.one, self.other
    #  int QTableView::verticalOffset() const
    self.assertAnswer(one.verticalOffset(), 0)
    self.assertAnswer(other.verticalOffset(), 0)

  def test_visual_region_for_selection(self) -> None:
    """What 'visualRegionForSelection' answers."""
    one, other = self.one, self.other
    #  QRegion QTableView::visualRegionForSelection(const QItemSelection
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
    #  QModelIndexList QTableView::selectedIndexes() const
    self.assertAnswer(one.selectedIndexes(), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedIndexes(), QList[QModelIndex]([]))

  def test_viewport_size_hint(self) -> None:
    """What 'viewportSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QTableView::viewportSizeHint() const
    self.assertAnswer(one.viewportSizeHint(), QSize(100, 30))
    self.assertAnswer(other.viewportSizeHint(), QSize(100, 30))

  def test_size_hint_for_row(self) -> None:
    """What 'sizeHintForRow' answers."""
    one, other = self.one, self.other
    #  int QTableView::sizeHintForRow(int row) const
    self.assertAnswer(one.sizeHintForRow(2), -1)
    self.assertAnswer(other.sizeHintForRow(3), -1)

  def test_size_hint_for_column(self) -> None:
    """What 'sizeHintForColumn' answers."""
    one, other = self.one, self.other
    #  int QTableView::sizeHintForColumn(int column) const
    self.assertAnswer(one.sizeHintForColumn(2), -1)
    self.assertAnswer(other.sizeHintForColumn(3), -1)

  def test_is_index_hidden(self) -> None:
    """What 'isIndexHidden' answers."""
    one, other = self.one, self.other
    #  bool QTableView::isIndexHidden(const QModelIndex &index) const
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QTableView::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    self.assertEqual(len(one.children()), 8)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)
    self.assertEqual(len(other.children()), 8)

  def test_set_root_index(self) -> None:
    """What 'setRootIndex' answers."""
    one, other = self.one, self.other
    #  void QTableView::setRootIndex(const QModelIndex &index)
    one.setRootIndex(QModelIndex())
    other.setRootIndex(QModelIndex())

  def test_set_selection_model(self) -> None:
    """What 'setSelectionModel' answers."""
    one, other = self.one, self.other
    #  void QTableView::setSelectionModel(QItemSelectionModel
    #      *selectionModel)
    selectionModel = QItemSelectionModel()
    one.setSelectionModel(selectionModel)
    selectionModel2 = QItemSelectionModel()
    other.setSelectionModel(selectionModel2)

  def test_set_horizontal_header(self) -> None:
    """What 'setHorizontalHeader' answers."""
    one, other = self.one, self.other
    #  void QTableView::setHorizontalHeader(QHeaderView *header)
    header = QHeaderView(Qt.Orientation.Horizontal)
    one.setHorizontalHeader(header)
    self.assertAnswer(one.viewportSizeHint(), QSize(100, 480))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    header2 = QHeaderView(Qt.Orientation.Horizontal)
    other.setHorizontalHeader(header2)
    self.assertAnswer(other.viewportSizeHint(), QSize(100, 480))
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_vertical_header(self) -> None:
    """What 'setVerticalHeader' answers."""
    one, other = self.one, self.other
    #  void QTableView::setVerticalHeader(QHeaderView *header)
    header = QHeaderView(Qt.Orientation.Horizontal)
    one.setVerticalHeader(header)
    self.assertAnswer(one.viewportSizeHint(), QSize(640, 30))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    header2 = QHeaderView(Qt.Orientation.Horizontal)
    other.setVerticalHeader(header2)
    self.assertAnswer(other.viewportSizeHint(), QSize(640, 30))
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_row_height(self) -> None:
    """What 'setRowHeight' answers."""
    one, other = self.one, self.other
    #  void QTableView::setRowHeight(int row, int height)
    one.setRowHeight(2, 3)
    other.setRowHeight(3, 5)

  def test_set_column_width(self) -> None:
    """What 'setColumnWidth' answers."""
    one, other = self.one, self.other
    #  void QTableView::setColumnWidth(int column, int width)
    one.setColumnWidth(2, 3)
    other.setColumnWidth(3, 5)

  def test_set_row_hidden(self) -> None:
    """What 'setRowHidden' answers."""
    one, other = self.one, self.other
    #  void QTableView::setRowHidden(int row, bool hide)
    one.setRowHidden(2, True)
    other.setRowHidden(3, False)

  def test_set_column_hidden(self) -> None:
    """What 'setColumnHidden' answers."""
    one, other = self.one, self.other
    #  void QTableView::setColumnHidden(int column, bool hide)
    one.setColumnHidden(2, True)
    other.setColumnHidden(3, False)

  def test_set_sorting_enabled(self) -> None:
    """What 'setSortingEnabled' answers."""
    one, other = self.one, self.other
    #  void QTableView::setSortingEnabled(bool enable)
    one.setSortingEnabled(True)
    self.assertAnswer(one.isSortingEnabled(), True)
    other.setSortingEnabled(False)

  def test_set_grid_style(self) -> None:
    """What 'setGridStyle' answers."""
    one, other = self.one, self.other
    #  void QTableView::setGridStyle(Qt::PenStyle style)
    one.setGridStyle(Qt.PenStyle.SolidLine)
    other.setGridStyle(Qt.PenStyle.MPenStyle)
    self.assertAnswer(other.gridStyle(), Qt.PenStyle.MPenStyle)

  def test_set_word_wrap(self) -> None:
    """What 'setWordWrap' answers."""
    one, other = self.one, self.other
    #  void QTableView::setWordWrap(bool on)
    one.setWordWrap(True)
    other.setWordWrap(False)
    self.assertAnswer(other.wordWrap(), False)

  def test_set_corner_button_enabled(self) -> None:
    """What 'setCornerButtonEnabled' answers."""
    one, other = self.one, self.other
    #  void QTableView::setCornerButtonEnabled(bool enable)
    one.setCornerButtonEnabled(True)
    other.setCornerButtonEnabled(False)
    self.assertAnswer(other.isCornerButtonEnabled(), False)

  def test_set_show_grid(self) -> None:
    """What 'setShowGrid' answers."""
    one, other = self.one, self.other
    #  void QTableView::setShowGrid(bool show)
    one.setShowGrid(True)
    other.setShowGrid(False)
    self.assertAnswer(other.showGrid(), False)

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QTableView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags command)
    one.setSelection(
        QRect(2, 3, 40, 30), QItemSelectionModel.SelectionFlags.Clear)
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    other.setSelection(
        QRect(-5, 10, 25, 15),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_made(self) -> None:
    """What a new QTableView answers."""
    #  QTableView::QTableView(QWidget *parent)
    parent = QWidget()
    made = QTableView(parent)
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
    made = QTableView(parent2)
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
    made = QTableView()

  def test_do_items_layout(self) -> None:
    """What 'doItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QTableView::doItemsLayout()
    one.doItemsLayout()
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    other.doItemsLayout()
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QTableView::scrollTo(const QModelIndex &index, ScrollHint hint)
    one.scrollTo(QModelIndex(), QAbstractItemView.ScrollHint.PositionAtTop)
    other.scrollTo(
        QModelIndex(), QAbstractItemView.ScrollHint.PositionAtCenter)
    one.scrollTo(QModelIndex())

  def test_clear_spans(self) -> None:
    """What 'clearSpans' answers."""
    one, other = self.one, self.other
    #  void QTableView::clearSpans()
    one.clearSpans()
    other.clearSpans()

  def test_select_row(self) -> None:
    """What 'selectRow' answers."""
    one, other = self.one, self.other
    #  void QTableView::selectRow(int row)
    one.selectRow(2)
    other.selectRow(3)

  def test_select_column(self) -> None:
    """What 'selectColumn' answers."""
    one, other = self.one, self.other
    #  void QTableView::selectColumn(int column)
    one.selectColumn(2)
    other.selectColumn(3)

  def test_hide_row(self) -> None:
    """What 'hideRow' answers."""
    one, other = self.one, self.other
    #  void QTableView::hideRow(int row)
    one.hideRow(2)
    other.hideRow(3)

  def test_hide_column(self) -> None:
    """What 'hideColumn' answers."""
    one, other = self.one, self.other
    #  void QTableView::hideColumn(int column)
    one.hideColumn(2)
    other.hideColumn(3)

  def test_show_row(self) -> None:
    """What 'showRow' answers."""
    one, other = self.one, self.other
    #  void QTableView::showRow(int row)
    one.showRow(2)
    other.showRow(3)

  def test_show_column(self) -> None:
    """What 'showColumn' answers."""
    one, other = self.one, self.other
    #  void QTableView::showColumn(int column)
    one.showColumn(2)
    other.showColumn(3)

  def test_resize_row_to_contents(self) -> None:
    """What 'resizeRowToContents' answers."""
    one, other = self.one, self.other
    #  void QTableView::resizeRowToContents(int row)
    one.resizeRowToContents(2)
    other.resizeRowToContents(3)

  def test_resize_rows_to_contents(self) -> None:
    """What 'resizeRowsToContents' answers."""
    one, other = self.one, self.other
    #  void QTableView::resizeRowsToContents()
    one.resizeRowsToContents()
    other.resizeRowsToContents()

  def test_resize_column_to_contents(self) -> None:
    """What 'resizeColumnToContents' answers."""
    one, other = self.one, self.other
    #  void QTableView::resizeColumnToContents(int column)
    one.resizeColumnToContents(2)
    other.resizeColumnToContents(3)

  def test_resize_columns_to_contents(self) -> None:
    """What 'resizeColumnsToContents' answers."""
    one, other = self.one, self.other
    #  void QTableView::resizeColumnsToContents()
    one.resizeColumnsToContents()
    other.resizeColumnsToContents()

  def test_sort_by_column(self) -> None:
    """What 'sortByColumn' answers."""
    one, other = self.one, self.other
    #  void QTableView::sortByColumn(int column, Qt::SortOrder order)
    one.sortByColumn(2, Qt.SortOrder.DescendingOrder)
    other.sortByColumn(3, Qt.SortOrder.DescendingOrder)

  def test_row_moved(self) -> None:
    """What 'rowMoved' answers."""
    one, other = self.one, self.other
    #  void QTableView::rowMoved(int row, int oldIndex, int newIndex)
    one.rowMoved(2, 3, 5)
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    other.rowMoved(3, 5, 7)
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_column_moved(self) -> None:
    """What 'columnMoved' answers."""
    one, other = self.one, self.other
    #  void QTableView::columnMoved(int column, int oldIndex, int newIndex)
    one.columnMoved(2, 3, 5)
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    other.columnMoved(3, 5, 7)
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_row_resized(self) -> None:
    """What 'rowResized' answers."""
    one, other = self.one, self.other
    #  void QTableView::rowResized(int row, int oldHeight, int newHeight)
    one.rowResized(2, 3, 5)
    other.rowResized(3, 5, 7)

  def test_column_resized(self) -> None:
    """What 'columnResized' answers."""
    one, other = self.one, self.other
    #  void QTableView::columnResized(int column, int oldWidth, int newWidth)
    one.columnResized(2, 3, 5)
    other.columnResized(3, 5, 7)

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QTableView::rowCountChanged(int oldCount, int newCount)
    one.rowCountChanged(2, 3)
    other.rowCountChanged(3, 5)

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QTableView::columnCountChanged(int oldCount, int newCount)
    one.columnCountChanged(2, 3)
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    other.columnCountChanged(3, 5)
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QTableView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_init_view_item_option(self) -> None:
    """What 'initViewItemOption' answers."""
    one, other = self.one, self.other
    #  void QTableView::initViewItemOption(QStyleOptionViewItem *option)
    #      const
    option = QStyleOptionViewItem()
    one.initViewItemOption(option)
    option = QStyleOptionViewItem()
    other.initViewItemOption(option)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QTableView::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QTableView::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QTableView::dropEvent(QDropEvent *event)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(event)
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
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
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))
    self.assertAnswer(
        other.dropIndicatorPosition(),
        QAbstractItemView.DropIndicatorPosition.OnViewport)

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTableView::moveCursor(CursorAction cursorAction,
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
    #  void QTableView::updateGeometries()
    one.updateGeometries()
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    other.updateGeometries()
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_vertical_scrollbar_action(self) -> None:
    """What 'verticalScrollbarAction' answers."""
    one, other = self.one, self.other
    #  void QTableView::verticalScrollbarAction(int action)
    one.verticalScrollbarAction(2)
    other.verticalScrollbarAction(3)

  def test_horizontal_scrollbar_action(self) -> None:
    """What 'horizontalScrollbarAction' answers."""
    one, other = self.one, self.other
    #  void QTableView::horizontalScrollbarAction(int action)
    one.horizontalScrollbarAction(2)
    other.horizontalScrollbarAction(3)

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QTableView::selectionChanged(const QItemSelection &selected,
    #      const QItemSelection &deselected)
    one.selectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))
    other.selectionChanged(
        QItemSelection(QModelIndex(), QModelIndex()),
        QItemSelection(QModelIndex(), QModelIndex()))

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QTableView::currentChanged(const QModelIndex &current, const
    #      QModelIndex &previous)
    one.currentChanged(QModelIndex(), QModelIndex())
    other.currentChanged(QModelIndex(), QModelIndex())

class TestQTableViewOfQt(TestQTableView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
