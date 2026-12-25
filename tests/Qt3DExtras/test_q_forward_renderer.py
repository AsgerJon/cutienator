"""
TestQForwardRenderer asks each function of QForwardRenderer what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QEntity, QNode
from cutienator.Qt3DExtras import QForwardRenderer
from cutienator.QtCore import QObject, QRectF, QSize
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQForwardRenderer(CharonTest):
  """The functions of QForwardRenderer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QForwardRenderer()
    self.other = QForwardRenderer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QForwardRenderer::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QForwardRenderer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QForwardRenderer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QForwardRenderer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QForwardRenderer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QForwardRenderer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_viewport_rect(self) -> None:
    """What 'viewportRect' answers."""
    one, other = self.one, self.other
    #  QRectF Qt3DExtras::QForwardRenderer::viewportRect() const
    self.assertAnswer(one.viewportRect(), QRectF(0.0, 0.0, 1.0, 1.0))
    self.assertAnswer(other.viewportRect(), QRectF(0.0, 0.0, 1.0, 1.0))

  def test_clear_color(self) -> None:
    """What 'clearColor' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QForwardRenderer::clearColor() const
    self.assertAnswer(one.clearColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.clearColor(), QColor(255, 255, 255, 255))

  def test_camera(self) -> None:
    """What 'camera' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DExtras::QForwardRenderer::camera() const
    self.assertIsNone(one.camera())
    self.assertIsNone(other.camera())

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QObject *Qt3DExtras::QForwardRenderer::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_external_render_target_size(self) -> None:
    """What 'externalRenderTargetSize' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DExtras::QForwardRenderer::externalRenderTargetSize() const
    self.assertAnswer(one.externalRenderTargetSize(), QSize(-1, -1))
    self.assertAnswer(other.externalRenderTargetSize(), QSize(-1, -1))

  def test_is_frustum_culling_enabled(self) -> None:
    """What 'isFrustumCullingEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QForwardRenderer::isFrustumCullingEnabled() const
    self.assertAnswer(one.isFrustumCullingEnabled(), True)
    self.assertAnswer(other.isFrustumCullingEnabled(), True)

  def test_gamma(self) -> None:
    """What 'gamma' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QForwardRenderer::gamma() const
    self.assertAnswer(one.gamma(), 2.200000047683716)
    self.assertAnswer(other.gamma(), 2.200000047683716)

  def test_show_debug_overlay(self) -> None:
    """What 'showDebugOverlay' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QForwardRenderer::showDebugOverlay() const
    self.assertAnswer(one.showDebugOverlay(), False)
    self.assertAnswer(other.showDebugOverlay(), False)

  def test_set_viewport_rect(self) -> None:
    """What 'setViewportRect' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setViewportRect(const QRectF
    #      &viewportRect)
    one.setViewportRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.viewportRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setViewportRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.viewportRect(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_clear_color(self) -> None:
    """What 'setClearColor' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setClearColor(const QColor
    #      &clearColor)
    one.setClearColor(QColor(12, 34, 56))
    self.assertAnswer(one.clearColor(), QColor(12, 34, 56, 255))
    other.setClearColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.clearColor(), QColor(200, 100, 50, 128))

  def test_set_camera(self) -> None:
    """What 'setCamera' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setCamera(Qt3DCore::QEntity
    #      *camera)
    camera = QEntity()
    one.setCamera(camera)
    camera2 = QEntity()
    other.setCamera(camera2)

  def test_set_surface(self) -> None:
    """What 'setSurface' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setSurface(QObject *surface)
    surface = QObject()
    one.setSurface(surface)
    surface2 = QObject()
    other.setSurface(surface2)

  def test_set_external_render_target_size(self) -> None:
    """What 'setExternalRenderTargetSize' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setExternalRenderTargetSize(const
    #      QSize &size)
    one.setExternalRenderTargetSize(QSize(30, 20))
    self.assertAnswer(one.externalRenderTargetSize(), QSize(30, 20))
    other.setExternalRenderTargetSize(QSize(7, 45))
    self.assertAnswer(other.externalRenderTargetSize(), QSize(7, 45))

  def test_set_frustum_culling_enabled(self) -> None:
    """What 'setFrustumCullingEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setFrustumCullingEnabled(bool
    #      enabled)
    one.setFrustumCullingEnabled(True)
    other.setFrustumCullingEnabled(False)
    self.assertAnswer(other.isFrustumCullingEnabled(), False)

  def test_set_gamma(self) -> None:
    """What 'setGamma' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setGamma(float gamma)
    one.setGamma(1.5)
    self.assertAnswer(one.gamma(), 1.5)
    other.setGamma(0.25)
    self.assertAnswer(other.gamma(), 0.25)

  def test_set_show_debug_overlay(self) -> None:
    """What 'setShowDebugOverlay' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::setShowDebugOverlay(bool
    #      showDebugOverlay)
    one.setShowDebugOverlay(True)
    self.assertAnswer(one.showDebugOverlay(), True)
    other.setShowDebugOverlay(False)

  def test_made(self) -> None:
    """What a new QForwardRenderer answers."""
    #  Qt3DExtras::QForwardRenderer::QForwardRenderer(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QForwardRenderer(parent)
    parent2 = QNode()
    made = QForwardRenderer(parent2)
    made = QForwardRenderer()

  def test_viewport_rect_changed(self) -> None:
    """What 'viewportRectChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::viewportRectChanged(const QRectF
    #      &viewportRect)
    self.assertEmits(
        one.viewportRectChanged,
        (QRectF(1.5, 2.0, 40.0, 30.5),),
        (QRectF(1.5, 2.0, 40.0, 30.5),))
    self.assertEmits(
        other.viewportRectChanged,
        (QRectF(-5.25, 10.0, 25.0, 15.0),),
        (QRectF(-5.25, 10.0, 25.0, 15.0),))

  def test_clear_color_changed(self) -> None:
    """What 'clearColorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::clearColorChanged(const QColor
    #      &clearColor)
    self.assertEmits(
        one.clearColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.clearColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_camera_changed(self) -> None:
    """What 'cameraChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::cameraChanged(Qt3DCore::QEntity
    #      *camera)
    camera = QEntity()
    self.assertEmits(one.cameraChanged, (camera,), (camera,))
    camera2 = QEntity()
    self.assertEmits(other.cameraChanged, (camera2,), (camera2,))

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::surfaceChanged(QObject *surface)
    surface = QObject()
    self.assertEmits(one.surfaceChanged, (surface,), (surface,))
    surface2 = QObject()
    self.assertEmits(other.surfaceChanged, (surface2,), (surface2,))

  def test_external_render_target_size_changed(self) -> None:
    """What 'externalRenderTargetSizeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::externalRenderTargetSizeChanged(
    #      const QSize &size)
    self.assertEmits(
        one.externalRenderTargetSizeChanged,
        (QSize(30, 20),),
        (QSize(30, 20),))
    self.assertEmits(
        other.externalRenderTargetSizeChanged,
        (QSize(7, 45),),
        (QSize(7, 45),))

  def test_frustum_culling_enabled_changed(self) -> None:
    """What 'frustumCullingEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::frustumCullingEnabledChanged(bool
    #      enabled)
    self.assertEmits(one.frustumCullingEnabledChanged, (True,), (True,))
    self.assertEmits(other.frustumCullingEnabledChanged, (False,), (False,))

  def test_gamma_changed(self) -> None:
    """What 'gammaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::gammaChanged(float gamma)
    self.assertEmits(one.gammaChanged, (1.5,), (1.5,))
    self.assertEmits(other.gammaChanged, (0.25,), (0.25,))

  def test_show_debug_overlay_changed(self) -> None:
    """What 'showDebugOverlayChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QForwardRenderer::showDebugOverlayChanged(bool
    #      showDebugOverlay)
    self.assertEmits(one.showDebugOverlayChanged, (True,), (True,))
    self.assertEmits(other.showDebugOverlayChanged, (False,), (False,))
