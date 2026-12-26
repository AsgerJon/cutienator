"""
TestQTableWidget asks each function of QTableWidget what Qt answers in C++.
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
from cutienator.QtWidgets import QAbstractItemView, QApplication
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem
from cutienator.QtWidgets import QTableWidgetSelectionRange, QWidget

from tests.charon_test import CharonTest


class TestQTableWidget(CharonTest):
  """The functions of QTableWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTableWidget()
    self.other = QTableWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTableWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTableWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTableWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTableWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTableWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTableWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::columnCount() const
    self.assertAnswer(one.columnCount(), 0)
    self.assertAnswer(other.columnCount(), 0)

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::row(const QTableWidgetItem *item) const
    item = QTableWidgetItem('Hello World')
    self.assertAnswer(one.row(item), -1)
    item2 = QTableWidgetItem('abcdefgh')
    self.assertAnswer(other.row(item2), -1)

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::column(const QTableWidgetItem *item) const
    item = QTableWidgetItem('Hello World')
    self.assertAnswer(one.column(item), -1)
    item2 = QTableWidgetItem('abcdefgh')
    self.assertAnswer(other.column(item2), -1)

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::item(int row, int column) const
    self.assertIsNone(one.item(2, 3))
    self.assertIsNone(other.item(3, 5))

  def test_items(self) -> None:
    """What 'items' answers."""
    one, other = self.one, self.other
    #  QList<QTableWidgetItem *> QTableWidget::items(const QMimeData *data)
    #      const
    data = QMimeData()
    self.assertEqual(len(one.items(data)), 0)
    data2 = QMimeData()
    self.assertEqual(len(other.items(data2)), 0)

  def test_index_from_item(self) -> None:
    """What 'indexFromItem' answers."""
    one, other = self.one, self.other
    #  QModelIndex QTableWidget::indexFromItem(const QTableWidgetItem *item)
    #      const
    item = QTableWidgetItem('Hello World')
    self.assertAnswer(one.indexFromItem(item), QModelIndex())
    item2 = QTableWidgetItem('abcdefgh')
    self.assertAnswer(other.indexFromItem(item2), QModelIndex())

  def test_item_from_index(self) -> None:
    """What 'itemFromIndex' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::itemFromIndex(const QModelIndex
    #      &index) const
    self.assertIsNone(one.itemFromIndex(QModelIndex()))
    self.assertIsNone(other.itemFromIndex(QModelIndex()))

  def test_vertical_header_item(self) -> None:
    """What 'verticalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::verticalHeaderItem(int row) const
    self.assertIsNone(one.verticalHeaderItem(2))
    self.assertIsNone(other.verticalHeaderItem(3))

  def test_horizontal_header_item(self) -> None:
    """What 'horizontalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::horizontalHeaderItem(int column) const
    self.assertIsNone(one.horizontalHeaderItem(2))
    self.assertIsNone(other.horizontalHeaderItem(3))

  def test_current_row(self) -> None:
    """What 'currentRow' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::currentRow() const
    self.assertAnswer(one.currentRow(), -1)
    self.assertAnswer(other.currentRow(), -1)

  def test_current_column(self) -> None:
    """What 'currentColumn' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::currentColumn() const
    self.assertAnswer(one.currentColumn(), -1)
    self.assertAnswer(other.currentColumn(), -1)

  def test_current_item(self) -> None:
    """What 'currentItem' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::currentItem() const
    self.assertIsNone(one.currentItem())
    self.assertIsNone(other.currentItem())

  def test_is_sorting_enabled(self) -> None:
    """What 'isSortingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTableWidget::isSortingEnabled() const
    self.assertAnswer(one.isSortingEnabled(), False)
    self.assertAnswer(other.isSortingEnabled(), False)

  def test_is_persistent_editor_open(self) -> None:
    """What 'isPersistentEditorOpen' answers."""
    one, other = self.one, self.other
    #  bool QTableWidget::isPersistentEditorOpen(QTableWidgetItem *item)
    #      const
    item = QTableWidgetItem('Hello World')
    self.assertAnswer(one.isPersistentEditorOpen(item), False)
    item2 = QTableWidgetItem('abcdefgh')
    self.assertAnswer(other.isPersistentEditorOpen(item2), False)
    item3 = QTableWidgetItem('Hello World')
    self.assertAnswer(one.isPersistentEditorOpen(item3), False)
    item4 = QTableWidgetItem('abcdefgh')
    self.assertAnswer(other.isPersistentEditorOpen(item4), False)

  def test_cell_widget(self) -> None:
    """What 'cellWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QTableWidget::cellWidget(int row, int column) const
    self.assertIsNone(one.cellWidget(2, 3))
    self.assertIsNone(other.cellWidget(3, 5))

  def test_selected_ranges(self) -> None:
    """What 'selectedRanges' answers."""
    one, other = self.one, self.other
    #  QList<QTableWidgetSelectionRange> QTableWidget::selectedRanges() const
    self.assertEqual(len(one.selectedRanges()), 0)
    self.assertEqual(len(other.selectedRanges()), 0)

  def test_selected_items(self) -> None:
    """What 'selectedItems' answers."""
    one, other = self.one, self.other
    #  QList<QTableWidgetItem *> QTableWidget::selectedItems() const
    self.assertEqual(len(one.selectedItems()), 0)
    self.assertEqual(len(other.selectedItems()), 0)

  def test_find_items(self) -> None:
    """What 'findItems' answers."""
    one, other = self.one, self.other
    #  QList<QTableWidgetItem *> QTableWidget::findItems(const QString &text,
    #      Qt::MatchFlags flags) const
    self.assertEqual(
        len(one.findItems('Hello World', Qt.MatchFlags.MatchContains)), 0)
    self.assertEqual(
        len(other.findItems('abcdefgh', Qt.MatchFlags.MatchRecursive)), 0)

  def test_visual_row(self) -> None:
    """What 'visualRow' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::visualRow(int logicalRow) const
    self.assertAnswer(one.visualRow(2), -1)
    self.assertAnswer(other.visualRow(3), -1)

  def test_visual_column(self) -> None:
    """What 'visualColumn' answers."""
    one, other = self.one, self.other
    #  int QTableWidget::visualColumn(int logicalColumn) const
    self.assertAnswer(one.visualColumn(2), -1)
    self.assertAnswer(other.visualColumn(3), -1)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::itemAt(const QPoint &p) const
    self.assertIsNone(one.itemAt(QPoint(3, -4)))
    self.assertIsNone(other.itemAt(QPoint(-7, 5)))
    #  QTableWidgetItem *QTableWidget::itemAt(int x, int y) const
    self.assertIsNone(one.itemAt(2, 3))
    self.assertIsNone(other.itemAt(3, 5))

  def test_visual_item_rect(self) -> None:
    """What 'visualItemRect' answers."""
    one, other = self.one, self.other
    #  QRect QTableWidget::visualItemRect(const QTableWidgetItem *item) const
    item = QTableWidgetItem('Hello World')
    self.assertAnswer(one.visualItemRect(item), QRect(0, 0, 0, 0))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertAnswer(other.visualItemRect(item2), QRect(0, 0, 0, 0))

  def test_item_prototype(self) -> None:
    """What 'itemPrototype' answers."""
    one, other = self.one, self.other
    #  const QTableWidgetItem *QTableWidget::itemPrototype() const
    self.assertIsNone(one.itemPrototype())
    self.assertIsNone(other.itemPrototype())

  def test_supported_drag_actions(self) -> None:
    """What 'supportedDragActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QTableWidget::supportedDragActions() const
    self.assertAnswer(
        one.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDragActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_mime_types(self) -> None:
    """What 'mimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QTableWidget::mimeTypes() const
    self.assertAnswer(
        one.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))
    self.assertAnswer(
        other.mimeTypes(),
        QStringList(['application/x-qabstractitemmodeldatalist']))

  def test_mime_data(self) -> None:
    """What 'mimeData' answers."""
    one, other = self.one, self.other
    #  QMimeData *QTableWidget::mimeData(const QList<QTableWidgetItem *>
    #      &items) const
    self.assertIs(
        type(
            one.mimeData(
                QList[QTableWidgetItem](
                    [QTableWidgetItem(), QTableWidgetItem()]))),
        QMimeData)
    self.assertIs(
        type(
            other.mimeData(
                QList[QTableWidgetItem](
                    [QTableWidgetItem(), QTableWidgetItem()]))),
        QMimeData)

  def test_supported_drop_actions(self) -> None:
    """What 'supportedDropActions' answers."""
    one, other = self.one, self.other
    #  Qt::DropActions QTableWidget::supportedDropActions() const
    self.assertAnswer(
        one.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)
    self.assertAnswer(
        other.supportedDropActions(),
        Qt.DropActions.CopyAction | Qt.DropActions.MoveAction)

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setRowCount(int rows)
    one.setRowCount(2)
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.viewportSizeHint(), QSize(100, 90))
    other.setRowCount(3)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(other.viewportSizeHint(), QSize(100, 120))

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setColumnCount(int columns)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)

  def test_set_item(self) -> None:
    """What 'setItem' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setItem(int row, int column, QTableWidgetItem
    #      *item)
    item = QTableWidgetItem('Hello World')
    one.setItem(2, 3, item)
    item2 = QTableWidgetItem('abcdefgh')
    other.setItem(3, 5, item2)

  def test_set_vertical_header_item(self) -> None:
    """What 'setVerticalHeaderItem' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setVerticalHeaderItem(int row, QTableWidgetItem
    #      *item)
    item = QTableWidgetItem('Hello World')
    one.setVerticalHeaderItem(2, item)
    item2 = QTableWidgetItem('abcdefgh')
    other.setVerticalHeaderItem(3, item2)

  def test_set_horizontal_header_item(self) -> None:
    """What 'setHorizontalHeaderItem' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setHorizontalHeaderItem(int column,
    #      QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    one.setHorizontalHeaderItem(2, item)
    item2 = QTableWidgetItem('abcdefgh')
    other.setHorizontalHeaderItem(3, item2)

  def test_set_vertical_header_labels(self) -> None:
    """What 'setVerticalHeaderLabels' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setVerticalHeaderLabels(const QStringList &labels)
    one.setVerticalHeaderLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setVerticalHeaderLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_horizontal_header_labels(self) -> None:
    """What 'setHorizontalHeaderLabels' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setHorizontalHeaderLabels(const QStringList
    #      &labels)
    one.setHorizontalHeaderLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setHorizontalHeaderLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_current_item(self) -> None:
    """What 'setCurrentItem' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setCurrentItem(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    one.setCurrentItem(item)
    item2 = QTableWidgetItem('abcdefgh')
    other.setCurrentItem(item2)
    #  void QTableWidget::setCurrentItem(QTableWidgetItem *item,
    #      QItemSelectionModel::SelectionFlags command)
    item3 = QTableWidgetItem('Hello World')
    one.setCurrentItem(item3, QItemSelectionModel.SelectionFlags.Clear)
    item4 = QTableWidgetItem('abcdefgh')
    other.setCurrentItem(
        item4, QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_set_current_cell(self) -> None:
    """What 'setCurrentCell' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setCurrentCell(int row, int column)
    one.setCurrentCell(2, 3)
    other.setCurrentCell(3, 5)
    #  void QTableWidget::setCurrentCell(int row, int column,
    #      QItemSelectionModel::SelectionFlags command)
    one.setCurrentCell(2, 3, QItemSelectionModel.SelectionFlags.Clear)
    other.setCurrentCell(
        3, 5, QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_set_sorting_enabled(self) -> None:
    """What 'setSortingEnabled' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setSortingEnabled(bool enable)
    one.setSortingEnabled(True)
    self.assertAnswer(one.isSortingEnabled(), True)
    other.setSortingEnabled(False)

  def test_set_cell_widget(self) -> None:
    """What 'setCellWidget' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setCellWidget(int row, int column, QWidget *widget)
    widget = QWidget()
    one.setCellWidget(2, 3, widget)
    widget2 = QWidget()
    other.setCellWidget(3, 5, widget2)

  def test_set_range_selected(self) -> None:
    """What 'setRangeSelected' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setRangeSelected(const QTableWidgetSelectionRange
    #      &range, bool select)
    one.setRangeSelected(QTableWidgetSelectionRange(2, 3, 5, 7), True)
    other.setRangeSelected(QTableWidgetSelectionRange(), False)

  def test_set_item_prototype(self) -> None:
    """What 'setItemPrototype' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setItemPrototype(const QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    one.setItemPrototype(item)
    item2 = QTableWidgetItem('abcdefgh')
    other.setItemPrototype(item2)

  def test_set_supported_drag_actions(self) -> None:
    """What 'setSupportedDragActions' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::setSupportedDragActions(Qt::DropActions actions)
    one.setSupportedDragActions(Qt.DropActions.CopyAction)
    self.assertAnswer(one.supportedDragActions(), Qt.DropActions.CopyAction)
    other.setSupportedDragActions(Qt.DropActions.TargetMoveAction)
    self.assertAnswer(
        other.supportedDragActions(), Qt.DropActions.TargetMoveAction)

  def test_made(self) -> None:
    """What a new QTableWidget answers."""
    #  QTableWidget::QTableWidget(QWidget *parent)
    parent = QWidget()
    made = QTableWidget(parent)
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
    made = QTableWidget(parent2)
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
    made = QTableWidget()
    #  QTableWidget::QTableWidget(int rows, int columns, QWidget *parent)
    parent3 = QWidget()
    made = QTableWidget(2, 3, parent3)
    self.assertAnswer(made.rowCount(), 2)
    self.assertAnswer(made.columnCount(), 3)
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
    parent4 = QWidget()
    made = QTableWidget(3, 5, parent4)
    self.assertAnswer(made.rowCount(), 3)
    self.assertAnswer(made.columnCount(), 5)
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
    made = QTableWidget(2, 3)
    self.assertAnswer(made.rowCount(), 2)
    self.assertAnswer(made.columnCount(), 3)

  def test_take_item(self) -> None:
    """What 'takeItem' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::takeItem(int row, int column)
    self.assertIsNone(one.takeItem(2, 3))
    self.assertIsNone(other.takeItem(3, 5))

  def test_take_vertical_header_item(self) -> None:
    """What 'takeVerticalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::takeVerticalHeaderItem(int row)
    self.assertIsNone(one.takeVerticalHeaderItem(2))
    self.assertIsNone(other.takeVerticalHeaderItem(3))

  def test_take_horizontal_header_item(self) -> None:
    """What 'takeHorizontalHeaderItem' answers."""
    one, other = self.one, self.other
    #  QTableWidgetItem *QTableWidget::takeHorizontalHeaderItem(int column)
    self.assertIsNone(one.takeHorizontalHeaderItem(2))
    self.assertIsNone(other.takeHorizontalHeaderItem(3))

  def test_sort_items(self) -> None:
    """What 'sortItems' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::sortItems(int column, Qt::SortOrder order)
    one.sortItems(2, Qt.SortOrder.DescendingOrder)
    other.sortItems(3, Qt.SortOrder.DescendingOrder)
    one.sortItems(2)

  def test_edit_item(self) -> None:
    """What 'editItem' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::editItem(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    one.editItem(item)
    item2 = QTableWidgetItem('abcdefgh')
    other.editItem(item2)

  def test_open_persistent_editor(self) -> None:
    """What 'openPersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::openPersistentEditor(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    one.openPersistentEditor(item)
    item2 = QTableWidgetItem('abcdefgh')
    other.openPersistentEditor(item2)

  def test_close_persistent_editor(self) -> None:
    """What 'closePersistentEditor' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::closePersistentEditor(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    one.closePersistentEditor(item)
    item2 = QTableWidgetItem('abcdefgh')
    other.closePersistentEditor(item2)

  def test_remove_cell_widget(self) -> None:
    """What 'removeCellWidget' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::removeCellWidget(int row, int column)
    one.removeCellWidget(2, 3)
    other.removeCellWidget(3, 5)

  def test_scroll_to_item(self) -> None:
    """What 'scrollToItem' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::scrollToItem(const QTableWidgetItem *item,
    #      QAbstractItemView::ScrollHint hint)
    item = QTableWidgetItem('Hello World')
    one.scrollToItem(item, QAbstractItemView.ScrollHint.PositionAtTop)
    item2 = QTableWidgetItem('abcdefgh')
    other.scrollToItem(item2, QAbstractItemView.ScrollHint.PositionAtCenter)
    item3 = QTableWidgetItem('Hello World')
    one.scrollToItem(item3)

  def test_insert_row(self) -> None:
    """What 'insertRow' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::insertRow(int row)
    one.insertRow(2)
    other.insertRow(3)

  def test_insert_column(self) -> None:
    """What 'insertColumn' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::insertColumn(int column)
    one.insertColumn(2)
    other.insertColumn(3)

  def test_remove_row(self) -> None:
    """What 'removeRow' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::removeRow(int row)
    one.removeRow(2)
    other.removeRow(3)

  def test_remove_column(self) -> None:
    """What 'removeColumn' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::removeColumn(int column)
    one.removeColumn(2)
    other.removeColumn(3)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::clear()
    one.clear()
    other.clear()

  def test_clear_contents(self) -> None:
    """What 'clearContents' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::clearContents()
    one.clearContents()
    other.clearContents()

  def test_item_pressed(self) -> None:
    """What 'itemPressed' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemPressed(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    self.assertEmits(one.itemPressed, (item,), (item,))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(other.itemPressed, (item2,), (item2,))

  def test_item_clicked(self) -> None:
    """What 'itemClicked' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemClicked(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    self.assertEmits(one.itemClicked, (item,), (item,))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(other.itemClicked, (item2,), (item2,))

  def test_item_double_clicked(self) -> None:
    """What 'itemDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemDoubleClicked(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    self.assertEmits(one.itemDoubleClicked, (item,), (item,))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(other.itemDoubleClicked, (item2,), (item2,))

  def test_item_activated(self) -> None:
    """What 'itemActivated' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemActivated(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    self.assertEmits(one.itemActivated, (item,), (item,))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(other.itemActivated, (item2,), (item2,))

  def test_item_entered(self) -> None:
    """What 'itemEntered' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemEntered(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    self.assertEmits(one.itemEntered, (item,), (item,))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(other.itemEntered, (item2,), (item2,))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemChanged(QTableWidgetItem *item)
    item = QTableWidgetItem('Hello World')
    self.assertEmits(one.itemChanged, (item,), (item,))
    item2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(other.itemChanged, (item2,), (item2,))

  def test_current_item_changed(self) -> None:
    """What 'currentItemChanged' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::currentItemChanged(QTableWidgetItem *current,
    #      QTableWidgetItem *previous)
    current = QTableWidgetItem('Hello World')
    previous = QTableWidgetItem('Hello World')
    self.assertEmits(
        one.currentItemChanged, (current, previous), (current, previous))
    current2 = QTableWidgetItem('abcdefgh')
    previous2 = QTableWidgetItem('abcdefgh')
    self.assertEmits(
        other.currentItemChanged,
        (current2, previous2),
        (current2, previous2))

  def test_item_selection_changed(self) -> None:
    """What 'itemSelectionChanged' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::itemSelectionChanged()
    self.assertEmits(one.itemSelectionChanged, (), ())
    self.assertEmits(other.itemSelectionChanged, (), ())

  def test_cell_pressed(self) -> None:
    """What 'cellPressed' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::cellPressed(int row, int column)
    self.assertEmits(one.cellPressed, (2, 3), (2, 3))
    self.assertEmits(other.cellPressed, (3, 5), (3, 5))

  def test_cell_clicked(self) -> None:
    """What 'cellClicked' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::cellClicked(int row, int column)
    self.assertEmits(one.cellClicked, (2, 3), (2, 3))
    self.assertEmits(other.cellClicked, (3, 5), (3, 5))

  def test_cell_double_clicked(self) -> None:
    """What 'cellDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::cellDoubleClicked(int row, int column)
    self.assertEmits(one.cellDoubleClicked, (2, 3), (2, 3))
    self.assertEmits(other.cellDoubleClicked, (3, 5), (3, 5))

  def test_cell_activated(self) -> None:
    """What 'cellActivated' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::cellActivated(int row, int column)
    self.assertEmits(one.cellActivated, (2, 3), (2, 3))
    self.assertEmits(other.cellActivated, (3, 5), (3, 5))

  def test_cell_entered(self) -> None:
    """What 'cellEntered' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::cellEntered(int row, int column)
    self.assertEmits(one.cellEntered, (2, 3), (2, 3))
    self.assertEmits(other.cellEntered, (3, 5), (3, 5))

  def test_cell_changed(self) -> None:
    """What 'cellChanged' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::cellChanged(int row, int column)
    self.assertEmits(one.cellChanged, (2, 3), (2, 3))
    self.assertEmits(other.cellChanged, (3, 5), (3, 5))

  def test_current_cell_changed(self) -> None:
    """What 'currentCellChanged' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::currentCellChanged(int currentRow, int
    #      currentColumn, int previousRow, int previousColumn)
    self.assertEmits(one.currentCellChanged, (2, 3, 5, 7), (2, 3, 5, 7))
    self.assertEmits(other.currentCellChanged, (3, 5, 7, 2), (3, 5, 7, 2))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QTableWidget::event(QEvent *e)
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
    #  bool QTableWidget::dropMimeData(int row, int column, const QMimeData
    #      *data, Qt::DropAction action)
    data = QMimeData()
    self.assertAnswer(
        one.dropMimeData(2, 3, data, Qt.DropAction.CopyAction), False)
    data2 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(3, 5, data2, Qt.DropAction.TargetMoveAction),
        False)
    data3 = QMimeData()
    self.assertAnswer(
        one.dropMimeData(5, 7, data3, Qt.DropAction.LinkAction), False)
    data4 = QMimeData()
    self.assertAnswer(
        other.dropMimeData(7, 2, data4, Qt.DropAction.MoveAction), False)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QTableWidget::dropEvent(QDropEvent *event)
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

class TestQTableWidgetOfQt(TestQTableWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
