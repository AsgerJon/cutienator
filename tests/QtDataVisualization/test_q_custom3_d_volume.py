"""
TestQCustom3DVolume asks each function of QCustom3DVolume what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, Qt
from cutienator.QtDataVisualization import QCustom3DVolume
from cutienator.QtGui import QColor, QGuiApplication, QImage, QVector3D

from tests.charon_test import CharonTest


class TestQCustom3DVolume(CharonTest):
  """The functions of QCustom3DVolume."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCustom3DVolume()
    self.other = QCustom3DVolume()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCustom3DVolume::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCustom3DVolume.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCustom3DVolume.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCustom3DVolume.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCustom3DVolume.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCustom3DVolume::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_texture_width(self) -> None:
    """What 'textureWidth' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::textureWidth() const
    self.assertAnswer(one.textureWidth(), 0)
    self.assertAnswer(other.textureWidth(), 0)

  def test_texture_height(self) -> None:
    """What 'textureHeight' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::textureHeight() const
    self.assertAnswer(one.textureHeight(), 0)
    self.assertAnswer(other.textureHeight(), 0)

  def test_texture_depth(self) -> None:
    """What 'textureDepth' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::textureDepth() const
    self.assertAnswer(one.textureDepth(), 0)
    self.assertAnswer(other.textureDepth(), 0)

  def test_texture_data_width(self) -> None:
    """What 'textureDataWidth' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::textureDataWidth() const
    self.assertAnswer(one.textureDataWidth(), 0)
    self.assertAnswer(other.textureDataWidth(), 0)

  def test_slice_index_x(self) -> None:
    """What 'sliceIndexX' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::sliceIndexX() const
    self.assertAnswer(one.sliceIndexX(), -1)
    self.assertAnswer(other.sliceIndexX(), -1)

  def test_slice_index_y(self) -> None:
    """What 'sliceIndexY' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::sliceIndexY() const
    self.assertAnswer(one.sliceIndexY(), -1)
    self.assertAnswer(other.sliceIndexY(), -1)

  def test_slice_index_z(self) -> None:
    """What 'sliceIndexZ' answers."""
    one, other = self.one, self.other
    #  int QCustom3DVolume::sliceIndexZ() const
    self.assertAnswer(one.sliceIndexZ(), -1)
    self.assertAnswer(other.sliceIndexZ(), -1)

  def test_color_table(self) -> None:
    """What 'colorTable' answers."""
    one, other = self.one, self.other
    #  QList<QRgb> QCustom3DVolume::colorTable() const
    self.assertAnswer(one.colorTable(), QList['quint32']([]))
    self.assertAnswer(other.colorTable(), QList['quint32']([]))

  def test_texture_data(self) -> None:
    """What 'textureData' answers."""
    one, other = self.one, self.other
    #  QList<uchar> *QCustom3DVolume::textureData() const
    self.assertIsNone(one.textureData())
    self.assertIsNone(other.textureData())

  def test_texture_format(self) -> None:
    """What 'textureFormat' answers."""
    one, other = self.one, self.other
    #  QImage::Format QCustom3DVolume::textureFormat() const
    self.assertAnswer(one.textureFormat(), QImage.Format.Format_ARGB32)
    self.assertAnswer(other.textureFormat(), QImage.Format.Format_ARGB32)

  def test_alpha_multiplier(self) -> None:
    """What 'alphaMultiplier' answers."""
    one, other = self.one, self.other
    #  float QCustom3DVolume::alphaMultiplier() const
    self.assertAnswer(one.alphaMultiplier(), 1.0)
    self.assertAnswer(other.alphaMultiplier(), 1.0)

  def test_preserve_opacity(self) -> None:
    """What 'preserveOpacity' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DVolume::preserveOpacity() const
    self.assertAnswer(one.preserveOpacity(), True)
    self.assertAnswer(other.preserveOpacity(), True)

  def test_use_high_def_shader(self) -> None:
    """What 'useHighDefShader' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DVolume::useHighDefShader() const
    self.assertAnswer(one.useHighDefShader(), True)
    self.assertAnswer(other.useHighDefShader(), True)

  def test_draw_slices(self) -> None:
    """What 'drawSlices' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DVolume::drawSlices() const
    self.assertAnswer(one.drawSlices(), False)
    self.assertAnswer(other.drawSlices(), False)

  def test_draw_slice_frames(self) -> None:
    """What 'drawSliceFrames' answers."""
    one, other = self.one, self.other
    #  bool QCustom3DVolume::drawSliceFrames() const
    self.assertAnswer(one.drawSliceFrames(), False)
    self.assertAnswer(other.drawSliceFrames(), False)

  def test_slice_frame_color(self) -> None:
    """What 'sliceFrameColor' answers."""
    one, other = self.one, self.other
    #  QColor QCustom3DVolume::sliceFrameColor() const
    self.assertAnswer(one.sliceFrameColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.sliceFrameColor(), QColor(0, 0, 0, 255))

  def test_slice_frame_widths(self) -> None:
    """What 'sliceFrameWidths' answers."""
    one, other = self.one, self.other
    #  QVector3D QCustom3DVolume::sliceFrameWidths() const
    self.assertAnswer(one.sliceFrameWidths(), QVector3D(0.01, 0.01, 0.01))
    self.assertAnswer(other.sliceFrameWidths(), QVector3D(0.01, 0.01, 0.01))

  def test_slice_frame_gaps(self) -> None:
    """What 'sliceFrameGaps' answers."""
    one, other = self.one, self.other
    #  QVector3D QCustom3DVolume::sliceFrameGaps() const
    self.assertAnswer(one.sliceFrameGaps(), QVector3D(0.01, 0.01, 0.01))
    self.assertAnswer(other.sliceFrameGaps(), QVector3D(0.01, 0.01, 0.01))

  def test_slice_frame_thicknesses(self) -> None:
    """What 'sliceFrameThicknesses' answers."""
    one, other = self.one, self.other
    #  QVector3D QCustom3DVolume::sliceFrameThicknesses() const
    self.assertAnswer(
        one.sliceFrameThicknesses(), QVector3D(0.01, 0.01, 0.01))
    self.assertAnswer(
        other.sliceFrameThicknesses(), QVector3D(0.01, 0.01, 0.01))

  def test_set_texture_width(self) -> None:
    """What 'setTextureWidth' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setTextureWidth(int value)
    one.setTextureWidth(2)
    self.assertAnswer(one.textureWidth(), 2)
    self.assertAnswer(one.textureDataWidth(), 8)
    other.setTextureWidth(3)
    self.assertAnswer(other.textureWidth(), 3)
    self.assertAnswer(other.textureDataWidth(), 12)

  def test_set_texture_height(self) -> None:
    """What 'setTextureHeight' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setTextureHeight(int value)
    one.setTextureHeight(2)
    self.assertAnswer(one.textureHeight(), 2)
    other.setTextureHeight(3)
    self.assertAnswer(other.textureHeight(), 3)

  def test_set_texture_depth(self) -> None:
    """What 'setTextureDepth' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setTextureDepth(int value)
    one.setTextureDepth(2)
    self.assertAnswer(one.textureDepth(), 2)
    other.setTextureDepth(3)
    self.assertAnswer(other.textureDepth(), 3)

  def test_set_texture_dimensions(self) -> None:
    """What 'setTextureDimensions' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setTextureDimensions(int width, int height, int
    #      depth)
    one.setTextureDimensions(2, 3, 5)
    self.assertAnswer(one.textureWidth(), 2)
    self.assertAnswer(one.textureHeight(), 3)
    self.assertAnswer(one.textureDepth(), 5)
    self.assertAnswer(one.textureDataWidth(), 8)
    other.setTextureDimensions(3, 5, 7)
    self.assertAnswer(other.textureWidth(), 3)
    self.assertAnswer(other.textureHeight(), 5)
    self.assertAnswer(other.textureDepth(), 7)
    self.assertAnswer(other.textureDataWidth(), 12)

  def test_set_slice_index_x(self) -> None:
    """What 'setSliceIndexX' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceIndexX(int value)
    one.setSliceIndexX(2)
    self.assertAnswer(one.sliceIndexX(), 2)
    other.setSliceIndexX(3)
    self.assertAnswer(other.sliceIndexX(), 3)

  def test_set_slice_index_y(self) -> None:
    """What 'setSliceIndexY' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceIndexY(int value)
    one.setSliceIndexY(2)
    self.assertAnswer(one.sliceIndexY(), 2)
    other.setSliceIndexY(3)
    self.assertAnswer(other.sliceIndexY(), 3)

  def test_set_slice_index_z(self) -> None:
    """What 'setSliceIndexZ' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceIndexZ(int value)
    one.setSliceIndexZ(2)
    self.assertAnswer(one.sliceIndexZ(), 2)
    other.setSliceIndexZ(3)
    self.assertAnswer(other.sliceIndexZ(), 3)

  def test_set_slice_indices(self) -> None:
    """What 'setSliceIndices' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceIndices(int x, int y, int z)
    one.setSliceIndices(2, 3, 5)
    self.assertAnswer(one.sliceIndexX(), 2)
    self.assertAnswer(one.sliceIndexY(), 3)
    self.assertAnswer(one.sliceIndexZ(), 5)
    other.setSliceIndices(3, 5, 7)
    self.assertAnswer(other.sliceIndexX(), 3)
    self.assertAnswer(other.sliceIndexY(), 5)
    self.assertAnswer(other.sliceIndexZ(), 7)

  def test_set_color_table(self) -> None:
    """What 'setColorTable' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setColorTable(const QList<QRgb> &colors)
    one.setColorTable(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.colorTable(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setColorTable(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.colorTable(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_texture_format(self) -> None:
    """What 'setTextureFormat' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setTextureFormat(QImage::Format format)
    one.setTextureFormat(QImage.Format.Format_Mono)
    other.setTextureFormat(QImage.Format.Format_CMYK8888)

  def test_set_alpha_multiplier(self) -> None:
    """What 'setAlphaMultiplier' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setAlphaMultiplier(float mult)
    one.setAlphaMultiplier(1.5)
    self.assertAnswer(one.alphaMultiplier(), 1.5)
    other.setAlphaMultiplier(0.25)
    self.assertAnswer(other.alphaMultiplier(), 0.25)

  def test_set_preserve_opacity(self) -> None:
    """What 'setPreserveOpacity' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setPreserveOpacity(bool enable)
    one.setPreserveOpacity(True)
    other.setPreserveOpacity(False)
    self.assertAnswer(other.preserveOpacity(), False)

  def test_set_use_high_def_shader(self) -> None:
    """What 'setUseHighDefShader' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setUseHighDefShader(bool enable)
    one.setUseHighDefShader(True)
    other.setUseHighDefShader(False)
    self.assertAnswer(other.useHighDefShader(), False)

  def test_set_draw_slices(self) -> None:
    """What 'setDrawSlices' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setDrawSlices(bool enable)
    one.setDrawSlices(True)
    self.assertAnswer(one.drawSlices(), True)
    other.setDrawSlices(False)

  def test_set_draw_slice_frames(self) -> None:
    """What 'setDrawSliceFrames' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setDrawSliceFrames(bool enable)
    one.setDrawSliceFrames(True)
    self.assertAnswer(one.drawSliceFrames(), True)
    other.setDrawSliceFrames(False)

  def test_set_slice_frame_color(self) -> None:
    """What 'setSliceFrameColor' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceFrameColor(const QColor &color)
    one.setSliceFrameColor(QColor(12, 34, 56))
    self.assertAnswer(one.sliceFrameColor(), QColor(12, 34, 56, 255))
    other.setSliceFrameColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.sliceFrameColor(), QColor(200, 100, 50, 128))

  def test_set_slice_frame_widths(self) -> None:
    """What 'setSliceFrameWidths' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceFrameWidths(const QVector3D &values)
    one.setSliceFrameWidths(QVector3D(1.5, -2.0, 0.5))
    other.setSliceFrameWidths(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.sliceFrameWidths(), QVector3D(0.25, 3.0, 1.0))

  def test_set_slice_frame_gaps(self) -> None:
    """What 'setSliceFrameGaps' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceFrameGaps(const QVector3D &values)
    one.setSliceFrameGaps(QVector3D(1.5, -2.0, 0.5))
    other.setSliceFrameGaps(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.sliceFrameGaps(), QVector3D(0.25, 3.0, 1.0))

  def test_set_slice_frame_thicknesses(self) -> None:
    """What 'setSliceFrameThicknesses' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::setSliceFrameThicknesses(const QVector3D
    #      &values)
    one.setSliceFrameThicknesses(QVector3D(1.5, -2.0, 0.5))
    other.setSliceFrameThicknesses(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.sliceFrameThicknesses(), QVector3D(0.25, 3.0, 1.0))

  def test_made(self) -> None:
    """What a new QCustom3DVolume answers."""
    #  QCustom3DVolume::QCustom3DVolume(QObject *parent)
    parent = QObject()
    made = QCustom3DVolume(parent)
    parent2 = QObject()
    made = QCustom3DVolume(parent2)
    made = QCustom3DVolume()

  def test_create_texture_data(self) -> None:
    """What 'createTextureData' answers."""
    one, other = self.one, self.other
    #  QList<uchar> *QCustom3DVolume::createTextureData(const QList<QImage *>
    #      &images)
    self.assertIsNotNone(
        one.createTextureData(QList[QImage]([QImage(), QImage()])))
    self.assertAnswer(one.textureDepth(), 2)
    self.assertIsNotNone(
        other.createTextureData(QList[QImage]([QImage(), QImage()])))
    self.assertAnswer(other.textureDepth(), 2)

  def test_render_slice(self) -> None:
    """What 'renderSlice' answers."""
    one, other = self.one, self.other
    #  QImage QCustom3DVolume::renderSlice(Qt::Axis axis, int index)
    self.assertAnswer(one.renderSlice(Qt.Axis.YAxis, 2), QImage())
    self.assertAnswer(other.renderSlice(Qt.Axis.ZAxis, 3), QImage())

  def test_texture_width_changed(self) -> None:
    """What 'textureWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::textureWidthChanged(int value)
    self.assertEmits(one.textureWidthChanged, (2,), (2,))
    self.assertEmits(other.textureWidthChanged, (3,), (3,))

  def test_texture_height_changed(self) -> None:
    """What 'textureHeightChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::textureHeightChanged(int value)
    self.assertEmits(one.textureHeightChanged, (2,), (2,))
    self.assertEmits(other.textureHeightChanged, (3,), (3,))

  def test_texture_depth_changed(self) -> None:
    """What 'textureDepthChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::textureDepthChanged(int value)
    self.assertEmits(one.textureDepthChanged, (2,), (2,))
    self.assertEmits(other.textureDepthChanged, (3,), (3,))

  def test_slice_index_xchanged(self) -> None:
    """What 'sliceIndexXChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceIndexXChanged(int value)
    self.assertEmits(one.sliceIndexXChanged, (2,), (2,))
    self.assertEmits(other.sliceIndexXChanged, (3,), (3,))

  def test_slice_index_ychanged(self) -> None:
    """What 'sliceIndexYChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceIndexYChanged(int value)
    self.assertEmits(one.sliceIndexYChanged, (2,), (2,))
    self.assertEmits(other.sliceIndexYChanged, (3,), (3,))

  def test_slice_index_zchanged(self) -> None:
    """What 'sliceIndexZChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceIndexZChanged(int value)
    self.assertEmits(one.sliceIndexZChanged, (2,), (2,))
    self.assertEmits(other.sliceIndexZChanged, (3,), (3,))

  def test_color_table_changed(self) -> None:
    """What 'colorTableChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::colorTableChanged()
    self.assertEmits(one.colorTableChanged, (), ())
    self.assertEmits(other.colorTableChanged, (), ())

  def test_texture_format_changed(self) -> None:
    """What 'textureFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::textureFormatChanged(QImage::Format format)
    self.assertEmits(
        one.textureFormatChanged,
        (QImage.Format.Format_Mono,),
        (QImage.Format.Format_Mono,))
    self.assertEmits(
        other.textureFormatChanged,
        (QImage.Format.Format_CMYK8888,),
        (QImage.Format.Format_CMYK8888,))

  def test_alpha_multiplier_changed(self) -> None:
    """What 'alphaMultiplierChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::alphaMultiplierChanged(float mult)
    self.assertEmits(one.alphaMultiplierChanged, (1.5,), (1.5,))
    self.assertEmits(other.alphaMultiplierChanged, (0.25,), (0.25,))

  def test_preserve_opacity_changed(self) -> None:
    """What 'preserveOpacityChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::preserveOpacityChanged(bool enabled)
    self.assertEmits(one.preserveOpacityChanged, (True,), (True,))
    self.assertEmits(other.preserveOpacityChanged, (False,), (False,))

  def test_use_high_def_shader_changed(self) -> None:
    """What 'useHighDefShaderChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::useHighDefShaderChanged(bool enabled)
    self.assertEmits(one.useHighDefShaderChanged, (True,), (True,))
    self.assertEmits(other.useHighDefShaderChanged, (False,), (False,))

  def test_draw_slices_changed(self) -> None:
    """What 'drawSlicesChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::drawSlicesChanged(bool enabled)
    self.assertEmits(one.drawSlicesChanged, (True,), (True,))
    self.assertEmits(other.drawSlicesChanged, (False,), (False,))

  def test_draw_slice_frames_changed(self) -> None:
    """What 'drawSliceFramesChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::drawSliceFramesChanged(bool enabled)
    self.assertEmits(one.drawSliceFramesChanged, (True,), (True,))
    self.assertEmits(other.drawSliceFramesChanged, (False,), (False,))

  def test_slice_frame_color_changed(self) -> None:
    """What 'sliceFrameColorChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceFrameColorChanged(const QColor &color)
    self.assertEmits(
        one.sliceFrameColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.sliceFrameColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_slice_frame_widths_changed(self) -> None:
    """What 'sliceFrameWidthsChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceFrameWidthsChanged(const QVector3D &values)
    self.assertEmits(
        one.sliceFrameWidthsChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.sliceFrameWidthsChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_slice_frame_gaps_changed(self) -> None:
    """What 'sliceFrameGapsChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceFrameGapsChanged(const QVector3D &values)
    self.assertEmits(
        one.sliceFrameGapsChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.sliceFrameGapsChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_slice_frame_thicknesses_changed(self) -> None:
    """What 'sliceFrameThicknessesChanged' answers."""
    one, other = self.one, self.other
    #  void QCustom3DVolume::sliceFrameThicknessesChanged(const QVector3D
    #      &values)
    self.assertEmits(
        one.sliceFrameThicknessesChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.sliceFrameThicknessesChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))
