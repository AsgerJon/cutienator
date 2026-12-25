"""
TestQRenderSurfaceSelector asks each function of QRenderSurfaceSelector what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QRenderSurfaceSelector
from cutienator.QtCore import QObject, QSize
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderSurfaceSelector(CharonTest):
  """The functions of QRenderSurfaceSelector."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderSurfaceSelector()
    self.other = QRenderSurfaceSelector()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderSurfaceSelector::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QRenderSurfaceSelector.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QRenderSurfaceSelector.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QRenderSurfaceSelector.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderSurfaceSelector.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderSurfaceSelector::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QObject *Qt3DRender::QRenderSurfaceSelector::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_external_render_target_size(self) -> None:
    """What 'externalRenderTargetSize' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DRender::QRenderSurfaceSelector::externalRenderTargetSize()
    #      const
    self.assertAnswer(one.externalRenderTargetSize(), QSize(-1, -1))
    self.assertAnswer(other.externalRenderTargetSize(), QSize(-1, -1))

  def test_surface_pixel_ratio(self) -> None:
    """What 'surfacePixelRatio' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QRenderSurfaceSelector::surfacePixelRatio() const
    self.assertAnswer(one.surfacePixelRatio(), 1.0)
    self.assertAnswer(other.surfacePixelRatio(), 1.0)

  def test_set_surface(self) -> None:
    """What 'setSurface' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSurfaceSelector::setSurface(QObject
    #      *surfaceObject)
    surfaceObject = QObject()
    one.setSurface(surfaceObject)
    surfaceObject2 = QObject()
    other.setSurface(surfaceObject2)

  def test_set_surface_pixel_ratio(self) -> None:
    """What 'setSurfacePixelRatio' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSurfaceSelector::setSurfacePixelRatio(float
    #      ratio)
    one.setSurfacePixelRatio(1.5)
    self.assertAnswer(one.surfacePixelRatio(), 1.5)
    other.setSurfacePixelRatio(0.25)
    self.assertAnswer(other.surfacePixelRatio(), 0.25)

  def test_set_external_render_target_size(self) -> None:
    """What 'setExternalRenderTargetSize' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSurfaceSelector::setExternalRenderTargetSize(
    #      const QSize &size)
    one.setExternalRenderTargetSize(QSize(30, 20))
    self.assertAnswer(one.externalRenderTargetSize(), QSize(30, 20))
    other.setExternalRenderTargetSize(QSize(7, 45))
    self.assertAnswer(other.externalRenderTargetSize(), QSize(7, 45))

  def test_made(self) -> None:
    """What a new QRenderSurfaceSelector answers."""
    #  Qt3DRender::QRenderSurfaceSelector::QRenderSurfaceSelector(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRenderSurfaceSelector(parent)
    parent2 = QNode()
    made = QRenderSurfaceSelector(parent2)
    made = QRenderSurfaceSelector()

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSurfaceSelector::surfaceChanged(QObject
    #      *surface)
    surface = QObject()
    self.assertEmits(one.surfaceChanged, (surface,), (surface,))
    surface2 = QObject()
    self.assertEmits(other.surfaceChanged, (surface2,), (surface2,))

  def test_external_render_target_size_changed(self) -> None:
    """What 'externalRenderTargetSizeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderSurfaceSelector::externalRenderTargetSizeChang
    #      ed(const QSize &size)
    self.assertEmits(
        one.externalRenderTargetSizeChanged,
        (QSize(30, 20),),
        (QSize(30, 20),))
    self.assertEmits(
        other.externalRenderTargetSizeChanged,
        (QSize(7, 45),),
        (QSize(7, 45),))

  def test_surface_pixel_ratio_changed(self) -> None:
    """What 'surfacePixelRatioChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QRenderSurfaceSelector::surfacePixelRatioChanged(float
    #      ratio)
    self.assertEmits(one.surfacePixelRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.surfacePixelRatioChanged, (0.25,), (0.25,))
