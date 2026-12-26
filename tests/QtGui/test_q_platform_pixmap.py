"""
TestQPlatformPixmap asks each function of QPlatformPixmap what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, QSize, QSizeF, Qt
from cutienator.QtGui import QBitmap, QColor, QGuiApplication, QImage
from cutienator.QtGui import QPaintDevice, QPixmap, QPlatformPixmap
from cutienator.QtGui import QTransform

from tests.charon_test import CharonTest


class TestQPlatformPixmap(CharonTest):
  """The functions of QPlatformPixmap."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QPixmap(20, 10)
    otherHolder = self.otherHolder = QPixmap(20, 10)
    self.one = oneHolder.handle()
    self.other = otherHolder.handle()

  def test_create(self) -> None:
    """What 'create' answers."""
    #  QPlatformPixmap *QPlatformPixmap::create(int w, int h, PixelType type)
    self.assertIsNotNone(
        QPlatformPixmap.create(2, 3, QPlatformPixmap.PixelType.BitmapType))
    self.assertIsNotNone(
        QPlatformPixmap.create(3, 5, QPlatformPixmap.PixelType.BitmapType))

  def test_create_compatible_platform_pixmap(self) -> None:
    """What 'createCompatiblePlatformPixmap' answers."""
    one, other = self.one, self.other
    #  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap()
    #      const
    self.assertIsNotNone(one.createCompatiblePlatformPixmap())
    self.assertIsNotNone(other.createCompatiblePlatformPixmap())

  def test_metric(self) -> None:
    """What 'metric' answers."""
    one, other = self.one, self.other
    #  int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric metric)
    #      const
    self.assertAnswer(
        one.metric(QPaintDevice.PaintDeviceMetric.PdmWidth), 20)
    self.assertAnswer(
        other.metric(
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB),
        0)

  def test_mask(self) -> None:
    """What 'mask' answers."""
    one, other = self.one, self.other
    #  QBitmap QPlatformPixmap::mask() const
    given = one.mask()
    self.assertIs(type(given), QBitmap)
    given = other.mask()
    self.assertIs(type(given), QBitmap)

  def test_has_alpha_channel(self) -> None:
    """What 'hasAlphaChannel' answers."""
    one, other = self.one, self.other
    #  bool QPlatformPixmap::hasAlphaChannel() const
    self.assertAnswer(one.hasAlphaChannel(), False)
    self.assertAnswer(other.hasAlphaChannel(), False)

  def test_transformed(self) -> None:
    """What 'transformed' answers."""
    one, other = self.one, self.other
    #  QPixmap QPlatformPixmap::transformed(const QTransform &matrix,
    #      Qt::TransformationMode mode) const
    given = one.transformed(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
        Qt.TransformationMode.SmoothTransformation)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 23)
    self.assertAnswer(given.height(), 31)
    self.assertAnswer(given.size(), QSize(23, 31))
    self.assertAnswer(given.rect(), QRect(0, 0, 23, 31))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(23.0, 31.0))
    self.assertAnswer(given.hasAlpha(), True)
    self.assertAnswer(given.hasAlphaChannel(), True)
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 6)
    self.assertAnswer(given.heightMM(), 8)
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
    self.assertAnswer(given.width(), 10)
    self.assertAnswer(given.height(), 40)
    self.assertAnswer(given.size(), QSize(10, 40))
    self.assertAnswer(given.rect(), QRect(0, 0, 10, 40))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(10.0, 40.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 3)
    self.assertAnswer(given.heightMM(), 11)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_to_image(self) -> None:
    """What 'toImage' answers."""
    other = self.other
    #  QImage QPlatformPixmap::toImage(const QRect &rect) const
    self.assertAnswer(other.toImage(QRect(-5, 10, 25, 15)), QImage())

  def test_paint_engine(self) -> None:
    """What 'paintEngine' answers."""
    one, other = self.one, self.other
    #  QPaintEngine *QPlatformPixmap::paintEngine() const
    self.assertIsNotNone(one.paintEngine())
    self.assertIsNotNone(other.paintEngine())

  def test_pixel_type(self) -> None:
    """What 'pixelType' answers."""
    one, other = self.one, self.other
    #  PixelType QPlatformPixmap::pixelType() const
    self.assertAnswer(one.pixelType(), QPlatformPixmap.PixelType.PixmapType)
    self.assertAnswer(
        other.pixelType(), QPlatformPixmap.PixelType.PixmapType)

  def test_class_id(self) -> None:
    """What 'classId' answers."""
    one, other = self.one, self.other
    #  ClassId QPlatformPixmap::classId() const
    self.assertAnswer(one.classId(), QPlatformPixmap.ClassId.RasterClass)
    self.assertAnswer(other.classId(), QPlatformPixmap.ClassId.RasterClass)

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  qreal QPlatformPixmap::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_buffer(self) -> None:
    """What 'buffer' answers."""
    one, other = self.one, self.other
    #  QImage *QPlatformPixmap::buffer()
    self.assertIsNotNone(one.buffer())
    self.assertIsNotNone(other.buffer())

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QPlatformPixmap::width() const
    self.assertAnswer(one.width(), 20)
    self.assertAnswer(other.width(), 20)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QPlatformPixmap::height() const
    self.assertAnswer(one.height(), 10)
    self.assertAnswer(other.height(), 10)

  def test_color_count(self) -> None:
    """What 'colorCount' answers."""
    one, other = self.one, self.other
    #  int QPlatformPixmap::colorCount() const
    self.assertAnswer(one.colorCount(), 0)
    self.assertAnswer(other.colorCount(), 0)

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int QPlatformPixmap::depth() const
    self.assertAnswer(one.depth(), 32)
    self.assertAnswer(other.depth(), 32)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QPlatformPixmap::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_set_device_pixel_ratio(self) -> None:
    """What 'setDevicePixelRatio' answers."""
    one, other = self.one, self.other
    #  void QPlatformPixmap::setDevicePixelRatio(qreal scaleFactor)
    one.setDevicePixelRatio(1.5)
    self.assertAnswer(one.devicePixelRatio(), 1.5)
    other.setDevicePixelRatio(0.25)
    self.assertAnswer(other.devicePixelRatio(), 0.25)

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QPlatformPixmap::resize(int width, int height)
    one.resize(2, 3)
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.height(), 3)
    other.resize(3, 5)
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.height(), 5)

  def test_from_image(self) -> None:
    """What 'fromImage' answers."""
    one, other = self.one, self.other
    #  void QPlatformPixmap::fromImage(const QImage &image,
    #      Qt::ImageConversionFlags flags)
    one.fromImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        Qt.ImageConversionFlags.ColorMode_Mask)
    self.assertAnswer(
        one.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(one.height(), 2)
    other.fromImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        Qt.ImageConversionFlags.NoFormatConversion)
    self.assertAnswer(
        other.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(other.width(), 2)
    self.assertAnswer(other.height(), 2)

  def test_from_image_in_place(self) -> None:
    """What 'fromImageInPlace' answers."""
    one, other = self.one, self.other
    #  void QPlatformPixmap::fromImageInPlace(QImage &image,
    #      Qt::ImageConversionFlags flags)
    image = QImage.fromData(
        QByteArray(
            b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 9 8 7'
            b' '))
    one.fromImageInPlace(image, Qt.ImageConversionFlags.ColorMode_Mask)
    self.assertAnswer(image, QImage())
    self.assertAnswer(
        one.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(one.height(), 2)
    image = QImage.fromData(
        QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))
    other.fromImageInPlace(image, Qt.ImageConversionFlags.NoFormatConversion)
    self.assertAnswer(image, QImage())
    self.assertAnswer(
        other.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(other.width(), 2)
    self.assertAnswer(other.height(), 2)

  def test_from_file(self) -> None:
    """What 'fromFile' answers."""
    one, other = self.one, self.other
    #  bool QPlatformPixmap::fromFile(const QString &filename, const char
    #      *format, Qt::ImageConversionFlags flags)
    self.assertAnswer(
        one.fromFile(
            'Hello World',
            'Hello World',
            Qt.ImageConversionFlags.ColorMode_Mask),
        False)
    self.assertAnswer(
        other.fromFile(
            'abcdefgh',
            'abcdefgh',
            Qt.ImageConversionFlags.NoFormatConversion),
        False)
    self.assertAnswer(
        one.fromFile(
            'x=1; y=2', 'x=1; y=2', Qt.ImageConversionFlags.OrderedDither),
        False)
    self.assertAnswer(
        other.fromFile(
            'Hello World',
            'Hello World',
            Qt.ImageConversionFlags.DiffuseAlphaDither),
        False)

  def test_copy(self) -> None:
    """What 'copy' answers."""
    one, other = self.one, self.other
    #  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
    #      &rect)
    one.copy(other, QRect(2, 3, 40, 30))
    self.assertAnswer(one.width(), 18)
    self.assertAnswer(one.height(), 7)
    other.copy(one, QRect(-5, 10, 25, 15))
    self.assertAnswer(other.toImage(), QImage())
    self.assertAnswer(other.serialNumber(), 0)
    self.assertAnswer(other.width(), 0)
    self.assertAnswer(other.height(), 0)
    self.assertAnswer(other.depth(), 0)
    self.assertAnswer(other.isNull(), True)
    self.assertAnswer(other.cacheKey(), 0)

  def test_scroll(self) -> None:
    """What 'scroll' answers."""
    one, other = self.one, self.other
    #  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
    self.assertAnswer(one.scroll(2, 3, QRect(2, 3, 40, 30)), True)
    self.assertAnswer(other.scroll(3, 5, QRect(-5, 10, 25, 15)), True)
    self.assertAnswer(one.scroll(5, 7, QRect(20, 8, 12, 60)), True)
    self.assertAnswer(other.scroll(7, 2, QRect(2, 3, 40, 30)), True)

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  void QPlatformPixmap::fill(const QColor &color)
    one.fill(QColor(12, 34, 56))
    other.fill(QColor(200, 100, 50, 128))
    self.assertAnswer(other.hasAlphaChannel(), True)
