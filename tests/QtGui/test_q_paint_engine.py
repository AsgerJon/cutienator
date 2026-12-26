"""
TestQPaintEngine asks each function of QPaintEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QRect, QSize, QSizeF, Qt
from cutienator.QtGui import QGuiApplication, QImage, QPaintEngine, QPicture
from cutienator.QtGui import QPixmap, QRegion

from tests.charon_test import CharonTest


class TestQPaintEngine(CharonTest):
  """The functions of QPaintEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QPicture()
    otherHolder = self.otherHolder = QPicture()
    self.one = oneHolder.paintEngine()
    self.other = otherHolder.paintEngine()

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QPaintEngine::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_paint_device(self) -> None:
    """What 'paintDevice' answers."""
    one, other = self.one, self.other
    #  QPaintDevice *QPaintEngine::paintDevice() const
    self.assertIsNone(one.paintDevice())
    self.assertIsNone(other.paintDevice())

  def test_system_clip(self) -> None:
    """What 'systemClip' answers."""
    one, other = self.one, self.other
    #  QRegion QPaintEngine::systemClip() const
    self.assertAnswer(one.systemClip(), QRegion())
    self.assertAnswer(other.systemClip(), QRegion())

  def test_system_rect(self) -> None:
    """What 'systemRect' answers."""
    one, other = self.one, self.other
    #  QRect QPaintEngine::systemRect() const
    self.assertAnswer(one.systemRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.systemRect(), QRect(0, 0, 0, 0))

  def test_coordinate_offset(self) -> None:
    """What 'coordinateOffset' answers."""
    one, other = self.one, self.other
    #  QPoint QPaintEngine::coordinateOffset() const
    self.assertAnswer(one.coordinateOffset(), QPoint(0, 0))
    self.assertAnswer(other.coordinateOffset(), QPoint(0, 0))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QPaintEngine::type() const
    self.assertAnswer(one.type(), QPaintEngine.Type.Picture)
    self.assertAnswer(other.type(), QPaintEngine.Type.Picture)

  def test_has_feature(self) -> None:
    """What 'hasFeature' answers."""
    one, other = self.one, self.other
    #  bool QPaintEngine::hasFeature(PaintEngineFeatures feature) const
    self.assertAnswer(
        one.hasFeature(QPaintEngine.PaintEngineFeatures.PrimitiveTransform),
        True)
    self.assertAnswer(
        other.hasFeature(QPaintEngine.PaintEngineFeatures.AllFeatures), True)
    self.assertAnswer(
        one.hasFeature(QPaintEngine.PaintEngineFeatures.Antialiasing), True)
    self.assertAnswer(
        other.hasFeature(
            QPaintEngine.PaintEngineFeatures.ConicalGradientFill),
        True)

  def test_painter(self) -> None:
    """What 'painter' answers."""
    one, other = self.one, self.other
    #  QPainter *QPaintEngine::painter() const
    self.assertIsNone(one.painter())
    self.assertIsNone(other.painter())

  def test_is_extended(self) -> None:
    """What 'isExtended' answers."""
    one, other = self.one, self.other
    #  bool QPaintEngine::isExtended() const
    self.assertAnswer(one.isExtended(), False)
    self.assertAnswer(other.isExtended(), False)

  def test_set_active(self) -> None:
    """What 'setActive' answers."""
    one, other = self.one, self.other
    #  void QPaintEngine::setActive(bool newState)
    one.setActive(True)
    self.assertAnswer(one.isActive(), True)
    other.setActive(False)

  def test_set_paint_device(self) -> None:
    """What 'setPaintDevice' answers."""
    one, other = self.one, self.other
    #  void QPaintEngine::setPaintDevice(QPaintDevice *device)
    device = QPicture()
    one.setPaintDevice(device)
    device2 = QPicture()
    other.setPaintDevice(device2)

  def test_set_system_clip(self) -> None:
    """What 'setSystemClip' answers."""
    one, other = self.one, self.other
    #  void QPaintEngine::setSystemClip(const QRegion &baseClip)
    one.setSystemClip(QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(one.systemClip(), QRegion(QRect(2, 3, 40, 30)))
    other.setSystemClip(QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(other.systemClip(), QRegion(QRect(-5, 10, 25, 15)))

  def test_set_system_rect(self) -> None:
    """What 'setSystemRect' answers."""
    one, other = self.one, self.other
    #  void QPaintEngine::setSystemRect(const QRect &rect)
    one.setSystemRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.systemRect(), QRect(2, 3, 40, 30))
    other.setSystemRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.systemRect(), QRect(-5, 10, 25, 15))

  def test_fix_neg_rect(self) -> None:
    """What 'fix_neg_rect' answers."""
    one, other = self.one, self.other
    #  void QPaintEngine::fix_neg_rect(int *x, int *y, int *w, int *h)
    self.assertAnswer(one.fix_neg_rect(), (0, 0, 0, 0))
    self.assertAnswer(other.fix_neg_rect(), (0, 0, 0, 0))

  def test_create_pixmap(self) -> None:
    """What 'createPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QPaintEngine::createPixmap(QSize size)
    given = one.createPixmap(QSize(30, 20))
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
    given = other.createPixmap(QSize(7, 45))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 7)
    self.assertAnswer(given.height(), 45)
    self.assertAnswer(given.size(), QSize(7, 45))
    self.assertAnswer(given.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(7.0, 45.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 2)
    self.assertAnswer(given.heightMM(), 12)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_create_pixmap_from_image(self) -> None:
    """What 'createPixmapFromImage' answers."""
    one, other = self.one, self.other
    #  QPixmap QPaintEngine::createPixmapFromImage(QImage image,
    #      Qt::ImageConversionFlags flags)
    given = one.createPixmapFromImage(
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
    given = other.createPixmapFromImage(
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
    given = one.createPixmapFromImage(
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
