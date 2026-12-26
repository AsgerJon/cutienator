"""
TestQTreeView asks each function of QTreeView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QItemSelection, QItemSelectionModel
from cutienator.QtCore import QList, QMimeData, QModelIndex, QPoint, QPointF
from cutienator.QtCore import QRect, QSize, QStringList, QStringListModel
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QDragMoveEvent, QKeyEvent, QMouseEvent
from cutienator.QtGui import QPaintEvent, QPainter, QPixmap, QRegion
from cutienator.QtWidgets import QAbstractItemView, QApplication, QHeaderView
from cutienator.QtWidgets import QTreeView, QWidget

from tests.charon_test import CharonTest


class TestQTreeView(CharonTest):
  """The functions of QTreeView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTreeView()
    self.other = QTreeView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTreeView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTreeView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTreeView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTreeView.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTreeView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTreeView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_header(self) -> None:
    """What 'header' answers."""
    one, other = self.one, self.other
    #  QHeaderView *QTreeView::header() const
    self.assertIs(type(one.header()), QHeaderView)
    self.assertIs(type(other.header()), QHeaderView)

  def test_auto_expand_delay(self) -> None:
    """What 'autoExpandDelay' answers."""
    one, other = self.one, self.other
    #  int QTreeView::autoExpandDelay() const
    self.assertAnswer(one.autoExpandDelay(), -1)
    self.assertAnswer(other.autoExpandDelay(), -1)

  def test_indentation(self) -> None:
    """What 'indentation' answers."""
    one, other = self.one, self.other
    #  int QTreeView::indentation() const
    self.assertAnswer(one.indentation(), 20)
    self.assertAnswer(other.indentation(), 20)

  def test_root_is_decorated(self) -> None:
    """What 'rootIsDecorated' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::rootIsDecorated() const
    self.assertAnswer(one.rootIsDecorated(), True)
    self.assertAnswer(other.rootIsDecorated(), True)

  def test_uniform_row_heights(self) -> None:
    """What 'uniformRowHeights' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::uniformRowHeights() const
    self.assertAnswer(one.uniformRowHeights(), False)
    self.assertAnswer(other.uniformRowHeights(), False)

  def test_items_expandable(self) -> None:
    """What 'itemsExpandable' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::itemsExpandable() const
    self.assertAnswer(one.itemsExpandable(), True)
    self.assertAnswer(other.itemsExpandable(), True)

  def test_expands_on_double_click(self) -> None:
    """What 'expandsOnDoubleClick' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::expandsOnDoubleClick() const
    self.assertAnswer(one.expandsOnDoubleClick(), True)
    self.assertAnswer(other.expandsOnDoubleClick(), True)

  def test_column_viewport_position(self) -> None:
    """What 'columnViewportPosition' answers."""
    one, other = self.one, self.other
    #  int QTreeView::columnViewportPosition(int column) const
    self.assertAnswer(one.columnViewportPosition(2), -1)
    self.assertAnswer(other.columnViewportPosition(3), -1)

  def test_column_width(self) -> None:
    """What 'columnWidth' answers."""
    one, other = self.one, self.other
    #  int QTreeView::columnWidth(int column) const
    self.assertAnswer(one.columnWidth(2), 0)
    self.assertAnswer(other.columnWidth(3), 0)

  def test_column_at(self) -> None:
    """What 'columnAt' answers."""
    one, other = self.one, self.other
    #  int QTreeView::columnAt(int x) const
    self.assertAnswer(one.columnAt(2), -1)
    self.assertAnswer(other.columnAt(3), -1)

  def test_is_column_hidden(self) -> None:
    """What 'isColumnHidden' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isColumnHidden(int column) const
    self.assertAnswer(one.isColumnHidden(2), False)
    self.assertAnswer(other.isColumnHidden(3), False)
    self.assertAnswer(one.isColumnHidden(5), False)
    self.assertAnswer(other.isColumnHidden(7), False)

  def test_is_header_hidden(self) -> None:
    """What 'isHeaderHidden' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isHeaderHidden() const
    self.assertAnswer(one.isHeaderHidden(), False)
    self.assertAnswer(other.isHeaderHidden(), False)

  def test_is_row_hidden(self) -> None:
    """What 'isRowHidden' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isRowHidden(int row, const QModelIndex &parent) const
    self.assertAnswer(one.isRowHidden(2, QModelIndex()), False)
    self.assertAnswer(other.isRowHidden(3, QModelIndex()), False)
    self.assertAnswer(one.isRowHidden(5, QModelIndex()), False)
    self.assertAnswer(other.isRowHidden(7, QModelIndex()), False)

  def test_is_first_column_spanned(self) -> None:
    """What 'isFirstColumnSpanned' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isFirstColumnSpanned(int row, const QModelIndex
    #      &parent) const
    self.assertAnswer(one.isFirstColumnSpanned(2, QModelIndex()), False)
    self.assertAnswer(other.isFirstColumnSpanned(3, QModelIndex()), False)
    self.assertAnswer(one.isFirstColumnSpanned(5, QModelIndex()), False)
    self.assertAnswer(other.isFirstColumnSpanned(7, QModelIndex()), False)

  def test_is_expanded(self) -> None:
    """What 'isExpanded' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isExpanded(const QModelIndex &index) const
    self.assertAnswer(one.isExpanded(QModelIndex()), False)
    self.assertAnswer(other.isExpanded(QModelIndex()), False)
    self.assertAnswer(one.isExpanded(QModelIndex()), False)
    self.assertAnswer(other.isExpanded(QModelIndex()), False)

  def test_is_sorting_enabled(self) -> None:
    """What 'isSortingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isSortingEnabled() const
    self.assertAnswer(one.isSortingEnabled(), False)
    self.assertAnswer(other.isSortingEnabled(), False)

  def test_is_animated(self) -> None:
    """What 'isAnimated' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isAnimated() const
    self.assertAnswer(one.isAnimated(), False)
    self.assertAnswer(other.isAnimated(), False)

  def test_all_columns_show_focus(self) -> None:
    """What 'allColumnsShowFocus' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::allColumnsShowFocus() const
    self.assertAnswer(one.allColumnsShowFocus(), False)
    self.assertAnswer(other.allColumnsShowFocus(), False)

  def test_word_wrap(self) -> None:
    """What 'wordWrap' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::wordWrap() const
    self.assertAnswer(one.wordWrap(), False)
    self.assertAnswer(other.wordWrap(), False)

  def test_tree_position(self) -> None:
    """What 'treePosition' answers."""
    one, other = self.one, self.other
    #  int QTreeView::treePosition() const
    self.assertAnswer(one.treePosition(), 0)
    self.assertAnswer(other.treePosition(), 0)

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    one, other = self.one, self.other
    #  QRect QTreeView::visualRect(const QModelIndex &index) const
    self.assertAnswer(one.visualRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.visualRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_item_decoration_rect(self) -> None:
    """What 'itemDecorationRect' answers."""
    one, other = self.one, self.other
    #  QRect QTreeView::itemDecorationRect(const QModelIndex &index) const
    self.assertAnswer(
        one.itemDecorationRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(
        other.itemDecorationRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_index_at(self) -> None:
    """What 'indexAt' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTreeView::indexAt(const QPoint &p) const
    self.assertAnswer(one.indexAt(QPoint(3, -4)), QModelIndex())
    self.assertAnswer(other.indexAt(QPoint(-7, 5)), QModelIndex())

  def test_index_above(self) -> None:
    """What 'indexAbove' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTreeView::indexAbove(const QModelIndex &index) const
    self.assertAnswer(one.indexAbove(QModelIndex()), QModelIndex())
    self.assertAnswer(other.indexAbove(QModelIndex()), QModelIndex())

  def test_index_below(self) -> None:
    """What 'indexBelow' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTreeView::indexBelow(const QModelIndex &index) const
    self.assertAnswer(one.indexBelow(QModelIndex()), QModelIndex())
    self.assertAnswer(other.indexBelow(QModelIndex()), QModelIndex())

  def test_horizontal_offset(self) -> None:
    """What 'horizontalOffset' answers."""
    one, other = self.one, self.other
    #  int QTreeView::horizontalOffset() const
    self.assertAnswer(one.horizontalOffset(), 0)
    self.assertAnswer(other.horizontalOffset(), 0)

  def test_vertical_offset(self) -> None:
    """What 'verticalOffset' answers."""
    one, other = self.one, self.other
    #  int QTreeView::verticalOffset() const
    self.assertAnswer(one.verticalOffset(), 0)
    self.assertAnswer(other.verticalOffset(), 0)

  def test_visual_region_for_selection(self) -> None:
    """What 'visualRegionForSelection' answers."""
    one, other = self.one, self.other
    #  QRegion QTreeView::visualRegionForSelection(const QItemSelection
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
    #  QModelIndexList QTreeView::selectedIndexes() const
    self.assertAnswer(one.selectedIndexes(), QList[QModelIndex]([]))
    self.assertAnswer(other.selectedIndexes(), QList[QModelIndex]([]))

  def test_viewport_size_hint(self) -> None:
    """What 'viewportSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QTreeView::viewportSizeHint() const
    self.assertAnswer(one.viewportSizeHint(), QSize(72, 48))
    self.assertAnswer(other.viewportSizeHint(), QSize(72, 48))

  def test_size_hint_for_column(self) -> None:
    """What 'sizeHintForColumn' answers."""
    one, other = self.one, self.other
    #  int QTreeView::sizeHintForColumn(int column) const
    self.assertAnswer(one.sizeHintForColumn(2), -1)
    self.assertAnswer(other.sizeHintForColumn(3), -1)

  def test_index_row_size_hint(self) -> None:
    """What 'indexRowSizeHint' answers."""
    one, other = self.one, self.other
    #  int QTreeView::indexRowSizeHint(const QModelIndex &index) const
    self.assertAnswer(one.indexRowSizeHint(QModelIndex()), 0)
    self.assertAnswer(other.indexRowSizeHint(QModelIndex()), 0)

  def test_row_height(self) -> None:
    """What 'rowHeight' answers."""
    one, other = self.one, self.other
    #  int QTreeView::rowHeight(const QModelIndex &index) const
    self.assertAnswer(one.rowHeight(QModelIndex()), 0)
    self.assertAnswer(other.rowHeight(QModelIndex()), 0)

  def test_is_index_hidden(self) -> None:
    """What 'isIndexHidden' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::isIndexHidden(const QModelIndex &index) const
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    self.assertEqual(len(one.children()), 6)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)
    self.assertEqual(len(other.children()), 6)

  def test_set_root_index(self) -> None:
    """What 'setRootIndex' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setRootIndex(const QModelIndex &index)
    one.setRootIndex(QModelIndex())
    other.setRootIndex(QModelIndex())

  def test_set_selection_model(self) -> None:
    """What 'setSelectionModel' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setSelectionModel(QItemSelectionModel *selectionModel)
    selectionModel = QItemSelectionModel()
    one.setSelectionModel(selectionModel)
    selectionModel2 = QItemSelectionModel()
    other.setSelectionModel(selectionModel2)

  def test_set_header(self) -> None:
    """What 'setHeader' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setHeader(QHeaderView *header)
    header = QHeaderView(Qt.Orientation.Horizontal)
    one.setHeader(header)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    header2 = QHeaderView(Qt.Orientation.Horizontal)
    other.setHeader(header2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_auto_expand_delay(self) -> None:
    """What 'setAutoExpandDelay' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setAutoExpandDelay(int delay)
    one.setAutoExpandDelay(2)
    self.assertAnswer(one.autoExpandDelay(), 2)
    other.setAutoExpandDelay(3)
    self.assertAnswer(other.autoExpandDelay(), 3)

  def test_set_indentation(self) -> None:
    """What 'setIndentation' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setIndentation(int i)
    one.setIndentation(2)
    self.assertAnswer(one.indentation(), 2)
    other.setIndentation(3)
    self.assertAnswer(other.indentation(), 3)

  def test_set_root_is_decorated(self) -> None:
    """What 'setRootIsDecorated' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setRootIsDecorated(bool show)
    one.setRootIsDecorated(True)
    other.setRootIsDecorated(False)
    self.assertAnswer(other.rootIsDecorated(), False)

  def test_set_uniform_row_heights(self) -> None:
    """What 'setUniformRowHeights' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setUniformRowHeights(bool uniform)
    one.setUniformRowHeights(True)
    self.assertAnswer(one.uniformRowHeights(), True)
    other.setUniformRowHeights(False)

  def test_set_items_expandable(self) -> None:
    """What 'setItemsExpandable' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setItemsExpandable(bool enable)
    one.setItemsExpandable(True)
    other.setItemsExpandable(False)
    self.assertAnswer(other.itemsExpandable(), False)

  def test_set_expands_on_double_click(self) -> None:
    """What 'setExpandsOnDoubleClick' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setExpandsOnDoubleClick(bool enable)
    one.setExpandsOnDoubleClick(True)
    other.setExpandsOnDoubleClick(False)
    self.assertAnswer(other.expandsOnDoubleClick(), False)

  def test_set_column_width(self) -> None:
    """What 'setColumnWidth' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setColumnWidth(int column, int width)
    one.setColumnWidth(2, 3)
    other.setColumnWidth(3, 5)

  def test_set_column_hidden(self) -> None:
    """What 'setColumnHidden' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setColumnHidden(int column, bool hide)
    one.setColumnHidden(2, True)
    other.setColumnHidden(3, False)

  def test_set_header_hidden(self) -> None:
    """What 'setHeaderHidden' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setHeaderHidden(bool hide)
    one.setHeaderHidden(True)
    self.assertAnswer(one.isHeaderHidden(), True)
    other.setHeaderHidden(False)

  def test_set_row_hidden(self) -> None:
    """What 'setRowHidden' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setRowHidden(int row, const QModelIndex &parent, bool
    #      hide)
    one.setRowHidden(2, QModelIndex(), True)
    other.setRowHidden(3, QModelIndex(), False)

  def test_set_first_column_spanned(self) -> None:
    """What 'setFirstColumnSpanned' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setFirstColumnSpanned(int row, const QModelIndex
    #      &parent, bool span)
    one.setFirstColumnSpanned(2, QModelIndex(), True)
    other.setFirstColumnSpanned(3, QModelIndex(), False)

  def test_set_expanded(self) -> None:
    """What 'setExpanded' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setExpanded(const QModelIndex &index, bool expand)
    one.setExpanded(QModelIndex(), True)
    other.setExpanded(QModelIndex(), False)

  def test_set_sorting_enabled(self) -> None:
    """What 'setSortingEnabled' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setSortingEnabled(bool enable)
    one.setSortingEnabled(True)
    self.assertAnswer(one.isSortingEnabled(), True)
    other.setSortingEnabled(False)

  def test_set_animated(self) -> None:
    """What 'setAnimated' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setAnimated(bool enable)
    one.setAnimated(True)
    self.assertAnswer(one.isAnimated(), True)
    other.setAnimated(False)

  def test_set_all_columns_show_focus(self) -> None:
    """What 'setAllColumnsShowFocus' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setAllColumnsShowFocus(bool enable)
    one.setAllColumnsShowFocus(True)
    self.assertAnswer(one.allColumnsShowFocus(), True)
    other.setAllColumnsShowFocus(False)

  def test_set_word_wrap(self) -> None:
    """What 'setWordWrap' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setWordWrap(bool on)
    one.setWordWrap(True)
    self.assertAnswer(one.wordWrap(), True)
    other.setWordWrap(False)

  def test_set_tree_position(self) -> None:
    """What 'setTreePosition' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setTreePosition(int logicalIndex)
    one.setTreePosition(2)
    self.assertAnswer(one.treePosition(), 2)
    other.setTreePosition(3)
    self.assertAnswer(other.treePosition(), 3)

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QTreeView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags command)
    one.setSelection(
        QRect(2, 3, 40, 30), QItemSelectionModel.SelectionFlags.Clear)
    other.setSelection(
        QRect(-5, 10, 25, 15),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_made(self) -> None:
    """What a new QTreeView answers."""
    #  QTreeView::QTreeView(QWidget *parent)
    parent = QWidget()
    made = QTreeView(parent)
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
    made = QTreeView(parent2)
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
    made = QTreeView()

  def test_reset_indentation(self) -> None:
    """What 'resetIndentation' answers."""
    one, other = self.one, self.other
    #  void QTreeView::resetIndentation()
    one.resetIndentation()
    other.resetIndentation()

  def test_keyboard_search(self) -> None:
    """What 'keyboardSearch' answers."""
    one, other = self.one, self.other
    #  void QTreeView::keyboardSearch(const QString &search)
    one.keyboardSearch('Hello World')
    other.keyboardSearch('abcdefgh')

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QTreeView::scrollTo(const QModelIndex &index, ScrollHint hint)
    one.scrollTo(QModelIndex(), QAbstractItemView.ScrollHint.PositionAtTop)
    other.scrollTo(
        QModelIndex(), QAbstractItemView.ScrollHint.PositionAtCenter)
    one.scrollTo(QModelIndex())

  def test_do_items_layout(self) -> None:
    """What 'doItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QTreeView::doItemsLayout()
    one.doItemsLayout()
    other.doItemsLayout()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QTreeView::reset()
    one.reset()
    other.reset()

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeView::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    one.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    one.dataChanged(QModelIndex(), QModelIndex())

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QTreeView::selectAll()
    one.selectAll()
    other.selectAll()

  def test_expanded(self) -> None:
    """What 'expanded' answers."""
    one, other = self.one, self.other
    #  void QTreeView::expanded(const QModelIndex &index)
    self.assertEmits(one.expanded, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.expanded, (QModelIndex(),), (QModelIndex(),))

  def test_collapsed(self) -> None:
    """What 'collapsed' answers."""
    one, other = self.one, self.other
    #  void QTreeView::collapsed(const QModelIndex &index)
    self.assertEmits(one.collapsed, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(other.collapsed, (QModelIndex(),), (QModelIndex(),))

  def test_hide_column(self) -> None:
    """What 'hideColumn' answers."""
    one, other = self.one, self.other
    #  void QTreeView::hideColumn(int column)
    one.hideColumn(2)
    other.hideColumn(3)

  def test_show_column(self) -> None:
    """What 'showColumn' answers."""
    one, other = self.one, self.other
    #  void QTreeView::showColumn(int column)
    one.showColumn(2)
    other.showColumn(3)

  def test_expand(self) -> None:
    """What 'expand' answers."""
    one, other = self.one, self.other
    #  void QTreeView::expand(const QModelIndex &index)
    one.expand(QModelIndex())
    other.expand(QModelIndex())

  def test_collapse(self) -> None:
    """What 'collapse' answers."""
    one, other = self.one, self.other
    #  void QTreeView::collapse(const QModelIndex &index)
    one.collapse(QModelIndex())
    other.collapse(QModelIndex())

  def test_resize_column_to_contents(self) -> None:
    """What 'resizeColumnToContents' answers."""
    one, other = self.one, self.other
    #  void QTreeView::resizeColumnToContents(int column)
    one.resizeColumnToContents(2)
    other.resizeColumnToContents(3)

  def test_sort_by_column(self) -> None:
    """What 'sortByColumn' answers."""
    one, other = self.one, self.other
    #  void QTreeView::sortByColumn(int column, Qt::SortOrder order)
    one.sortByColumn(2, Qt.SortOrder.DescendingOrder)
    other.sortByColumn(3, Qt.SortOrder.DescendingOrder)

  def test_expand_all(self) -> None:
    """What 'expandAll' answers."""
    one, other = self.one, self.other
    #  void QTreeView::expandAll()
    one.expandAll()
    other.expandAll()

  def test_expand_recursively(self) -> None:
    """What 'expandRecursively' answers."""
    one, other = self.one, self.other
    #  void QTreeView::expandRecursively(const QModelIndex &index, int depth)
    one.expandRecursively(QModelIndex(), 2)
    other.expandRecursively(QModelIndex(), 3)
    one.expandRecursively(QModelIndex())

  def test_collapse_all(self) -> None:
    """What 'collapseAll' answers."""
    one, other = self.one, self.other
    #  void QTreeView::collapseAll()
    one.collapseAll()
    other.collapseAll()

  def test_expand_to_depth(self) -> None:
    """What 'expandToDepth' answers."""
    one, other = self.one, self.other
    #  void QTreeView::expandToDepth(int depth)
    one.expandToDepth(2)
    other.expandToDepth(3)

  def test_column_resized(self) -> None:
    """What 'columnResized' answers."""
    one, other = self.one, self.other
    #  void QTreeView::columnResized(int column, int oldSize, int newSize)
    one.columnResized(2, 3, 5)
    other.columnResized(3, 5, 7)

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeView::columnCountChanged(int oldCount, int newCount)
    one.columnCountChanged(2, 3)
    other.columnCountChanged(3, 5)

  def test_column_moved(self) -> None:
    """What 'columnMoved' answers."""
    one, other = self.one, self.other
    #  void QTreeView::columnMoved()
    one.columnMoved()
    other.columnMoved()

  def test_reexpand(self) -> None:
    """What 'reexpand' answers."""
    one, other = self.one, self.other
    #  void QTreeView::reexpand()
    one.reexpand()
    other.reexpand()

  def test_rows_removed(self) -> None:
    """What 'rowsRemoved' answers."""
    one, other = self.one, self.other
    #  void QTreeView::rowsRemoved(const QModelIndex &parent, int first, int
    #      last)
    one.rowsRemoved(QModelIndex(), 2, 3)
    other.rowsRemoved(QModelIndex(), 3, 5)

  def test_vertical_scrollbar_value_changed(self) -> None:
    """What 'verticalScrollbarValueChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeView::verticalScrollbarValueChanged(int value)
    one.verticalScrollbarValueChanged(2)
    other.verticalScrollbarValueChanged(3)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QTreeView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QTreeView::rowsInserted(const QModelIndex &parent, int start, int
    #      end)
    one.rowsInserted(QModelIndex(), 2, 3)
    other.rowsInserted(QModelIndex(), 3, 5)

  def test_rows_about_to_be_removed(self) -> None:
    """What 'rowsAboutToBeRemoved' answers."""
    one, other = self.one, self.other
    #  void QTreeView::rowsAboutToBeRemoved(const QModelIndex &parent, int
    #      start, int end)
    one.rowsAboutToBeRemoved(QModelIndex(), 2, 3)
    self.assertAnswer(one.state(), QAbstractItemView.State.CollapsingState)
    other.rowsAboutToBeRemoved(QModelIndex(), 3, 5)
    self.assertAnswer(other.state(), QAbstractItemView.State.CollapsingState)

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTreeView::moveCursor(CursorAction cursorAction,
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

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_draw_tree(self) -> None:
    """What 'drawTree' answers."""
    one, other = self.one, self.other
    #  void QTreeView::drawTree(QPainter *painter, const QRegion &region)
    #      const
    painter = QPainter(QPixmap(40, 30))
    one.drawTree(painter, QRegion(QRect(2, 3, 40, 30)))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawTree(painter2, QRegion(QRect(-5, 10, 25, 15)))

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::mousePressEvent(QMouseEvent *event)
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

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::mouseReleaseEvent(QMouseEvent *event)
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
    #  void QTreeView::mouseDoubleClickEvent(QMouseEvent *event)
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

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::mouseMoveEvent(QMouseEvent *event)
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

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QTreeView::dragMoveEvent(QDragMoveEvent *event)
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

  def test_viewport_event(self) -> None:
    """What 'viewportEvent' answers."""
    one, other = self.one, self.other
    #  bool QTreeView::viewportEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)

  def test_update_geometries(self) -> None:
    """What 'updateGeometries' answers."""
    one, other = self.one, self.other
    #  void QTreeView::updateGeometries()
    one.updateGeometries()
    other.updateGeometries()

  def test_horizontal_scrollbar_action(self) -> None:
    """What 'horizontalScrollbarAction' answers."""
    one, other = self.one, self.other
    #  void QTreeView::horizontalScrollbarAction(int action)
    one.horizontalScrollbarAction(2)
    other.horizontalScrollbarAction(3)

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeView::selectionChanged(const QItemSelection &selected, const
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
    #  void QTreeView::currentChanged(const QModelIndex &current, const
    #      QModelIndex &previous)
    one.currentChanged(QModelIndex(), QModelIndex())
    other.currentChanged(QModelIndex(), QModelIndex())

class TestQTreeViewOfQt(TestQTreeView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
