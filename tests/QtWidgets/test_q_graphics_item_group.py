"""
TestQGraphicsItemGroup asks each function of QGraphicsItemGroup what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF
from cutienator.QtGui import QPainter, QPainterPath, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsItemGroup
from cutienator.QtWidgets import QGraphicsRectItem, QStyleOptionGraphicsItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGraphicsItemGroup(CharonTest):
  """The functions of QGraphicsItemGroup."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsItemGroup()
    self.other = QGraphicsItemGroup()

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItemGroup::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItemGroup::isObscuredBy(const QGraphicsItem *item) const
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertAnswer(one.isObscuredBy(item), False)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item2), False)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertAnswer(one.isObscuredBy(item3), False)
    item4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item4), False)

  def test_opaque_area(self) -> None:
    """What 'opaqueArea' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsItemGroup::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsItemGroup::type() const
    self.assertAnswer(one.type(), 10)
    self.assertAnswer(other.type(), 10)

  def test_made(self) -> None:
    """What a new QGraphicsItemGroup answers."""
    #  QGraphicsItemGroup::QGraphicsItemGroup(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsItemGroup(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsItemGroup(parent2)
    made = QGraphicsItemGroup()

  def test_add_to_group(self) -> None:
    """What 'addToGroup' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemGroup::addToGroup(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.addToGroup(item)
    self.assertAnswer(one.boundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertEqual(len(one.childItems()), 1)
    self.assertAnswer(
        one.childrenBoundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.addToGroup(item2)
    self.assertAnswer(other.boundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))
    self.assertEqual(len(other.childItems()), 1)
    self.assertAnswer(
        other.childrenBoundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))

  def test_remove_from_group(self) -> None:
    """What 'removeFromGroup' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemGroup::removeFromGroup(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.removeFromGroup(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.removeFromGroup(item2)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemGroup::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsItemGroupOfQt(TestQGraphicsItemGroup):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
