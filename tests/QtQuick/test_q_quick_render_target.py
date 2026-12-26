"""
TestQQuickRenderTarget asks each function of QQuickRenderTarget what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QQuickRenderTarget

from tests.charon_test import CharonTest


class TestQQuickRenderTarget(CharonTest):
  """The functions of QQuickRenderTarget."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickRenderTarget()
    self.other = QQuickRenderTarget()

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  qreal QQuickRenderTarget::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_mirror_vertically(self) -> None:
    """What 'mirrorVertically' answers."""
    one, other = self.one, self.other
    #  bool QQuickRenderTarget::mirrorVertically() const
    self.assertAnswer(one.mirrorVertically(), False)
    self.assertAnswer(other.mirrorVertically(), False)

  def test_depth_texture(self) -> None:
    """What 'depthTexture' answers."""
    one, other = self.one, self.other
    #  QRhiTexture *QQuickRenderTarget::depthTexture() const
    self.assertIsNone(one.depthTexture())
    self.assertIsNone(other.depthTexture())

  def test_set_device_pixel_ratio(self) -> None:
    """What 'setDevicePixelRatio' answers."""
    one, other = self.one, self.other
    #  void QQuickRenderTarget::setDevicePixelRatio(qreal ratio)
    one.setDevicePixelRatio(1.5)
    self.assertAnswer(one.devicePixelRatio(), 1.5)
    other.setDevicePixelRatio(0.25)
    self.assertAnswer(other.devicePixelRatio(), 0.25)

  def test_set_mirror_vertically(self) -> None:
    """What 'setMirrorVertically' answers."""
    one, other = self.one, self.other
    #  void QQuickRenderTarget::setMirrorVertically(bool enable)
    one.setMirrorVertically(True)
    self.assertAnswer(one.mirrorVertically(), True)
    other.setMirrorVertically(False)

  def test_made(self) -> None:
    """What a new QQuickRenderTarget answers."""
    one, other = self.one, self.other
    #  QQuickRenderTarget::QQuickRenderTarget()
    made = QQuickRenderTarget()
    #  QQuickRenderTarget::QQuickRenderTarget(const QQuickRenderTarget
    #      &other)
    made = QQuickRenderTarget(other)
    made = QQuickRenderTarget(one)
