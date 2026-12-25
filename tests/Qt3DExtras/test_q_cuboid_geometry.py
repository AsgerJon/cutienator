"""
TestQCuboidGeometry asks each function of QCuboidGeometry what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QNode
from cutienator.Qt3DExtras import QCuboidGeometry
from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCuboidGeometry(CharonTest):
  """The functions of QCuboidGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCuboidGeometry()
    self.other = QCuboidGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QCuboidGeometry::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QCuboidGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCuboidGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCuboidGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCuboidGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QCuboidGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x_extent(self) -> None:
    """What 'xExtent' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QCuboidGeometry::xExtent() const
    self.assertAnswer(one.xExtent(), 1.0)
    self.assertAnswer(other.xExtent(), 1.0)

  def test_y_extent(self) -> None:
    """What 'yExtent' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QCuboidGeometry::yExtent() const
    self.assertAnswer(one.yExtent(), 1.0)
    self.assertAnswer(other.yExtent(), 1.0)

  def test_z_extent(self) -> None:
    """What 'zExtent' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QCuboidGeometry::zExtent() const
    self.assertAnswer(one.zExtent(), 1.0)
    self.assertAnswer(other.zExtent(), 1.0)

  def test_yz_mesh_resolution(self) -> None:
    """What 'yzMeshResolution' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DExtras::QCuboidGeometry::yzMeshResolution() const
    self.assertAnswer(one.yzMeshResolution(), QSize(2, 2))
    self.assertAnswer(other.yzMeshResolution(), QSize(2, 2))

  def test_xy_mesh_resolution(self) -> None:
    """What 'xyMeshResolution' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DExtras::QCuboidGeometry::xyMeshResolution() const
    self.assertAnswer(one.xyMeshResolution(), QSize(2, 2))
    self.assertAnswer(other.xyMeshResolution(), QSize(2, 2))

  def test_xz_mesh_resolution(self) -> None:
    """What 'xzMeshResolution' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DExtras::QCuboidGeometry::xzMeshResolution() const
    self.assertAnswer(one.xzMeshResolution(), QSize(2, 2))
    self.assertAnswer(other.xzMeshResolution(), QSize(2, 2))

  def test_position_attribute(self) -> None:
    """What 'positionAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QCuboidGeometry::positionAttribute()
    #      const
    self.assertIs(type(one.positionAttribute()), QAttribute)
    self.assertIs(type(other.positionAttribute()), QAttribute)

  def test_normal_attribute(self) -> None:
    """What 'normalAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QCuboidGeometry::normalAttribute()
    #      const
    self.assertIs(type(one.normalAttribute()), QAttribute)
    self.assertIs(type(other.normalAttribute()), QAttribute)

  def test_tex_coord_attribute(self) -> None:
    """What 'texCoordAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QCuboidGeometry::texCoordAttribute()
    #      const
    self.assertIs(type(one.texCoordAttribute()), QAttribute)
    self.assertIs(type(other.texCoordAttribute()), QAttribute)

  def test_tangent_attribute(self) -> None:
    """What 'tangentAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QCuboidGeometry::tangentAttribute()
    #      const
    self.assertIs(type(one.tangentAttribute()), QAttribute)
    self.assertIs(type(other.tangentAttribute()), QAttribute)

  def test_index_attribute(self) -> None:
    """What 'indexAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QCuboidGeometry::indexAttribute()
    #      const
    self.assertIs(type(one.indexAttribute()), QAttribute)
    self.assertIs(type(other.indexAttribute()), QAttribute)

  def test_set_xextent(self) -> None:
    """What 'setXExtent' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::setXExtent(float xExtent)
    one.setXExtent(1.5)
    self.assertAnswer(one.xExtent(), 1.5)
    other.setXExtent(0.25)
    self.assertAnswer(other.xExtent(), 0.25)

  def test_set_yextent(self) -> None:
    """What 'setYExtent' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::setYExtent(float yExtent)
    one.setYExtent(1.5)
    self.assertAnswer(one.yExtent(), 1.5)
    other.setYExtent(0.25)
    self.assertAnswer(other.yExtent(), 0.25)

  def test_set_zextent(self) -> None:
    """What 'setZExtent' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::setZExtent(float zExtent)
    one.setZExtent(1.5)
    self.assertAnswer(one.zExtent(), 1.5)
    other.setZExtent(0.25)
    self.assertAnswer(other.zExtent(), 0.25)

  def test_set_yzmesh_resolution(self) -> None:
    """What 'setYZMeshResolution' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::setYZMeshResolution(const QSize
    #      &resolution)
    one.setYZMeshResolution(QSize(30, 20))
    self.assertAnswer(one.yzMeshResolution(), QSize(30, 20))
    other.setYZMeshResolution(QSize(7, 45))
    self.assertAnswer(other.yzMeshResolution(), QSize(7, 45))

  def test_set_xzmesh_resolution(self) -> None:
    """What 'setXZMeshResolution' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::setXZMeshResolution(const QSize
    #      &resolution)
    one.setXZMeshResolution(QSize(30, 20))
    self.assertAnswer(one.xzMeshResolution(), QSize(30, 20))
    other.setXZMeshResolution(QSize(7, 45))
    self.assertAnswer(other.xzMeshResolution(), QSize(7, 45))

  def test_set_xymesh_resolution(self) -> None:
    """What 'setXYMeshResolution' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::setXYMeshResolution(const QSize
    #      &resolution)
    one.setXYMeshResolution(QSize(30, 20))
    self.assertAnswer(one.xyMeshResolution(), QSize(30, 20))
    other.setXYMeshResolution(QSize(7, 45))
    self.assertAnswer(other.xyMeshResolution(), QSize(7, 45))

  def test_made(self) -> None:
    """What a new QCuboidGeometry answers."""
    #  Qt3DExtras::QCuboidGeometry::QCuboidGeometry(QNode *parent)
    parent = QNode()
    made = QCuboidGeometry(parent)
    parent2 = QNode()
    made = QCuboidGeometry(parent2)
    made = QCuboidGeometry()

  def test_update_indices(self) -> None:
    """What 'updateIndices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::updateIndices()
    one.updateIndices()
    other.updateIndices()

  def test_update_vertices(self) -> None:
    """What 'updateVertices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::updateVertices()
    one.updateVertices()
    other.updateVertices()

  def test_x_extent_changed(self) -> None:
    """What 'xExtentChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::xExtentChanged(float xExtent)
    self.assertEmits(one.xExtentChanged, (1.5,), (1.5,))
    self.assertEmits(other.xExtentChanged, (0.25,), (0.25,))

  def test_y_extent_changed(self) -> None:
    """What 'yExtentChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::yExtentChanged(float yExtent)
    self.assertEmits(one.yExtentChanged, (1.5,), (1.5,))
    self.assertEmits(other.yExtentChanged, (0.25,), (0.25,))

  def test_z_extent_changed(self) -> None:
    """What 'zExtentChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::zExtentChanged(float zExtent)
    self.assertEmits(one.zExtentChanged, (1.5,), (1.5,))
    self.assertEmits(other.zExtentChanged, (0.25,), (0.25,))

  def test_yz_mesh_resolution_changed(self) -> None:
    """What 'yzMeshResolutionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::yzMeshResolutionChanged(const QSize
    #      &yzMeshResolution)
    self.assertEmits(
        one.yzMeshResolutionChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(
        other.yzMeshResolutionChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_xz_mesh_resolution_changed(self) -> None:
    """What 'xzMeshResolutionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::xzMeshResolutionChanged(const QSize
    #      &xzMeshResolution)
    self.assertEmits(
        one.xzMeshResolutionChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(
        other.xzMeshResolutionChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_xy_mesh_resolution_changed(self) -> None:
    """What 'xyMeshResolutionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QCuboidGeometry::xyMeshResolutionChanged(const QSize
    #      &xyMeshResolution)
    self.assertEmits(
        one.xyMeshResolutionChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(
        other.xyMeshResolutionChanged, (QSize(7, 45),), (QSize(7, 45),))
