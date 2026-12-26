"""
TestQRhiTextureRenderTargetDescription asks each function of
QRhiTextureRenderTargetDescription what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtGui import QRhiTextureRenderTargetDescription

from tests.charon_test import CharonTest


class TestQRhiTextureRenderTargetDescription(CharonTest):
  """The functions of QRhiTextureRenderTargetDescription."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiTextureRenderTargetDescription()
    self.other = QRhiTextureRenderTargetDescription()

  def test_depth_stencil_buffer(self) -> None:
    """What 'depthStencilBuffer' answers."""
    one, other = self.one, self.other
    #  QRhiRenderBuffer
    #      *QRhiTextureRenderTargetDescription::depthStencilBuffer() const
    self.assertIsNone(one.depthStencilBuffer())
    self.assertIsNone(other.depthStencilBuffer())

  def test_depth_texture(self) -> None:
    """What 'depthTexture' answers."""
    one, other = self.one, self.other
    #  QRhiTexture *QRhiTextureRenderTargetDescription::depthTexture() const
    self.assertIsNone(one.depthTexture())
    self.assertIsNone(other.depthTexture())

  def test_depth_layer(self) -> None:
    """What 'depthLayer' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureRenderTargetDescription::depthLayer() const
    self.assertAnswer(one.depthLayer(), -1)
    self.assertAnswer(other.depthLayer(), -1)

  def test_depth_resolve_texture(self) -> None:
    """What 'depthResolveTexture' answers."""
    one, other = self.one, self.other
    #  QRhiTexture *QRhiTextureRenderTargetDescription::depthResolveTexture()
    #      const
    self.assertIsNone(one.depthResolveTexture())
    self.assertIsNone(other.depthResolveTexture())

  def test_shading_rate_map(self) -> None:
    """What 'shadingRateMap' answers."""
    one, other = self.one, self.other
    #  QRhiShadingRateMap
    #      *QRhiTextureRenderTargetDescription::shadingRateMap() const
    self.assertIsNone(one.shadingRateMap())
    self.assertIsNone(other.shadingRateMap())

  def test_set_depth_layer(self) -> None:
    """What 'setDepthLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureRenderTargetDescription::setDepthLayer(int depthLayer)
    one.setDepthLayer(2)
    self.assertAnswer(one.depthLayer(), 2)
    other.setDepthLayer(3)
    self.assertAnswer(other.depthLayer(), 3)

  def test_made(self) -> None:
    """What a new QRhiTextureRenderTargetDescription answers."""
    one, other = self.one, self.other
    #  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription
    #      ()
    made = QRhiTextureRenderTargetDescription()
    #  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription
    #      (const QRhiTextureRenderTargetDescription &other)
    made = QRhiTextureRenderTargetDescription(other)
    made = QRhiTextureRenderTargetDescription(one)
