"""
TestQRgba64 asks each function of QRgba64 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRgba64

from tests.charon_test import CharonTest


class TestQRgba64(CharonTest):
  """The functions of QRgba64."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRgba64.fromRgba64(1000, 20000, 300, 65535)
    self.other = QRgba64.fromRgba64(65535, 128, 4000, 30000)
    self.empty = QRgba64()

  def test_from_rgba64(self) -> None:
    """What 'fromRgba64' answers."""
    #  QRgba64 QRgba64::fromRgba64(quint64 c)
    self.assertAnswer(QRgba64.fromRgba64(2), QRgba64.fromRgba64(2, 0, 0, 0))
    self.assertAnswer(QRgba64.fromRgba64(3), QRgba64.fromRgba64(3, 0, 0, 0))
    #  QRgba64 QRgba64::fromRgba64(quint16 red, quint16 green, quint16 blue,
    #      quint16 alpha)
    self.assertAnswer(
        QRgba64.fromRgba64(2, 3, 5, 7), QRgba64.fromRgba64(2, 3, 5, 7))
    self.assertAnswer(
        QRgba64.fromRgba64(3, 5, 7, 2), QRgba64.fromRgba64(3, 5, 7, 2))

  def test_from_rgba(self) -> None:
    """What 'fromRgba' answers."""
    #  QRgba64 QRgba64::fromRgba(quint8 red, quint8 green, quint8 blue,
    #      quint8 alpha)
    self.assertAnswer(
        QRgba64.fromRgba(2, 3, 5, 7),
        QRgba64.fromRgba64(514, 771, 1285, 1799))
    self.assertAnswer(
        QRgba64.fromRgba(3, 5, 7, 2),
        QRgba64.fromRgba64(771, 1285, 1799, 514))

  def test_from_argb32(self) -> None:
    """What 'fromArgb32' answers."""
    #  QRgba64 QRgba64::fromArgb32(uint rgb)
    self.assertAnswer(
        QRgba64.fromArgb32(2), QRgba64.fromRgba64(0, 0, 514, 0))
    self.assertAnswer(
        QRgba64.fromArgb32(3), QRgba64.fromRgba64(0, 0, 771, 0))

  def test_is_opaque(self) -> None:
    """What 'isOpaque' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRgba64::isOpaque() const
    self.assertAnswer(one.isOpaque(), True)
    self.assertAnswer(other.isOpaque(), False)
    self.assertAnswer(empty.isOpaque(), False)

  def test_is_transparent(self) -> None:
    """What 'isTransparent' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRgba64::isTransparent() const
    self.assertAnswer(one.isTransparent(), False)
    self.assertAnswer(other.isTransparent(), False)
    self.assertAnswer(empty.isTransparent(), True)

  def test_red(self) -> None:
    """What 'red' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint16 QRgba64::red() const
    self.assertAnswer(one.red(), 1000)
    self.assertAnswer(other.red(), 65535)
    self.assertAnswer(empty.red(), 0)

  def test_green(self) -> None:
    """What 'green' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint16 QRgba64::green() const
    self.assertAnswer(one.green(), 20000)
    self.assertAnswer(other.green(), 128)
    self.assertAnswer(empty.green(), 0)

  def test_blue(self) -> None:
    """What 'blue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint16 QRgba64::blue() const
    self.assertAnswer(one.blue(), 300)
    self.assertAnswer(other.blue(), 4000)
    self.assertAnswer(empty.blue(), 0)

  def test_alpha(self) -> None:
    """What 'alpha' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint16 QRgba64::alpha() const
    self.assertAnswer(one.alpha(), 65535)
    self.assertAnswer(other.alpha(), 30000)
    self.assertAnswer(empty.alpha(), 0)

  def test_red8(self) -> None:
    """What 'red8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint8 QRgba64::red8() const
    self.assertAnswer(one.red8(), 4)
    self.assertAnswer(other.red8(), 255)
    self.assertAnswer(empty.red8(), 0)

  def test_green8(self) -> None:
    """What 'green8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint8 QRgba64::green8() const
    self.assertAnswer(one.green8(), 78)
    self.assertAnswer(other.green8(), 0)
    self.assertAnswer(empty.green8(), 0)

  def test_blue8(self) -> None:
    """What 'blue8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint8 QRgba64::blue8() const
    self.assertAnswer(one.blue8(), 1)
    self.assertAnswer(other.blue8(), 16)
    self.assertAnswer(empty.blue8(), 0)

  def test_alpha8(self) -> None:
    """What 'alpha8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  quint8 QRgba64::alpha8() const
    self.assertAnswer(one.alpha8(), 255)
    self.assertAnswer(other.alpha8(), 117)
    self.assertAnswer(empty.alpha8(), 0)

  def test_to_argb32(self) -> None:
    """What 'toArgb32' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  uint QRgba64::toArgb32() const
    self.assertAnswer(one.toArgb32(), 4278472193)
    self.assertAnswer(other.toArgb32(), 1979645968)
    self.assertAnswer(empty.toArgb32(), 0)

  def test_to_rgb16(self) -> None:
    """What 'toRgb16' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  ushort QRgba64::toRgb16() const
    self.assertAnswer(one.toRgb16(), 608)
    self.assertAnswer(other.toRgb16(), 63489)
    self.assertAnswer(empty.toRgb16(), 0)

  def test_premultiplied(self) -> None:
    """What 'premultiplied' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRgba64 QRgba64::premultiplied() const
    self.assertAnswer(
        one.premultiplied(), QRgba64.fromRgba64(1000, 20000, 300, 65535))
    self.assertAnswer(
        other.premultiplied(), QRgba64.fromRgba64(30000, 59, 1831, 30000))
    self.assertAnswer(empty.premultiplied(), QRgba64.fromRgba64(0, 0, 0, 0))

  def test_unpremultiplied(self) -> None:
    """What 'unpremultiplied' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRgba64 QRgba64::unpremultiplied() const
    self.assertAnswer(
        one.unpremultiplied(), QRgba64.fromRgba64(1000, 20000, 300, 65535))
    self.assertAnswer(
        other.unpremultiplied(), QRgba64.fromRgba64(12089, 280, 8738, 30000))
    self.assertAnswer(
        empty.unpremultiplied(), QRgba64.fromRgba64(0, 0, 0, 0))

  def test_set_red(self) -> None:
    """What 'setRed' answers."""
    one, other = self.one, self.other
    #  void QRgba64::setRed(quint16 _red)
    one.setRed(2)
    self.assertAnswer(one, QRgba64.fromRgba64(2, 20000, 300, 65535))
    other.setRed(3)
    self.assertAnswer(other, QRgba64.fromRgba64(3, 128, 4000, 30000))

  def test_set_green(self) -> None:
    """What 'setGreen' answers."""
    one, other = self.one, self.other
    #  void QRgba64::setGreen(quint16 _green)
    one.setGreen(2)
    self.assertAnswer(one, QRgba64.fromRgba64(1000, 2, 300, 65535))
    other.setGreen(3)
    self.assertAnswer(other, QRgba64.fromRgba64(65535, 3, 4000, 30000))

  def test_set_blue(self) -> None:
    """What 'setBlue' answers."""
    one, other = self.one, self.other
    #  void QRgba64::setBlue(quint16 _blue)
    one.setBlue(2)
    self.assertAnswer(one, QRgba64.fromRgba64(1000, 20000, 2, 65535))
    other.setBlue(3)
    self.assertAnswer(other, QRgba64.fromRgba64(65535, 128, 3, 30000))

  def test_set_alpha(self) -> None:
    """What 'setAlpha' answers."""
    one, other = self.one, self.other
    #  void QRgba64::setAlpha(quint16 _alpha)
    one.setAlpha(2)
    self.assertAnswer(one, QRgba64.fromRgba64(1000, 20000, 300, 2))
    other.setAlpha(3)
    self.assertAnswer(other, QRgba64.fromRgba64(65535, 128, 4000, 3))

  def test_made(self) -> None:
    """What a new QRgba64 answers."""
    #  QRgba64::QRgba64()
    self.assertAnswer(QRgba64(), QRgba64.fromRgba64(0, 0, 0, 0))
    #  QRgba64::QRgba64(const QRgba64 &other)
    self.assertAnswer(
        QRgba64(QRgba64.fromRgba64(65535, 128, 4000, 30000)),
        QRgba64.fromRgba64(65535, 128, 4000, 30000))
    self.assertAnswer(
        QRgba64(QRgba64.fromRgba64(1000, 20000, 300, 65535)),
        QRgba64.fromRgba64(1000, 20000, 300, 65535))
