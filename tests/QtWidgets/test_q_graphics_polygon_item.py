"""
TestQGraphicsPolygonItem asks each function of QGraphicsPolygonItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, QVariant, Qt
from cutienator.QtGui import QPainter, QPainterPath, QPixmap, QPolygonF
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsPolygonItem, QGraphicsRectItem
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsPolygonItem(CharonTest):
  """The functions of QGraphicsPolygonItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsPolygonItem()
    self.other = QGraphicsPolygonItem()

  def test_polygon(self) -> None:
    """What 'polygon' answers."""
    one, other = self.one, self.other
    #  QPolygonF QGraphicsPolygonItem::polygon() const
    self.assertAnswer(one.polygon(), QPolygonF([]))
    self.assertAnswer(other.polygon(), QPolygonF([]))

  def test_fill_rule(self) -> None:
    """What 'fillRule' answers."""
    one, other = self.one, self.other
    #  Qt::FillRule QGraphicsPolygonItem::fillRule() const
    self.assertAnswer(one.fillRule(), Qt.FillRule.OddEvenFill)
    self.assertAnswer(other.fillRule(), Qt.FillRule.OddEvenFill)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsPolygonItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsPolygonItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPolygonItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPolygonItem::isObscuredBy(const QGraphicsItem *item)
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
    #  QPainterPath QGraphicsPolygonItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsPolygonItem::type() const
    self.assertAnswer(one.type(), 5)
    self.assertAnswer(other.type(), 5)

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPolygonItem::supportsExtension(Extension extension)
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
    #  QVariant QGraphicsPolygonItem::extension(const QVariant &variant)
    #      const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_polygon(self) -> None:
    """What 'setPolygon' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPolygonItem::setPolygon(const QPolygonF &polygon)
    one.setPolygon(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        one.polygon(),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(
            0.9582207641679663,
            1.458220764167967,
            29.451842712982625,
            25.237933510994665))
    self.assertAnswer(
        one.sceneBoundingRect(),
        QRectF(
            0.9582207641679663,
            1.458220764167967,
            29.451842712982625,
            25.237933510994665))
    other.setPolygon(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    self.assertAnswer(
        other.polygon(),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(
            -0.5521576303742333,
            -0.5521576303742326,
            10.050430509496673,
            8.091953249423543))
    self.assertAnswer(
        other.sceneBoundingRect(),
        QRectF(
            -0.5521576303742333,
            -0.5521576303742326,
            10.050430509496673,
            8.091953249423543))

  def test_set_fill_rule(self) -> None:
    """What 'setFillRule' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPolygonItem::setFillRule(Qt::FillRule rule)
    one.setFillRule(Qt.FillRule.WindingFill)
    self.assertAnswer(one.fillRule(), Qt.FillRule.WindingFill)
    other.setFillRule(Qt.FillRule.WindingFill)
    self.assertAnswer(other.fillRule(), Qt.FillRule.WindingFill)

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPolygonItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsPolygonItem answers."""
    #  QGraphicsPolygonItem::QGraphicsPolygonItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsPolygonItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsPolygonItem(parent2)
    made = QGraphicsPolygonItem()
    #  QGraphicsPolygonItem::QGraphicsPolygonItem(const QPolygonF &polygon,
    #      QGraphicsItem *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsPolygonItem(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]),
        parent3)
    self.assertAnswer(
        made.polygon(),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            0.9582207641679663,
            1.458220764167967,
            29.451842712982625,
            25.237933510994665))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            0.9582207641679663,
            1.458220764167967,
            29.451842712982625,
            25.237933510994665))
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsPolygonItem(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
        parent4)
    self.assertAnswer(
        made.polygon(),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            -0.5521576303742333,
            -0.5521576303742326,
            10.050430509496673,
            8.091953249423543))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            -0.5521576303742333,
            -0.5521576303742326,
            10.050430509496673,
            8.091953249423543))
    made = QGraphicsPolygonItem(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        made.polygon(),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            0.9582207641679663,
            1.458220764167967,
            29.451842712982625,
            25.237933510994665))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            0.9582207641679663,
            1.458220764167967,
            29.451842712982625,
            25.237933510994665))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPolygonItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsPolygonItemOfQt(TestQGraphicsPolygonItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
