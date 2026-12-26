"""
TestQPixmap asks each function of QPixmap what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, QSize, QSizeF, Qt
from cutienator.QtGui import QBitmap, QColor, QGuiApplication, QImage
from cutienator.QtGui import QPaintDevice, QPixmap, QRegion, QTransform

from tests.charon_test import CharonTest


class TestQPixmap(CharonTest):
  """The functions of QPixmap."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPixmap.fromImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.other = QPixmap.fromImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_true_matrix(self) -> None:
    """What 'trueMatrix' answers."""
    #  QTransform QPixmap::trueMatrix(const QTransform &m, int w, int h)
    self.assertAnswer(
        QPixmap.trueMatrix(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
            2,
            3),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 1.0, 0.5, 1.0))
    self.assertAnswer(
        QPixmap.trueMatrix(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0), 3, 5),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 1.0))

  def test_from_image(self) -> None:
    """What 'fromImage' answers."""
    #  QPixmap QPixmap::fromImage(const QImage &image,
    #      Qt::ImageConversionFlags flags)
    given = QPixmap.fromImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        Qt.ImageConversionFlags.ColorMode_Mask)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = QPixmap.fromImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        Qt.ImageConversionFlags.NoFormatConversion)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = QPixmap.fromImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_from_image_in_place(self) -> None:
    """What 'fromImageInPlace' answers."""
    #  QPixmap QPixmap::fromImageInPlace(QImage &image,
    #      Qt::ImageConversionFlags flags)
    image = QImage.fromData(
        QByteArray(
            b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 9 8 7'
            b' '))
    given = QPixmap.fromImageInPlace(
        image, Qt.ImageConversionFlags.ColorMode_Mask)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(image, QImage())
    image = QImage.fromData(
        QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))
    given = QPixmap.fromImageInPlace(
        image, Qt.ImageConversionFlags.NoFormatConversion)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(image, QImage())
    image = QImage.fromData(
        QByteArray(
            b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 9 8 7'
            b' '))
    given = QPixmap.fromImageInPlace(image)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    self.assertAnswer(image, QImage())

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QPixmap::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_dev_type(self) -> None:
    """What 'devType' answers."""
    one, other = self.one, self.other
    #  int QPixmap::devType() const
    self.assertAnswer(one.devType(), 2)
    self.assertAnswer(other.devType(), 2)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QPixmap::width() const
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(other.width(), 2)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QPixmap::height() const
    self.assertAnswer(one.height(), 2)
    self.assertAnswer(other.height(), 2)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QPixmap::size() const
    self.assertAnswer(one.size(), QSize(3, 2))
    self.assertAnswer(other.size(), QSize(2, 2))

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRect QPixmap::rect() const
    self.assertAnswer(one.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(other.rect(), QRect(0, 0, 2, 2))

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int QPixmap::depth() const
    self.assertAnswer(one.depth(), 32)
    self.assertAnswer(other.depth(), 32)

  def test_mask(self) -> None:
    """What 'mask' answers."""
    one, other = self.one, self.other
    #  QBitmap QPixmap::mask() const
    given = one.mask()
    self.assertIs(type(given), QBitmap)
    given = other.mask()
    self.assertIs(type(given), QBitmap)

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  qreal QPixmap::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_device_independent_size(self) -> None:
    """What 'deviceIndependentSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QPixmap::deviceIndependentSize() const
    self.assertAnswer(one.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(other.deviceIndependentSize(), QSizeF(2.0, 2.0))

  def test_has_alpha(self) -> None:
    """What 'hasAlpha' answers."""
    one, other = self.one, self.other
    #  bool QPixmap::hasAlpha() const
    self.assertAnswer(one.hasAlpha(), False)
    self.assertAnswer(other.hasAlpha(), False)

  def test_has_alpha_channel(self) -> None:
    """What 'hasAlphaChannel' answers."""
    one, other = self.one, self.other
    #  bool QPixmap::hasAlphaChannel() const
    self.assertAnswer(one.hasAlphaChannel(), False)
    self.assertAnswer(other.hasAlphaChannel(), False)

  def test_create_heuristic_mask(self) -> None:
    """What 'createHeuristicMask' answers."""
    one, other = self.one, self.other
    #  QBitmap QPixmap::createHeuristicMask(bool clipTight) const
    given = one.createHeuristicMask(True)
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
    given = other.createHeuristicMask(False)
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
    given = one.createHeuristicMask()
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

  def test_create_mask_from_color(self) -> None:
    """What 'createMaskFromColor' answers."""
    one, other = self.one, self.other
    #  QBitmap QPixmap::createMaskFromColor(const QColor &maskColor,
    #      Qt::MaskMode mode) const
    given = one.createMaskFromColor(
        QColor(12, 34, 56), Qt.MaskMode.MaskOutColor)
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
    given = other.createMaskFromColor(
        QColor(200, 100, 50, 128), Qt.MaskMode.MaskOutColor)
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
    given = one.createMaskFromColor(QColor(12, 34, 56))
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

  def test_scaled(self) -> None:
    """What 'scaled' answers."""
    one, other = self.one, self.other
    #  QPixmap QPixmap::scaled(int w, int h, Qt::AspectRatioMode aspectMode,
    #      Qt::TransformationMode mode) const
    given = one.scaled(
        2,
        3,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 1)
    self.assertAnswer(given.size(), QSize(2, 1))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 1))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 1.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(QByteArray(b'P3 2 1 255 122 70 27 36 61 95 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.scaled(
        3,
        5,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 5)
    self.assertAnswer(given.height(), 5)
    self.assertAnswer(given.size(), QSize(5, 5))
    self.assertAnswer(given.rect(), QRect(0, 0, 5, 5))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(5.0, 5.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 5 5 255 1 2 3 4 6 8 20 25 31 36 45 54 40 50 60 25 26'
                b' 27 26 27 29 30 35 40 34 43 51 36 45 54 127 127 128 116'
                b' 117 118 73 76 79 30 35 39 20 25 30 229 229 229 207 207'
                b' 207 117 117 118 26 27 28 4 5 6 255 255 255 230 230 230'
                b' 128 128 128 25 25 25 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.scaled(2, 3)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 3)
    self.assertAnswer(given.size(), QSize(2, 3))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 3))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 3.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 2 3 255 255 0 0 0 0 255 255 0 0 0 0 255 12 34 56 9 8'
                b' 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.scaled(2, 3, Qt.AspectRatioMode.KeepAspectRatio)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 1)
    self.assertAnswer(given.size(), QSize(2, 1))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 1))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 1.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(QByteArray(b'P3 2 1 255 255 0 0 0 0 255 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    #  QPixmap QPixmap::scaled(const QSize &s, Qt::AspectRatioMode
    #      aspectMode, Qt::TransformationMode mode) const
    given = one.scaled(
        QSize(30, 20),
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 30)
    self.assertAnswer(given.height(), 20)
    self.assertAnswer(given.size(), QSize(30, 20))
    self.assertAnswer(given.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 8)
    self.assertAnswer(given.heightMM(), 5)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.scaled(
        QSize(7, 45),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 45)
    self.assertAnswer(given.height(), 45)
    self.assertAnswer(given.size(), QSize(45, 45))
    self.assertAnswer(given.rect(), QRect(0, 0, 45, 45))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(45.0, 45.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 12)
    self.assertAnswer(given.heightMM(), 12)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.scaled(QSize(30, 20))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 30)
    self.assertAnswer(given.height(), 20)
    self.assertAnswer(given.size(), QSize(30, 20))
    self.assertAnswer(given.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 8)
    self.assertAnswer(given.heightMM(), 5)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.scaled(QSize(30, 20), Qt.AspectRatioMode.KeepAspectRatio)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 30)
    self.assertAnswer(given.height(), 20)
    self.assertAnswer(given.size(), QSize(30, 20))
    self.assertAnswer(given.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 8)
    self.assertAnswer(given.heightMM(), 5)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_scaled_to_width(self) -> None:
    """What 'scaledToWidth' answers."""
    one, other = self.one, self.other
    #  QPixmap QPixmap::scaledToWidth(int w, Qt::TransformationMode mode)
    #      const
    given = one.scaledToWidth(2, Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 1)
    self.assertAnswer(given.size(), QSize(2, 1))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 1))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 1.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(QByteArray(b'P3 2 1 255 122 70 27 36 61 95 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.scaledToWidth(
        3, Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 3)
    self.assertAnswer(given.size(), QSize(3, 3))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 3))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 3.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 3 255 1 2 3 20 25 31 40 50 60 127 127 128 73 76 79'
                b' 20 25 30 255 255 255 128 128 128 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.scaledToWidth(2)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 1)
    self.assertAnswer(given.size(), QSize(2, 1))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 1))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 1.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(QByteArray(b'P3 2 1 255 255 0 0 0 0 255 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_scaled_to_height(self) -> None:
    """What 'scaledToHeight' answers."""
    one, other = self.one, self.other
    #  QPixmap QPixmap::scaledToHeight(int h, Qt::TransformationMode mode)
    #      const
    given = one.scaledToHeight(2, Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.scaledToHeight(
        3, Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 3)
    self.assertAnswer(given.size(), QSize(3, 3))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 3))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 3.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 3 255 1 2 3 20 25 31 40 50 60 127 127 128 73 76 79'
                b' 20 25 30 255 255 255 128 128 128 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.scaledToHeight(2)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_transformed(self) -> None:
    """What 'transformed' answers."""
    one, other = self.one, self.other
    #  QPixmap QPixmap::transformed(const QTransform &a0,
    #      Qt::TransformationMode mode) const
    given = one.transformed(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 4)
    self.assertAnswer(given.height(), 6)
    self.assertAnswer(given.size(), QSize(4, 6))
    self.assertAnswer(given.rect(), QRect(0, 0, 4, 6))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(4.0, 6.0))
    self.assertAnswer(given.hasAlpha(), True)
    self.assertAnswer(given.hasAlphaChannel(), True)
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 2)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.transformed(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0),
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 1)
    self.assertAnswer(given.height(), 8)
    self.assertAnswer(given.size(), QSize(1, 8))
    self.assertAnswer(given.rect(), QRect(0, 0, 1, 8))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(1.0, 8.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 1 8 255 20 26 31 20 26 31 33 38 43 60 64 67 87 89 91'
                b' 114 114 115 127 127 127 127 127 127 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.heightMM(), 2)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.transformed(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 4)
    self.assertAnswer(given.height(), 6)
    self.assertAnswer(given.size(), QSize(4, 6))
    self.assertAnswer(given.rect(), QRect(0, 0, 4, 6))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(4.0, 6.0))
    self.assertAnswer(given.hasAlpha(), True)
    self.assertAnswer(given.hasAlphaChannel(), True)
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 2)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_to_image(self) -> None:
    """What 'toImage' answers."""
    one, other = self.one, self.other
    #  QImage QPixmap::toImage() const
    self.assertAnswer(
        one.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        other.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_copy(self) -> None:
    """What 'copy' answers."""
    one, other = self.one, self.other
    #  QPixmap QPixmap::copy(int x, int y, int width, int height) const
    given = one.copy(2, 3, 5, 7)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.copy(3, 5, 7, 2)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    #  QPixmap QPixmap::copy(const QRect &rect) const
    given = one.copy(QRect(2, 3, 40, 30))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.copy(QRect(-5, 10, 25, 15))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = one.copy()
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other = self.one, self.other
    #  bool QPixmap::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)

  def test_is_qbitmap(self) -> None:
    """What 'isQBitmap' answers."""
    one, other = self.one, self.other
    #  bool QPixmap::isQBitmap() const
    self.assertAnswer(one.isQBitmap(), False)
    self.assertAnswer(other.isQBitmap(), False)

  def test_handle(self) -> None:
    """What 'handle' answers."""
    one, other = self.one, self.other
    #  QPlatformPixmap *QPixmap::handle() const
    self.assertIsNotNone(one.handle())
    self.assertIsNotNone(other.handle())

  def test_paint_engine(self) -> None:
    """What 'paintEngine' answers."""
    one, other = self.one, self.other
    #  QPaintEngine *QPixmap::paintEngine() const
    self.assertIsNotNone(one.paintEngine())
    self.assertIsNotNone(other.paintEngine())

  def test_metric(self) -> None:
    """What 'metric' answers."""
    one, other = self.one, self.other
    #  int QPixmap::metric(PaintDeviceMetric a0) const
    self.assertAnswer(one.metric(QPaintDevice.PaintDeviceMetric.PdmWidth), 3)
    self.assertAnswer(
        other.metric(
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB),
        0)

  def test_set_mask(self) -> None:
    """What 'setMask' answers."""
    one, other = self.one, self.other
    #  void QPixmap::setMask(const QBitmap &a0)
    one.setMask(QBitmap(2, 3))
    other.setMask(QBitmap())

  def test_set_device_pixel_ratio(self) -> None:
    """What 'setDevicePixelRatio' answers."""
    one, other = self.one, self.other
    #  void QPixmap::setDevicePixelRatio(qreal scaleFactor)
    one.setDevicePixelRatio(1.5)
    self.assertAnswer(one.devicePixelRatio(), 1.5)
    self.assertAnswer(
        one.deviceIndependentSize(), QSizeF(2.0, 1.3333333333333333))
    self.assertAnswer(one.devicePixelRatioF(), 1.5)
    other.setDevicePixelRatio(0.25)
    self.assertAnswer(other.devicePixelRatio(), 0.25)
    self.assertAnswer(other.deviceIndependentSize(), QSizeF(8.0, 8.0))
    self.assertAnswer(other.devicePixelRatioF(), 0.25)

  def test_made(self) -> None:
    """What a new QPixmap answers."""
    one, other = self.one, self.other
    #  QPixmap::QPixmap()
    made = QPixmap()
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
    #  QPixmap::QPixmap(int w, int h)
    made = QPixmap(2, 3)
    self.assertAnswer(made.width(), 2)
    self.assertAnswer(made.height(), 3)
    self.assertAnswer(made.size(), QSize(2, 3))
    self.assertAnswer(made.rect(), QRect(0, 0, 2, 3))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(2.0, 3.0))
    made = QPixmap(3, 5)
    self.assertAnswer(made.height(), 5)
    self.assertAnswer(made.size(), QSize(3, 5))
    self.assertAnswer(made.rect(), QRect(0, 0, 3, 5))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(3.0, 5.0))
    #  QPixmap::QPixmap(const QSize &a0)
    made = QPixmap(QSize(30, 20))
    self.assertAnswer(made.width(), 30)
    self.assertAnswer(made.height(), 20)
    self.assertAnswer(made.size(), QSize(30, 20))
    self.assertAnswer(made.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(made.widthMM(), 8)
    self.assertAnswer(made.heightMM(), 5)
    made = QPixmap(QSize(7, 45))
    self.assertAnswer(made.width(), 7)
    self.assertAnswer(made.height(), 45)
    self.assertAnswer(made.size(), QSize(7, 45))
    self.assertAnswer(made.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(7.0, 45.0))
    self.assertAnswer(made.widthMM(), 2)
    self.assertAnswer(made.heightMM(), 12)
    #  QPixmap::QPixmap(const QString &fileName, const char *format,
    #      Qt::ImageConversionFlags flags)
    made = QPixmap(
        'Hello World', 'Hello World', Qt.ImageConversionFlags.ColorMode_Mask)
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
    made = QPixmap(
        'abcdefgh', 'abcdefgh', Qt.ImageConversionFlags.NoFormatConversion)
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
    made = QPixmap('Hello World')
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
    made = QPixmap('Hello World', 'Hello World')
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
    #  QPixmap::QPixmap(const QPixmap &a0)
    made = QPixmap(other)
    self.assertAnswer(made.width(), 2)
    self.assertAnswer(made.size(), QSize(2, 2))
    self.assertAnswer(made.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(made.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        made.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(made.isDetached(), False)
    made = QPixmap(one)
    self.assertAnswer(made.isDetached(), False)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPixmap::swap(QPixmap &other)
    one.swap(other)
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.size(), QSize(2, 2))
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(one.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        one.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    other.swap(one)

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  void QPixmap::fill(const QColor &fillColor)
    one.fill(QColor(12, 34, 56))
    self.assertAnswer(
        one.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 12 34 56 12 34 56 12 34 56 12 34 56 12 34 56'
                b' 12 34 56 ')))
    other.fill(QColor(200, 100, 50, 128))
    self.assertAnswer(other.hasAlpha(), True)
    self.assertAnswer(other.hasAlphaChannel(), True)
    one.fill()
    self.assertAnswer(
        one.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 255 255 255 255 255 255 255 255 255 255 '
                b'255 255 255 255 255 255 255 ')))

  def test_convert_from_image(self) -> None:
    """What 'convertFromImage' answers."""
    one, other = self.one, self.other
    #  bool QPixmap::convertFromImage(const QImage &img,
    #      Qt::ImageConversionFlags flags)
    self.assertAnswer(
        one.convertFromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100'
                    b' 50 9 8 7 ')),
            Qt.ImageConversionFlags.ColorMode_Mask),
        True)
    self.assertAnswer(
        other.convertFromImage(
            QImage.fromData(
                QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
            Qt.ImageConversionFlags.NoFormatConversion),
        True)
    self.assertAnswer(
        one.convertFromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100'
                    b' 50 9 8 7 ')),
            Qt.ImageConversionFlags.OrderedDither),
        True)
    self.assertAnswer(
        other.convertFromImage(
            QImage.fromData(
                QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
            Qt.ImageConversionFlags.DiffuseAlphaDither),
        True)
    self.assertAnswer(
        one.convertFromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        True)

  def test_scroll(self) -> None:
    """What 'scroll' answers."""
    one, other = self.one, self.other
    #  void QPixmap::scroll(int dx, int dy, int x, int y, int width, int
    #      height, QRegion *exposed)
    exposed = QRegion(QRect(2, 3, 40, 30))
    one.scroll(2, 3, 5, 7, 2, 3, exposed)
    self.assertAnswer(exposed, QRegion(QRect(2, 3, 40, 30)))
    exposed = QRegion(QRect(-5, 10, 25, 15))
    other.scroll(3, 5, 7, 2, 3, 5, exposed)
    self.assertAnswer(exposed, QRegion(QRect(-5, 10, 25, 15)))
    one.scroll(2, 3, 5, 7, 2, 3)
    #  void QPixmap::scroll(int dx, int dy, const QRect &rect, QRegion
    #      *exposed)
    exposed = QRegion(QRect(2, 3, 40, 30))
    one.scroll(2, 3, QRect(2, 3, 40, 30), exposed)
    self.assertAnswer(exposed, QRegion(QRect(2, 3, 40, 30)))
    exposed = QRegion(QRect(-5, 10, 25, 15))
    other.scroll(3, 5, QRect(-5, 10, 25, 15), exposed)
    self.assertAnswer(exposed, QRegion(QRect(-5, 10, 25, 15)))
    one.scroll(2, 3, QRect(2, 3, 40, 30))

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QPixmap::detach()
    one.detach()
    other.detach()

class TestQPixmapOfQt(TestQPixmap):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
