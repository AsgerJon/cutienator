"""
TestQGraphicsPixmapItem asks each function of QGraphicsPixmapItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPointF, QRectF, QVariant, Qt
from cutienator.QtGui import QImage, QPainter, QPainterPath, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsPixmapItem, QGraphicsRectItem
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsPixmapItem(CharonTest):
  """The functions of QGraphicsPixmapItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsPixmapItem()
    self.other = QGraphicsPixmapItem()

  def test_pixmap(self) -> None:
    """What 'pixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QGraphicsPixmapItem::pixmap() const
    given = one.pixmap()
    self.assertIs(type(given), QPixmap)
    given = other.pixmap()
    self.assertIs(type(given), QPixmap)

  def test_transformation_mode(self) -> None:
    """What 'transformationMode' answers."""
    one, other = self.one, self.other
    #  Qt::TransformationMode QGraphicsPixmapItem::transformationMode() const
    self.assertAnswer(
        one.transformationMode(), Qt.TransformationMode.FastTransformation)
    self.assertAnswer(
        other.transformationMode(), Qt.TransformationMode.FastTransformation)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsPixmapItem::offset() const
    self.assertAnswer(one.offset(), QPointF(0.0, 0.0))
    self.assertAnswer(other.offset(), QPointF(0.0, 0.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsPixmapItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsPixmapItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPixmapItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPixmapItem::isObscuredBy(const QGraphicsItem *item)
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
    #  QPainterPath QGraphicsPixmapItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsPixmapItem::type() const
    self.assertAnswer(one.type(), 7)
    self.assertAnswer(other.type(), 7)

  def test_shape_mode(self) -> None:
    """What 'shapeMode' answers."""
    one, other = self.one, self.other
    #  ShapeMode QGraphicsPixmapItem::shapeMode() const
    self.assertAnswer(
        one.shapeMode(), QGraphicsPixmapItem.ShapeMode.MaskShape)
    self.assertAnswer(
        other.shapeMode(), QGraphicsPixmapItem.ShapeMode.MaskShape)

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPixmapItem::supportsExtension(Extension extension) const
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
    #  QVariant QGraphicsPixmapItem::extension(const QVariant &variant) const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_pixmap(self) -> None:
    """What 'setPixmap' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPixmapItem::setPixmap(const QPixmap &pixmap)
    one.setPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    other.setPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 2.0, 2.0))
    self.assertAnswer(other.sceneBoundingRect(), QRectF(0.0, 0.0, 2.0, 2.0))

  def test_set_transformation_mode(self) -> None:
    """What 'setTransformationMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPixmapItem::setTransformationMode(Qt::TransformationMode
    #      mode)
    one.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
    self.assertAnswer(
        one.transformationMode(), Qt.TransformationMode.SmoothTransformation)
    other.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
    self.assertAnswer(
        other.transformationMode(),
        Qt.TransformationMode.SmoothTransformation)

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPixmapItem::setOffset(const QPointF &offset)
    one.setOffset(QPointF(1.5, -2.0))
    self.assertAnswer(one.offset(), QPointF(1.5, -2.0))
    other.setOffset(QPointF(-0.75, 3.25))
    self.assertAnswer(other.offset(), QPointF(-0.75, 3.25))
    #  void QGraphicsPixmapItem::setOffset(qreal x, qreal y)
    one.setOffset(1.5, 0.25)
    self.assertAnswer(one.offset(), QPointF(1.5, 0.25))
    other.setOffset(0.25, 3.0)
    self.assertAnswer(other.offset(), QPointF(0.25, 3.0))

  def test_set_shape_mode(self) -> None:
    """What 'setShapeMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPixmapItem::setShapeMode(ShapeMode mode)
    one.setShapeMode(QGraphicsPixmapItem.ShapeMode.BoundingRectShape)
    self.assertAnswer(
        one.shapeMode(), QGraphicsPixmapItem.ShapeMode.BoundingRectShape)
    other.setShapeMode(QGraphicsPixmapItem.ShapeMode.HeuristicMaskShape)
    self.assertAnswer(
        other.shapeMode(), QGraphicsPixmapItem.ShapeMode.HeuristicMaskShape)

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPixmapItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsPixmapItem answers."""
    #  QGraphicsPixmapItem::QGraphicsPixmapItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsPixmapItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsPixmapItem(parent2)
    made = QGraphicsPixmapItem()
    #  QGraphicsPixmapItem::QGraphicsPixmapItem(const QPixmap &pixmap,
    #      QGraphicsItem *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsPixmapItem(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        parent3)
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsPixmapItem(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        parent4)
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, 2.0, 2.0))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(0.0, 0.0, 2.0, 2.0))
    made = QGraphicsPixmapItem(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPixmapItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)

class TestQGraphicsPixmapItemOfQt(TestQGraphicsPixmapItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
