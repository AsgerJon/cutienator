"""
TestQAbstract3DSeries asks each function of QAbstract3DSeries what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtDataVisualization import Q3DTheme, QAbstract3DSeries
from cutienator.QtDataVisualization import QBar3DSeries
from cutienator.QtGui import QColor, QGuiApplication, QLinearGradient
from cutienator.QtGui import QQuaternion, QVector3D

from tests.charon_test import CharonTest


class TestQAbstract3DSeries(CharonTest):
  """The functions of QAbstract3DSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBar3DSeries()
    self.other = QBar3DSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstract3DSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstract3DSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstract3DSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstract3DSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstract3DSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstract3DSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  SeriesType QAbstract3DSeries::type() const
    self.assertAnswer(one.type(), QAbstract3DSeries.SeriesType.SeriesTypeBar)
    self.assertAnswer(
        other.type(), QAbstract3DSeries.SeriesType.SeriesTypeBar)

  def test_item_label_format(self) -> None:
    """What 'itemLabelFormat' answers."""
    one, other = self.one, self.other
    #  QString QAbstract3DSeries::itemLabelFormat() const
    self.assertAnswer(one.itemLabelFormat(), '@valueLabel')
    self.assertAnswer(other.itemLabelFormat(), '@valueLabel')

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DSeries::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_mesh(self) -> None:
    """What 'mesh' answers."""
    one, other = self.one, self.other
    #  Mesh QAbstract3DSeries::mesh() const
    self.assertAnswer(one.mesh(), QAbstract3DSeries.Mesh.MeshBevelBar)
    self.assertAnswer(other.mesh(), QAbstract3DSeries.Mesh.MeshBevelBar)

  def test_is_mesh_smooth(self) -> None:
    """What 'isMeshSmooth' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DSeries::isMeshSmooth() const
    self.assertAnswer(one.isMeshSmooth(), False)
    self.assertAnswer(other.isMeshSmooth(), False)

  def test_mesh_rotation(self) -> None:
    """What 'meshRotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion QAbstract3DSeries::meshRotation() const
    self.assertAnswer(one.meshRotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.meshRotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_user_defined_mesh(self) -> None:
    """What 'userDefinedMesh' answers."""
    one, other = self.one, self.other
    #  QString QAbstract3DSeries::userDefinedMesh() const
    self.assertAnswer(one.userDefinedMesh(), '')
    self.assertAnswer(other.userDefinedMesh(), '')

  def test_color_style(self) -> None:
    """What 'colorStyle' answers."""
    one, other = self.one, self.other
    #  Q3DTheme::ColorStyle QAbstract3DSeries::colorStyle() const
    self.assertAnswer(
        one.colorStyle(), Q3DTheme.ColorStyle.ColorStyleUniform)
    self.assertAnswer(
        other.colorStyle(), Q3DTheme.ColorStyle.ColorStyleUniform)

  def test_base_color(self) -> None:
    """What 'baseColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstract3DSeries::baseColor() const
    self.assertAnswer(one.baseColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.baseColor(), QColor(0, 0, 0, 255))

  def test_base_gradient(self) -> None:
    """What 'baseGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient QAbstract3DSeries::baseGradient() const
    given = one.baseGradient()
    self.assertIs(type(given), QLinearGradient)
    given = other.baseGradient()
    self.assertIs(type(given), QLinearGradient)

  def test_single_highlight_color(self) -> None:
    """What 'singleHighlightColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstract3DSeries::singleHighlightColor() const
    self.assertAnswer(one.singleHighlightColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.singleHighlightColor(), QColor(0, 0, 0, 255))

  def test_single_highlight_gradient(self) -> None:
    """What 'singleHighlightGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient QAbstract3DSeries::singleHighlightGradient() const
    given = one.singleHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    given = other.singleHighlightGradient()
    self.assertIs(type(given), QLinearGradient)

  def test_multi_highlight_color(self) -> None:
    """What 'multiHighlightColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstract3DSeries::multiHighlightColor() const
    self.assertAnswer(one.multiHighlightColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.multiHighlightColor(), QColor(0, 0, 0, 255))

  def test_multi_highlight_gradient(self) -> None:
    """What 'multiHighlightGradient' answers."""
    one, other = self.one, self.other
    #  QLinearGradient QAbstract3DSeries::multiHighlightGradient() const
    given = one.multiHighlightGradient()
    self.assertIs(type(given), QLinearGradient)
    given = other.multiHighlightGradient()
    self.assertIs(type(given), QLinearGradient)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QAbstract3DSeries::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_item_label(self) -> None:
    """What 'itemLabel' answers."""
    one, other = self.one, self.other
    #  QString QAbstract3DSeries::itemLabel() const
    self.assertAnswer(one.itemLabel(), '')
    self.assertAnswer(other.itemLabel(), '')

  def test_is_item_label_visible(self) -> None:
    """What 'isItemLabelVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DSeries::isItemLabelVisible() const
    self.assertAnswer(one.isItemLabelVisible(), True)
    self.assertAnswer(other.isItemLabelVisible(), True)

  def test_set_item_label_format(self) -> None:
    """What 'setItemLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setItemLabelFormat(const QString &format)
    one.setItemLabelFormat('Hello World')
    self.assertAnswer(one.itemLabelFormat(), 'Hello World')
    other.setItemLabelFormat('abcdefgh')
    self.assertAnswer(other.itemLabelFormat(), 'abcdefgh')

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)

  def test_set_mesh(self) -> None:
    """What 'setMesh' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setMesh(Mesh mesh)
    one.setMesh(QAbstract3DSeries.Mesh.MeshBar)
    self.assertAnswer(one.mesh(), QAbstract3DSeries.Mesh.MeshBar)
    other.setMesh(QAbstract3DSeries.Mesh.MeshPoint)

  def test_set_mesh_smooth(self) -> None:
    """What 'setMeshSmooth' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setMeshSmooth(bool enable)
    one.setMeshSmooth(True)
    self.assertAnswer(one.isMeshSmooth(), True)
    other.setMeshSmooth(False)

  def test_set_mesh_rotation(self) -> None:
    """What 'setMeshRotation' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setMeshRotation(const QQuaternion &rotation)
    one.setMeshRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.meshRotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.setMeshRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(
        other.meshRotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_set_mesh_axis_and_angle(self) -> None:
    """What 'setMeshAxisAndAngle' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setMeshAxisAndAngle(const QVector3D &axis,
    #      float angle)
    one.setMeshAxisAndAngle(QVector3D(1.5, -2.0, 0.5), 1.5)
    self.assertAnswer(
        one.meshRotation(),
        QQuaternion(0.99991435, 0.007701243, -0.010268324, 0.002567081))
    other.setMeshAxisAndAngle(QVector3D(0.25, 3.0, 1.0), 0.25)
    self.assertAnswer(
        other.meshRotation(),
        QQuaternion(0.9999976, 0.0001719389, 0.0020632667, 0.0006877556))

  def test_set_user_defined_mesh(self) -> None:
    """What 'setUserDefinedMesh' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setUserDefinedMesh(const QString &fileName)
    one.setUserDefinedMesh('Hello World')
    self.assertAnswer(one.userDefinedMesh(), 'Hello World')
    other.setUserDefinedMesh('abcdefgh')
    self.assertAnswer(other.userDefinedMesh(), 'abcdefgh')

  def test_set_color_style(self) -> None:
    """What 'setColorStyle' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setColorStyle(Q3DTheme::ColorStyle style)
    one.setColorStyle(Q3DTheme.ColorStyle.ColorStyleObjectGradient)
    self.assertAnswer(
        one.colorStyle(), Q3DTheme.ColorStyle.ColorStyleObjectGradient)
    other.setColorStyle(Q3DTheme.ColorStyle.ColorStyleRangeGradient)
    self.assertAnswer(
        other.colorStyle(), Q3DTheme.ColorStyle.ColorStyleRangeGradient)

  def test_set_base_color(self) -> None:
    """What 'setBaseColor' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setBaseColor(const QColor &color)
    one.setBaseColor(QColor(12, 34, 56))
    self.assertAnswer(one.baseColor(), QColor(12, 34, 56, 255))
    other.setBaseColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.baseColor(), QColor(200, 100, 50, 128))

  def test_set_base_gradient(self) -> None:
    """What 'setBaseGradient' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setBaseGradient(const QLinearGradient
    #      &gradient)
    one.setBaseGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setBaseGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_single_highlight_color(self) -> None:
    """What 'setSingleHighlightColor' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setSingleHighlightColor(const QColor &color)
    one.setSingleHighlightColor(QColor(12, 34, 56))
    self.assertAnswer(one.singleHighlightColor(), QColor(12, 34, 56, 255))
    other.setSingleHighlightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.singleHighlightColor(), QColor(200, 100, 50, 128))

  def test_set_single_highlight_gradient(self) -> None:
    """What 'setSingleHighlightGradient' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setSingleHighlightGradient(const
    #      QLinearGradient &gradient)
    one.setSingleHighlightGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setSingleHighlightGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_multi_highlight_color(self) -> None:
    """What 'setMultiHighlightColor' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setMultiHighlightColor(const QColor &color)
    one.setMultiHighlightColor(QColor(12, 34, 56))
    self.assertAnswer(one.multiHighlightColor(), QColor(12, 34, 56, 255))
    other.setMultiHighlightColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.multiHighlightColor(), QColor(200, 100, 50, 128))

  def test_set_multi_highlight_gradient(self) -> None:
    """What 'setMultiHighlightGradient' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setMultiHighlightGradient(const
    #      QLinearGradient &gradient)
    one.setMultiHighlightGradient(
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.setMultiHighlightGradient(
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_item_label_visible(self) -> None:
    """What 'setItemLabelVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::setItemLabelVisible(bool visible)
    one.setItemLabelVisible(True)
    other.setItemLabelVisible(False)
    self.assertAnswer(other.isItemLabelVisible(), False)

  def test_item_label_format_changed(self) -> None:
    """What 'itemLabelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::itemLabelFormatChanged(const QString &format)
    self.assertEmits(
        one.itemLabelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.itemLabelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_visibility_changed(self) -> None:
    """What 'visibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::visibilityChanged(bool visible)
    self.assertEmits(one.visibilityChanged, (True,), (True,))
    self.assertEmits(other.visibilityChanged, (False,), (False,))

  def test_mesh_changed(self) -> None:
    """What 'meshChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::meshChanged(QAbstract3DSeries::Mesh mesh)
    self.assertEmits(
        one.meshChanged,
        (QAbstract3DSeries.Mesh.MeshBar,),
        (QAbstract3DSeries.Mesh.MeshBar,))
    self.assertEmits(
        other.meshChanged,
        (QAbstract3DSeries.Mesh.MeshPoint,),
        (QAbstract3DSeries.Mesh.MeshPoint,))

  def test_mesh_smooth_changed(self) -> None:
    """What 'meshSmoothChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::meshSmoothChanged(bool enabled)
    self.assertEmits(one.meshSmoothChanged, (True,), (True,))
    self.assertEmits(other.meshSmoothChanged, (False,), (False,))

  def test_mesh_rotation_changed(self) -> None:
    """What 'meshRotationChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::meshRotationChanged(const QQuaternion
    #      &rotation)
    self.assertEmits(
        one.meshRotationChanged,
        (QQuaternion(0.5, 0.5, -0.5, 0.5),),
        (QQuaternion(0.5, 0.5, -0.5, 0.5),))
    self.assertEmits(
        other.meshRotationChanged,
        (QQuaternion(1.0, 0.25, 2.0, -0.75),),
        (QQuaternion(1.0, 0.25, 2.0, -0.75),))

  def test_user_defined_mesh_changed(self) -> None:
    """What 'userDefinedMeshChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::userDefinedMeshChanged(const QString
    #      &fileName)
    self.assertEmits(
        one.userDefinedMeshChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.userDefinedMeshChanged, ('abcdefgh',), ('abcdefgh',))

  def test_color_style_changed(self) -> None:
    """What 'colorStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::colorStyleChanged(Q3DTheme::ColorStyle style)
    self.assertEmits(
        one.colorStyleChanged,
        (Q3DTheme.ColorStyle.ColorStyleObjectGradient,),
        (Q3DTheme.ColorStyle.ColorStyleObjectGradient,))
    self.assertEmits(
        other.colorStyleChanged,
        (Q3DTheme.ColorStyle.ColorStyleRangeGradient,),
        (Q3DTheme.ColorStyle.ColorStyleRangeGradient,))

  def test_base_color_changed(self) -> None:
    """What 'baseColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::baseColorChanged(const QColor &color)
    self.assertEmits(
        one.baseColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.baseColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_single_highlight_color_changed(self) -> None:
    """What 'singleHighlightColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::singleHighlightColorChanged(const QColor
    #      &color)
    self.assertEmits(
        one.singleHighlightColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.singleHighlightColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_multi_highlight_color_changed(self) -> None:
    """What 'multiHighlightColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::multiHighlightColorChanged(const QColor
    #      &color)
    self.assertEmits(
        one.multiHighlightColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.multiHighlightColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_item_label_changed(self) -> None:
    """What 'itemLabelChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::itemLabelChanged(const QString &label)
    self.assertEmits(
        one.itemLabelChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.itemLabelChanged, ('abcdefgh',), ('abcdefgh',))

  def test_item_label_visibility_changed(self) -> None:
    """What 'itemLabelVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DSeries::itemLabelVisibilityChanged(bool visible)
    self.assertEmits(one.itemLabelVisibilityChanged, (True,), (True,))
    self.assertEmits(other.itemLabelVisibilityChanged, (False,), (False,))
