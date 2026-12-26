"""
TestQGraphicsAnchorLayout asks each function of QGraphicsAnchorLayout what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF, QSizeF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsAnchor
from cutienator.QtWidgets import QGraphicsAnchorLayout, QGraphicsWidget

from tests.charon_test import CharonTest


class TestQGraphicsAnchorLayout(CharonTest):
  """The functions of QGraphicsAnchorLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsAnchorLayout()
    self.other = QGraphicsAnchorLayout()

  def test_horizontal_spacing(self) -> None:
    """What 'horizontalSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsAnchorLayout::horizontalSpacing() const
    self.assertAnswer(one.horizontalSpacing(), 6.0)
    self.assertAnswer(other.horizontalSpacing(), 6.0)

  def test_vertical_spacing(self) -> None:
    """What 'verticalSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsAnchorLayout::verticalSpacing() const
    self.assertAnswer(one.verticalSpacing(), 6.0)
    self.assertAnswer(other.verticalSpacing(), 6.0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QGraphicsAnchorLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QGraphicsLayoutItem *QGraphicsAnchorLayout::itemAt(int index) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one = self.one
    #  QSizeF QGraphicsAnchorLayout::sizeHint(Qt::SizeHint which, const
    #      QSizeF &constraint) const
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize, QSizeF(2.5, 4.0)),
        QSizeF(0.0, 0.0))
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize), QSizeF(0.0, 0.0))

  def test_set_horizontal_spacing(self) -> None:
    """What 'setHorizontalSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::setHorizontalSpacing(qreal spacing)
    one.setHorizontalSpacing(1.5)
    self.assertAnswer(one.horizontalSpacing(), 1.5)
    other.setHorizontalSpacing(0.25)
    self.assertAnswer(other.horizontalSpacing(), 0.25)

  def test_set_vertical_spacing(self) -> None:
    """What 'setVerticalSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::setVerticalSpacing(qreal spacing)
    one.setVerticalSpacing(1.5)
    self.assertAnswer(one.verticalSpacing(), 1.5)
    other.setVerticalSpacing(0.25)
    self.assertAnswer(other.verticalSpacing(), 0.25)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::setSpacing(qreal spacing)
    one.setSpacing(1.5)
    self.assertAnswer(one.horizontalSpacing(), 1.5)
    self.assertAnswer(one.verticalSpacing(), 1.5)
    other.setSpacing(0.25)
    self.assertAnswer(other.horizontalSpacing(), 0.25)
    self.assertAnswer(other.verticalSpacing(), 0.25)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::setGeometry(const QRectF &rect)
    one.setGeometry(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.geometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    other.setGeometry(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.geometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 25.0, 15.0))

  def test_made(self) -> None:
    """What a new QGraphicsAnchorLayout answers."""
    #  QGraphicsAnchorLayout::QGraphicsAnchorLayout(QGraphicsLayoutItem
    #      *parent)
    parent = QGraphicsWidget()
    made = QGraphicsAnchorLayout(parent)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    parent2 = QGraphicsWidget()
    made = QGraphicsAnchorLayout(parent2)
    self.assertAnswer(made.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.minimumWidth(), 18.0)
    self.assertAnswer(made.minimumHeight(), 18.0)
    self.assertAnswer(made.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(made.preferredWidth(), 18.0)
    self.assertAnswer(made.preferredHeight(), 18.0)
    self.assertAnswer(made.contentsRect(), QRectF(9.0, 9.0, -18.0, -18.0))
    made = QGraphicsAnchorLayout()

  def test_add_anchor(self) -> None:
    """What 'addAnchor' answers."""
    one, other = self.one, self.other
    #  QGraphicsAnchor *QGraphicsAnchorLayout::addAnchor(QGraphicsLayoutItem
    #      *firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem
    #      *secondItem, Qt::AnchorPoint secondEdge)
    firstItem = QGraphicsWidget()
    secondItem = QGraphicsWidget()
    self.assertIsNone(
        one.addAnchor(
            firstItem,
            Qt.AnchorPoint.AnchorHorizontalCenter,
            secondItem,
            Qt.AnchorPoint.AnchorBottom))
    firstItem2 = QGraphicsWidget()
    secondItem2 = QGraphicsWidget()
    self.assertIs(
        type(
            other.addAnchor(
                firstItem2,
                Qt.AnchorPoint.AnchorBottom,
                secondItem2,
                Qt.AnchorPoint.AnchorTop)),
        QGraphicsAnchor)
    self.assertAnswer(other.count(), 2)

  def test_anchor(self) -> None:
    """What 'anchor' answers."""
    one, other = self.one, self.other
    #  QGraphicsAnchor *QGraphicsAnchorLayout::anchor(QGraphicsLayoutItem
    #      *firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem
    #      *secondItem, Qt::AnchorPoint secondEdge)
    firstItem = QGraphicsWidget()
    secondItem = QGraphicsWidget()
    self.assertIsNone(
        one.anchor(
            firstItem,
            Qt.AnchorPoint.AnchorHorizontalCenter,
            secondItem,
            Qt.AnchorPoint.AnchorBottom))
    firstItem2 = QGraphicsWidget()
    secondItem2 = QGraphicsWidget()
    self.assertIsNone(
        other.anchor(
            firstItem2,
            Qt.AnchorPoint.AnchorBottom,
            secondItem2,
            Qt.AnchorPoint.AnchorTop))

  def test_add_corner_anchors(self) -> None:
    """What 'addCornerAnchors' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::addCornerAnchors(QGraphicsLayoutItem
    #      *firstItem, Qt::Corner firstCorner, QGraphicsLayoutItem
    #      *secondItem, Qt::Corner secondCorner)
    firstItem = QGraphicsWidget()
    secondItem = QGraphicsWidget()
    one.addCornerAnchors(
        firstItem,
        Qt.Corner.TopRightCorner,
        secondItem,
        Qt.Corner.BottomRightCorner)
    self.assertAnswer(one.count(), 2)
    firstItem2 = QGraphicsWidget()
    secondItem2 = QGraphicsWidget()
    other.addCornerAnchors(
        firstItem2,
        Qt.Corner.BottomRightCorner,
        secondItem2,
        Qt.Corner.BottomLeftCorner)
    self.assertAnswer(other.count(), 2)

  def test_add_anchors(self) -> None:
    """What 'addAnchors' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::addAnchors(QGraphicsLayoutItem *firstItem,
    #      QGraphicsLayoutItem *secondItem, Qt::Orientations orientations)
    firstItem = QGraphicsWidget()
    secondItem = QGraphicsWidget()
    one.addAnchors(firstItem, secondItem, Qt.Orientations.Horizontal)
    self.assertAnswer(one.count(), 2)
    firstItem2 = QGraphicsWidget()
    secondItem2 = QGraphicsWidget()
    other.addAnchors(firstItem2, secondItem2, Qt.Orientations.Vertical)
    self.assertAnswer(other.count(), 2)
    firstItem3 = QGraphicsWidget()
    secondItem3 = QGraphicsWidget()
    one.addAnchors(firstItem3, secondItem3)
    self.assertAnswer(one.count(), 4)

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::removeAt(int index)
    one.removeAt(2)
    other.removeAt(3)

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsAnchorLayout::invalidate()
    one.invalidate()
    other.invalidate()

class TestQGraphicsAnchorLayoutOfQt(TestQGraphicsAnchorLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
