"""
TestQRhiWidget asks each function of QRhiWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QApplication, QRhiWidget, QWidget

from tests.charon_test import CharonTest


class TestQRhiWidget(CharonTest):
  """The functions of QRhiWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiWidget()
    self.other = QRhiWidget()

  def test_api(self) -> None:
    """What 'api' answers."""
    one, other = self.one, self.other
    #  Api QRhiWidget::api() const
    self.assertAnswer(one.api(), QRhiWidget.Api.OpenGL)
    self.assertAnswer(other.api(), QRhiWidget.Api.OpenGL)

  def test_is_debug_layer_enabled(self) -> None:
    """What 'isDebugLayerEnabled' answers."""
    one, other = self.one, self.other
    #  bool QRhiWidget::isDebugLayerEnabled() const
    self.assertAnswer(one.isDebugLayerEnabled(), False)
    self.assertAnswer(other.isDebugLayerEnabled(), False)

  def test_sample_count(self) -> None:
    """What 'sampleCount' answers."""
    one, other = self.one, self.other
    #  int QRhiWidget::sampleCount() const
    self.assertAnswer(one.sampleCount(), 1)
    self.assertAnswer(other.sampleCount(), 1)

  def test_color_buffer_format(self) -> None:
    """What 'colorBufferFormat' answers."""
    one, other = self.one, self.other
    #  TextureFormat QRhiWidget::colorBufferFormat() const
    self.assertAnswer(
        one.colorBufferFormat(), QRhiWidget.TextureFormat.RGBA8)
    self.assertAnswer(
        other.colorBufferFormat(), QRhiWidget.TextureFormat.RGBA8)

  def test_fixed_color_buffer_size(self) -> None:
    """What 'fixedColorBufferSize' answers."""
    one, other = self.one, self.other
    #  QSize QRhiWidget::fixedColorBufferSize() const
    self.assertAnswer(one.fixedColorBufferSize(), QSize(-1, -1))
    self.assertAnswer(other.fixedColorBufferSize(), QSize(-1, -1))

  def test_set_api(self) -> None:
    """What 'setApi' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::setApi(Api api)
    one.setApi(QRhiWidget.Api.OpenGL)
    other.setApi(QRhiWidget.Api.Direct3D12)
    self.assertAnswer(other.api(), QRhiWidget.Api.Direct3D12)

  def test_set_debug_layer_enabled(self) -> None:
    """What 'setDebugLayerEnabled' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::setDebugLayerEnabled(bool enable)
    one.setDebugLayerEnabled(True)
    self.assertAnswer(one.isDebugLayerEnabled(), True)
    other.setDebugLayerEnabled(False)

  def test_set_sample_count(self) -> None:
    """What 'setSampleCount' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::setSampleCount(int samples)
    one.setSampleCount(2)
    self.assertAnswer(one.sampleCount(), 2)
    other.setSampleCount(3)
    self.assertAnswer(other.sampleCount(), 3)

  def test_set_color_buffer_format(self) -> None:
    """What 'setColorBufferFormat' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::setColorBufferFormat(TextureFormat format)
    one.setColorBufferFormat(QRhiWidget.TextureFormat.RGBA16F)
    self.assertAnswer(
        one.colorBufferFormat(), QRhiWidget.TextureFormat.RGBA16F)
    other.setColorBufferFormat(QRhiWidget.TextureFormat.RGB10A2)
    self.assertAnswer(
        other.colorBufferFormat(), QRhiWidget.TextureFormat.RGB10A2)

  def test_set_fixed_color_buffer_size(self) -> None:
    """What 'setFixedColorBufferSize' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::setFixedColorBufferSize(QSize pixelSize)
    one.setFixedColorBufferSize(QSize(30, 20))
    self.assertAnswer(one.fixedColorBufferSize(), QSize(30, 20))
    other.setFixedColorBufferSize(QSize(7, 45))
    self.assertAnswer(other.fixedColorBufferSize(), QSize(7, 45))
    #  void QRhiWidget::setFixedColorBufferSize(int w, int h)
    one.setFixedColorBufferSize(2, 3)
    self.assertAnswer(one.fixedColorBufferSize(), QSize(2, 3))
    other.setFixedColorBufferSize(3, 5)
    self.assertAnswer(other.fixedColorBufferSize(), QSize(3, 5))

  def test_made(self) -> None:
    """What a new QRhiWidget answers."""
    #  QRhiWidget::QRhiWidget(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QRhiWidget(parent, Qt.WindowFlags.Window)
    parent2 = QWidget()
    made = QRhiWidget(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QRhiWidget()
    parent3 = QWidget()
    made = QRhiWidget(parent3)

  def test_frame_submitted(self) -> None:
    """What 'frameSubmitted' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::frameSubmitted()
    self.assertEmits(one.frameSubmitted, (), ())
    self.assertEmits(other.frameSubmitted, (), ())

  def test_render_failed(self) -> None:
    """What 'renderFailed' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::renderFailed()
    self.assertEmits(one.renderFailed, (), ())
    self.assertEmits(other.renderFailed, (), ())

  def test_sample_count_changed(self) -> None:
    """What 'sampleCountChanged' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::sampleCountChanged(int samples)
    self.assertEmits(one.sampleCountChanged, (2,), (2,))
    self.assertEmits(other.sampleCountChanged, (3,), (3,))

  def test_color_buffer_format_changed(self) -> None:
    """What 'colorBufferFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::colorBufferFormatChanged(TextureFormat format)
    self.assertEmits(
        one.colorBufferFormatChanged,
        (QRhiWidget.TextureFormat.RGBA16F,),
        (QRhiWidget.TextureFormat.RGBA16F,))
    self.assertEmits(
        other.colorBufferFormatChanged,
        (QRhiWidget.TextureFormat.RGB10A2,),
        (QRhiWidget.TextureFormat.RGB10A2,))

  def test_fixed_color_buffer_size_changed(self) -> None:
    """What 'fixedColorBufferSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::fixedColorBufferSizeChanged(const QSize &pixelSize)
    self.assertEmits(
        one.fixedColorBufferSizeChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(
        other.fixedColorBufferSizeChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_mirror_vertically_changed(self) -> None:
    """What 'mirrorVerticallyChanged' answers."""
    one, other = self.one, self.other
    #  void QRhiWidget::mirrorVerticallyChanged(bool enabled)
    self.assertEmits(one.mirrorVerticallyChanged, (True,), (True,))
    self.assertEmits(other.mirrorVerticallyChanged, (False,), (False,))

class TestQRhiWidgetOfQt(TestQRhiWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
