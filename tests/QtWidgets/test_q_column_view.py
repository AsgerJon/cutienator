"""
TestQColumnView asks each function of QColumnView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QItemSelection, QItemSelectionModel, QList
from cutienator.QtCore import QModelIndex, QPoint, QRect, QSize, QStringList
from cutienator.QtCore import QStringListModel, Qt
from cutienator.QtGui import QRegion, QResizeEvent
from cutienator.QtWidgets import QAbstractItemView, QApplication, QColumnView
from cutienator.QtWidgets import QListView, QWidget

from tests.charon_test import CharonTest


class TestQColumnView(CharonTest):
  """The functions of QColumnView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColumnView()
    self.other = QColumnView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QColumnView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QColumnView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QColumnView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QColumnView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QColumnView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QColumnView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_index_at(self) -> None:
    """What 'indexAt' answers."""
    one, other = self.one, self.other
    #  QModelIndex QColumnView::indexAt(const QPoint &point) const
    self.assertAnswer(one.indexAt(QPoint(3, -4)), QModelIndex())
    self.assertAnswer(other.indexAt(QPoint(-7, 5)), QModelIndex())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QColumnView::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(256, 192))
    self.assertAnswer(other.sizeHint(), QSize(256, 192))

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    one, other = self.one, self.other
    #  QRect QColumnView::visualRect(const QModelIndex &index) const
    self.assertAnswer(one.visualRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.visualRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_resize_grips_visible(self) -> None:
    """What 'resizeGripsVisible' answers."""
    one, other = self.one, self.other
    #  bool QColumnView::resizeGripsVisible() const
    self.assertAnswer(one.resizeGripsVisible(), True)
    self.assertAnswer(other.resizeGripsVisible(), True)

  def test_is_preview_column_visible(self) -> None:
    """What 'isPreviewColumnVisible' answers."""
    one, other = self.one, self.other
    #  bool QColumnView::isPreviewColumnVisible() const
    self.assertAnswer(one.isPreviewColumnVisible(), True)
    self.assertAnswer(other.isPreviewColumnVisible(), True)

  def test_preview_widget(self) -> None:
    """What 'previewWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QColumnView::previewWidget() const
    self.assertIsNone(one.previewWidget())
    self.assertIsNone(other.previewWidget())

  def test_column_widths(self) -> None:
    """What 'columnWidths' answers."""
    one, other = self.one, self.other
    #  QList<int> QColumnView::columnWidths() const
    self.assertAnswer(one.columnWidths(), QList[int]([]))
    self.assertAnswer(other.columnWidths(), QList[int]([]))

  def test_is_index_hidden(self) -> None:
    """What 'isIndexHidden' answers."""
    one, other = self.one, self.other
    #  bool QColumnView::isIndexHidden(const QModelIndex &index) const
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(one.isIndexHidden(QModelIndex()), False)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), False)

  def test_visual_region_for_selection(self) -> None:
    """What 'visualRegionForSelection' answers."""
    one, other = self.one, self.other
    #  QRegion QColumnView::visualRegionForSelection(const QItemSelection
    #      &selection) const
    self.assertAnswer(
        one.visualRegionForSelection(
            QItemSelection(QModelIndex(), QModelIndex())),
        QRegion())
    self.assertAnswer(
        other.visualRegionForSelection(
            QItemSelection(QModelIndex(), QModelIndex())),
        QRegion())

  def test_horizontal_offset(self) -> None:
    """What 'horizontalOffset' answers."""
    one, other = self.one, self.other
    #  int QColumnView::horizontalOffset() const
    self.assertAnswer(one.horizontalOffset(), 0)
    self.assertAnswer(other.horizontalOffset(), 0)

  def test_vertical_offset(self) -> None:
    """What 'verticalOffset' answers."""
    one, other = self.one, self.other
    #  int QColumnView::verticalOffset() const
    self.assertAnswer(one.verticalOffset(), 0)
    self.assertAnswer(other.verticalOffset(), 0)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    self.assertAnswer(one.columnWidths(), QList[int]([256]))
    self.assertEqual(len(one.children()), 5)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)
    self.assertAnswer(other.columnWidths(), QList[int]([256]))
    self.assertEqual(len(other.children()), 5)

  def test_set_selection_model(self) -> None:
    """What 'setSelectionModel' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setSelectionModel(QItemSelectionModel
    #      *selectionModel)
    selectionModel = QItemSelectionModel()
    one.setSelectionModel(selectionModel)
    selectionModel2 = QItemSelectionModel()
    other.setSelectionModel(selectionModel2)

  def test_set_root_index(self) -> None:
    """What 'setRootIndex' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setRootIndex(const QModelIndex &index)
    one.setRootIndex(QModelIndex())
    other.setRootIndex(QModelIndex())

  def test_set_resize_grips_visible(self) -> None:
    """What 'setResizeGripsVisible' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setResizeGripsVisible(bool visible)
    one.setResizeGripsVisible(True)
    other.setResizeGripsVisible(False)
    self.assertAnswer(other.resizeGripsVisible(), False)

  def test_set_preview_column_visible(self) -> None:
    """What 'setPreviewColumnVisible' answers."""
    one = self.one
    #  void QColumnView::setPreviewColumnVisible(bool visible)
    one.setPreviewColumnVisible(True)

  def test_set_preview_widget(self) -> None:
    """What 'setPreviewWidget' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setPreviewWidget(QWidget *widget)
    widget = QWidget()
    one.setPreviewWidget(widget)
    self.assertEqual(len(one.children()), 5)
    widget2 = QWidget()
    other.setPreviewWidget(widget2)
    self.assertEqual(len(other.children()), 5)

  def test_set_column_widths(self) -> None:
    """What 'setColumnWidths' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setColumnWidths(const QList<int> &list)
    one.setColumnWidths(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setColumnWidths(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QColumnView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags command)
    one.setSelection(
        QRect(2, 3, 40, 30), QItemSelectionModel.SelectionFlags.Clear)
    other.setSelection(
        QRect(-5, 10, 25, 15),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_made(self) -> None:
    """What a new QColumnView answers."""
    #  QColumnView::QColumnView(QWidget *parent)
    parent = QWidget()
    made = QColumnView(parent)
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
    made = QColumnView(parent2)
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
    made = QColumnView()

  def test_update_preview_widget(self) -> None:
    """What 'updatePreviewWidget' answers."""
    one, other = self.one, self.other
    #  void QColumnView::updatePreviewWidget(const QModelIndex &index)
    self.assertEmits(
        one.updatePreviewWidget, (QModelIndex(),), (QModelIndex(),))
    self.assertEmits(
        other.updatePreviewWidget, (QModelIndex(),), (QModelIndex(),))

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QColumnView::scrollTo(const QModelIndex &index, ScrollHint hint)
    one.scrollTo(QModelIndex(), QAbstractItemView.ScrollHint.PositionAtTop)
    other.scrollTo(
        QModelIndex(), QAbstractItemView.ScrollHint.PositionAtCenter)
    one.scrollTo(QModelIndex())

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QColumnView::selectAll()
    one.selectAll()
    other.selectAll()

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  QModelIndex QColumnView::moveCursor(CursorAction cursorAction,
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

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QColumnView::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QColumnView::rowsInserted(const QModelIndex &parent, int start,
    #      int end)
    one.rowsInserted(QModelIndex(), 2, 3)
    other.rowsInserted(QModelIndex(), 3, 5)

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QColumnView::currentChanged(const QModelIndex &current, const
    #      QModelIndex &previous)
    one.currentChanged(QModelIndex(), QModelIndex())
    other.currentChanged(QModelIndex(), QModelIndex())

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QColumnView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_initialize_column(self) -> None:
    """What 'initializeColumn' answers."""
    one, other = self.one, self.other
    #  void QColumnView::initializeColumn(QAbstractItemView *column) const
    column = QListView()
    one.initializeColumn(column)
    column2 = QListView()
    other.initializeColumn(column2)

class TestQColumnViewOfQt(TestQColumnView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
