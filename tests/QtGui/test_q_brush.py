"""
TestQBrush asks each function of QBrush what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, Qt
from cutienator.QtGui import QBrush, QColor, QGradient, QGuiApplication
from cutienator.QtGui import QImage, QPixmap, QTransform

from tests.charon_test import CharonTest


class TestQBrush(CharonTest):
  """The functions of QBrush."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBrush(QColor(12, 34, 56))
    self.other = QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)
    self.empty = QBrush()

  def test_style(self) -> None:
    """What 'style' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::BrushStyle QBrush::style() const
    self.assertAnswer(one.style(), Qt.BrushStyle.SolidPattern)
    self.assertAnswer(other.style(), Qt.BrushStyle.Dense4Pattern)
    self.assertAnswer(empty.style(), Qt.BrushStyle.NoBrush)

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTransform QBrush::transform() const
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        empty.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPixmap QBrush::texture() const
    given = one.texture()
    self.assertIs(type(given), QPixmap)
    given = other.texture()
    self.assertIs(type(given), QPixmap)
    given = empty.texture()
    self.assertIs(type(given), QPixmap)

  def test_texture_image(self) -> None:
    """What 'textureImage' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QImage QBrush::textureImage() const
    self.assertAnswer(one.textureImage(), QImage())
    self.assertAnswer(other.textureImage(), QImage())
    self.assertAnswer(empty.textureImage(), QImage())

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const QColor &QBrush::color() const
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 255))
    self.assertAnswer(empty.color(), QColor(0, 0, 0, 255))

  def test_gradient(self) -> None:
    """What 'gradient' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const QGradient *QBrush::gradient() const
    self.assertIsNone(one.gradient())
    self.assertIsNone(other.gradient())
    self.assertIsNone(empty.gradient())

  def test_is_opaque(self) -> None:
    """What 'isOpaque' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QBrush::isOpaque() const
    self.assertAnswer(one.isOpaque(), True)
    self.assertAnswer(other.isOpaque(), False)
    self.assertAnswer(empty.isOpaque(), False)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QBrush::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), False)

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QBrush::setStyle(Qt::BrushStyle a0)
    one.setStyle(Qt.BrushStyle.SolidPattern)
    self.assertAnswer(one, QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setStyle(Qt.BrushStyle.TexturePattern)
    self.assertAnswer(
        other, QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_transform(self) -> None:
    """What 'setTransform' answers."""
    one, other = self.one, self.other
    #  void QBrush::setTransform(const QTransform &a0)
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    other.setTransform(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))

  def test_set_texture(self) -> None:
    """What 'setTexture' answers."""
    one, other = self.one, self.other
    #  void QBrush::setTexture(const QPixmap &pixmap)
    one.setTexture(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.setTexture(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_set_texture_image(self) -> None:
    """What 'setTextureImage' answers."""
    one, other = self.one, self.other
    #  void QBrush::setTextureImage(const QImage &image)
    one.setTextureImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setTextureImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QBrush::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one, QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other, QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(5)))
    #  void QBrush::setColor(Qt::GlobalColor color)
    one.setColor(Qt.GlobalColor.color1)
    self.assertAnswer(one, QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    other.setColor(Qt.GlobalColor.transparent)
    self.assertAnswer(other, QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(5)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QBrush::operator==(const QBrush &b) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QBrush(QColor(12, 34, 56)), False)
    #  bool operator==(const QBrush &lhs, const QColor &rhs)
    self.assertAnswer(one == QColor(12, 34, 56), True)
    self.assertAnswer(other == QColor(200, 100, 50, 128), False)
    self.assertAnswer(one == QColor(0, 255, 127), False)
    self.assertAnswer(other == QColor(12, 34, 56), False)
    #  bool operator==(const QBrush &lhs, const Qt::GlobalColor &rhs)
    self.assertAnswer(one == Qt.GlobalColor.color1, False)
    self.assertAnswer(other == Qt.GlobalColor.transparent, False)
    self.assertAnswer(one == Qt.GlobalColor.cyan, False)
    self.assertAnswer(other == Qt.GlobalColor.red, False)
    #  bool operator==(const QBrush &lhs, const Qt::BrushStyle &rhs)
    self.assertAnswer(one == Qt.BrushStyle.SolidPattern, False)
    self.assertAnswer(other == Qt.BrushStyle.TexturePattern, False)
    self.assertAnswer(one == Qt.BrushStyle.VerPattern, False)
    self.assertAnswer(other == Qt.BrushStyle.Dense6Pattern, False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QBrush::operator!=(const QBrush &b) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QBrush(QColor(12, 34, 56)), True)
    #  bool operator!=(const QBrush &lhs, const QColor &rhs)
    self.assertAnswer(one != QColor(12, 34, 56), False)
    self.assertAnswer(other != QColor(200, 100, 50, 128), True)
    self.assertAnswer(one != QColor(0, 255, 127), True)
    self.assertAnswer(other != QColor(12, 34, 56), True)
    #  bool operator!=(const QBrush &lhs, const Qt::GlobalColor &rhs)
    self.assertAnswer(one != Qt.GlobalColor.color1, True)
    self.assertAnswer(other != Qt.GlobalColor.transparent, True)
    self.assertAnswer(one != Qt.GlobalColor.cyan, True)
    self.assertAnswer(other != Qt.GlobalColor.red, True)
    #  bool operator!=(const QBrush &lhs, const Qt::BrushStyle &rhs)
    self.assertAnswer(one != Qt.BrushStyle.SolidPattern, True)
    self.assertAnswer(other != Qt.BrushStyle.TexturePattern, True)
    self.assertAnswer(one != Qt.BrushStyle.VerPattern, True)
    self.assertAnswer(other != Qt.BrushStyle.Dense6Pattern, True)

  def test_made(self) -> None:
    """What a new QBrush answers."""
    #  QBrush::QBrush()
    self.assertAnswer(
        QBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    #  QBrush::QBrush(Qt::BrushStyle bs)
    self.assertAnswer(
        QBrush(Qt.BrushStyle.SolidPattern),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        QBrush(Qt.BrushStyle.TexturePattern),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    #  QBrush::QBrush(const QColor &color, Qt::BrushStyle bs)
    self.assertAnswer(
        QBrush(QColor(12, 34, 56), Qt.BrushStyle.SolidPattern),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle.TexturePattern),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    #  QBrush::QBrush(Qt::GlobalColor color, Qt::BrushStyle bs)
    self.assertAnswer(
        QBrush(Qt.GlobalColor.color1, Qt.BrushStyle.SolidPattern),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        QBrush(Qt.GlobalColor.transparent, Qt.BrushStyle.TexturePattern),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        QBrush(Qt.GlobalColor.color1),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    #  QBrush::QBrush(const QBrush &brush)
    self.assertAnswer(
        QBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        QBrush(QBrush(QColor(12, 34, 56))),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    #  QBrush::QBrush(const QGradient &gradient)
    self.assertAnswer(
        QBrush(QGradient()), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QBrush::swap(QBrush &other)
    given = QBrush(QColor(12, 34, 56))
    one.swap(given)
    self.assertAnswer(one, QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given, QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    given = QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)
    other.swap(given)
    self.assertAnswer(
        other, QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        given, QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
