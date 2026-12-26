"""
TestQPaintDevice asks each function of QPaintDevice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint
from cutienator.QtGui import QGuiApplication, QPaintDevice, QPainter
from cutienator.QtGui import QPicture, QPixmap

from tests.charon_test import CharonTest


class TestQPaintDevice(CharonTest):
  """The functions of QPaintDevice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPicture()
    self.other = QPicture()

  def test_device_pixel_ratio_fscale(self) -> None:
    """What 'devicePixelRatioFScale' answers."""
    #  qreal QPaintDevice::devicePixelRatioFScale()
    self.assertAnswer(QPaintDevice.devicePixelRatioFScale(), 65536.0)

  def test_encode_metric_f(self) -> None:
    """What 'encodeMetricF' answers."""
    #  int QPaintDevice::encodeMetricF(PaintDeviceMetric metric, double
    #      value)
    self.assertAnswer(
        QPaintDevice.encodeMetricF(
            QPaintDevice.PaintDeviceMetric.PdmWidth, 1.5),
        1073217536)
    self.assertAnswer(
        QPaintDevice.encodeMetricF(
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB,
            0.25),
        0)

  def test_dev_type(self) -> None:
    """What 'devType' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::devType() const
    self.assertAnswer(one.devType(), 5)
    self.assertAnswer(other.devType(), 5)

  def test_painting_active(self) -> None:
    """What 'paintingActive' answers."""
    one, other = self.one, self.other
    #  bool QPaintDevice::paintingActive() const
    self.assertAnswer(one.paintingActive(), False)
    self.assertAnswer(other.paintingActive(), False)

  def test_paint_engine(self) -> None:
    """What 'paintEngine' answers."""
    one, other = self.one, self.other
    #  QPaintEngine *QPaintDevice::paintEngine() const
    self.assertIsNotNone(one.paintEngine())
    self.assertIsNotNone(other.paintEngine())

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_width_mm(self) -> None:
    """What 'widthMM' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::widthMM() const
    self.assertAnswer(one.widthMM(), 0)
    self.assertAnswer(other.widthMM(), 0)

  def test_height_mm(self) -> None:
    """What 'heightMM' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::heightMM() const
    self.assertAnswer(one.heightMM(), 0)
    self.assertAnswer(other.heightMM(), 0)

  def test_logical_dpi_x(self) -> None:
    """What 'logicalDpiX' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::logicalDpiX() const
    self.assertAnswer(one.logicalDpiX(), 96)
    self.assertAnswer(other.logicalDpiX(), 96)

  def test_logical_dpi_y(self) -> None:
    """What 'logicalDpiY' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::logicalDpiY() const
    self.assertAnswer(one.logicalDpiY(), 96)
    self.assertAnswer(other.logicalDpiY(), 96)

  def test_physical_dpi_x(self) -> None:
    """What 'physicalDpiX' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::physicalDpiX() const
    self.assertAnswer(one.physicalDpiX(), 96)
    self.assertAnswer(other.physicalDpiX(), 96)

  def test_physical_dpi_y(self) -> None:
    """What 'physicalDpiY' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::physicalDpiY() const
    self.assertAnswer(one.physicalDpiY(), 96)
    self.assertAnswer(other.physicalDpiY(), 96)

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  qreal QPaintDevice::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_device_pixel_ratio_f(self) -> None:
    """What 'devicePixelRatioF' answers."""
    one, other = self.one, self.other
    #  qreal QPaintDevice::devicePixelRatioF() const
    self.assertAnswer(one.devicePixelRatioF(), 1.0)
    self.assertAnswer(other.devicePixelRatioF(), 1.0)

  def test_color_count(self) -> None:
    """What 'colorCount' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::colorCount() const
    self.assertAnswer(one.colorCount(), 16777216)
    self.assertAnswer(other.colorCount(), 16777216)

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::depth() const
    self.assertAnswer(one.depth(), 24)
    self.assertAnswer(other.depth(), 24)

  def test_metric(self) -> None:
    """What 'metric' answers."""
    one, other = self.one, self.other
    #  int QPaintDevice::metric(PaintDeviceMetric metric) const
    self.assertAnswer(one.metric(QPaintDevice.PaintDeviceMetric.PdmWidth), 0)
    self.assertAnswer(
        other.metric(
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB),
        0)

  def test_redirected(self) -> None:
    """What 'redirected' answers."""
    one, other = self.one, self.other
    #  QPaintDevice *QPaintDevice::redirected(QPoint *offset) const
    offset = QPoint(3, -4)
    self.assertIsNone(one.redirected(offset))
    self.assertAnswer(offset, QPoint(3, -4))
    offset = QPoint(-7, 5)
    self.assertIsNone(other.redirected(offset))
    self.assertAnswer(offset, QPoint(-7, 5))

  def test_shared_painter(self) -> None:
    """What 'sharedPainter' answers."""
    one, other = self.one, self.other
    #  QPainter *QPaintDevice::sharedPainter() const
    self.assertIsNone(one.sharedPainter())
    self.assertIsNone(other.sharedPainter())

  def test_get_decoded_metric_f(self) -> None:
    """What 'getDecodedMetricF' answers."""
    one = self.one
    #  double QPaintDevice::getDecodedMetricF(PaintDeviceMetric metricA,
    #      PaintDeviceMetric metricB) const
    self.assertAnswer(
        one.getDecodedMetricF(
            QPaintDevice.PaintDeviceMetric.PdmWidth,
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB),
        0.0)

  def test_init_painter(self) -> None:
    """What 'initPainter' answers."""
    one, other = self.one, self.other
    #  void QPaintDevice::initPainter(QPainter *painter) const
    painter = QPainter(QPixmap(40, 30))
    one.initPainter(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.initPainter(painter2)

class TestQPaintDeviceOfQt(TestQPaintDevice):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
