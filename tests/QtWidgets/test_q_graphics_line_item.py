"""
TestQGraphicsLineItem asks each function of QGraphicsLineItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLineF, QPointF, QRectF, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QPainter, QPainterPath, QPen
from cutienator.QtGui import QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsLineItem, QGraphicsRectItem
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsLineItem(CharonTest):
  """The functions of QGraphicsLineItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsLineItem()
    self.other = QGraphicsLineItem()

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QGraphicsLineItem::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_line(self) -> None:
    """What 'line' answers."""
    one, other = self.one, self.other
    #  QLineF QGraphicsLineItem::line() const
    self.assertAnswer(one.line(), QLineF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.line(), QLineF(0.0, 0.0, 0.0, 0.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsLineItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsLineItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLineItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLineItem::isObscuredBy(const QGraphicsItem *item) const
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
    #  QPainterPath QGraphicsLineItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsLineItem::type() const
    self.assertAnswer(one.type(), 6)
    self.assertAnswer(other.type(), 6)

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsLineItem::supportsExtension(Extension extension) const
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
    #  QVariant QGraphicsLineItem::extension(const QVariant &variant) const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLineItem::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_line(self) -> None:
    """What 'setLine' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLineItem::setLine(const QLineF &line)
    one.setLine(QLineF(1.5, -2.0, 4.5, 2.0))
    self.assertAnswer(one.line(), QLineF(1.5, -2.0, 4.5, 2.0))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(
            0.7999999999999996,
            -2.6999999999999997,
            4.4,
            5.3999999999999995))
    self.assertAnswer(
        one.sceneBoundingRect(),
        QRectF(
            0.7999999999999996,
            -2.6999999999999997,
            4.4,
            5.3999999999999995))
    other.setLine(QLineF(0.25, 3.0, -1.0, 0.5))
    self.assertAnswer(other.line(), QLineF(0.25, 3.0, -1.0, 0.5))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(
            -1.6708203932499368,
            -0.17082039324993709,
            2.5916407864998736,
            3.841640786499874))
    self.assertAnswer(
        other.sceneBoundingRect(),
        QRectF(
            -1.6708203932499368,
            -0.17082039324993709,
            2.5916407864998736,
            3.841640786499874))
    #  void QGraphicsLineItem::setLine(qreal x1, qreal y1, qreal x2, qreal
    #      y2)
    one.setLine(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.line(), QLineF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(
            0.8216261482025211,
            -3.178373851797479,
            2.8567477035949573,
            4.106747703594958))
    self.assertAnswer(
        one.sceneBoundingRect(),
        QRectF(
            0.8216261482025211,
            -3.178373851797479,
            2.8567477035949573,
            4.106747703594958))
    other.setLine(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.line(), QLineF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(
            -3.178373851797479,
            0.8216261482025211,
            4.106747703594958,
            2.8567477035949573))
    self.assertAnswer(
        other.sceneBoundingRect(),
        QRectF(
            -3.178373851797479,
            0.8216261482025211,
            4.106747703594958,
            2.8567477035949573))

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLineItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsLineItem answers."""
    #  QGraphicsLineItem::QGraphicsLineItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsLineItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsLineItem(parent2)
    made = QGraphicsLineItem()
    #  QGraphicsLineItem::QGraphicsLineItem(const QLineF &line, QGraphicsItem
    #      *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsLineItem(QLineF(1.5, -2.0, 4.5, 2.0), parent3)
    self.assertAnswer(made.line(), QLineF(1.5, -2.0, 4.5, 2.0))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            0.7999999999999996,
            -2.6999999999999997,
            4.4,
            5.3999999999999995))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            0.7999999999999996,
            -2.6999999999999997,
            4.4,
            5.3999999999999995))
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsLineItem(QLineF(0.25, 3.0, -1.0, 0.5), parent4)
    self.assertAnswer(made.line(), QLineF(0.25, 3.0, -1.0, 0.5))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            -1.6708203932499368,
            -0.17082039324993709,
            2.5916407864998736,
            3.841640786499874))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            -1.6708203932499368,
            -0.17082039324993709,
            2.5916407864998736,
            3.841640786499874))
    made = QGraphicsLineItem(QLineF(1.5, -2.0, 4.5, 2.0))
    self.assertAnswer(made.line(), QLineF(1.5, -2.0, 4.5, 2.0))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            0.7999999999999996,
            -2.6999999999999997,
            4.4,
            5.3999999999999995))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            0.7999999999999996,
            -2.6999999999999997,
            4.4,
            5.3999999999999995))
    #  QGraphicsLineItem::QGraphicsLineItem(qreal x1, qreal y1, qreal x2,
    #      qreal y2, QGraphicsItem *parent)
    parent5 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsLineItem(1.5, 0.25, 3.0, -2.5, parent5)
    self.assertAnswer(made.line(), QLineF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            0.8216261482025211,
            -3.178373851797479,
            2.8567477035949573,
            4.106747703594958))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            0.8216261482025211,
            -3.178373851797479,
            2.8567477035949573,
            4.106747703594958))
    parent6 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsLineItem(0.25, 3.0, -2.5, 1.5, parent6)
    self.assertAnswer(made.line(), QLineF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            -3.178373851797479,
            0.8216261482025211,
            4.106747703594958,
            2.8567477035949573))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            -3.178373851797479,
            0.8216261482025211,
            4.106747703594958,
            2.8567477035949573))
    made = QGraphicsLineItem(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.line(), QLineF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        made.boundingRect(),
        QRectF(
            0.8216261482025211,
            -3.178373851797479,
            2.8567477035949573,
            4.106747703594958))
    self.assertAnswer(
        made.sceneBoundingRect(),
        QRectF(
            0.8216261482025211,
            -3.178373851797479,
            2.8567477035949573,
            4.106747703594958))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsLineItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsLineItemOfQt(TestQGraphicsLineItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
