"""
TestQCanvasImagePattern asks each function of QCanvasImagePattern what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasImage, QCanvasImagePattern
from cutienator.QtCore import QByteArray, QPointF, QSizeF
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasImagePattern(CharonTest):
  """The functions of QCanvasImagePattern."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasImagePattern()
    self.other = QCanvasImagePattern()

  def test_start_position(self) -> None:
    """What 'startPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QCanvasImagePattern::startPosition() const
    self.assertAnswer(one.startPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.startPosition(), QPointF(0.0, 0.0))

  def test_image_size(self) -> None:
    """What 'imageSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QCanvasImagePattern::imageSize() const
    self.assertAnswer(one.imageSize(), QSizeF(100.0, 100.0))
    self.assertAnswer(other.imageSize(), QSizeF(100.0, 100.0))

  def test_image(self) -> None:
    """What 'image' answers."""
    one, other = self.one, self.other
    #  QCanvasImage QCanvasImagePattern::image() const
    given = one.image()
    self.assertIs(type(given), QCanvasImage)
    given = other.image()
    self.assertIs(type(given), QCanvasImage)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasImagePattern::rotation() const
    self.assertAnswer(one.rotation(), 0.0)
    self.assertAnswer(other.rotation(), 0.0)

  def test_tint_color(self) -> None:
    """What 'tintColor' answers."""
    one, other = self.one, self.other
    #  QColor QCanvasImagePattern::tintColor() const
    self.assertAnswer(one.tintColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.tintColor(), QColor(255, 255, 255, 255))

  def test_set_start_position(self) -> None:
    """What 'setStartPosition' answers."""
    one, other = self.one, self.other
    #  void QCanvasImagePattern::setStartPosition(qreal x, qreal y)
    one.setStartPosition(1.5, 0.25)
    self.assertAnswer(one.startPosition(), QPointF(1.5, 0.25))
    other.setStartPosition(0.25, 3.0)
    self.assertAnswer(other.startPosition(), QPointF(0.25, 3.0))
    #  void QCanvasImagePattern::setStartPosition(QPointF point)
    one.setStartPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.startPosition(), QPointF(1.5, -2.0))
    other.setStartPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.startPosition(), QPointF(-0.75, 3.25))

  def test_set_image_size(self) -> None:
    """What 'setImageSize' answers."""
    one, other = self.one, self.other
    #  void QCanvasImagePattern::setImageSize(qreal width, qreal height)
    one.setImageSize(1.5, 0.25)
    self.assertAnswer(one.imageSize(), QSizeF(1.5, 0.25))
    other.setImageSize(0.25, 3.0)
    self.assertAnswer(other.imageSize(), QSizeF(0.25, 3.0))
    #  void QCanvasImagePattern::setImageSize(QSizeF size)
    one.setImageSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.imageSize(), QSizeF(2.5, 4.0))
    other.setImageSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.imageSize(), QSizeF(6.25, 1.5))

  def test_set_image(self) -> None:
    """What 'setImage' answers."""
    one, other = self.one, self.other
    #  void QCanvasImagePattern::setImage(const QCanvasImage &image)
    one.setImage(QCanvasImage())
    other.setImage(QCanvasImage())

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QCanvasImagePattern::setRotation(qreal rotation)
    one.setRotation(1.5)
    self.assertAnswer(one.rotation(), 1.5)
    other.setRotation(0.25)
    self.assertAnswer(other.rotation(), 0.25)

  def test_set_tint_color(self) -> None:
    """What 'setTintColor' answers."""
    one, other = self.one, self.other
    #  void QCanvasImagePattern::setTintColor(QColor color)
    one.setTintColor(QColor(12, 34, 56))
    self.assertAnswer(one.tintColor(), QColor(12, 34, 56, 255))
    other.setTintColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.tintColor(), QColor(200, 100, 50, 128))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCanvasImagePattern &lhs, const
    #      QCanvasImagePattern &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCanvasImagePattern(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCanvasImagePattern &lhs, const
    #      QCanvasImagePattern &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCanvasImagePattern(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QCanvasImagePattern
    #      &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00@Y\x00\x00\x00\x00\x00\x00@Y\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x01\xff\xff\xff\xff\xff\xff\xff'
            b'\xff\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00@Y\x00\x00\x00\x00\x00\x00@Y\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x01\xff\xff\xff\xff\xff\xff\xff'
            b'\xff\x00\x00'))
    #  QDebug operator<<(QDebug a0, const QCanvasImagePattern &a1)
    self.assertAnswer(
        self.debugged(one),
        'QCanvasImagePattern(QPointF(0,0), QSizeF(100, 100)) ')
    self.assertAnswer(
        self.debugged(other),
        'QCanvasImagePattern(QPointF(0,0), QSizeF(100, 100)) ')

  def test_made(self) -> None:
    """What a new QCanvasImagePattern answers."""
    one, other = self.one, self.other
    #  QCanvasImagePattern::QCanvasImagePattern()
    made = QCanvasImagePattern()
    #  QCanvasImagePattern::QCanvasImagePattern(const QCanvasImage &image)
    made = QCanvasImagePattern(QCanvasImage())
    self.assertAnswer(made.imageSize(), QSizeF(0.0, 0.0))
    made = QCanvasImagePattern(QCanvasImage())
    self.assertAnswer(made.imageSize(), QSizeF(0.0, 0.0))
    #  QCanvasImagePattern::QCanvasImagePattern(const QCanvasImage &image,
    #      QPointF startPosition, QSizeF imageSize)
    made = QCanvasImagePattern(
        QCanvasImage(), QPointF(1.5, -2.0), QSizeF(2.5, 4.0))
    self.assertAnswer(made.startPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(made.imageSize(), QSizeF(2.5, 4.0))
    made = QCanvasImagePattern(
        QCanvasImage(), QPointF(-0.75, 3.25), QSizeF(6.25, 1.5))
    self.assertAnswer(made.startPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.imageSize(), QSizeF(6.25, 1.5))
    #  QCanvasImagePattern::QCanvasImagePattern(const QCanvasImage &image,
    #      qreal startX, qreal startY, qreal imageWidth, qreal imageHeight)
    made = QCanvasImagePattern(QCanvasImage(), 1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.startPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(made.imageSize(), QSizeF(3.0, -2.5))
    made = QCanvasImagePattern(QCanvasImage(), 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.startPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(made.imageSize(), QSizeF(-2.5, 1.5))
    #  QCanvasImagePattern::QCanvasImagePattern(const QCanvasImagePattern
    #      &a0)
    made = QCanvasImagePattern(other)
    made = QCanvasImagePattern(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasImagePattern::swap(QCanvasImagePattern &other)
    one.swap(other)
    other.swap(one)
