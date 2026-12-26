"""
TestQBoxLayout asks each function of QBoxLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QRect, QSize, Qt
from cutienator.QtWidgets import QApplication, QBoxLayout, QHBoxLayout
from cutienator.QtWidgets import QSpacerItem, QWidget

from tests.charon_test import CharonTest


class TestQBoxLayout(CharonTest):
  """The functions of QBoxLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBoxLayout(QBoxLayout.Direction.RightToLeft)
    self.other = QBoxLayout(QBoxLayout.Direction.Up)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBoxLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBoxLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBoxLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBoxLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBoxLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBoxLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other = self.one, self.other
    #  Direction QBoxLayout::direction() const
    self.assertAnswer(one.direction(), QBoxLayout.Direction.RightToLeft)
    self.assertAnswer(other.direction(), QBoxLayout.Direction.BottomToTop)

  def test_spacing(self) -> None:
    """What 'spacing' answers."""
    one, other = self.one, self.other
    #  int QBoxLayout::spacing() const
    self.assertAnswer(one.spacing(), -1)
    self.assertAnswer(other.spacing(), -1)

  def test_stretch(self) -> None:
    """What 'stretch' answers."""
    one, other = self.one, self.other
    #  int QBoxLayout::stretch(int index) const
    self.assertAnswer(one.stretch(2), -1)
    self.assertAnswer(other.stretch(3), -1)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QBoxLayout::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QBoxLayout::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QBoxLayout::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(0, 524287))
    self.assertAnswer(other.maximumSize(), QSize(524287, 0))

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QBoxLayout::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QBoxLayout::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_minimum_height_for_width(self) -> None:
    """What 'minimumHeightForWidth' answers."""
    one, other = self.one, self.other
    #  int QBoxLayout::minimumHeightForWidth(int a0) const
    self.assertAnswer(one.minimumHeightForWidth(2), -1)
    self.assertAnswer(other.minimumHeightForWidth(3), -1)

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QBoxLayout::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QBoxLayout::itemAt(int a0) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QBoxLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_set_direction(self) -> None:
    """What 'setDirection' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::setDirection(Direction a0)
    one.setDirection(QBoxLayout.Direction.RightToLeft)
    other.setDirection(QBoxLayout.Direction.Up)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::setSpacing(int spacing)
    one.setSpacing(2)
    self.assertAnswer(one.spacing(), 2)
    other.setSpacing(3)
    self.assertAnswer(other.spacing(), 3)

  def test_set_stretch_factor(self) -> None:
    """What 'setStretchFactor' answers."""
    one, other = self.one, self.other
    #  bool QBoxLayout::setStretchFactor(QWidget *w, int stretch)
    w = QWidget()
    self.assertAnswer(one.setStretchFactor(w, 2), False)
    w2 = QWidget()
    self.assertAnswer(other.setStretchFactor(w2, 3), False)
    w3 = QWidget()
    self.assertAnswer(one.setStretchFactor(w3, 5), False)
    w4 = QWidget()
    self.assertAnswer(other.setStretchFactor(w4, 7), False)
    #  bool QBoxLayout::setStretchFactor(QLayout *l, int stretch)
    l = QHBoxLayout()
    self.assertAnswer(one.setStretchFactor(l, 2), False)
    l2 = QHBoxLayout()
    self.assertAnswer(other.setStretchFactor(l2, 3), False)
    l3 = QHBoxLayout()
    self.assertAnswer(one.setStretchFactor(l3, 5), False)
    l4 = QHBoxLayout()
    self.assertAnswer(other.setStretchFactor(l4, 7), False)

  def test_set_stretch(self) -> None:
    """What 'setStretch' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::setStretch(int index, int stretch)
    one.setStretch(2, 3)
    other.setStretch(3, 5)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.contentsRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QBoxLayout answers."""
    #  QBoxLayout::QBoxLayout(Direction a0, QWidget *parent)
    parent = QWidget()
    made = QBoxLayout(QBoxLayout.Direction.RightToLeft, parent)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(22, 524287))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(22, 524287))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    parent2 = QWidget()
    made = QBoxLayout(QBoxLayout.Direction.Up, parent2)
    self.assertAnswer(made.direction(), QBoxLayout.Direction.BottomToTop)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(524287, 22))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(524287, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    made = QBoxLayout(QBoxLayout.Direction.RightToLeft)

  def test_add_spacing(self) -> None:
    """What 'addSpacing' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addSpacing(int size)
    one.addSpacing(2)
    self.assertAnswer(one.sizeHint(), QSize(2, 0))
    self.assertAnswer(one.minimumSize(), QSize(2, 0))
    self.assertAnswer(one.maximumSize(), QSize(2, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(2, 0))
    self.assertAnswer(one.totalMaximumSize(), QSize(2, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(2, 0))
    other.addSpacing(3)
    self.assertAnswer(other.sizeHint(), QSize(0, 3))
    self.assertAnswer(other.minimumSize(), QSize(0, 3))
    self.assertAnswer(other.maximumSize(), QSize(524287, 3))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(0, 3))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 3))
    self.assertAnswer(other.totalSizeHint(), QSize(0, 3))

  def test_add_stretch(self) -> None:
    """What 'addStretch' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addStretch(int stretch)
    one.addStretch(2)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    other.addStretch(3)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    one.addStretch()
    self.assertAnswer(one.count(), 2)

  def test_add_spacer_item(self) -> None:
    """What 'addSpacerItem' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addSpacerItem(QSpacerItem *spacerItem)
    spacerItem = QSpacerItem(40, 30)
    one.addSpacerItem(spacerItem)
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(40, 30))
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(40, 30))
    spacerItem2 = QSpacerItem(25, 15)
    other.addSpacerItem(spacerItem2)
    self.assertAnswer(other.sizeHint(), QSize(25, 15))
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addWidget(QWidget *a0, int stretch, Qt::Alignment
    #      alignment)
    a0 = QWidget()
    one.addWidget(a0, 2, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 1)
    a02 = QWidget()
    other.addWidget(a02, 3, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 1)
    a03 = QWidget()
    one.addWidget(a03)
    self.assertAnswer(one.count(), 2)
    a04 = QWidget()
    one.addWidget(a04, 2)
    self.assertAnswer(one.count(), 3)

  def test_add_layout(self) -> None:
    """What 'addLayout' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addLayout(QLayout *layout, int stretch)
    layout = QHBoxLayout()
    one.addLayout(layout, 2)
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 1)
    self.assertEqual(len(one.children()), 1)
    layout2 = QHBoxLayout()
    other.addLayout(layout2, 3)
    self.assertAnswer(other.maximumSize(), QSize(0, 524287))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMaximumSize(), QSize(0, 524287))
    self.assertEqual(len(other.children()), 1)
    layout3 = QHBoxLayout()
    one.addLayout(layout3)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.children()), 2)

  def test_add_strut(self) -> None:
    """What 'addStrut' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addStrut(int a0)
    one.addStrut(2)
    self.assertAnswer(one.sizeHint(), QSize(0, 2))
    self.assertAnswer(one.minimumSize(), QSize(0, 2))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(0, 2))
    self.assertAnswer(one.totalSizeHint(), QSize(0, 2))
    other.addStrut(3)
    self.assertAnswer(other.sizeHint(), QSize(3, 0))
    self.assertAnswer(other.minimumSize(), QSize(3, 0))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(3, 0))
    self.assertAnswer(other.totalSizeHint(), QSize(3, 0))

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::addItem(QLayoutItem *a0)
    a0 = QSpacerItem(40, 30)
    one.addItem(a0)
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(40, 30))
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(40, 30))
    a02 = QSpacerItem(25, 15)
    other.addItem(a02)
    self.assertAnswer(other.sizeHint(), QSize(25, 15))
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))

  def test_insert_spacing(self) -> None:
    """What 'insertSpacing' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::insertSpacing(int index, int size)
    one.insertSpacing(2, 3)
    self.assertAnswer(one.sizeHint(), QSize(3, 0))
    self.assertAnswer(one.minimumSize(), QSize(3, 0))
    self.assertAnswer(one.maximumSize(), QSize(3, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(3, 0))
    self.assertAnswer(one.totalMaximumSize(), QSize(3, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(3, 0))
    other.insertSpacing(3, 5)
    self.assertAnswer(other.sizeHint(), QSize(0, 5))
    self.assertAnswer(other.minimumSize(), QSize(0, 5))
    self.assertAnswer(other.maximumSize(), QSize(524287, 5))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(0, 5))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 5))
    self.assertAnswer(other.totalSizeHint(), QSize(0, 5))

  def test_insert_stretch(self) -> None:
    """What 'insertStretch' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::insertStretch(int index, int stretch)
    one.insertStretch(2, 3)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    other.insertStretch(3, 5)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    one.insertStretch(2)
    self.assertAnswer(one.count(), 2)

  def test_insert_spacer_item(self) -> None:
    """What 'insertSpacerItem' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::insertSpacerItem(int index, QSpacerItem *spacerItem)
    spacerItem = QSpacerItem(40, 30)
    one.insertSpacerItem(2, spacerItem)
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(40, 30))
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(40, 30))
    spacerItem2 = QSpacerItem(25, 15)
    other.insertSpacerItem(3, spacerItem2)
    self.assertAnswer(other.sizeHint(), QSize(25, 15))
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))

  def test_insert_widget(self) -> None:
    """What 'insertWidget' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::insertWidget(int index, QWidget *widget, int stretch,
    #      Qt::Alignment alignment)
    widget = QWidget()
    one.insertWidget(2, widget, 3, Qt.Alignment.AlignLeft)
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 1)
    widget2 = QWidget()
    other.insertWidget(3, widget2, 5, Qt.Alignment.AlignCenter)
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 1)
    widget3 = QWidget()
    one.insertWidget(2, widget3)
    self.assertAnswer(one.count(), 2)
    widget4 = QWidget()
    one.insertWidget(2, widget4, 3)
    self.assertAnswer(one.count(), 3)

  def test_insert_layout(self) -> None:
    """What 'insertLayout' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::insertLayout(int index, QLayout *layout, int stretch)
    layout = QHBoxLayout()
    one.insertLayout(2, layout, 3)
    self.assertAnswer(one.expandingDirections(), Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 1)
    self.assertEqual(len(one.children()), 1)
    layout2 = QHBoxLayout()
    other.insertLayout(3, layout2, 5)
    self.assertAnswer(other.maximumSize(), QSize(0, 524287))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMaximumSize(), QSize(0, 524287))
    self.assertEqual(len(other.children()), 1)
    layout3 = QHBoxLayout()
    one.insertLayout(2, layout3)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.children()), 2)

  def test_insert_item(self) -> None:
    """What 'insertItem' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::insertItem(int index, QLayoutItem *a1)
    a1 = QSpacerItem(40, 30)
    one.insertItem(2, a1)
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(40, 30))
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(40, 30))
    a12 = QSpacerItem(25, 15)
    other.insertItem(3, a12)
    self.assertAnswer(other.sizeHint(), QSize(25, 15))
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QBoxLayout::invalidate()
    one.invalidate()
    other.invalidate()

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QBoxLayout::takeAt(int a0)
    self.assertIsNone(one.takeAt(2))
    self.assertIsNone(other.takeAt(3))

class TestQBoxLayoutOfQt(TestQBoxLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
