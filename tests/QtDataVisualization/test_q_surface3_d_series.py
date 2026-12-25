"""
TestQSurface3DSeries asks each function of QSurface3DSeries what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject, QPoint
from cutienator.QtDataVisualization import QSurface3DSeries
from cutienator.QtDataVisualization import QSurfaceDataProxy
from cutienator.QtGui import QColor, QGuiApplication, QImage

from tests.charon_test import CharonTest


class TestQSurface3DSeries(CharonTest):
  """The functions of QSurface3DSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSurface3DSeries()
    self.other = QSurface3DSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSurface3DSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSurface3DSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSurface3DSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSurface3DSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSurface3DSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_invalid_selection_position(self) -> None:
    """What 'invalidSelectionPosition' answers."""
    #  QPoint QSurface3DSeries::invalidSelectionPosition()
    self.assertAnswer(
        QSurface3DSeries.invalidSelectionPosition(), QPoint(-1, -1))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSurface3DSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_data_proxy(self) -> None:
    """What 'dataProxy' answers."""
    one, other = self.one, self.other
    #  QSurfaceDataProxy *QSurface3DSeries::dataProxy() const
    self.assertIs(type(one.dataProxy()), QSurfaceDataProxy)
    self.assertIs(type(other.dataProxy()), QSurfaceDataProxy)

  def test_selected_point(self) -> None:
    """What 'selectedPoint' answers."""
    one, other = self.one, self.other
    #  QPoint QSurface3DSeries::selectedPoint() const
    self.assertAnswer(one.selectedPoint(), QPoint(-1, -1))
    self.assertAnswer(other.selectedPoint(), QPoint(-1, -1))

  def test_is_flat_shading_enabled(self) -> None:
    """What 'isFlatShadingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSurface3DSeries::isFlatShadingEnabled() const
    self.assertAnswer(one.isFlatShadingEnabled(), True)
    self.assertAnswer(other.isFlatShadingEnabled(), True)

  def test_draw_mode(self) -> None:
    """What 'drawMode' answers."""
    one, other = self.one, self.other
    #  QSurface3DSeries::DrawFlags QSurface3DSeries::drawMode() const
    self.assertAnswer(
        one.drawMode(), QSurface3DSeries.DrawFlags.DrawSurfaceAndWireframe)
    self.assertAnswer(
        other.drawMode(), QSurface3DSeries.DrawFlags.DrawSurfaceAndWireframe)

  def test_is_flat_shading_supported(self) -> None:
    """What 'isFlatShadingSupported' answers."""
    one, other = self.one, self.other
    #  bool QSurface3DSeries::isFlatShadingSupported() const
    self.assertAnswer(one.isFlatShadingSupported(), True)
    self.assertAnswer(other.isFlatShadingSupported(), True)

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  QImage QSurface3DSeries::texture() const
    self.assertAnswer(one.texture(), QImage())
    self.assertAnswer(other.texture(), QImage())

  def test_texture_file(self) -> None:
    """What 'textureFile' answers."""
    one, other = self.one, self.other
    #  QString QSurface3DSeries::textureFile() const
    self.assertAnswer(one.textureFile(), '')
    self.assertAnswer(other.textureFile(), '')

  def test_wireframe_color(self) -> None:
    """What 'wireframeColor' answers."""
    one, other = self.one, self.other
    #  QColor QSurface3DSeries::wireframeColor() const
    self.assertAnswer(one.wireframeColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.wireframeColor(), QColor(0, 0, 0, 255))

  def test_set_data_proxy(self) -> None:
    """What 'setDataProxy' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setDataProxy(QSurfaceDataProxy *proxy)
    proxy = QSurfaceDataProxy()
    one.setDataProxy(proxy)
    proxy2 = QSurfaceDataProxy()
    other.setDataProxy(proxy2)

  def test_set_selected_point(self) -> None:
    """What 'setSelectedPoint' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setSelectedPoint(const QPoint &position)
    one.setSelectedPoint(QPoint(3, -4))
    self.assertAnswer(one.selectedPoint(), QPoint(3, -4))
    other.setSelectedPoint(QPoint(-7, 5))
    self.assertAnswer(other.selectedPoint(), QPoint(-7, 5))

  def test_set_flat_shading_enabled(self) -> None:
    """What 'setFlatShadingEnabled' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setFlatShadingEnabled(bool enabled)
    one.setFlatShadingEnabled(True)
    other.setFlatShadingEnabled(False)
    self.assertAnswer(other.isFlatShadingEnabled(), False)

  def test_set_draw_mode(self) -> None:
    """What 'setDrawMode' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setDrawMode(DrawFlags mode)
    one.setDrawMode(QSurface3DSeries.DrawFlags.DrawWireframe)
    self.assertAnswer(
        one.drawMode(), QSurface3DSeries.DrawFlags.DrawWireframe)
    other.setDrawMode(QSurface3DSeries.DrawFlags.DrawSurfaceAndWireframe)

  def test_set_texture(self) -> None:
    """What 'setTexture' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setTexture(const QImage &texture)
    one.setTexture(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        one.texture(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setTexture(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        other.texture(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_texture_file(self) -> None:
    """What 'setTextureFile' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setTextureFile(const QString &filename)
    one.setTextureFile('Hello World')
    other.setTextureFile('abcdefgh')

  def test_set_wireframe_color(self) -> None:
    """What 'setWireframeColor' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::setWireframeColor(const QColor &color)
    one.setWireframeColor(QColor(12, 34, 56))
    self.assertAnswer(one.wireframeColor(), QColor(12, 34, 56, 255))
    other.setWireframeColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.wireframeColor(), QColor(200, 100, 50, 128))

  def test_made(self) -> None:
    """What a new QSurface3DSeries answers."""
    #  QSurface3DSeries::QSurface3DSeries(QSurfaceDataProxy *dataProxy,
    #      QObject *parent)
    dataProxy3 = QSurfaceDataProxy()
    parent = QObject()
    made = QSurface3DSeries(dataProxy3, parent)
    dataProxy4 = QSurfaceDataProxy()
    parent2 = QObject()
    made = QSurface3DSeries(dataProxy4, parent2)
    dataProxy5 = QSurfaceDataProxy()
    made = QSurface3DSeries(dataProxy5)
    #  QSurface3DSeries::QSurface3DSeries(QObject *parent)
    parent3 = QObject()
    made = QSurface3DSeries(parent3)
    parent4 = QObject()
    made = QSurface3DSeries(parent4)
    made = QSurface3DSeries()

  def test_data_proxy_changed(self) -> None:
    """What 'dataProxyChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::dataProxyChanged(QSurfaceDataProxy *proxy)
    proxy = QSurfaceDataProxy()
    self.assertEmits(one.dataProxyChanged, (proxy,), (proxy,))
    proxy2 = QSurfaceDataProxy()
    self.assertEmits(other.dataProxyChanged, (proxy2,), (proxy2,))

  def test_selected_point_changed(self) -> None:
    """What 'selectedPointChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::selectedPointChanged(const QPoint &position)
    self.assertEmits(
        one.selectedPointChanged, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.selectedPointChanged, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_flat_shading_enabled_changed(self) -> None:
    """What 'flatShadingEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::flatShadingEnabledChanged(bool enable)
    self.assertEmits(one.flatShadingEnabledChanged, (True,), (True,))
    self.assertEmits(other.flatShadingEnabledChanged, (False,), (False,))

  def test_flat_shading_supported_changed(self) -> None:
    """What 'flatShadingSupportedChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::flatShadingSupportedChanged(bool enable)
    self.assertEmits(one.flatShadingSupportedChanged, (True,), (True,))
    self.assertEmits(other.flatShadingSupportedChanged, (False,), (False,))

  def test_draw_mode_changed(self) -> None:
    """What 'drawModeChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::drawModeChanged(QSurface3DSeries::DrawFlags
    #      mode)
    self.assertEmits(
        one.drawModeChanged,
        (QSurface3DSeries.DrawFlags.DrawWireframe,),
        (QSurface3DSeries.DrawFlags.DrawWireframe,))
    self.assertEmits(
        other.drawModeChanged,
        (QSurface3DSeries.DrawFlags.DrawSurfaceAndWireframe,),
        (QSurface3DSeries.DrawFlags.DrawSurfaceAndWireframe,))

  def test_texture_changed(self) -> None:
    """What 'textureChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::textureChanged(const QImage &image)
    self.assertEmits(
        one.textureChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.textureChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

  def test_texture_file_changed(self) -> None:
    """What 'textureFileChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::textureFileChanged(const QString &filename)
    self.assertEmits(
        one.textureFileChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textureFileChanged, ('abcdefgh',), ('abcdefgh',))

  def test_wireframe_color_changed(self) -> None:
    """What 'wireframeColorChanged' answers."""
    one, other = self.one, self.other
    #  void QSurface3DSeries::wireframeColorChanged(const QColor &color)
    self.assertEmits(
        one.wireframeColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.wireframeColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))
