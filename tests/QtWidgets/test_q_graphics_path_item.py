"""
TestQGraphicsPathItem asks each function of QGraphicsPathItem what Qt answers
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
from cutienator.QtWidgets import QGraphicsPathItem, QGraphicsRectItem
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsPathItem(CharonTest):
  """The functions of QGraphicsPathItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsPathItem()
    self.other = QGraphicsPathItem()

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsPathItem::path() const
    given = one.path()
    self.assertIs(type(given), QPainterPath)
    given = other.path()
    self.assertIs(type(given), QPainterPath)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsPathItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsPathItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPathItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPathItem::isObscuredBy(const QGraphicsItem *item) const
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
    #  QPainterPath QGraphicsPathItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsPathItem::type() const
    self.assertAnswer(one.type(), 2)
    self.assertAnswer(other.type(), 2)

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsPathItem::supportsExtension(Extension extension) const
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
    #  QVariant QGraphicsPathItem::extension(const QVariant &variant) const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPathItem::setPath(const QPainterPath &path)
    one.setPath(QPainterPath(QPointF(1.5, -2.0)))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    other.setPath(QPainterPath(QPointF(4.0, 0.5)))
    self.assertAnswer(other.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(other.sceneBoundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPathItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsPathItem answers."""
    #  QGraphicsPathItem::QGraphicsPathItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsPathItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsPathItem(parent2)
    made = QGraphicsPathItem()
    #  QGraphicsPathItem::QGraphicsPathItem(const QPainterPath &path,
    #      QGraphicsItem *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsPathItem(QPainterPath(QPointF(1.5, -2.0)), parent3)
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsPathItem(QPainterPath(QPointF(4.0, 0.5)), parent4)
    made = QGraphicsPathItem(QPainterPath(QPointF(1.5, -2.0)))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsPathItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsPathItemOfQt(TestQGraphicsPathItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
