"""
TestQHeaderView asks each function of QHeaderView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QItemSelection
from cutienator.QtCore import QItemSelectionModel, QList, QModelIndex, QPoint
from cutienator.QtCore import QPointF, QRect, QSize, QStringList
from cutienator.QtCore import QStringListModel, Qt
from cutienator.QtGui import QMouseEvent, QPaintEvent, QPainter, QPixmap
from cutienator.QtGui import QRegion
from cutienator.QtWidgets import QAbstractItemView, QApplication, QHeaderView
from cutienator.QtWidgets import QStyleOptionFrame, QStyleOptionHeader
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQHeaderView(CharonTest):
  """The functions of QHeaderView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHeaderView(Qt.Orientation.Horizontal)
    self.other = QHeaderView(Qt.Orientation.Vertical)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHeaderView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHeaderView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QHeaderView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHeaderView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHeaderView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHeaderView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QHeaderView::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::offset() const
    self.assertAnswer(one.offset(), 0)
    self.assertAnswer(other.offset(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QHeaderView::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(), QSize(-1, -1))

  def test_section_size_hint(self) -> None:
    """What 'sectionSizeHint' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::sectionSizeHint(int logicalIndex) const
    self.assertAnswer(one.sectionSizeHint(2), -1)
    self.assertAnswer(other.sectionSizeHint(3), -1)

  def test_visual_index_at(self) -> None:
    """What 'visualIndexAt' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::visualIndexAt(int position) const
    self.assertAnswer(one.visualIndexAt(2), -1)
    self.assertAnswer(other.visualIndexAt(3), -1)

  def test_logical_index_at(self) -> None:
    """What 'logicalIndexAt' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::logicalIndexAt(int position) const
    self.assertAnswer(one.logicalIndexAt(2), -1)
    self.assertAnswer(other.logicalIndexAt(3), -1)
    #  int QHeaderView::logicalIndexAt(int x, int y) const
    self.assertAnswer(one.logicalIndexAt(2, 3), -1)
    self.assertAnswer(other.logicalIndexAt(3, 5), -1)
    #  int QHeaderView::logicalIndexAt(const QPoint &pos) const
    self.assertAnswer(one.logicalIndexAt(QPoint(3, -4)), -1)
    self.assertAnswer(other.logicalIndexAt(QPoint(-7, 5)), -1)

  def test_section_size(self) -> None:
    """What 'sectionSize' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::sectionSize(int logicalIndex) const
    self.assertAnswer(one.sectionSize(2), 0)
    self.assertAnswer(other.sectionSize(3), 0)

  def test_section_position(self) -> None:
    """What 'sectionPosition' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::sectionPosition(int logicalIndex) const
    self.assertAnswer(one.sectionPosition(2), -1)
    self.assertAnswer(other.sectionPosition(3), -1)

  def test_section_viewport_position(self) -> None:
    """What 'sectionViewportPosition' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::sectionViewportPosition(int logicalIndex) const
    self.assertAnswer(one.sectionViewportPosition(2), -1)
    self.assertAnswer(other.sectionViewportPosition(3), -1)

  def test_is_section_hidden(self) -> None:
    """What 'isSectionHidden' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::isSectionHidden(int logicalIndex) const
    self.assertAnswer(one.isSectionHidden(2), False)
    self.assertAnswer(other.isSectionHidden(3), False)
    self.assertAnswer(one.isSectionHidden(5), False)
    self.assertAnswer(other.isSectionHidden(7), False)

  def test_hidden_section_count(self) -> None:
    """What 'hiddenSectionCount' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::hiddenSectionCount() const
    self.assertAnswer(one.hiddenSectionCount(), 0)
    self.assertAnswer(other.hiddenSectionCount(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_visual_index(self) -> None:
    """What 'visualIndex' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::visualIndex(int logicalIndex) const
    self.assertAnswer(one.visualIndex(2), -1)
    self.assertAnswer(other.visualIndex(3), -1)

  def test_logical_index(self) -> None:
    """What 'logicalIndex' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::logicalIndex(int visualIndex) const
    self.assertAnswer(one.logicalIndex(2), -1)
    self.assertAnswer(other.logicalIndex(3), -1)

  def test_sections_movable(self) -> None:
    """What 'sectionsMovable' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::sectionsMovable() const
    self.assertAnswer(one.sectionsMovable(), False)
    self.assertAnswer(other.sectionsMovable(), False)

  def test_is_first_section_movable(self) -> None:
    """What 'isFirstSectionMovable' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::isFirstSectionMovable() const
    self.assertAnswer(one.isFirstSectionMovable(), True)
    self.assertAnswer(other.isFirstSectionMovable(), True)

  def test_sections_clickable(self) -> None:
    """What 'sectionsClickable' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::sectionsClickable() const
    self.assertAnswer(one.sectionsClickable(), False)
    self.assertAnswer(other.sectionsClickable(), False)

  def test_highlight_sections(self) -> None:
    """What 'highlightSections' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::highlightSections() const
    self.assertAnswer(one.highlightSections(), False)
    self.assertAnswer(other.highlightSections(), False)

  def test_section_resize_mode(self) -> None:
    """What 'sectionResizeMode' answers."""
    one, other = self.one, self.other
    #  ResizeMode QHeaderView::sectionResizeMode(int logicalIndex) const
    self.assertAnswer(one.sectionResizeMode(2), QHeaderView.ResizeMode.Fixed)
    self.assertAnswer(
        other.sectionResizeMode(3), QHeaderView.ResizeMode.Fixed)

  def test_resize_contents_precision(self) -> None:
    """What 'resizeContentsPrecision' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::resizeContentsPrecision() const
    self.assertAnswer(one.resizeContentsPrecision(), 1000)
    self.assertAnswer(other.resizeContentsPrecision(), 1000)

  def test_stretch_section_count(self) -> None:
    """What 'stretchSectionCount' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::stretchSectionCount() const
    self.assertAnswer(one.stretchSectionCount(), 0)
    self.assertAnswer(other.stretchSectionCount(), 0)

  def test_is_sort_indicator_shown(self) -> None:
    """What 'isSortIndicatorShown' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::isSortIndicatorShown() const
    self.assertAnswer(one.isSortIndicatorShown(), False)
    self.assertAnswer(other.isSortIndicatorShown(), False)

  def test_sort_indicator_section(self) -> None:
    """What 'sortIndicatorSection' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::sortIndicatorSection() const
    self.assertAnswer(one.sortIndicatorSection(), 0)
    self.assertAnswer(other.sortIndicatorSection(), 0)

  def test_sort_indicator_order(self) -> None:
    """What 'sortIndicatorOrder' answers."""
    one, other = self.one, self.other
    #  Qt::SortOrder QHeaderView::sortIndicatorOrder() const
    self.assertAnswer(one.sortIndicatorOrder(), Qt.SortOrder.DescendingOrder)
    self.assertAnswer(
        other.sortIndicatorOrder(), Qt.SortOrder.DescendingOrder)

  def test_is_sort_indicator_clearable(self) -> None:
    """What 'isSortIndicatorClearable' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::isSortIndicatorClearable() const
    self.assertAnswer(one.isSortIndicatorClearable(), False)
    self.assertAnswer(other.isSortIndicatorClearable(), False)

  def test_stretch_last_section(self) -> None:
    """What 'stretchLastSection' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::stretchLastSection() const
    self.assertAnswer(one.stretchLastSection(), False)
    self.assertAnswer(other.stretchLastSection(), False)

  def test_cascading_section_resizes(self) -> None:
    """What 'cascadingSectionResizes' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::cascadingSectionResizes() const
    self.assertAnswer(one.cascadingSectionResizes(), False)
    self.assertAnswer(other.cascadingSectionResizes(), False)

  def test_default_section_size(self) -> None:
    """What 'defaultSectionSize' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::defaultSectionSize() const
    self.assertAnswer(one.defaultSectionSize(), 100)
    self.assertAnswer(other.defaultSectionSize(), 30)

  def test_maximum_section_size(self) -> None:
    """What 'maximumSectionSize' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::maximumSectionSize() const
    self.assertAnswer(one.maximumSectionSize(), 1048575)
    self.assertAnswer(other.maximumSectionSize(), 1048575)

  def test_default_alignment(self) -> None:
    """What 'defaultAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QHeaderView::defaultAlignment() const
    self.assertAnswer(one.defaultAlignment(), Qt.Alignment.AlignCenter)
    self.assertAnswer(
        other.defaultAlignment(),
        Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)

  def test_sections_moved(self) -> None:
    """What 'sectionsMoved' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::sectionsMoved() const
    self.assertAnswer(one.sectionsMoved(), False)
    self.assertAnswer(other.sectionsMoved(), False)

  def test_sections_hidden(self) -> None:
    """What 'sectionsHidden' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::sectionsHidden() const
    self.assertAnswer(one.sectionsHidden(), False)
    self.assertAnswer(other.sectionsHidden(), False)

  def test_save_state(self) -> None:
    """What 'saveState' answers."""
    one, other = self.one, self.other
    #  QByteArray QHeaderView::saveState() const
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_horizontal_offset(self) -> None:
    """What 'horizontalOffset' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::horizontalOffset() const
    self.assertAnswer(one.horizontalOffset(), 0)
    self.assertAnswer(other.horizontalOffset(), 0)

  def test_vertical_offset(self) -> None:
    """What 'verticalOffset' answers."""
    one, other = self.one, self.other
    #  int QHeaderView::verticalOffset() const
    self.assertAnswer(one.verticalOffset(), 0)
    self.assertAnswer(other.verticalOffset(), 0)

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    one, other = self.one, self.other
    #  QRect QHeaderView::visualRect(const QModelIndex &index) const
    self.assertAnswer(one.visualRect(QModelIndex()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.visualRect(QModelIndex()), QRect(0, 0, 0, 0))

  def test_index_at(self) -> None:
    """What 'indexAt' answers."""
    one, other = self.one, self.other
    #  QModelIndex QHeaderView::indexAt(const QPoint &p) const
    self.assertAnswer(one.indexAt(QPoint(3, -4)), QModelIndex())
    self.assertAnswer(other.indexAt(QPoint(-7, 5)), QModelIndex())

  def test_is_index_hidden(self) -> None:
    """What 'isIndexHidden' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::isIndexHidden(const QModelIndex &index) const
    self.assertAnswer(one.isIndexHidden(QModelIndex()), True)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), True)
    self.assertAnswer(one.isIndexHidden(QModelIndex()), True)
    self.assertAnswer(other.isIndexHidden(QModelIndex()), True)

  def test_visual_region_for_selection(self) -> None:
    """What 'visualRegionForSelection' answers."""
    one, other = self.one, self.other
    #  QRegion QHeaderView::visualRegionForSelection(const QItemSelection
    #      &selection) const
    self.assertAnswer(
        one.visualRegionForSelection(
            QItemSelection(QModelIndex(), QModelIndex())),
        QRegion())
    self.assertAnswer(
        other.visualRegionForSelection(
            QItemSelection(QModelIndex(), QModelIndex())),
        QRegion())

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00d\x00\x00\x00\x01'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00'))
    self.assertEqual(len(one.children()), 4)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00<\x00\x00\x00\x02'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00'))
    self.assertEqual(len(other.children()), 4)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setVisible(bool v)
    one.setVisible(True)
    self.assertAnswer(one.maximumViewportSize(), QSize(200, 100))
    self.assertAnswer(one.frameRect(), QRect(0, 0, 200, 100))
    self.assertAnswer(one.size(), QSize(200, 100))
    self.assertAnswer(one.width(), 200)
    self.assertAnswer(one.height(), 100)
    self.assertAnswer(one.rect(), QRect(0, 0, 200, 100))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 200, 100))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 200, 100)))
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 200, 100))
    other.setVisible(False)

  def test_set_section_hidden(self) -> None:
    """What 'setSectionHidden' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSectionHidden(int logicalIndex, bool hide)
    one.setSectionHidden(2, True)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setSectionHidden(3, False)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_sections_movable(self) -> None:
    """What 'setSectionsMovable' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSectionsMovable(bool movable)
    one.setSectionsMovable(True)
    self.assertAnswer(one.sectionsMovable(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setSectionsMovable(False)

  def test_set_first_section_movable(self) -> None:
    """What 'setFirstSectionMovable' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setFirstSectionMovable(bool movable)
    one.setFirstSectionMovable(True)
    other.setFirstSectionMovable(False)
    self.assertAnswer(other.isFirstSectionMovable(), False)

  def test_set_sections_clickable(self) -> None:
    """What 'setSectionsClickable' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSectionsClickable(bool clickable)
    one.setSectionsClickable(True)
    self.assertAnswer(one.sectionsClickable(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setSectionsClickable(False)

  def test_set_highlight_sections(self) -> None:
    """What 'setHighlightSections' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setHighlightSections(bool highlight)
    one.setHighlightSections(True)
    self.assertAnswer(one.highlightSections(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setHighlightSections(False)

  def test_set_section_resize_mode(self) -> None:
    """What 'setSectionResizeMode' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSectionResizeMode(ResizeMode mode)
    one.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x01\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01'))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setSectionResizeMode(QHeaderView.ResizeMode.Custom)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x02\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    #  void QHeaderView::setSectionResizeMode(int logicalIndex, ResizeMode
    #      mode)
    one.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
    other.setSectionResizeMode(3, QHeaderView.ResizeMode.Custom)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_resize_contents_precision(self) -> None:
    """What 'setResizeContentsPrecision' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setResizeContentsPrecision(int precision)
    one.setResizeContentsPrecision(2)
    self.assertAnswer(one.resizeContentsPrecision(), 2)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setResizeContentsPrecision(3)
    self.assertAnswer(other.resizeContentsPrecision(), 3)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_set_sort_indicator_shown(self) -> None:
    """What 'setSortIndicatorShown' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSortIndicatorShown(bool show)
    one.setSortIndicatorShown(True)
    self.assertAnswer(one.isSortIndicatorShown(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setSortIndicatorShown(False)

  def test_set_sort_indicator(self) -> None:
    """What 'setSortIndicator' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSortIndicator(int logicalIndex, Qt::SortOrder
    #      order)
    one.setSortIndicator(2, Qt.SortOrder.DescendingOrder)
    self.assertAnswer(one.sortIndicatorSection(), 2)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setSortIndicator(3, Qt.SortOrder.DescendingOrder)
    self.assertAnswer(other.sortIndicatorSection(), 3)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_set_sort_indicator_clearable(self) -> None:
    """What 'setSortIndicatorClearable' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSortIndicatorClearable(bool clearable)
    one.setSortIndicatorClearable(True)
    self.assertAnswer(one.isSortIndicatorClearable(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setSortIndicatorClearable(False)

  def test_set_stretch_last_section(self) -> None:
    """What 'setStretchLastSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setStretchLastSection(bool stretch)
    one.setStretchLastSection(True)
    self.assertAnswer(one.stretchLastSection(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\xff\xff\xff\xff\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01'))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setStretchLastSection(False)

  def test_set_cascading_section_resizes(self) -> None:
    """What 'setCascadingSectionResizes' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setCascadingSectionResizes(bool enable)
    one.setCascadingSectionResizes(True)
    self.assertAnswer(one.cascadingSectionResizes(), True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setCascadingSectionResizes(False)

  def test_set_default_section_size(self) -> None:
    """What 'setDefaultSectionSize' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setDefaultSectionSize(int size)
    one.setDefaultSectionSize(2)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setDefaultSectionSize(3)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_minimum_section_size(self) -> None:
    """What 'setMinimumSectionSize' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setMinimumSectionSize(int size)
    one.setMinimumSectionSize(2)
    self.assertAnswer(one.minimumSectionSize(), 2)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\x00\x00\x00\x02\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setMinimumSectionSize(3)
    self.assertAnswer(other.minimumSectionSize(), 3)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\x00\x00\x00\x03\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_set_maximum_section_size(self) -> None:
    """What 'setMaximumSectionSize' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setMaximumSectionSize(int size)
    one.setMaximumSectionSize(2)
    self.assertAnswer(one.minimumSectionSize(), 2)
    self.assertAnswer(one.maximumSectionSize(), 2)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\x00\x00\x00\x02\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setMaximumSectionSize(3)
    self.assertAnswer(other.minimumSectionSize(), 3)
    self.assertAnswer(other.maximumSectionSize(), 3)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\x00\x00\x00\x03\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_set_default_alignment(self) -> None:
    """What 'setDefaultAlignment' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setDefaultAlignment(Qt::Alignment alignment)
    one.setDefaultAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.defaultAlignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x01\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.setDefaultAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.defaultAlignment(), Qt.Alignment.AlignCenter)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setOffset(int offset)
    one.setOffset(2)
    self.assertAnswer(one.offset(), 2)
    self.assertAnswer(one.horizontalOffset(), 2)
    other.setOffset(3)
    self.assertAnswer(other.offset(), 3)
    self.assertAnswer(other.verticalOffset(), 3)

  def test_set_offset_to_section_position(self) -> None:
    """What 'setOffsetToSectionPosition' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setOffsetToSectionPosition(int visualIndex)
    one.setOffsetToSectionPosition(2)
    other.setOffsetToSectionPosition(3)

  def test_set_offset_to_last_section(self) -> None:
    """What 'setOffsetToLastSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setOffsetToLastSection()
    one.setOffsetToLastSection()
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setOffsetToLastSection()
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::setSelection(const QRect &rect,
    #      QItemSelectionModel::SelectionFlags flags)
    one.setSelection(
        QRect(2, 3, 40, 30), QItemSelectionModel.SelectionFlags.Clear)
    other.setSelection(
        QRect(-5, 10, 25, 15),
        QItemSelectionModel.SelectionFlags.ClearAndSelect)

  def test_made(self) -> None:
    """What a new QHeaderView answers."""
    #  QHeaderView::QHeaderView(Qt::Orientation orientation, QWidget *parent)
    parent = QWidget()
    made = QHeaderView(Qt.Orientation.Horizontal, parent)
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QHeaderView(Qt.Orientation.Vertical, parent2)
    self.assertAnswer(made.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(made.defaultSectionSize(), 30)
    self.assertAnswer(
        made.defaultAlignment(),
        Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)
    self.assertAnswer(
        made.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QHeaderView(Qt.Orientation.Horizontal)

  def test_move_section(self) -> None:
    """What 'moveSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::moveSection(int from, int to)
    one.moveSection(2, 3)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.moveSection(3, 5)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_swap_sections(self) -> None:
    """What 'swapSections' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::swapSections(int first, int second)
    one.swapSections(2, 3)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.swapSections(3, 5)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_resize_section(self) -> None:
    """What 'resizeSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::resizeSection(int logicalIndex, int size)
    one.resizeSection(2, 3)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.resizeSection(3, 5)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_resize_sections(self) -> None:
    """What 'resizeSections' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::resizeSections(QHeaderView::ResizeMode mode)
    one.resizeSections(QHeaderView.ResizeMode.Stretch)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01'))
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.resizeSections(QHeaderView.ResizeMode.Custom)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    #  void QHeaderView::resizeSections()
    one.resizeSections()
    other.resizeSections()

  def test_hide_section(self) -> None:
    """What 'hideSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::hideSection(int logicalIndex)
    one.hideSection(2)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.hideSection(3)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_show_section(self) -> None:
    """What 'showSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::showSection(int logicalIndex)
    one.showSection(2)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.showSection(3)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_reset_default_section_size(self) -> None:
    """What 'resetDefaultSectionSize' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::resetDefaultSectionSize()
    one.resetDefaultSectionSize()
    other.resetDefaultSectionSize()

  def test_do_items_layout(self) -> None:
    """What 'doItemsLayout' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::doItemsLayout()
    one.doItemsLayout()
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.doItemsLayout()
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_restore_state(self) -> None:
    """What 'restoreState' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::restoreState(const QByteArray &state)
    self.assertAnswer(one.restoreState(QByteArray(b'Hello World')), False)
    self.assertAnswer(other.restoreState(QByteArray(b'abcdefgh')), False)
    self.assertAnswer(one.restoreState(QByteArray(b'x=1; y=2')), False)
    self.assertAnswer(other.restoreState(QByteArray(b'Hello World')), False)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::reset()
    one.reset()
    other.reset()

  def test_header_data_changed(self) -> None:
    """What 'headerDataChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::headerDataChanged(Qt::Orientation orientation, int
    #      logicalFirst, int logicalLast)
    one.headerDataChanged(Qt.Orientation.Horizontal, 2, 3)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.headerDataChanged(Qt.Orientation.Vertical, 3, 5)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_section_moved(self) -> None:
    """What 'sectionMoved' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionMoved(int logicalIndex, int oldVisualIndex,
    #      int newVisualIndex)
    self.assertEmits(one.sectionMoved, (2, 3, 5), (2, 3, 5))
    self.assertEmits(other.sectionMoved, (3, 5, 7), (3, 5, 7))

  def test_section_resized(self) -> None:
    """What 'sectionResized' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionResized(int logicalIndex, int oldSize, int
    #      newSize)
    self.assertEmits(one.sectionResized, (2, 3, 5), (2, 3, 5))
    self.assertEmits(other.sectionResized, (3, 5, 7), (3, 5, 7))

  def test_section_pressed(self) -> None:
    """What 'sectionPressed' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionPressed(int logicalIndex)
    self.assertEmits(one.sectionPressed, (2,), (2,))
    self.assertEmits(other.sectionPressed, (3,), (3,))

  def test_section_clicked(self) -> None:
    """What 'sectionClicked' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionClicked(int logicalIndex)
    self.assertEmits(one.sectionClicked, (2,), (2,))
    self.assertEmits(other.sectionClicked, (3,), (3,))

  def test_section_entered(self) -> None:
    """What 'sectionEntered' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionEntered(int logicalIndex)
    self.assertEmits(one.sectionEntered, (2,), (2,))
    self.assertEmits(other.sectionEntered, (3,), (3,))

  def test_section_double_clicked(self) -> None:
    """What 'sectionDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionDoubleClicked(int logicalIndex)
    self.assertEmits(one.sectionDoubleClicked, (2,), (2,))
    self.assertEmits(other.sectionDoubleClicked, (3,), (3,))

  def test_section_count_changed(self) -> None:
    """What 'sectionCountChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionCountChanged(int oldCount, int newCount)
    self.assertEmits(one.sectionCountChanged, (2, 3), (2, 3))
    self.assertEmits(other.sectionCountChanged, (3, 5), (3, 5))

  def test_section_handle_double_clicked(self) -> None:
    """What 'sectionHandleDoubleClicked' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionHandleDoubleClicked(int logicalIndex)
    self.assertEmits(one.sectionHandleDoubleClicked, (2,), (2,))
    self.assertEmits(other.sectionHandleDoubleClicked, (3,), (3,))

  def test_geometries_changed(self) -> None:
    """What 'geometriesChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::geometriesChanged()
    self.assertEmits(one.geometriesChanged, (), ())
    self.assertEmits(other.geometriesChanged, (), ())

  def test_sort_indicator_changed(self) -> None:
    """What 'sortIndicatorChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sortIndicatorChanged(int logicalIndex, Qt::SortOrder
    #      order)
    self.assertEmits(
        one.sortIndicatorChanged,
        (2, Qt.SortOrder.DescendingOrder),
        (2, Qt.SortOrder.DescendingOrder))
    self.assertEmits(
        other.sortIndicatorChanged,
        (3, Qt.SortOrder.DescendingOrder),
        (3, Qt.SortOrder.DescendingOrder))

  def test_sort_indicator_clearable_changed(self) -> None:
    """What 'sortIndicatorClearableChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sortIndicatorClearableChanged(bool clearable)
    self.assertEmits(one.sortIndicatorClearableChanged, (True,), (True,))
    self.assertEmits(other.sortIndicatorClearableChanged, (False,), (False,))

  def test_update_section(self) -> None:
    """What 'updateSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::updateSection(int logicalIndex)
    one.updateSection(2)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.updateSection(3)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_sections_inserted(self) -> None:
    """What 'sectionsInserted' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionsInserted(const QModelIndex &parent, int
    #      logicalFirst, int logicalLast)
    one.sectionsInserted(QModelIndex(), 2, 3)
    other.sectionsInserted(QModelIndex(), 3, 5)

  def test_sections_about_to_be_removed(self) -> None:
    """What 'sectionsAboutToBeRemoved' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::sectionsAboutToBeRemoved(const QModelIndex &parent,
    #      int logicalFirst, int logicalLast)
    one.sectionsAboutToBeRemoved(QModelIndex(), 2, 3)
    other.sectionsAboutToBeRemoved(QModelIndex(), 3, 5)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::initialize()
    one.initialize()
    other.initialize()

  def test_initialize_sections(self) -> None:
    """What 'initializeSections' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::initializeSections()
    one.initializeSections()
    other.initializeSections()
    #  void QHeaderView::initializeSections(int start, int end)
    one.initializeSections(2, 3)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xc8\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00d\xff\xff\xff\xff\x00\x00\x00\x84\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    other.initializeSections(3, 5)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00'
            b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00Z\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x1e\xff\xff\xff\xff\x00\x00\x00\x81\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x03\xe8\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::currentChanged(const QModelIndex &current, const
    #      QModelIndex &old)
    one.currentChanged(QModelIndex(), QModelIndex())
    other.currentChanged(QModelIndex(), QModelIndex())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::mousePressEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(e)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(e)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::mouseMoveEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(e)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(e)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::mouseReleaseEvent(QMouseEvent *e)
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

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::mouseDoubleClickEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(e)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(e)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_viewport_event(self) -> None:
    """What 'viewportEvent' answers."""
    one, other = self.one, self.other
    #  bool QHeaderView::viewportEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(e), False)

  def test_paint_section(self) -> None:
    """What 'paintSection' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::paintSection(QPainter *painter, const QRect &rect,
    #      int logicalIndex) const
    painter = QPainter(QPixmap(40, 30))
    one.paintSection(painter, QRect(2, 3, 40, 30), 2)
    painter2 = QPainter(QPixmap(40, 30))
    other.paintSection(painter2, QRect(-5, 10, 25, 15), 3)

  def test_update_geometries(self) -> None:
    """What 'updateGeometries' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::updateGeometries()
    one.updateGeometries()
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.updateGeometries()
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::dataChanged(const QModelIndex &topLeft, const
    #      QModelIndex &bottomRight, const QList<int> &roles)
    one.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.dataChanged(
        QModelIndex(), QModelIndex(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    one.dataChanged(QModelIndex(), QModelIndex())

  def test_rows_inserted(self) -> None:
    """What 'rowsInserted' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::rowsInserted(const QModelIndex &parent, int start,
    #      int end)
    one.rowsInserted(QModelIndex(), 2, 3)
    other.rowsInserted(QModelIndex(), 3, 5)

  def test_scroll_to(self) -> None:
    """What 'scrollTo' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::scrollTo(const QModelIndex &index, ScrollHint hint)
    one.scrollTo(QModelIndex(), QAbstractItemView.ScrollHint.PositionAtTop)
    other.scrollTo(
        QModelIndex(), QAbstractItemView.ScrollHint.PositionAtCenter)

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  QModelIndex QHeaderView::moveCursor(CursorAction a0,
    #      Qt::KeyboardModifiers a1)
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

  def test_init_style_option_for_index(self) -> None:
    """What 'initStyleOptionForIndex' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::initStyleOptionForIndex(QStyleOptionHeader *option,
    #      int logicalIndex) const
    option = QStyleOptionHeader()
    one.initStyleOptionForIndex(option, 2)
    option = QStyleOptionHeader()
    other.initStyleOptionForIndex(option, 3)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QHeaderView::initStyleOption(QStyleOptionHeader *option) const
    option = QStyleOptionHeader()
    one.initStyleOption(option)
    option = QStyleOptionHeader()
    other.initStyleOption(option)
    #  void QHeaderView::initStyleOption(QStyleOptionFrame *option) const
    option = QStyleOptionFrame()
    one.initStyleOption(option)
    option = QStyleOptionFrame()
    other.initStyleOption(option)

class TestQHeaderViewOfQt(TestQHeaderView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
