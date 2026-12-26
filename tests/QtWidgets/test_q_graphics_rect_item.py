"""
TestQGraphicsRectItem asks each function of QGraphicsRectItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, QVariant
from cutienator.QtGui import QPainter, QPainterPath, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsRectItem, QStyleOptionGraphicsItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGraphicsRectItem(CharonTest):
  """The functions of QGraphicsRectItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsRectItem()
    self.other = QGraphicsRectItem()

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsRectItem::rect() const
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsRectItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(-0.5, -0.5, 1.0, 1.0))
    self.assertAnswer(other.boundingRect(), QRectF(-0.5, -0.5, 1.0, 1.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsRectItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsRectItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsRectItem::isObscuredBy(const QGraphicsItem *item) const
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
    #  QPainterPath QGraphicsRectItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsRectItem::type() const
    self.assertAnswer(one.type(), 3)
    self.assertAnswer(other.type(), 3)

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsRectItem::supportsExtension(Extension extension) const
    self.assertAnswer(
        one.supportsExtension(QGraphicsItem.Extension.UserExtension), False)
    self.assertAnswer(
        other.supportsExtension(QGraphicsItem.Extension.UserExtension),
        False)
    self.assertAnswer(
        one.supportsExtension(QGraphicsItem.Extension.UserExtension), False)
    self.assertAnswer(
        other.supportsExtension(QGraphicsItem.Extension.UserExtension),
        False)

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsRectItem::extension(const QVariant &variant) const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRectItem::setRect(const QRectF &rect)
    one.setRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.boundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    other.setRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.boundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    #  void QGraphicsRectItem::setRect(qreal x, qreal y, qreal w, qreal h)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(one.boundingRect(), QRectF(1.0, -0.25, 4.0, -1.5))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, -0.25, 4.0, -1.5))
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(-0.25, 2.5, -1.5, 2.5))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.25, 2.5, -1.5, 2.5))

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRectItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsRectItem answers."""
    #  QGraphicsRectItem::QGraphicsRectItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsRectItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsRectItem(parent2)
    made = QGraphicsRectItem()
    #  QGraphicsRectItem::QGraphicsRectItem(const QRectF &rect, QGraphicsItem
    #      *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsRectItem(QRectF(1.5, 2.0, 40.0, 30.5), parent3)
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsRectItem(QRectF(-5.25, 10.0, 25.0, 15.0), parent4)
    self.assertAnswer(made.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.boundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertAnswer(
        made.sceneBoundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    made = QGraphicsRectItem(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    #  QGraphicsRectItem::QGraphicsRectItem(qreal x, qreal y, qreal w, qreal
    #      h, QGraphicsItem *parent)
    parent5 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsRectItem(1.5, 0.25, 3.0, -2.5, parent5)
    self.assertAnswer(made.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, -0.25, 4.0, -1.5))
    self.assertAnswer(
        made.sceneBoundingRect(), QRectF(1.0, -0.25, 4.0, -1.5))
    parent6 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsRectItem(0.25, 3.0, -2.5, 1.5, parent6)
    self.assertAnswer(made.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(made.boundingRect(), QRectF(-0.25, 2.5, -1.5, 2.5))
    self.assertAnswer(
        made.sceneBoundingRect(), QRectF(-0.25, 2.5, -1.5, 2.5))
    made = QGraphicsRectItem(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, -0.25, 4.0, -1.5))
    self.assertAnswer(
        made.sceneBoundingRect(), QRectF(1.0, -0.25, 4.0, -1.5))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRectItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsRectItemOfQt(TestQGraphicsRectItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
