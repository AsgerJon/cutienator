"""
TestQRawFont asks each function of QRawFont what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QFont, QGuiApplication, QRawFont

from tests.charon_test import CharonTest


class TestQRawFont(CharonTest):
  """The functions of QRawFont."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRawFont()
    self.other = QRawFont()

  def test_pixel_size(self) -> None:
    """What 'pixelSize' answers."""
    one, other = self.one, self.other
    #  qreal QRawFont::pixelSize() const
    self.assertAnswer(one.pixelSize(), 0.0)
    self.assertAnswer(other.pixelSize(), 0.0)

  def test_set_pixel_size(self) -> None:
    """What 'setPixelSize' answers."""
    one, other = self.one, self.other
    #  void QRawFont::setPixelSize(qreal pixelSize)
    one.setPixelSize(1.5)
    other.setPixelSize(0.25)

  def test_made(self) -> None:
    """What a new QRawFont answers."""
    one, other = self.one, self.other
    #  QRawFont::QRawFont()
    made = QRawFont()
    #  QRawFont::QRawFont(const QString &fileName, qreal pixelSize,
    #      QFont::HintingPreference hintingPreference)
    made = QRawFont(
        'Hello World', 1.5, QFont.HintingPreference.PreferNoHinting)
    made = QRawFont(
        'abcdefgh', 0.25, QFont.HintingPreference.PreferFullHinting)
    made = QRawFont('Hello World', 1.5)
    #  QRawFont::QRawFont(const QByteArray &fontData, qreal pixelSize,
    #      QFont::HintingPreference hintingPreference)
    made = QRawFont(
        QByteArray(b'Hello World'),
        1.5,
        QFont.HintingPreference.PreferNoHinting)
    made = QRawFont(
        QByteArray(b'abcdefgh'),
        0.25,
        QFont.HintingPreference.PreferFullHinting)
    made = QRawFont(QByteArray(b'Hello World'), 1.5)
    #  QRawFont::QRawFont(const QRawFont &other)
    made = QRawFont(other)
    made = QRawFont(one)
