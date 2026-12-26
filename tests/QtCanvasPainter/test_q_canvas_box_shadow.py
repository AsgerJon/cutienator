"""
TestQCanvasBoxShadow asks each function of QCanvasBoxShadow what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasBoxShadow
from cutienator.QtCore import QByteArray, QRectF
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasBoxShadow(CharonTest):
  """The functions of QCanvasBoxShadow."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasBoxShadow(1.5, 0.25, 3.0, -2.5)
    self.other = QCanvasBoxShadow()

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QCanvasBoxShadow::rect() const
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 100.0, 100.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QCanvasBoxShadow::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.5, -0.75, 5.0, -0.5))
    self.assertAnswer(other.boundingRect(), QRectF(-1.0, -1.0, 102.0, 102.0))

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::radius() const
    self.assertAnswer(one.radius(), 0.0)
    self.assertAnswer(other.radius(), 0.0)

  def test_blur(self) -> None:
    """What 'blur' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::blur() const
    self.assertAnswer(one.blur(), 0.0)
    self.assertAnswer(other.blur(), 0.0)

  def test_spread(self) -> None:
    """What 'spread' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::spread() const
    self.assertAnswer(one.spread(), 0.0)
    self.assertAnswer(other.spread(), 0.0)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasBoxShadow::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 255))

  def test_top_left_radius(self) -> None:
    """What 'topLeftRadius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::topLeftRadius() const
    self.assertAnswer(one.topLeftRadius(), -1.0)
    self.assertAnswer(other.topLeftRadius(), -1.0)

  def test_top_right_radius(self) -> None:
    """What 'topRightRadius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::topRightRadius() const
    self.assertAnswer(one.topRightRadius(), -1.0)
    self.assertAnswer(other.topRightRadius(), -1.0)

  def test_bottom_left_radius(self) -> None:
    """What 'bottomLeftRadius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::bottomLeftRadius() const
    self.assertAnswer(one.bottomLeftRadius(), -1.0)
    self.assertAnswer(other.bottomLeftRadius(), -1.0)

  def test_bottom_right_radius(self) -> None:
    """What 'bottomRightRadius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxShadow::bottomRightRadius() const
    self.assertAnswer(one.bottomRightRadius(), -1.0)
    self.assertAnswer(other.bottomRightRadius(), -1.0)

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setRect(const QRectF &rect)
    one.setRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.boundingRect(), QRectF(0.5, 1.0, 42.0, 32.5))
    other.setRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.boundingRect(), QRectF(-6.25, 9.0, 27.0, 17.0))
    #  void QCanvasBoxShadow::setRect(qreal x, qreal y, qreal width, qreal
    #      height)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(one.boundingRect(), QRectF(0.5, -0.75, 5.0, -0.5))
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(-0.75, 2.0, -0.5, 3.5))

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setRadius(qreal radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)

  def test_set_blur(self) -> None:
    """What 'setBlur' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setBlur(qreal blur)
    one.setBlur(1.5)
    self.assertAnswer(one.boundingRect(), QRectF(-1.0, -2.25, 8.0, 2.5))
    self.assertAnswer(one.blur(), 1.5)
    other.setBlur(0.25)
    self.assertAnswer(
        other.boundingRect(), QRectF(-1.25, -1.25, 102.5, 102.5))
    self.assertAnswer(other.blur(), 0.25)

  def test_set_spread(self) -> None:
    """What 'setSpread' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setSpread(qreal spread)
    one.setSpread(1.5)
    self.assertAnswer(one.boundingRect(), QRectF(-1.0, -2.25, 8.0, 2.5))
    self.assertAnswer(one.spread(), 1.5)
    other.setSpread(0.25)
    self.assertAnswer(
        other.boundingRect(), QRectF(-1.25, -1.25, 102.5, 102.5))
    self.assertAnswer(other.spread(), 0.25)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_top_left_radius(self) -> None:
    """What 'setTopLeftRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setTopLeftRadius(qreal radius)
    one.setTopLeftRadius(1.5)
    self.assertAnswer(one.topLeftRadius(), 1.5)
    other.setTopLeftRadius(0.25)
    self.assertAnswer(other.topLeftRadius(), 0.25)

  def test_set_top_right_radius(self) -> None:
    """What 'setTopRightRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setTopRightRadius(qreal radius)
    one.setTopRightRadius(1.5)
    self.assertAnswer(one.topRightRadius(), 1.5)
    other.setTopRightRadius(0.25)
    self.assertAnswer(other.topRightRadius(), 0.25)

  def test_set_bottom_left_radius(self) -> None:
    """What 'setBottomLeftRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setBottomLeftRadius(qreal radius)
    one.setBottomLeftRadius(1.5)
    self.assertAnswer(one.bottomLeftRadius(), 1.5)
    other.setBottomLeftRadius(0.25)
    self.assertAnswer(other.bottomLeftRadius(), 0.25)

  def test_set_bottom_right_radius(self) -> None:
    """What 'setBottomRightRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::setBottomRightRadius(qreal radius)
    one.setBottomRightRadius(1.5)
    self.assertAnswer(one.bottomRightRadius(), 1.5)
    other.setBottomRightRadius(0.25)
    self.assertAnswer(other.bottomRightRadius(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasBoxShadow &lhs, const QCanvasBoxShadow
    #      &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasBoxShadow(1.5, 0.25, 3.0, -2.5), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasBoxShadow &lhs, const QCanvasBoxShadow
    #      &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasBoxShadow(1.5, 0.25, 3.0, -2.5), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QCanvasBoxShadow &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'?\xf8\x00\x00\x00\x00\x00\x00?\xd0\x00\x00\x00\x00\x00\x00@'
            b'\x08\x00\x00\x00\x00\x00\x00\xc0\x04\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\xbf\xf0\x00\x00\x00\x00'
            b'\x00\x00\xbf\xf0\x00\x00\x00\x00\x00\x00\xbf\xf0\x00\x00\x00'
            b'\x00\x00\x00\xbf\xf0\x00\x00\x00\x00\x00\x00\x01\xff\xff\x00'
            b'\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00@Y\x00\x00\x00\x00\x00\x00@Y\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\xbf\xf0\x00\x00\x00\x00\x00'
            b'\x00\xbf\xf0\x00\x00\x00\x00\x00\x00\xbf\xf0\x00\x00\x00\x00'
            b'\x00\x00\xbf\xf0\x00\x00\x00\x00\x00\x00\x01\xff\xff\x00\x00'
            b'\x00\x00\x00\x00\x00\x00'))
    #  QDebug operator<<(QDebug a0, const QCanvasBoxShadow &a1)
    self.assertAnswer(
        self.debugged(one), 'QCanvasBoxShadow(QRectF(1.5,0.25 3x-2.5)) ')
    self.assertAnswer(
        self.debugged(other), 'QCanvasBoxShadow(QRectF(0,0 100x100)) ')

  def test_made(self) -> None:
    """What a new QCanvasBoxShadow answers."""
    one, other = self.one, self.other
    #  QCanvasBoxShadow::QCanvasBoxShadow()
    made = QCanvasBoxShadow()
    self.assertAnswer(made.rect(), QRectF(0.0, 0.0, 100.0, 100.0))
    self.assertAnswer(made.boundingRect(), QRectF(-1.0, -1.0, 102.0, 102.0))
    #  QCanvasBoxShadow::QCanvasBoxShadow(qreal x, qreal y, qreal width,
    #      qreal height)
    made = QCanvasBoxShadow(1.5, 0.25, 3.0, -2.5)
    made = QCanvasBoxShadow(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(made.boundingRect(), QRectF(-0.75, 2.0, -0.5, 3.5))
    #  QCanvasBoxShadow::QCanvasBoxShadow(const QRectF &rect)
    made = QCanvasBoxShadow(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.boundingRect(), QRectF(0.5, 1.0, 42.0, 32.5))
    made = QCanvasBoxShadow(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.boundingRect(), QRectF(-6.25, 9.0, 27.0, 17.0))
    #  QCanvasBoxShadow::QCanvasBoxShadow(const QCanvasBoxShadow &a0)
    made = QCanvasBoxShadow(other)
    self.assertAnswer(made.rect(), QRectF(0.0, 0.0, 100.0, 100.0))
    self.assertAnswer(made.boundingRect(), QRectF(-1.0, -1.0, 102.0, 102.0))
    made = QCanvasBoxShadow(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxShadow::swap(QCanvasBoxShadow &other)
    one.swap(other)
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 100.0, 100.0))
    self.assertAnswer(one.boundingRect(), QRectF(-1.0, -1.0, 102.0, 102.0))
    other.swap(one)
