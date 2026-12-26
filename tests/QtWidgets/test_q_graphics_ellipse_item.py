"""
TestQGraphicsEllipseItem asks each function of QGraphicsEllipseItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, QVariant
from cutienator.QtGui import QPainter, QPainterPath, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsEllipseItem
from cutienator.QtWidgets import QGraphicsItem, QGraphicsRectItem
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsEllipseItem(CharonTest):
  """The functions of QGraphicsEllipseItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsEllipseItem()
    self.other = QGraphicsEllipseItem()

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsEllipseItem::rect() const
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_start_angle(self) -> None:
    """What 'startAngle' answers."""
    one, other = self.one, self.other
    #  int QGraphicsEllipseItem::startAngle() const
    self.assertAnswer(one.startAngle(), 0)
    self.assertAnswer(other.startAngle(), 0)

  def test_span_angle(self) -> None:
    """What 'spanAngle' answers."""
    one, other = self.one, self.other
    #  int QGraphicsEllipseItem::spanAngle() const
    self.assertAnswer(one.spanAngle(), 5760)
    self.assertAnswer(other.spanAngle(), 5760)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsEllipseItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsEllipseItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsEllipseItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsEllipseItem::isObscuredBy(const QGraphicsItem *item)
    #      const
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
    #  QPainterPath QGraphicsEllipseItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsEllipseItem::type() const
    self.assertAnswer(one.type(), 4)
    self.assertAnswer(other.type(), 4)

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsEllipseItem::supportsExtension(Extension extension)
    #      const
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
    #  QVariant QGraphicsEllipseItem::extension(const QVariant &variant)
    #      const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEllipseItem::setRect(const QRectF &rect)
    one.setRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.boundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    other.setRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.boundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    #  void QGraphicsEllipseItem::setRect(qreal x, qreal y, qreal w, qreal h)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(one.boundingRect(), QRectF(1.0, -2.75, 4.0, 3.5))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, -2.75, 4.0, 3.5))
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(-2.75, 2.5, 3.5, 2.5))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-2.75, 2.5, 3.5, 2.5))

  def test_set_start_angle(self) -> None:
    """What 'setStartAngle' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEllipseItem::setStartAngle(int angle)
    one.setStartAngle(2)
    self.assertAnswer(one.startAngle(), 2)
    other.setStartAngle(3)
    self.assertAnswer(other.startAngle(), 3)

  def test_set_span_angle(self) -> None:
    """What 'setSpanAngle' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEllipseItem::setSpanAngle(int angle)
    one.setSpanAngle(2)
    self.assertAnswer(one.spanAngle(), 2)
    other.setSpanAngle(3)
    self.assertAnswer(other.spanAngle(), 3)

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEllipseItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsEllipseItem answers."""
    #  QGraphicsEllipseItem::QGraphicsEllipseItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsEllipseItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsEllipseItem(parent2)
    made = QGraphicsEllipseItem()
    #  QGraphicsEllipseItem::QGraphicsEllipseItem(const QRectF &rect,
    #      QGraphicsItem *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsEllipseItem(QRectF(1.5, 2.0, 40.0, 30.5), parent3)
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsEllipseItem(QRectF(-5.25, 10.0, 25.0, 15.0), parent4)
    self.assertAnswer(made.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.boundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertAnswer(
        made.sceneBoundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    made = QGraphicsEllipseItem(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(1.0, 1.5, 41.0, 31.5))
    #  QGraphicsEllipseItem::QGraphicsEllipseItem(qreal x, qreal y, qreal w,
    #      qreal h, QGraphicsItem *parent)
    parent5 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsEllipseItem(1.5, 0.25, 3.0, -2.5, parent5)
    self.assertAnswer(made.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, -2.75, 4.0, 3.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(1.0, -2.75, 4.0, 3.5))
    parent6 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsEllipseItem(0.25, 3.0, -2.5, 1.5, parent6)
    self.assertAnswer(made.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(made.boundingRect(), QRectF(-2.75, 2.5, 3.5, 2.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(-2.75, 2.5, 3.5, 2.5))
    made = QGraphicsEllipseItem(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(made.boundingRect(), QRectF(1.0, -2.75, 4.0, 3.5))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(1.0, -2.75, 4.0, 3.5))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEllipseItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsEllipseItemOfQt(TestQGraphicsEllipseItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
