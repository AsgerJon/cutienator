"""
TestQQuick3DGeometry asks each function of QQuick3DGeometry what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QVector3D
from cutienator.QtQuick3D import QQuick3DGeometry, QQuick3DObject

from tests.charon_test import CharonTest


class TestQQuick3DGeometry(CharonTest):
  """The functions of QQuick3DGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuick3DGeometry()
    self.other = QQuick3DGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuick3DGeometry::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuick3DGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQuick3DGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuick3DGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuick3DGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuick3DGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_vertex_data(self) -> None:
    """What 'vertexData' answers."""
    one, other = self.one, self.other
    #  QByteArray QQuick3DGeometry::vertexData() const
    self.assertAnswer(one.vertexData(), QByteArray(b''))
    self.assertAnswer(other.vertexData(), QByteArray(b''))

  def test_index_data(self) -> None:
    """What 'indexData' answers."""
    one, other = self.one, self.other
    #  QByteArray QQuick3DGeometry::indexData() const
    self.assertAnswer(one.indexData(), QByteArray(b''))
    self.assertAnswer(other.indexData(), QByteArray(b''))

  def test_attribute_count(self) -> None:
    """What 'attributeCount' answers."""
    one, other = self.one, self.other
    #  int QQuick3DGeometry::attributeCount() const
    self.assertAnswer(one.attributeCount(), 0)
    self.assertAnswer(other.attributeCount(), 0)

  def test_primitive_type(self) -> None:
    """What 'primitiveType' answers."""
    one, other = self.one, self.other
    #  PrimitiveType QQuick3DGeometry::primitiveType() const
    self.assertAnswer(
        one.primitiveType(), QQuick3DGeometry.PrimitiveType.Triangles)
    self.assertAnswer(
        other.primitiveType(), QQuick3DGeometry.PrimitiveType.Triangles)

  def test_bounds_min(self) -> None:
    """What 'boundsMin' answers."""
    one, other = self.one, self.other
    #  QVector3D QQuick3DGeometry::boundsMin() const
    self.assertAnswer(one.boundsMin(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.boundsMin(), QVector3D(0.0, 0.0, 0.0))

  def test_bounds_max(self) -> None:
    """What 'boundsMax' answers."""
    one, other = self.one, self.other
    #  QVector3D QQuick3DGeometry::boundsMax() const
    self.assertAnswer(one.boundsMax(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.boundsMax(), QVector3D(0.0, 0.0, 0.0))

  def test_stride(self) -> None:
    """What 'stride' answers."""
    one, other = self.one, self.other
    #  int QQuick3DGeometry::stride() const
    self.assertAnswer(one.stride(), 0)
    self.assertAnswer(other.stride(), 0)

  def test_subset_count(self) -> None:
    """What 'subsetCount' answers."""
    one, other = self.one, self.other
    #  int QQuick3DGeometry::subsetCount() const
    self.assertAnswer(one.subsetCount(), 0)
    self.assertAnswer(other.subsetCount(), 0)
    #  int QQuick3DGeometry::subsetCount(int subset) const
    self.assertAnswer(one.subsetCount(2), 0)
    self.assertAnswer(other.subsetCount(3), 0)

  def test_subset_bounds_min(self) -> None:
    """What 'subsetBoundsMin' answers."""
    one, other = self.one, self.other
    #  QVector3D QQuick3DGeometry::subsetBoundsMin(int subset) const
    self.assertAnswer(one.subsetBoundsMin(2), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.subsetBoundsMin(3), QVector3D(0.0, 0.0, 0.0))

  def test_subset_bounds_max(self) -> None:
    """What 'subsetBoundsMax' answers."""
    one, other = self.one, self.other
    #  QVector3D QQuick3DGeometry::subsetBoundsMax(int subset) const
    self.assertAnswer(one.subsetBoundsMax(2), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.subsetBoundsMax(3), QVector3D(0.0, 0.0, 0.0))

  def test_subset_offset(self) -> None:
    """What 'subsetOffset' answers."""
    one, other = self.one, self.other
    #  int QQuick3DGeometry::subsetOffset(int subset) const
    self.assertAnswer(one.subsetOffset(2), 0)
    self.assertAnswer(other.subsetOffset(3), 0)

  def test_subset_name(self) -> None:
    """What 'subsetName' answers."""
    one, other = self.one, self.other
    #  QString QQuick3DGeometry::subsetName(int subset) const
    self.assertAnswer(one.subsetName(2), '')
    self.assertAnswer(other.subsetName(3), '')

  def test_target_data(self) -> None:
    """What 'targetData' answers."""
    one, other = self.one, self.other
    #  QByteArray QQuick3DGeometry::targetData() const
    self.assertAnswer(one.targetData(), QByteArray(b''))
    self.assertAnswer(other.targetData(), QByteArray(b''))

  def test_target_attribute_count(self) -> None:
    """What 'targetAttributeCount' answers."""
    one, other = self.one, self.other
    #  int QQuick3DGeometry::targetAttributeCount() const
    self.assertAnswer(one.targetAttributeCount(), 0)
    self.assertAnswer(other.targetAttributeCount(), 0)

  def test_set_vertex_data(self) -> None:
    """What 'setVertexData' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::setVertexData(const QByteArray &data)
    one.setVertexData(QByteArray(b'Hello World'))
    self.assertAnswer(one.vertexData(), QByteArray(b'Hello World'))
    other.setVertexData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.vertexData(), QByteArray(b'abcdefgh'))
    #  void QQuick3DGeometry::setVertexData(int offset, const QByteArray
    #      &data)
    one.setVertexData(2, QByteArray(b'Hello World'))
    self.assertAnswer(one.vertexData(), QByteArray(b'HeHello Wor'))
    other.setVertexData(3, QByteArray(b'abcdefgh'))
    self.assertAnswer(other.vertexData(), QByteArray(b'abcabcde'))

  def test_set_index_data(self) -> None:
    """What 'setIndexData' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::setIndexData(const QByteArray &data)
    one.setIndexData(QByteArray(b'Hello World'))
    self.assertAnswer(one.indexData(), QByteArray(b'Hello World'))
    other.setIndexData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.indexData(), QByteArray(b'abcdefgh'))
    #  void QQuick3DGeometry::setIndexData(int offset, const QByteArray
    #      &data)
    one.setIndexData(2, QByteArray(b'Hello World'))
    self.assertAnswer(one.indexData(), QByteArray(b'HeHello Wor'))
    other.setIndexData(3, QByteArray(b'abcdefgh'))
    self.assertAnswer(other.indexData(), QByteArray(b'abcabcde'))

  def test_set_stride(self) -> None:
    """What 'setStride' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::setStride(int stride)
    one.setStride(2)
    self.assertAnswer(one.stride(), 2)
    other.setStride(3)
    self.assertAnswer(other.stride(), 3)

  def test_set_bounds(self) -> None:
    """What 'setBounds' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::setBounds(const QVector3D &min, const QVector3D
    #      &max)
    one.setBounds(QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(one.boundsMin(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.boundsMax(), QVector3D(0.25, 3.0, 1.0))
    other.setBounds(QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(other.boundsMin(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.boundsMax(), QVector3D(4.0, 0.5, -1.5))

  def test_set_primitive_type(self) -> None:
    """What 'setPrimitiveType' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::setPrimitiveType(PrimitiveType type)
    one.setPrimitiveType(QQuick3DGeometry.PrimitiveType.LineStrip)
    self.assertAnswer(
        one.primitiveType(), QQuick3DGeometry.PrimitiveType.LineStrip)
    other.setPrimitiveType(QQuick3DGeometry.PrimitiveType.Triangles)

  def test_set_target_data(self) -> None:
    """What 'setTargetData' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::setTargetData(const QByteArray &data)
    one.setTargetData(QByteArray(b'Hello World'))
    self.assertAnswer(one.targetData(), QByteArray(b'Hello World'))
    other.setTargetData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.targetData(), QByteArray(b'abcdefgh'))
    #  void QQuick3DGeometry::setTargetData(int offset, const QByteArray
    #      &data)
    one.setTargetData(2, QByteArray(b'Hello World'))
    self.assertAnswer(one.targetData(), QByteArray(b'HeHello Wor'))
    other.setTargetData(3, QByteArray(b'abcdefgh'))
    self.assertAnswer(other.targetData(), QByteArray(b'abcabcde'))

  def test_made(self) -> None:
    """What a new QQuick3DGeometry answers."""
    #  QQuick3DGeometry::QQuick3DGeometry(QQuick3DObject *parent)
    parent = QQuick3DObject()
    made = QQuick3DGeometry(parent)
    parent2 = QQuick3DObject()
    made = QQuick3DGeometry(parent2)
    made = QQuick3DGeometry()

  def test_add_subset(self) -> None:
    """What 'addSubset' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::addSubset(int offset, int count, const
    #      QVector3D &boundsMin, const QVector3D &boundsMax, const QString
    #      &name)
    one.addSubset(
        2,
        3,
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        'Hello World')
    self.assertAnswer(one.subsetCount(), 1)
    other.addSubset(
        3,
        5,
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        'abcdefgh')
    self.assertAnswer(other.subsetCount(), 1)
    one.addSubset(2, 3, QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(one.subsetCount(), 2)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::clear()
    one.clear()
    other.clear()

  def test_geometry_node_dirty(self) -> None:
    """What 'geometryNodeDirty' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::geometryNodeDirty()
    self.assertEmits(one.geometryNodeDirty, (), ())
    self.assertEmits(other.geometryNodeDirty, (), ())

  def test_geometry_changed(self) -> None:
    """What 'geometryChanged' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::geometryChanged()
    self.assertEmits(one.geometryChanged, (), ())
    self.assertEmits(other.geometryChanged, (), ())

  def test_mark_all_dirty(self) -> None:
    """What 'markAllDirty' answers."""
    one, other = self.one, self.other
    #  void QQuick3DGeometry::markAllDirty()
    one.markAllDirty()
    other.markAllDirty()

class TestQQuick3DGeometryOfQt(TestQQuick3DGeometry):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
