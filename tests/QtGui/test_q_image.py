"""
TestQImage asks each function of QImage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QByteArrayView, QList
from cutienator.QtCore import QPoint, QRect, QSize, QSizeF, QStringList, Qt
from cutienator.QtGui import QColor, QColorSpace, QColorTransform
from cutienator.QtGui import QGuiApplication, QImage, QPaintDevice
from cutienator.QtGui import QPixelFormat, QTransform

from tests.charon_test import CharonTest


class TestQImage(CharonTest):
  """The functions of QImage."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QImage.fromData(
        QByteArray(
            b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 9 8 7'
            b' '))
    self.other = QImage.fromData(
        QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))
    self.empty = QImage()

  def test_true_matrix(self) -> None:
    """What 'trueMatrix' answers."""
    #  QTransform QImage::trueMatrix(const QTransform &a0, int w, int h)
    self.assertAnswer(
        QImage.trueMatrix(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
            2,
            3),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 1.0, 0.5, 1.0))
    self.assertAnswer(
        QImage.trueMatrix(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0), 3, 5),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 1.0))

  def test_from_data(self) -> None:
    """What 'fromData' answers."""
    #  QImage QImage::fromData(QByteArrayView data, const char *format)
    self.assertAnswer(
        QImage.fromData(QByteArrayView(b'Hello World'), 'Hello World'),
        QImage())
    self.assertAnswer(
        QImage.fromData(QByteArrayView(b'abcdefgh'), 'abcdefgh'), QImage())
    self.assertAnswer(
        QImage.fromData(QByteArrayView(b'Hello World')), QImage())
    #  QImage QImage::fromData(const QByteArray &data, const char *format)
    self.assertAnswer(
        QImage.fromData(QByteArray(b'Hello World'), 'Hello World'), QImage())
    self.assertAnswer(
        QImage.fromData(QByteArray(b'abcdefgh'), 'abcdefgh'), QImage())
    self.assertAnswer(QImage.fromData(QByteArray(b'Hello World')), QImage())

  def test_to_pixel_format(self) -> None:
    """What 'toPixelFormat' answers."""
    #  QPixelFormat QImage::toPixelFormat(QImage::Format format)
    given = QImage.toPixelFormat(QImage.Format.Format_Mono)
    self.assertIs(type(given), QPixelFormat)
    self.assertAnswer(given.colorModel(), QPixelFormat.ColorModel.Indexed)
    self.assertAnswer(given.channelCount(), 1)
    self.assertAnswer(given.redSize(), 1)
    self.assertAnswer(given.cyanSize(), 1)
    self.assertAnswer(given.hueSize(), 1)
    self.assertAnswer(given.bitsPerPixel(), 1)
    self.assertAnswer(
        given.alphaUsage(), QPixelFormat.AlphaUsage.IgnoresAlpha)
    self.assertAnswer(
        given.typeInterpretation(),
        QPixelFormat.TypeInterpretation.UnsignedByte)
    self.assertAnswer(given.byteOrder(), QPixelFormat.ByteOrder.BigEndian)
    given = QImage.toPixelFormat(QImage.Format.Format_CMYK8888)
    self.assertIs(type(given), QPixelFormat)
    self.assertAnswer(given.colorModel(), QPixelFormat.ColorModel.CMYK)
    self.assertAnswer(given.channelCount(), 4)
    self.assertAnswer(given.redSize(), 8)
    self.assertAnswer(given.greenSize(), 8)
    self.assertAnswer(given.blueSize(), 8)
    self.assertAnswer(given.cyanSize(), 8)
    self.assertAnswer(given.magentaSize(), 8)
    self.assertAnswer(given.yellowSize(), 8)
    self.assertAnswer(given.blackSize(), 8)
    self.assertAnswer(given.hueSize(), 8)
    self.assertAnswer(given.saturationSize(), 8)
    self.assertAnswer(given.lightnessSize(), 8)
    self.assertAnswer(given.brightnessSize(), 8)
    self.assertAnswer(given.bitsPerPixel(), 32)
    self.assertAnswer(
        given.alphaUsage(), QPixelFormat.AlphaUsage.IgnoresAlpha)

  def test_to_image_format(self) -> None:
    """What 'toImageFormat' answers."""
    #  QImage::Format QImage::toImageFormat(QPixelFormat format)
    self.assertAnswer(
        QImage.toImageFormat(
            QPixelFormat(
                QPixelFormat.ColorModel.BGR,
                2,
                3,
                5,
                7,
                2,
                3,
                QPixelFormat.AlphaUsage.IgnoresAlpha,
                QPixelFormat.AlphaPosition.AtEnd,
                QPixelFormat.AlphaPremultiplied.Premultiplied,
                QPixelFormat.TypeInterpretation.UnsignedShort,
                QPixelFormat.ByteOrder.BigEndian,
                5)),
        QImage.Format.Format_Invalid)
    self.assertAnswer(
        QImage.toImageFormat(QPixelFormat()), QImage.Format.Format_Invalid)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QImage::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_dev_type(self) -> None:
    """What 'devType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::devType() const
    self.assertAnswer(one.devType(), 3)
    self.assertAnswer(other.devType(), 3)
    self.assertAnswer(empty.devType(), 3)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QImage::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), False)

  def test_copy(self) -> None:
    """What 'copy' answers."""
    one, other = self.one, self.other
    #  QImage QImage::copy(const QRect &rect) const
    self.assertAnswer(
        one.copy(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    #  QImage QImage::copy(int x, int y, int w, int h) const
    self.assertAnswer(
        one.copy(2, 3, 5, 7),
        QImage.fromData(
            QByteArray(
                b'P3 5 7 255 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 '
                b'0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0'
                b' 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 '
                b'0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0'
                b' ')))
    self.assertAnswer(
        other.copy(3, 5, 7, 2),
        QImage.fromData(
            QByteArray(
                b'P3 7 2 255 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 '
                b'0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 ')))

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Format QImage::format() const
    self.assertAnswer(one.format(), QImage.Format.Format_RGB32)
    self.assertAnswer(other.format(), QImage.Format.Format_RGB32)
    self.assertAnswer(empty.format(), QImage.Format.Format_Invalid)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::width() const
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(other.width(), 2)
    self.assertAnswer(empty.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::height() const
    self.assertAnswer(one.height(), 2)
    self.assertAnswer(other.height(), 2)
    self.assertAnswer(empty.height(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSize QImage::size() const
    self.assertAnswer(one.size(), QSize(3, 2))
    self.assertAnswer(other.size(), QSize(2, 2))
    self.assertAnswer(empty.size(), QSize(0, 0))

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QImage::rect() const
    self.assertAnswer(one.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(other.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(empty.rect(), QRect(0, 0, 0, 0))

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::depth() const
    self.assertAnswer(one.depth(), 32)
    self.assertAnswer(other.depth(), 32)
    self.assertAnswer(empty.depth(), 0)

  def test_color_count(self) -> None:
    """What 'colorCount' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::colorCount() const
    self.assertAnswer(one.colorCount(), 0)
    self.assertAnswer(other.colorCount(), 0)
    self.assertAnswer(empty.colorCount(), 0)

  def test_bit_plane_count(self) -> None:
    """What 'bitPlaneCount' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::bitPlaneCount() const
    self.assertAnswer(one.bitPlaneCount(), 24)
    self.assertAnswer(other.bitPlaneCount(), 24)
    self.assertAnswer(empty.bitPlaneCount(), 0)

  def test_all_gray(self) -> None:
    """What 'allGray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QImage::allGray() const
    self.assertAnswer(one.allGray(), False)
    self.assertAnswer(other.allGray(), False)
    self.assertAnswer(empty.allGray(), True)

  def test_is_grayscale(self) -> None:
    """What 'isGrayscale' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QImage::isGrayscale() const
    self.assertAnswer(one.isGrayscale(), False)
    self.assertAnswer(other.isGrayscale(), False)
    self.assertAnswer(empty.isGrayscale(), False)

  def test_bits(self) -> None:
    """What 'bits' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  uchar *QImage::bits()
    one.bits()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.bits()
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    empty.bits()
    self.assertAnswer(empty, QImage())

  def test_size_in_bytes(self) -> None:
    """What 'sizeInBytes' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QImage::sizeInBytes() const
    self.assertAnswer(one.sizeInBytes(), 24)
    self.assertAnswer(other.sizeInBytes(), 16)
    self.assertAnswer(empty.sizeInBytes(), 0)

  def test_bytes_per_line(self) -> None:
    """What 'bytesPerLine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QImage::bytesPerLine() const
    self.assertAnswer(one.bytesPerLine(), 12)
    self.assertAnswer(other.bytesPerLine(), 8)
    self.assertAnswer(empty.bytesPerLine(), 0)

  def test_valid(self) -> None:
    """What 'valid' answers."""
    one, other = self.one, self.other
    #  bool QImage::valid(int x, int y) const
    self.assertAnswer(one.valid(2, 3), False)
    self.assertAnswer(other.valid(3, 5), False)
    self.assertAnswer(one.valid(5, 7), False)
    self.assertAnswer(other.valid(7, 2), False)
    #  bool QImage::valid(const QPoint &pt) const
    self.assertAnswer(one.valid(QPoint(3, -4)), False)
    self.assertAnswer(other.valid(QPoint(-7, 5)), False)
    self.assertAnswer(one.valid(QPoint(12, 9)), False)
    self.assertAnswer(other.valid(QPoint(3, -4)), False)

  def test_pixel_index(self) -> None:
    """What 'pixelIndex' answers."""
    one, other = self.one, self.other
    #  int QImage::pixelIndex(int x, int y) const
    self.assertAnswer(one.pixelIndex(2, 3), -12345)
    self.assertAnswer(other.pixelIndex(3, 5), -12345)
    #  int QImage::pixelIndex(const QPoint &pt) const
    self.assertAnswer(one.pixelIndex(QPoint(3, -4)), -12345)
    self.assertAnswer(other.pixelIndex(QPoint(-7, 5)), -12345)

  def test_pixel(self) -> None:
    """What 'pixel' answers."""
    one, other = self.one, self.other
    #  QRgb QImage::pixel(int x, int y) const
    self.assertAnswer(one.pixel(2, 3), 12345)
    self.assertAnswer(other.pixel(3, 5), 12345)
    #  QRgb QImage::pixel(const QPoint &pt) const
    self.assertAnswer(one.pixel(QPoint(3, -4)), 12345)
    self.assertAnswer(other.pixel(QPoint(-7, 5)), 12345)

  def test_pixel_color(self) -> None:
    """What 'pixelColor' answers."""
    one, other = self.one, self.other
    #  QColor QImage::pixelColor(int x, int y) const
    self.assertAnswer(one.pixelColor(2, 3), QColor())
    self.assertAnswer(other.pixelColor(3, 5), QColor())
    #  QColor QImage::pixelColor(const QPoint &pt) const
    self.assertAnswer(one.pixelColor(QPoint(3, -4)), QColor())
    self.assertAnswer(other.pixelColor(QPoint(-7, 5)), QColor())

  def test_color_table(self) -> None:
    """What 'colorTable' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QList<QRgb> QImage::colorTable() const
    self.assertAnswer(one.colorTable(), QList['quint32']([]))
    self.assertAnswer(other.colorTable(), QList['quint32']([]))
    self.assertAnswer(empty.colorTable(), QList['quint32']([]))

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QImage::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)
    self.assertAnswer(empty.devicePixelRatio(), 1.0)

  def test_device_independent_size(self) -> None:
    """What 'deviceIndependentSize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSizeF QImage::deviceIndependentSize() const
    self.assertAnswer(one.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(other.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(empty.deviceIndependentSize(), QSizeF(0.0, 0.0))

  def test_has_alpha_channel(self) -> None:
    """What 'hasAlphaChannel' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QImage::hasAlphaChannel() const
    self.assertAnswer(one.hasAlphaChannel(), False)
    self.assertAnswer(other.hasAlphaChannel(), False)
    self.assertAnswer(empty.hasAlphaChannel(), False)

  def test_create_alpha_mask(self) -> None:
    """What 'createAlphaMask' answers."""
    one, other = self.one, self.other
    #  QImage QImage::createAlphaMask(Qt::ImageConversionFlags flags) const
    self.assertAnswer(
        one.createAlphaMask(Qt.ImageConversionFlags.ColorMode_Mask),
        QImage())
    self.assertAnswer(
        other.createAlphaMask(Qt.ImageConversionFlags.NoFormatConversion),
        QImage())
    self.assertAnswer(one.createAlphaMask(), QImage())

  def test_scaled(self) -> None:
    """What 'scaled' answers."""
    one, other = self.one, self.other
    #  QImage QImage::scaled(int w, int h, Qt::AspectRatioMode aspectMode,
    #      Qt::TransformationMode mode) const
    self.assertAnswer(
        one.scaled(
            2,
            3,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(QByteArray(b'P3 2 1 255 122 70 27 36 61 95 ')))
    self.assertAnswer(
        other.scaled(
            3,
            5,
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(
            QByteArray(
                b'P3 5 5 255 1 2 3 4 6 8 20 25 31 36 45 54 40 50 60 25 26'
                b' 27 26 27 29 30 35 40 34 43 51 36 45 54 127 127 128 116'
                b' 117 118 73 76 79 30 35 39 20 25 30 229 229 229 207 207'
                b' 207 117 117 118 26 27 28 4 5 6 255 255 255 230 230 230'
                b' 128 128 128 25 25 25 0 0 0 ')))
    self.assertAnswer(
        one.scaled(2, 3),
        QImage.fromData(
            QByteArray(
                b'P3 2 3 255 255 0 0 0 0 255 255 0 0 0 0 255 12 34 56 9 8'
                b' 7 ')))
    self.assertAnswer(
        one.scaled(2, 3, Qt.AspectRatioMode.KeepAspectRatio),
        QImage.fromData(QByteArray(b'P3 2 1 255 255 0 0 0 0 255 ')))

  def test_scaled_to_width(self) -> None:
    """What 'scaledToWidth' answers."""
    one, other = self.one, self.other
    #  QImage QImage::scaledToWidth(int w, Qt::TransformationMode mode) const
    self.assertAnswer(
        one.scaledToWidth(2, Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(QByteArray(b'P3 2 1 255 122 70 27 36 61 95 ')))
    self.assertAnswer(
        other.scaledToWidth(3, Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(
            QByteArray(
                b'P3 3 3 255 1 2 3 20 25 31 40 50 60 127 127 128 73 76 79'
                b' 20 25 30 255 255 255 128 128 128 0 0 0 ')))
    self.assertAnswer(
        one.scaledToWidth(2),
        QImage.fromData(QByteArray(b'P3 2 1 255 255 0 0 0 0 255 ')))

  def test_scaled_to_height(self) -> None:
    """What 'scaledToHeight' answers."""
    one, other = self.one, self.other
    #  QImage QImage::scaledToHeight(int h, Qt::TransformationMode mode)
    #      const
    self.assertAnswer(
        one.scaledToHeight(2, Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        other.scaledToHeight(3, Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(
            QByteArray(
                b'P3 3 3 255 1 2 3 20 25 31 40 50 60 127 127 128 73 76 79'
                b' 20 25 30 255 255 255 128 128 128 0 0 0 ')))
    self.assertAnswer(
        one.scaledToHeight(2),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))

  def test_transformed(self) -> None:
    """What 'transformed' answers."""
    other = self.other
    #  QImage QImage::transformed(const QTransform &matrix,
    #      Qt::TransformationMode mode) const
    self.assertAnswer(
        other.transformed(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0),
            Qt.TransformationMode.SmoothTransformation),
        QImage.fromData(
            QByteArray(
                b'P3 1 8 255 20 26 31 20 26 31 33 38 43 60 64 67 87 89 91'
                b' 114 114 115 127 127 127 127 127 127 ')))

  def test_mirrored(self) -> None:
    """What 'mirrored' answers."""
    one, other = self.one, self.other
    #  QImage QImage::mirrored(bool horizontally, bool vertically) const
    self.assertAnswer(
        one.mirrored(True, False),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 9 8 7 200 100 50 12 '
                b'34 56 ')))
    self.assertAnswer(
        other.mirrored(False, True),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 255 255 255 0 0 0 1 2 3 40 50 60 ')))
    self.assertAnswer(
        one.mirrored(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 12 34 56 200 100 50 9 8 7 255 0 0 0 255 0 0 '
                b'0 255 ')))
    self.assertAnswer(
        one.mirrored(True),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 9 8 7 200 100 50 12 34 56 0 0 255 0 255 0 25'
                b'5 0 0 ')))

  def test_rgb_swapped(self) -> None:
    """What 'rgbSwapped' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QImage QImage::rgbSwapped() const
    self.assertAnswer(
        one.rgbSwapped(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 56 34 12 50 100 200 '
                b'7 8 9 ')))
    self.assertAnswer(
        other.rgbSwapped(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 3 2 1 60 50 40 255 255 255 0 0 0 ')))
    self.assertAnswer(empty.rgbSwapped(), QImage())

  def test_flipped(self) -> None:
    """What 'flipped' answers."""
    one, other = self.one, self.other
    #  QImage QImage::flipped(Qt::Orientations orient) const
    self.assertAnswer(
        one.flipped(Qt.Orientations.Horizontal),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 9 8 7 200 100 50 12 '
                b'34 56 ')))
    self.assertAnswer(
        other.flipped(Qt.Orientations.Vertical),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 255 255 255 0 0 0 1 2 3 40 50 60 ')))
    self.assertAnswer(
        one.flipped(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 12 34 56 200 100 50 9 8 7 255 0 0 0 255 0 0 '
                b'0 255 ')))

  def test_color_space(self) -> None:
    """What 'colorSpace' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QColorSpace QImage::colorSpace() const
    given = one.colorSpace()
    self.assertIs(type(given), QColorSpace)
    given = other.colorSpace()
    self.assertIs(type(given), QColorSpace)
    given = empty.colorSpace()
    self.assertIs(type(given), QColorSpace)

  def test_converted_to_color_space(self) -> None:
    """What 'convertedToColorSpace' answers."""
    one, other = self.one, self.other
    #  QImage QImage::convertedToColorSpace(const QColorSpace &colorSpace)
    #      const
    self.assertAnswer(
        one.convertedToColorSpace(
            QColorSpace(QColorSpace.NamedColorSpace.SRgb)),
        QImage())
    self.assertAnswer(
        other.convertedToColorSpace(
            QColorSpace(QColorSpace.NamedColorSpace.DisplayP3)),
        QImage())
    #  QImage QImage::convertedToColorSpace(const QColorSpace &colorSpace,
    #      QImage::Format format, Qt::ImageConversionFlags flags) const
    self.assertAnswer(
        one.convertedToColorSpace(
            QColorSpace(QColorSpace.NamedColorSpace.SRgb),
            QImage.Format.Format_Mono,
            Qt.ImageConversionFlags.ColorMode_Mask),
        QImage())
    self.assertAnswer(
        other.convertedToColorSpace(
            QColorSpace(QColorSpace.NamedColorSpace.DisplayP3),
            QImage.Format.Format_CMYK8888,
            Qt.ImageConversionFlags.NoFormatConversion),
        QImage())
    self.assertAnswer(
        one.convertedToColorSpace(
            QColorSpace(QColorSpace.NamedColorSpace.SRgb),
            QImage.Format.Format_Mono),
        QImage())

  def test_color_transformed(self) -> None:
    """What 'colorTransformed' answers."""
    one, other = self.one, self.other
    #  QImage QImage::colorTransformed(const QColorTransform &transform)
    #      const
    self.assertAnswer(
        one.colorTransformed(QColorTransform()),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        other.colorTransformed(QColorTransform()),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_save(self) -> None:
    """What 'save' answers."""
    one, other = self.one, self.other
    #  bool QImage::save(const QString &fileName, const char *format, int
    #      quality) const
    self.assertAnswer(one.save('Hello World', 'Hello World', 2), False)
    self.assertAnswer(other.save('abcdefgh', 'abcdefgh', 3), False)
    self.assertAnswer(one.save('x=1; y=2', 'x=1; y=2', 5), False)
    self.assertAnswer(other.save('Hello World', 'Hello World', 7), False)
    self.assertAnswer(one.save('Hello World'), False)
    self.assertAnswer(one.save('Hello World', 'Hello World'), False)
    #  bool QImage::save(QIODevice *device, const char *format, int quality)
    #      const
    device = QBuffer()
    self.assertAnswer(one.save(device, 'Hello World', 2), False)
    device2 = QBuffer()
    self.assertAnswer(other.save(device2, 'abcdefgh', 3), False)
    device3 = QBuffer()
    self.assertAnswer(one.save(device3, 'x=1; y=2', 5), False)
    device4 = QBuffer()
    self.assertAnswer(other.save(device4, 'Hello World', 7), False)
    device5 = QBuffer()
    self.assertAnswer(one.save(device5), False)
    device6 = QBuffer()
    self.assertAnswer(one.save(device6, 'Hello World'), False)

  def test_paint_engine(self) -> None:
    """What 'paintEngine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPaintEngine *QImage::paintEngine() const
    self.assertIsNotNone(one.paintEngine())
    self.assertIsNotNone(other.paintEngine())
    self.assertIsNone(empty.paintEngine())

  def test_dots_per_meter_x(self) -> None:
    """What 'dotsPerMeterX' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::dotsPerMeterX() const
    self.assertAnswer(one.dotsPerMeterX(), 3780)
    self.assertAnswer(other.dotsPerMeterX(), 3780)
    self.assertAnswer(empty.dotsPerMeterX(), 0)

  def test_dots_per_meter_y(self) -> None:
    """What 'dotsPerMeterY' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QImage::dotsPerMeterY() const
    self.assertAnswer(one.dotsPerMeterY(), 3780)
    self.assertAnswer(other.dotsPerMeterY(), 3780)
    self.assertAnswer(empty.dotsPerMeterY(), 0)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QImage::offset() const
    self.assertAnswer(one.offset(), QPoint(0, 0))
    self.assertAnswer(other.offset(), QPoint(0, 0))
    self.assertAnswer(empty.offset(), QPoint(0, 0))

  def test_text_keys(self) -> None:
    """What 'textKeys' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QStringList QImage::textKeys() const
    self.assertAnswer(one.textKeys(), QStringList([]))
    self.assertAnswer(other.textKeys(), QStringList([]))
    self.assertAnswer(empty.textKeys(), QStringList([]))

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QImage::text(const QString &key) const
    self.assertAnswer(one.text('Hello World'), '')
    self.assertAnswer(other.text('abcdefgh'), '')
    self.assertAnswer(one.text(), '')

  def test_pixel_format(self) -> None:
    """What 'pixelFormat' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPixelFormat QImage::pixelFormat() const
    given = one.pixelFormat()
    self.assertIs(type(given), QPixelFormat)
    self.assertAnswer(given.channelCount(), 4)
    self.assertAnswer(given.redSize(), 8)
    self.assertAnswer(given.greenSize(), 8)
    self.assertAnswer(given.blueSize(), 8)
    self.assertAnswer(given.cyanSize(), 8)
    self.assertAnswer(given.magentaSize(), 8)
    self.assertAnswer(given.yellowSize(), 8)
    self.assertAnswer(given.hueSize(), 8)
    self.assertAnswer(given.saturationSize(), 8)
    self.assertAnswer(given.lightnessSize(), 8)
    self.assertAnswer(given.brightnessSize(), 8)
    self.assertAnswer(given.alphaSize(), 8)
    self.assertAnswer(given.bitsPerPixel(), 32)
    self.assertAnswer(
        given.alphaUsage(), QPixelFormat.AlphaUsage.IgnoresAlpha)
    given = other.pixelFormat()
    self.assertIs(type(given), QPixelFormat)
    self.assertAnswer(given.channelCount(), 4)
    self.assertAnswer(given.redSize(), 8)
    self.assertAnswer(given.greenSize(), 8)
    self.assertAnswer(given.blueSize(), 8)
    self.assertAnswer(given.cyanSize(), 8)
    self.assertAnswer(given.magentaSize(), 8)
    self.assertAnswer(given.yellowSize(), 8)
    self.assertAnswer(given.hueSize(), 8)
    self.assertAnswer(given.saturationSize(), 8)
    self.assertAnswer(given.lightnessSize(), 8)
    self.assertAnswer(given.brightnessSize(), 8)
    self.assertAnswer(given.alphaSize(), 8)
    self.assertAnswer(given.bitsPerPixel(), 32)
    self.assertAnswer(
        given.alphaUsage(), QPixelFormat.AlphaUsage.IgnoresAlpha)
    given = empty.pixelFormat()
    self.assertIs(type(given), QPixelFormat)

  def test_metric(self) -> None:
    """What 'metric' answers."""
    one, other = self.one, self.other
    #  int QImage::metric(PaintDeviceMetric metric) const
    self.assertAnswer(one.metric(QPaintDevice.PaintDeviceMetric.PdmWidth), 3)
    self.assertAnswer(
        other.metric(
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB),
        0)

  def test_mirrored_helper(self) -> None:
    """What 'mirrored_helper' answers."""
    one, other = self.one, self.other
    #  QImage QImage::mirrored_helper(bool horizontal, bool vertical) const
    self.assertAnswer(
        one.mirrored_helper(True, False),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 9 8 7 200 100 50 12 '
                b'34 56 ')))
    self.assertAnswer(
        other.mirrored_helper(False, True),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 255 255 255 0 0 0 1 2 3 40 50 60 ')))

  def test_rgb_swapped_helper(self) -> None:
    """What 'rgbSwapped_helper' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QImage QImage::rgbSwapped_helper() const
    self.assertAnswer(
        one.rgbSwapped_helper(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 56 34 12 50 100 200 '
                b'7 8 9 ')))
    self.assertAnswer(
        other.rgbSwapped_helper(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 3 2 1 60 50 40 255 255 255 0 0 0 ')))
    self.assertAnswer(empty.rgbSwapped_helper(), QImage())

  def test_smooth_scaled(self) -> None:
    """What 'smoothScaled' answers."""
    one, other = self.one, self.other
    #  QImage QImage::smoothScaled(int w, int h) const
    self.assertAnswer(
        one.smoothScaled(2, 3),
        QImage.fromData(
            QByteArray(
                b'P3 2 3 255 170 84 0 0 84 170 122 70 26 36 62 96 74 55 5'
                b'4 72 38 21 ')))
    self.assertAnswer(
        other.smoothScaled(3, 5),
        QImage.fromData(
            QByteArray(
                b'P3 3 5 255 1 2 3 20 25 31 40 50 60 25 26 27 30 35 40 36'
                b' 45 54 127 127 128 73 76 79 20 25 30 229 229 229 117 11'
                b'7 118 4 5 6 255 255 255 128 128 128 0 0 0 ')))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QImage::setColor(int i, QRgb c)
    one.setColor(2, 2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setColor(3, 3)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_color_count(self) -> None:
    """What 'setColorCount' answers."""
    one, other = self.one, self.other
    #  void QImage::setColorCount(int a0)
    one.setColorCount(2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setColorCount(3)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_pixel(self) -> None:
    """What 'setPixel' answers."""
    one, other = self.one, self.other
    #  void QImage::setPixel(int x, int y, uint index_or_rgb)
    one.setPixel(2, 3, 2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setPixel(3, 5, 3)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QImage::setPixel(const QPoint &pt, uint index_or_rgb)
    one.setPixel(QPoint(3, -4), 2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setPixel(QPoint(-7, 5), 3)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_pixel_color(self) -> None:
    """What 'setPixelColor' answers."""
    one, other = self.one, self.other
    #  void QImage::setPixelColor(int x, int y, const QColor &c)
    one.setPixelColor(2, 3, QColor(12, 34, 56))
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setPixelColor(3, 5, QColor(200, 100, 50, 128))
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QImage::setPixelColor(const QPoint &pt, const QColor &c)
    one.setPixelColor(QPoint(3, -4), QColor(12, 34, 56))
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setPixelColor(QPoint(-7, 5), QColor(200, 100, 50, 128))
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_color_table(self) -> None:
    """What 'setColorTable' answers."""
    one, other = self.one, self.other
    #  void QImage::setColorTable(const QList<QRgb> &colors)
    one.setColorTable(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setColorTable(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_device_pixel_ratio(self) -> None:
    """What 'setDevicePixelRatio' answers."""
    one, other = self.one, self.other
    #  void QImage::setDevicePixelRatio(qreal scaleFactor)
    one.setDevicePixelRatio(1.5)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setDevicePixelRatio(0.25)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_alpha_channel(self) -> None:
    """What 'setAlphaChannel' answers."""
    one, other = self.one, self.other
    #  void QImage::setAlphaChannel(const QImage &alphaChannel)
    one.setAlphaChannel(other)
    other.setAlphaChannel(one)

  def test_set_color_space(self) -> None:
    """What 'setColorSpace' answers."""
    one, other = self.one, self.other
    #  void QImage::setColorSpace(const QColorSpace &colorSpace)
    one.setColorSpace(QColorSpace(QColorSpace.NamedColorSpace.SRgb))
    other.setColorSpace(QColorSpace(QColorSpace.NamedColorSpace.DisplayP3))

  def test_set_dots_per_meter_x(self) -> None:
    """What 'setDotsPerMeterX' answers."""
    one, other = self.one, self.other
    #  void QImage::setDotsPerMeterX(int a0)
    one.setDotsPerMeterX(2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setDotsPerMeterX(3)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_dots_per_meter_y(self) -> None:
    """What 'setDotsPerMeterY' answers."""
    one, other = self.one, self.other
    #  void QImage::setDotsPerMeterY(int a0)
    one.setDotsPerMeterY(2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setDotsPerMeterY(3)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QImage::setOffset(const QPoint &a0)
    one.setOffset(QPoint(3, -4))
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setOffset(QPoint(-7, 5))
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QImage::setText(const QString &key, const QString &value)
    one.setText('Hello World', 'abcdefgh')
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setText('abcdefgh', 'x=1; y=2')
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QImage::operator==(const QImage &a0) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QImage::operator!=(const QImage &a0) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        True)

  def test_made(self) -> None:
    """What a new QImage answers."""
    #  QImage::QImage()
    self.assertAnswer(QImage(), QImage())
    #  QImage::QImage(const QString &fileName, const char *format)
    self.assertAnswer(QImage('Hello World', 'Hello World'), QImage())
    self.assertAnswer(QImage('abcdefgh', 'abcdefgh'), QImage())
    self.assertAnswer(QImage('Hello World'), QImage())
    #  QImage::QImage(const QImage &a0)
    self.assertAnswer(
        QImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        QImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QImage::swap(QImage &other)
    given = QImage.fromData(
        QByteArray(
            b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 9 8 7'
            b' '))
    one.swap(given)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        given,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    given = QImage.fromData(
        QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))
    other.swap(given)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        given,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QImage::detach()
    one.detach()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.detach()
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    empty.detach()
    self.assertAnswer(empty, QImage())

  def test_reinterpret_as_format(self) -> None:
    """What 'reinterpretAsFormat' answers."""
    one, other = self.one, self.other
    #  bool QImage::reinterpretAsFormat(Format f)
    self.assertAnswer(
        one.reinterpretAsFormat(QImage.Format.Format_Mono), False)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        other.reinterpretAsFormat(QImage.Format.Format_CMYK8888), True)
    self.assertAnswer(
        one.reinterpretAsFormat(QImage.Format.Format_BGR30), True)
    self.assertAnswer(
        other.reinterpretAsFormat(QImage.Format.Format_RGB888), False)

  def test_convert_to(self) -> None:
    """What 'convertTo' answers."""
    one, other = self.one, self.other
    #  void QImage::convertTo(Format f, Qt::ImageConversionFlags flags)
    one.convertTo(
        QImage.Format.Format_Mono, Qt.ImageConversionFlags.ColorMode_Mask)
    other.convertTo(
        QImage.Format.Format_CMYK8888,
        Qt.ImageConversionFlags.NoFormatConversion)
    one.convertTo(QImage.Format.Format_Mono)

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  void QImage::fill(uint pixel)
    one.fill(2)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(b'P3 3 2 255 0 0 2 0 0 2 0 0 2 0 0 2 0 0 2 0 0 2 ')))
    other.fill(3)
    self.assertAnswer(
        other,
        QImage.fromData(QByteArray(b'P3 2 2 255 0 0 3 0 0 3 0 0 3 0 0 3 ')))
    #  void QImage::fill(const QColor &color)
    one.fill(QColor(12, 34, 56))
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 12 34 56 12 34 56 12 34 56 12 34 56 12 34 56'
                b' 12 34 56 ')))
    other.fill(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(
                b'P3 2 2 255 200 100 50 200 100 50 200 100 50 200 100 50 ')))
    #  void QImage::fill(Qt::GlobalColor color)
    one.fill(Qt.GlobalColor.color1)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(b'P3 3 2 255 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 ')))
    other.fill(Qt.GlobalColor.transparent)
    self.assertAnswer(
        other,
        QImage.fromData(QByteArray(b'P3 2 2 255 0 0 0 0 0 0 0 0 0 0 0 0 ')))

  def test_mirror(self) -> None:
    """What 'mirror' answers."""
    one, other = self.one, self.other
    #  void QImage::mirror(bool horizontally, bool vertically)
    one.mirror(True, False)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 9 8 7 200 100 50 12 '
                b'34 56 ')))
    other.mirror(False, True)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 255 255 255 0 0 0 1 2 3 40 50 60 ')))
    one.mirror()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 9 8 7 200 100 50 12 34 56 0 0 255 0 255 0 25'
                b'5 0 0 ')))
    one.mirror(True)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))

  def test_flip(self) -> None:
    """What 'flip' answers."""
    one, other = self.one, self.other
    #  void QImage::flip(Qt::Orientations orient)
    one.flip(Qt.Orientations.Horizontal)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 9 8 7 200 100 50 12 '
                b'34 56 ')))
    other.flip(Qt.Orientations.Vertical)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 255 255 255 0 0 0 1 2 3 40 50 60 ')))
    one.flip()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 9 8 7 200 100 50 12 34 56 0 0 255 0 255 0 25'
                b'5 0 0 ')))

  def test_rgb_swap(self) -> None:
    """What 'rgbSwap' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QImage::rgbSwap()
    one.rgbSwap()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 56 34 12 50 100 200 '
                b'7 8 9 ')))
    other.rgbSwap()
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 3 2 1 60 50 40 255 255 255 0 0 0 ')))
    empty.rgbSwap()
    self.assertAnswer(empty, QImage())

  def test_invert_pixels(self) -> None:
    """What 'invertPixels' answers."""
    one, other = self.one, self.other
    #  void QImage::invertPixels(InvertMode a0)
    one.invertPixels(QImage.InvertMode.InvertRgba)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 255 255 255 0 255 255 255 0 243 221 199 55'
                b' 155 205 246 247 248 ')))
    other.invertPixels(QImage.InvertMode.InvertRgba)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(
                b'P3 2 2 255 254 253 252 215 205 195 0 0 0 255 255 255 ')))
    one.invertPixels()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))

  def test_convert_to_color_space(self) -> None:
    """What 'convertToColorSpace' answers."""
    one, other = self.one, self.other
    #  void QImage::convertToColorSpace(const QColorSpace &colorSpace)
    one.convertToColorSpace(QColorSpace(QColorSpace.NamedColorSpace.SRgb))
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.convertToColorSpace(
        QColorSpace(QColorSpace.NamedColorSpace.DisplayP3))
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QImage::convertToColorSpace(const QColorSpace &colorSpace,
    #      QImage::Format format, Qt::ImageConversionFlags flags)
    one.convertToColorSpace(
        QColorSpace(QColorSpace.NamedColorSpace.SRgb),
        QImage.Format.Format_Mono,
        Qt.ImageConversionFlags.ColorMode_Mask)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.convertToColorSpace(
        QColorSpace(QColorSpace.NamedColorSpace.DisplayP3),
        QImage.Format.Format_CMYK8888,
        Qt.ImageConversionFlags.NoFormatConversion)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    one.convertToColorSpace(
        QColorSpace(QColorSpace.NamedColorSpace.SRgb),
        QImage.Format.Format_Mono)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))

  def test_apply_color_transform(self) -> None:
    """What 'applyColorTransform' answers."""
    one, other = self.one, self.other
    #  void QImage::applyColorTransform(const QColorTransform &transform)
    one.applyColorTransform(QColorTransform())
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.applyColorTransform(QColorTransform())
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QImage::applyColorTransform(const QColorTransform &transform,
    #      QImage::Format format, Qt::ImageConversionFlags flags)
    one.applyColorTransform(
        QColorTransform(),
        QImage.Format.Format_Mono,
        Qt.ImageConversionFlags.ColorMode_Mask)
    other.applyColorTransform(
        QColorTransform(),
        QImage.Format.Format_CMYK8888,
        Qt.ImageConversionFlags.NoFormatConversion)
    one.applyColorTransform(QColorTransform(), QImage.Format.Format_Mono)

  def test_load(self) -> None:
    """What 'load' answers."""
    one, other = self.one, self.other
    #  bool QImage::load(QIODevice *device, const char *format)
    device = QBuffer()
    self.assertAnswer(one.load(device, 'Hello World'), False)
    self.assertAnswer(one, QImage())
    device2 = QBuffer()
    self.assertAnswer(other.load(device2, 'abcdefgh'), False)
    self.assertAnswer(other, QImage())
    device3 = QBuffer()
    self.assertAnswer(one.load(device3, 'x=1; y=2'), False)
    self.assertAnswer(one, QImage())
    device4 = QBuffer()
    self.assertAnswer(other.load(device4, 'Hello World'), False)
    self.assertAnswer(other, QImage())
    #  bool QImage::load(const QString &fileName, const char *format)
    self.assertAnswer(one.load('Hello World', 'Hello World'), False)
    self.assertAnswer(one, QImage())
    self.assertAnswer(other.load('abcdefgh', 'abcdefgh'), False)
    self.assertAnswer(other, QImage())
    self.assertAnswer(one.load('x=1; y=2', 'x=1; y=2'), False)
    self.assertAnswer(one, QImage())
    self.assertAnswer(other.load('Hello World', 'Hello World'), False)
    self.assertAnswer(other, QImage())
    self.assertAnswer(one.load('Hello World'), False)
    self.assertAnswer(one, QImage())

  def test_load_from_data(self) -> None:
    """What 'loadFromData' answers."""
    one, other = self.one, self.other
    #  bool QImage::loadFromData(QByteArrayView data, const char *format)
    self.assertAnswer(
        one.loadFromData(QByteArrayView(b'Hello World'), 'Hello World'),
        False)
    self.assertAnswer(one, QImage())
    self.assertAnswer(
        other.loadFromData(QByteArrayView(b'abcdefgh'), 'abcdefgh'), False)
    self.assertAnswer(other, QImage())
    self.assertAnswer(
        one.loadFromData(QByteArrayView(b'x=1; y=2'), 'x=1; y=2'), False)
    self.assertAnswer(one, QImage())
    self.assertAnswer(
        other.loadFromData(QByteArrayView(b'Hello World'), 'Hello World'),
        False)
    self.assertAnswer(other, QImage())
    self.assertAnswer(
        one.loadFromData(QByteArrayView(b'Hello World')), False)
    self.assertAnswer(one, QImage())
    #  bool QImage::loadFromData(const QByteArray &data, const char *format)
    self.assertAnswer(
        one.loadFromData(QByteArray(b'Hello World'), 'Hello World'), False)
    self.assertAnswer(one, QImage())
    self.assertAnswer(
        other.loadFromData(QByteArray(b'abcdefgh'), 'abcdefgh'), False)
    self.assertAnswer(other, QImage())
    self.assertAnswer(
        one.loadFromData(QByteArray(b'x=1; y=2'), 'x=1; y=2'), False)
    self.assertAnswer(one, QImage())
    self.assertAnswer(
        other.loadFromData(QByteArray(b'Hello World'), 'Hello World'), False)
    self.assertAnswer(other, QImage())
    self.assertAnswer(one.loadFromData(QByteArray(b'Hello World')), False)
    self.assertAnswer(one, QImage())

  def test_mirrored_inplace(self) -> None:
    """What 'mirrored_inplace' answers."""
    one, other = self.one, self.other
    #  void QImage::mirrored_inplace(bool horizontal, bool vertical)
    one.mirrored_inplace(True, False)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 9 8 7 200 100 50 12 '
                b'34 56 ')))
    other.mirrored_inplace(False, True)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 255 255 255 0 0 0 1 2 3 40 50 60 ')))

  def test_rgb_swapped_inplace(self) -> None:
    """What 'rgbSwapped_inplace' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QImage::rgbSwapped_inplace()
    one.rgbSwapped_inplace()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 0 0 255 0 255 0 255 0 0 56 34 12 50 100 200 '
                b'7 8 9 ')))
    other.rgbSwapped_inplace()
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 3 2 1 60 50 40 255 255 255 0 0 0 ')))
    empty.rgbSwapped_inplace()
    self.assertAnswer(empty, QImage())

  def test_convert_to_format_inplace(self) -> None:
    """What 'convertToFormat_inplace' answers."""
    one, other = self.one, self.other
    #  bool QImage::convertToFormat_inplace(Format format,
    #      Qt::ImageConversionFlags flags)
    self.assertAnswer(
        one.convertToFormat_inplace(
            QImage.Format.Format_Mono,
            Qt.ImageConversionFlags.ColorMode_Mask),
        False)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        other.convertToFormat_inplace(
            QImage.Format.Format_CMYK8888,
            Qt.ImageConversionFlags.NoFormatConversion),
        False)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        one.convertToFormat_inplace(
            QImage.Format.Format_BGR30,
            Qt.ImageConversionFlags.OrderedDither),
        True)
    self.assertAnswer(
        other.convertToFormat_inplace(
            QImage.Format.Format_RGB888,
            Qt.ImageConversionFlags.DiffuseAlphaDither),
        True)

  def test_detach_metadata(self) -> None:
    """What 'detachMetadata' answers."""
    one, other = self.one, self.other
    #  void QImage::detachMetadata(bool invalidateCache)
    one.detachMetadata(True)
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.detachMetadata(False)
    self.assertAnswer(
        other,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    one.detachMetadata()
    self.assertAnswer(
        one,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))

class TestQImageOfQt(TestQImage):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other, self.empty)
