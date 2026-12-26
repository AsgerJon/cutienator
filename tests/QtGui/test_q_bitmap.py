"""
TestQBitmap asks each function of QBitmap what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, QSize, QSizeF, Qt
from cutienator.QtGui import QBitmap, QGuiApplication, QImage, QPixmap
from cutienator.QtGui import QTransform

from tests.charon_test import CharonTest


class TestQBitmap(CharonTest):
  """The functions of QBitmap."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBitmap(2, 3)
    self.other = QBitmap()

  def test_from_image(self) -> None:
    """What 'fromImage' answers."""
    #  QBitmap QBitmap::fromImage(const QImage &image,
    #      Qt::ImageConversionFlags flags)
    given = QBitmap.fromImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        Qt.ImageConversionFlags.ColorMode_Mask)
    self.assertIs(type(given), QBitmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 1)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(given.colorCount(), 2)
    given = QBitmap.fromImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        Qt.ImageConversionFlags.NoFormatConversion)
    self.assertIs(type(given), QBitmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 1)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(given.colorCount(), 2)
    given = QBitmap.fromImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertIs(type(given), QBitmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 1)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(given.colorCount(), 2)

  def test_from_pixmap(self) -> None:
    """What 'fromPixmap' answers."""
    #  QBitmap QBitmap::fromPixmap(const QPixmap &pixmap)
    given = QBitmap.fromPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertIs(type(given), QBitmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 1)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(given.colorCount(), 2)
    given = QBitmap.fromPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    self.assertIs(type(given), QBitmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 1)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(given.colorCount(), 2)

  def test_transformed(self) -> None:
    """What 'transformed' answers."""
    one, other = self.one, self.other
    #  QBitmap QBitmap::transformed(const QTransform &matrix) const
    given = one.transformed(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertIs(type(given), QBitmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 8)
    self.assertAnswer(given.size(), QSize(3, 8))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 8))
    self.assertAnswer(given.depth(), 1)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 8.0))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 2)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(given.colorCount(), 2)
    given = other.transformed(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertIs(type(given), QBitmap)

  def test_made(self) -> None:
    """What a new QBitmap answers."""
    one, other = self.one, self.other
    #  QBitmap::QBitmap()
    made = QBitmap()
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.width(), 0)
    self.assertAnswer(made.height(), 0)
    self.assertAnswer(made.size(), QSize(0, 0))
    self.assertAnswer(made.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.depth(), 0)
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(made.toImage(), QImage())
    self.assertAnswer(made.cacheKey(), 0)
    self.assertAnswer(made.widthMM(), 0)
    self.assertAnswer(made.heightMM(), 0)
    self.assertAnswer(made.logicalDpiX(), 0)
    self.assertAnswer(made.logicalDpiY(), 0)
    self.assertAnswer(made.physicalDpiX(), 0)
    self.assertAnswer(made.physicalDpiY(), 0)
    self.assertAnswer(made.devicePixelRatioF(), 0.0)
    self.assertAnswer(made.colorCount(), 0)
    #  QBitmap::QBitmap(const QBitmap &other)
    made = QBitmap(other)
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.width(), 0)
    self.assertAnswer(made.height(), 0)
    self.assertAnswer(made.size(), QSize(0, 0))
    self.assertAnswer(made.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.depth(), 0)
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(made.toImage(), QImage())
    self.assertAnswer(made.cacheKey(), 0)
    self.assertAnswer(made.isDetached(), False)
    self.assertAnswer(made.widthMM(), 0)
    self.assertAnswer(made.heightMM(), 0)
    self.assertAnswer(made.logicalDpiX(), 0)
    self.assertAnswer(made.logicalDpiY(), 0)
    self.assertAnswer(made.physicalDpiX(), 0)
    self.assertAnswer(made.physicalDpiY(), 0)
    self.assertAnswer(made.devicePixelRatioF(), 0.0)
    self.assertAnswer(made.colorCount(), 0)
    made = QBitmap(one)
    self.assertAnswer(made.isDetached(), False)
    #  QBitmap::QBitmap(const QPixmap &a0)
    made = QBitmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(made.width(), 3)
    self.assertAnswer(made.height(), 2)
    self.assertAnswer(made.size(), QSize(3, 2))
    self.assertAnswer(made.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(3.0, 2.0))
    made = QBitmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    self.assertAnswer(made.height(), 2)
    self.assertAnswer(made.size(), QSize(2, 2))
    self.assertAnswer(made.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(2.0, 2.0))
    #  QBitmap::QBitmap(int w, int h)
    made = QBitmap(2, 3)
    made = QBitmap(3, 5)
    self.assertAnswer(made.width(), 3)
    self.assertAnswer(made.height(), 5)
    self.assertAnswer(made.size(), QSize(3, 5))
    self.assertAnswer(made.rect(), QRect(0, 0, 3, 5))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(3.0, 5.0))
    #  QBitmap::QBitmap(const QSize &a0)
    made = QBitmap(QSize(30, 20))
    self.assertAnswer(made.width(), 30)
    self.assertAnswer(made.height(), 20)
    self.assertAnswer(made.size(), QSize(30, 20))
    self.assertAnswer(made.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(made.widthMM(), 8)
    self.assertAnswer(made.heightMM(), 5)
    made = QBitmap(QSize(7, 45))
    self.assertAnswer(made.width(), 7)
    self.assertAnswer(made.height(), 45)
    self.assertAnswer(made.size(), QSize(7, 45))
    self.assertAnswer(made.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(7.0, 45.0))
    self.assertAnswer(made.widthMM(), 2)
    self.assertAnswer(made.heightMM(), 12)
    #  QBitmap::QBitmap(const QString &fileName, const char *format)
    made = QBitmap('Hello World', 'Hello World')
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.width(), 0)
    self.assertAnswer(made.height(), 0)
    self.assertAnswer(made.size(), QSize(0, 0))
    self.assertAnswer(made.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.depth(), 0)
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(made.toImage(), QImage())
    self.assertAnswer(made.cacheKey(), 0)
    self.assertAnswer(made.widthMM(), 0)
    self.assertAnswer(made.heightMM(), 0)
    self.assertAnswer(made.logicalDpiX(), 0)
    self.assertAnswer(made.logicalDpiY(), 0)
    self.assertAnswer(made.physicalDpiX(), 0)
    self.assertAnswer(made.physicalDpiY(), 0)
    self.assertAnswer(made.devicePixelRatioF(), 0.0)
    self.assertAnswer(made.colorCount(), 0)
    made = QBitmap('abcdefgh', 'abcdefgh')
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.width(), 0)
    self.assertAnswer(made.height(), 0)
    self.assertAnswer(made.size(), QSize(0, 0))
    self.assertAnswer(made.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.depth(), 0)
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(made.toImage(), QImage())
    self.assertAnswer(made.cacheKey(), 0)
    self.assertAnswer(made.widthMM(), 0)
    self.assertAnswer(made.heightMM(), 0)
    self.assertAnswer(made.logicalDpiX(), 0)
    self.assertAnswer(made.logicalDpiY(), 0)
    self.assertAnswer(made.physicalDpiX(), 0)
    self.assertAnswer(made.physicalDpiY(), 0)
    self.assertAnswer(made.devicePixelRatioF(), 0.0)
    self.assertAnswer(made.colorCount(), 0)
    made = QBitmap('Hello World')
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.width(), 0)
    self.assertAnswer(made.height(), 0)
    self.assertAnswer(made.size(), QSize(0, 0))
    self.assertAnswer(made.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.depth(), 0)
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(made.toImage(), QImage())
    self.assertAnswer(made.cacheKey(), 0)
    self.assertAnswer(made.widthMM(), 0)
    self.assertAnswer(made.heightMM(), 0)
    self.assertAnswer(made.logicalDpiX(), 0)
    self.assertAnswer(made.logicalDpiY(), 0)
    self.assertAnswer(made.physicalDpiX(), 0)
    self.assertAnswer(made.physicalDpiY(), 0)
    self.assertAnswer(made.devicePixelRatioF(), 0.0)
    self.assertAnswer(made.colorCount(), 0)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QBitmap::swap(QBitmap &other)
    one.swap(other)
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(one.size(), QSize(0, 0))
    self.assertAnswer(one.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(one.depth(), 0)
    self.assertAnswer(one.deviceIndependentSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(one.toImage(), QImage())
    self.assertAnswer(one.cacheKey(), 0)
    self.assertAnswer(one.widthMM(), 0)
    self.assertAnswer(one.heightMM(), 0)
    self.assertAnswer(one.logicalDpiX(), 0)
    self.assertAnswer(one.logicalDpiY(), 0)
    self.assertAnswer(one.physicalDpiX(), 0)
    self.assertAnswer(one.physicalDpiY(), 0)
    self.assertAnswer(one.devicePixelRatioF(), 0.0)
    self.assertAnswer(one.colorCount(), 0)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBitmap::clear()
    one.clear()
    other.clear()
