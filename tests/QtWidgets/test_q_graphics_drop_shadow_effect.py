"""
TestQGraphicsDropShadowEffect asks each function of QGraphicsDropShadowEffect
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, QRectF
from cutienator.QtGui import QColor, QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsDropShadowEffect

from tests.charon_test import CharonTest


class TestQGraphicsDropShadowEffect(CharonTest):
  """The functions of QGraphicsDropShadowEffect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsDropShadowEffect()
    self.other = QGraphicsDropShadowEffect()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsDropShadowEffect::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QGraphicsDropShadowEffect.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QGraphicsDropShadowEffect.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QGraphicsDropShadowEffect.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsDropShadowEffect.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsDropShadowEffect::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bounding_rect_for(self) -> None:
    """What 'boundingRectFor' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsDropShadowEffect::boundingRectFor(const QRectF &rect)
    #      const
    self.assertAnswer(
        one.boundingRectFor(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 49.0, 39.5))
    self.assertAnswer(
        other.boundingRectFor(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 34.0, 24.0))

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsDropShadowEffect::offset() const
    self.assertAnswer(one.offset(), QPointF(8.0, 8.0))
    self.assertAnswer(other.offset(), QPointF(8.0, 8.0))

  def test_x_offset(self) -> None:
    """What 'xOffset' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsDropShadowEffect::xOffset() const
    self.assertAnswer(one.xOffset(), 8.0)
    self.assertAnswer(other.xOffset(), 8.0)

  def test_y_offset(self) -> None:
    """What 'yOffset' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsDropShadowEffect::yOffset() const
    self.assertAnswer(one.yOffset(), 8.0)
    self.assertAnswer(other.yOffset(), 8.0)

  def test_blur_radius(self) -> None:
    """What 'blurRadius' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsDropShadowEffect::blurRadius() const
    self.assertAnswer(one.blurRadius(), 1.0)
    self.assertAnswer(other.blurRadius(), 1.0)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QGraphicsDropShadowEffect::color() const
    self.assertAnswer(one.color(), QColor(63, 63, 63, 180))
    self.assertAnswer(other.color(), QColor(63, 63, 63, 180))

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::setOffset(const QPointF &ofs)
    one.setOffset(QPointF(1.5, -2.0))
    self.assertAnswer(one.offset(), QPointF(1.5, -2.0))
    self.assertAnswer(one.xOffset(), 1.5)
    self.assertAnswer(one.yOffset(), -2.0)
    other.setOffset(QPointF(-0.75, 3.25))
    self.assertAnswer(other.offset(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.xOffset(), -0.75)
    self.assertAnswer(other.yOffset(), 3.25)
    #  void QGraphicsDropShadowEffect::setOffset(qreal dx, qreal dy)
    one.setOffset(1.5, 0.25)
    self.assertAnswer(one.offset(), QPointF(1.5, 0.25))
    self.assertAnswer(one.yOffset(), 0.25)
    other.setOffset(0.25, 3.0)
    self.assertAnswer(other.offset(), QPointF(0.25, 3.0))
    self.assertAnswer(other.xOffset(), 0.25)
    self.assertAnswer(other.yOffset(), 3.0)
    #  void QGraphicsDropShadowEffect::setOffset(qreal d)
    one.setOffset(1.5)
    self.assertAnswer(one.offset(), QPointF(1.5, 1.5))
    self.assertAnswer(one.yOffset(), 1.5)
    other.setOffset(0.25)
    self.assertAnswer(other.offset(), QPointF(0.25, 0.25))
    self.assertAnswer(other.yOffset(), 0.25)

  def test_set_xoffset(self) -> None:
    """What 'setXOffset' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::setXOffset(qreal dx)
    one.setXOffset(1.5)
    self.assertAnswer(one.offset(), QPointF(1.5, 8.0))
    self.assertAnswer(one.xOffset(), 1.5)
    other.setXOffset(0.25)
    self.assertAnswer(other.offset(), QPointF(0.25, 8.0))
    self.assertAnswer(other.xOffset(), 0.25)

  def test_set_yoffset(self) -> None:
    """What 'setYOffset' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::setYOffset(qreal dy)
    one.setYOffset(1.5)
    self.assertAnswer(one.offset(), QPointF(8.0, 1.5))
    self.assertAnswer(one.yOffset(), 1.5)
    other.setYOffset(0.25)
    self.assertAnswer(other.offset(), QPointF(8.0, 0.25))
    self.assertAnswer(other.yOffset(), 0.25)

  def test_set_blur_radius(self) -> None:
    """What 'setBlurRadius' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::setBlurRadius(qreal blurRadius)
    one.setBlurRadius(1.5)
    self.assertAnswer(one.blurRadius(), 1.5)
    other.setBlurRadius(0.25)
    self.assertAnswer(other.blurRadius(), 0.25)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_made(self) -> None:
    """What a new QGraphicsDropShadowEffect answers."""
    #  QGraphicsDropShadowEffect::QGraphicsDropShadowEffect(QObject *parent)
    parent = QObject()
    made = QGraphicsDropShadowEffect(parent)
    parent2 = QObject()
    made = QGraphicsDropShadowEffect(parent2)
    made = QGraphicsDropShadowEffect()

  def test_offset_changed(self) -> None:
    """What 'offsetChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::offsetChanged(const QPointF &offset)
    self.assertEmits(
        one.offsetChanged, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.offsetChanged,
        (QPointF(-0.75, 3.25),),
        (QPointF(-0.75, 3.25),))

  def test_blur_radius_changed(self) -> None:
    """What 'blurRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::blurRadiusChanged(qreal blurRadius)
    self.assertEmits(one.blurRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.blurRadiusChanged, (0.25,), (0.25,))

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::colorChanged(const QColor &color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_draw(self) -> None:
    """What 'draw' answers."""
    one, other = self.one, self.other
    #  void QGraphicsDropShadowEffect::draw(QPainter *painter)
    painter = QPainter(QPixmap(40, 30))
    one.draw(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.draw(painter2)

class TestQGraphicsDropShadowEffectOfQt(TestQGraphicsDropShadowEffect):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
