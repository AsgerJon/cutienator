"""
TestQGridLayout asks each function of QGridLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QRect, QSize, Qt
from cutienator.QtWidgets import QApplication, QGridLayout, QHBoxLayout
from cutienator.QtWidgets import QSpacerItem, QWidget

from tests.charon_test import CharonTest


class TestQGridLayout(CharonTest):
  """The functions of QGridLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGridLayout()
    self.other = QGridLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGridLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGridLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QGridLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGridLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGridLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGridLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QGridLayout::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QGridLayout::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QGridLayout::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(0, 0))
    self.assertAnswer(other.maximumSize(), QSize(0, 0))

  def test_horizontal_spacing(self) -> None:
    """What 'horizontalSpacing' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::horizontalSpacing() const
    self.assertAnswer(one.horizontalSpacing(), -1)
    self.assertAnswer(other.horizontalSpacing(), -1)

  def test_vertical_spacing(self) -> None:
    """What 'verticalSpacing' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::verticalSpacing() const
    self.assertAnswer(one.verticalSpacing(), -1)
    self.assertAnswer(other.verticalSpacing(), -1)

  def test_spacing(self) -> None:
    """What 'spacing' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::spacing() const
    self.assertAnswer(one.spacing(), -1)
    self.assertAnswer(other.spacing(), -1)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::columnCount() const
    self.assertAnswer(one.columnCount(), 1)
    self.assertAnswer(other.columnCount(), 1)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::rowCount() const
    self.assertAnswer(one.rowCount(), 1)
    self.assertAnswer(other.rowCount(), 1)

  def test_cell_rect(self) -> None:
    """What 'cellRect' answers."""
    one, other = self.one, self.other
    #  QRect QGridLayout::cellRect(int row, int column) const
    self.assertAnswer(one.cellRect(2, 3), QRect(0, 0, 0, 0))
    self.assertAnswer(other.cellRect(3, 5), QRect(0, 0, 0, 0))

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QGridLayout::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_minimum_height_for_width(self) -> None:
    """What 'minimumHeightForWidth' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::minimumHeightForWidth(int a0) const
    self.assertAnswer(one.minimumHeightForWidth(2), -1)
    self.assertAnswer(other.minimumHeightForWidth(3), -1)

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QGridLayout::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_origin_corner(self) -> None:
    """What 'originCorner' answers."""
    one, other = self.one, self.other
    #  Qt::Corner QGridLayout::originCorner() const
    self.assertAnswer(one.originCorner(), Qt.Corner.TopLeftCorner)
    self.assertAnswer(other.originCorner(), Qt.Corner.TopLeftCorner)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QGridLayout::itemAt(int index) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_item_at_position(self) -> None:
    """What 'itemAtPosition' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QGridLayout::itemAtPosition(int row, int column) const
    self.assertIsNone(one.itemAtPosition(2, 3))
    self.assertIsNone(other.itemAtPosition(3, 5))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QGridLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_set_horizontal_spacing(self) -> None:
    """What 'setHorizontalSpacing' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setHorizontalSpacing(int spacing)
    one.setHorizontalSpacing(2)
    self.assertAnswer(one.horizontalSpacing(), 2)
    other.setHorizontalSpacing(3)
    self.assertAnswer(other.horizontalSpacing(), 3)

  def test_set_vertical_spacing(self) -> None:
    """What 'setVerticalSpacing' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setVerticalSpacing(int spacing)
    one.setVerticalSpacing(2)
    self.assertAnswer(one.verticalSpacing(), 2)
    other.setVerticalSpacing(3)
    self.assertAnswer(other.verticalSpacing(), 3)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setSpacing(int spacing)
    one.setSpacing(2)
    self.assertAnswer(one.horizontalSpacing(), 2)
    self.assertAnswer(one.verticalSpacing(), 2)
    self.assertAnswer(one.spacing(), 2)
    other.setSpacing(3)
    self.assertAnswer(other.horizontalSpacing(), 3)
    self.assertAnswer(other.verticalSpacing(), 3)
    self.assertAnswer(other.spacing(), 3)

  def test_set_row_stretch(self) -> None:
    """What 'setRowStretch' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setRowStretch(int row, int stretch)
    one.setRowStretch(2, 3)
    self.assertAnswer(one.maximumSize(), QSize(0, 524287))
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(one.totalMaximumSize(), QSize(0, 524287))
    other.setRowStretch(3, 5)
    self.assertAnswer(other.maximumSize(), QSize(0, 524287))
    self.assertAnswer(other.rowCount(), 4)
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.totalMaximumSize(), QSize(0, 524287))

  def test_set_column_stretch(self) -> None:
    """What 'setColumnStretch' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setColumnStretch(int column, int stretch)
    one.setColumnStretch(2, 3)
    self.assertAnswer(one.maximumSize(), QSize(524287, 0))
    self.assertAnswer(one.columnCount(), 3)
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 0))
    other.setColumnStretch(3, 5)
    self.assertAnswer(other.maximumSize(), QSize(524287, 0))
    self.assertAnswer(other.columnCount(), 4)
    self.assertAnswer(
        other.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 0))

  def test_set_row_minimum_height(self) -> None:
    """What 'setRowMinimumHeight' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setRowMinimumHeight(int row, int minSize)
    one.setRowMinimumHeight(2, 3)
    self.assertAnswer(one.sizeHint(), QSize(0, 3))
    self.assertAnswer(one.minimumSize(), QSize(0, 3))
    self.assertAnswer(one.maximumSize(), QSize(0, 3))
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(one.totalMinimumSize(), QSize(0, 3))
    self.assertAnswer(one.totalMaximumSize(), QSize(0, 3))
    self.assertAnswer(one.totalSizeHint(), QSize(0, 3))
    other.setRowMinimumHeight(3, 5)
    self.assertAnswer(other.sizeHint(), QSize(0, 5))
    self.assertAnswer(other.minimumSize(), QSize(0, 5))
    self.assertAnswer(other.maximumSize(), QSize(0, 5))
    self.assertAnswer(other.rowCount(), 4)
    self.assertAnswer(other.totalMinimumSize(), QSize(0, 5))
    self.assertAnswer(other.totalMaximumSize(), QSize(0, 5))
    self.assertAnswer(other.totalSizeHint(), QSize(0, 5))

  def test_set_column_minimum_width(self) -> None:
    """What 'setColumnMinimumWidth' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setColumnMinimumWidth(int column, int minSize)
    one.setColumnMinimumWidth(2, 3)
    self.assertAnswer(one.sizeHint(), QSize(3, 0))
    self.assertAnswer(one.minimumSize(), QSize(3, 0))
    self.assertAnswer(one.maximumSize(), QSize(3, 0))
    self.assertAnswer(one.columnCount(), 3)
    self.assertAnswer(one.totalMinimumSize(), QSize(3, 0))
    self.assertAnswer(one.totalMaximumSize(), QSize(3, 0))
    self.assertAnswer(one.totalSizeHint(), QSize(3, 0))
    other.setColumnMinimumWidth(3, 5)
    self.assertAnswer(other.sizeHint(), QSize(5, 0))
    self.assertAnswer(other.minimumSize(), QSize(5, 0))
    self.assertAnswer(other.maximumSize(), QSize(5, 0))
    self.assertAnswer(other.columnCount(), 4)
    self.assertAnswer(other.totalMinimumSize(), QSize(5, 0))
    self.assertAnswer(other.totalMaximumSize(), QSize(5, 0))
    self.assertAnswer(other.totalSizeHint(), QSize(5, 0))

  def test_set_origin_corner(self) -> None:
    """What 'setOriginCorner' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setOriginCorner(Qt::Corner a0)
    one.setOriginCorner(Qt.Corner.TopRightCorner)
    self.assertAnswer(one.originCorner(), Qt.Corner.TopRightCorner)
    other.setOriginCorner(Qt.Corner.BottomRightCorner)
    self.assertAnswer(other.originCorner(), Qt.Corner.BottomRightCorner)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.contentsRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))

  def test_set_default_positioning(self) -> None:
    """What 'setDefaultPositioning' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::setDefaultPositioning(int n, Qt::Orientation orient)
    one.setDefaultPositioning(2, Qt.Orientation.Horizontal)
    self.assertAnswer(one.columnCount(), 2)
    other.setDefaultPositioning(3, Qt.Orientation.Vertical)
    self.assertAnswer(other.rowCount(), 3)

  def test_made(self) -> None:
    """What a new QGridLayout answers."""
    #  QGridLayout::QGridLayout(QWidget *parent)
    parent = QWidget()
    made = QGridLayout(parent)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(22, 22))
    self.assertAnswer(made.horizontalSpacing(), 6)
    self.assertAnswer(made.verticalSpacing(), 6)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(22, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    parent2 = QWidget()
    made = QGridLayout(parent2)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(22, 22))
    self.assertAnswer(made.horizontalSpacing(), 6)
    self.assertAnswer(made.verticalSpacing(), 6)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(22, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    made = QGridLayout()

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::invalidate()
    one.invalidate()
    other.invalidate()

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::addWidget(QWidget *w)
    w = QWidget()
    one.addWidget(w)
    self.assertAnswer(one.count(), 1)
    w2 = QWidget()
    other.addWidget(w2)
    self.assertAnswer(other.count(), 1)
    #  void QGridLayout::addWidget(QWidget *a0, int row, int column,
    #      Qt::Alignment a3)
    a0 = QWidget()
    one.addWidget(a0, 2, 3, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.columnCount(), 4)
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(one.count(), 2)
    a02 = QWidget()
    other.addWidget(a02, 3, 5, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.columnCount(), 6)
    self.assertAnswer(other.rowCount(), 4)
    self.assertAnswer(other.count(), 2)
    a03 = QWidget()
    one.addWidget(a03, 2, 3)
    self.assertAnswer(one.count(), 3)
    #  void QGridLayout::addWidget(QWidget *a0, int row, int column, int
    #      rowSpan, int columnSpan, Qt::Alignment a5)
    a04 = QWidget()
    one.addWidget(a04, 2, 3, 5, 7, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.columnCount(), 10)
    self.assertAnswer(one.rowCount(), 7)
    self.assertAnswer(one.count(), 4)
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    a05 = QWidget()
    other.addWidget(a05, 3, 5, 7, 2, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.columnCount(), 7)
    self.assertAnswer(other.rowCount(), 10)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    a06 = QWidget()
    one.addWidget(a06, 2, 3, 5, 7)
    self.assertAnswer(one.count(), 5)

  def test_add_layout(self) -> None:
    """What 'addLayout' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::addLayout(QLayout *a0, int row, int column,
    #      Qt::Alignment a3)
    a0 = QHBoxLayout()
    one.addLayout(a0, 2, 3, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.columnCount(), 4)
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertEqual(len(one.children()), 1)
    a02 = QHBoxLayout()
    other.addLayout(a02, 3, 5, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.columnCount(), 6)
    self.assertAnswer(other.rowCount(), 4)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertEqual(len(other.children()), 1)
    a03 = QHBoxLayout()
    one.addLayout(a03, 2, 3)
    self.assertAnswer(one.maximumSize(), QSize(0, 524287))
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.totalMaximumSize(), QSize(0, 524287))
    self.assertEqual(len(one.children()), 2)
    #  void QGridLayout::addLayout(QLayout *a0, int row, int column, int
    #      rowSpan, int columnSpan, Qt::Alignment a5)
    a04 = QHBoxLayout()
    one.addLayout(a04, 2, 3, 5, 7, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.columnCount(), 10)
    self.assertAnswer(one.rowCount(), 7)
    self.assertAnswer(one.count(), 3)
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertEqual(len(one.children()), 3)
    a05 = QHBoxLayout()
    other.addLayout(a05, 3, 5, 7, 2, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.columnCount(), 7)
    self.assertAnswer(other.rowCount(), 10)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.children()), 2)
    a06 = QHBoxLayout()
    one.addLayout(a06, 2, 3, 5, 7)
    self.assertAnswer(one.count(), 4)
    self.assertEqual(len(one.children()), 4)

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QGridLayout::takeAt(int index)
    self.assertIsNone(one.takeAt(2))
    self.assertIsNone(other.takeAt(3))

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::addItem(QLayoutItem *item, int row, int column, int
    #      rowSpan, int columnSpan, Qt::Alignment a5)
    item = QSpacerItem(40, 30)
    one.addItem(item, 2, 3, 5, 7, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.columnCount(), 10)
    self.assertAnswer(one.rowCount(), 7)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(40, 30))
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(40, 30))
    item2 = QSpacerItem(25, 15)
    other.addItem(item2, 3, 5, 7, 2, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.sizeHint(), QSize(25, 15))
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.columnCount(), 7)
    self.assertAnswer(other.rowCount(), 10)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))
    item3 = QSpacerItem(40, 30)
    one.addItem(item3, 2, 3)
    self.assertAnswer(one.count(), 2)
    item4 = QSpacerItem(40, 30)
    one.addItem(item4, 2, 3, 5)
    self.assertAnswer(one.count(), 3)
    item5 = QSpacerItem(40, 30)
    one.addItem(item5, 2, 3, 5, 7)
    self.assertAnswer(one.count(), 4)
    #  void QGridLayout::addItem(QLayoutItem *a0)
    a0 = QSpacerItem(40, 30)
    one.addItem(a0)
    self.assertAnswer(one.sizeHint(), QSize(80, 60))
    self.assertAnswer(one.minimumSize(), QSize(80, 60))
    self.assertAnswer(one.rowCount(), 8)
    self.assertAnswer(one.count(), 5)
    self.assertAnswer(one.totalMinimumSize(), QSize(80, 60))
    self.assertAnswer(one.totalSizeHint(), QSize(80, 60))
    a02 = QSpacerItem(25, 15)
    other.addItem(a02)
    self.assertAnswer(other.sizeHint(), QSize(50, 30))
    self.assertAnswer(other.minimumSize(), QSize(50, 30))
    self.assertAnswer(other.rowCount(), 11)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.totalMinimumSize(), QSize(50, 30))
    self.assertAnswer(other.totalSizeHint(), QSize(50, 30))

  def test_get_item_position(self) -> None:
    """What 'getItemPosition' answers."""
    one, other = self.one, self.other
    #  void QGridLayout::getItemPosition(int idx, int *row, int *column, int
    #      *rowSpan, int *columnSpan) const
    self.assertAnswer(one.getItemPosition(2), (0, 0, 0, 0))
    self.assertAnswer(other.getItemPosition(3), (0, 0, 0, 0))

class TestQGridLayoutOfQt(TestQGridLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
