"""
TestQGeometryRenderer asks each function of QGeometryRenderer what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QGeometry, QNode
from cutienator.Qt3DRender import QGeometryRenderer
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQGeometryRenderer(CharonTest):
  """The functions of QGeometryRenderer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeometryRenderer()
    self.other = QGeometryRenderer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QGeometryRenderer::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QGeometryRenderer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGeometryRenderer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGeometryRenderer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGeometryRenderer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QGeometryRenderer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_instance_count(self) -> None:
    """What 'instanceCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::instanceCount() const
    self.assertAnswer(one.instanceCount(), 1)
    self.assertAnswer(other.instanceCount(), 1)

  def test_vertex_count(self) -> None:
    """What 'vertexCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::vertexCount() const
    self.assertAnswer(one.vertexCount(), 0)
    self.assertAnswer(other.vertexCount(), 0)

  def test_index_offset(self) -> None:
    """What 'indexOffset' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::indexOffset() const
    self.assertAnswer(one.indexOffset(), 0)
    self.assertAnswer(other.indexOffset(), 0)

  def test_first_instance(self) -> None:
    """What 'firstInstance' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::firstInstance() const
    self.assertAnswer(one.firstInstance(), 0)
    self.assertAnswer(other.firstInstance(), 0)

  def test_first_vertex(self) -> None:
    """What 'firstVertex' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::firstVertex() const
    self.assertAnswer(one.firstVertex(), 0)
    self.assertAnswer(other.firstVertex(), 0)

  def test_index_buffer_byte_offset(self) -> None:
    """What 'indexBufferByteOffset' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::indexBufferByteOffset() const
    self.assertAnswer(one.indexBufferByteOffset(), 0)
    self.assertAnswer(other.indexBufferByteOffset(), 0)

  def test_restart_index_value(self) -> None:
    """What 'restartIndexValue' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::restartIndexValue() const
    self.assertAnswer(one.restartIndexValue(), -1)
    self.assertAnswer(other.restartIndexValue(), -1)

  def test_vertices_per_patch(self) -> None:
    """What 'verticesPerPatch' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGeometryRenderer::verticesPerPatch() const
    self.assertAnswer(one.verticesPerPatch(), 0)
    self.assertAnswer(other.verticesPerPatch(), 0)

  def test_primitive_restart_enabled(self) -> None:
    """What 'primitiveRestartEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QGeometryRenderer::primitiveRestartEnabled() const
    self.assertAnswer(one.primitiveRestartEnabled(), False)
    self.assertAnswer(other.primitiveRestartEnabled(), False)

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QGeometry *Qt3DRender::QGeometryRenderer::geometry() const
    self.assertIsNone(one.geometry())
    self.assertIsNone(other.geometry())

  def test_primitive_type(self) -> None:
    """What 'primitiveType' answers."""
    one, other = self.one, self.other
    #  PrimitiveType Qt3DRender::QGeometryRenderer::primitiveType() const
    self.assertAnswer(
        one.primitiveType(), QGeometryRenderer.PrimitiveType.Triangles)
    self.assertAnswer(
        other.primitiveType(), QGeometryRenderer.PrimitiveType.Triangles)

  def test_sort_index(self) -> None:
    """What 'sortIndex' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QGeometryRenderer::sortIndex() const
    self.assertAnswer(one.sortIndex(), -1.0)
    self.assertAnswer(other.sortIndex(), -1.0)

  def test_set_instance_count(self) -> None:
    """What 'setInstanceCount' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setInstanceCount(int
    #      instanceCount)
    one.setInstanceCount(2)
    self.assertAnswer(one.instanceCount(), 2)
    other.setInstanceCount(3)
    self.assertAnswer(other.instanceCount(), 3)

  def test_set_vertex_count(self) -> None:
    """What 'setVertexCount' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setVertexCount(int vertexCount)
    one.setVertexCount(2)
    self.assertAnswer(one.vertexCount(), 2)
    other.setVertexCount(3)
    self.assertAnswer(other.vertexCount(), 3)

  def test_set_index_offset(self) -> None:
    """What 'setIndexOffset' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setIndexOffset(int indexOffset)
    one.setIndexOffset(2)
    self.assertAnswer(one.indexOffset(), 2)
    other.setIndexOffset(3)
    self.assertAnswer(other.indexOffset(), 3)

  def test_set_first_instance(self) -> None:
    """What 'setFirstInstance' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setFirstInstance(int
    #      firstInstance)
    one.setFirstInstance(2)
    self.assertAnswer(one.firstInstance(), 2)
    other.setFirstInstance(3)
    self.assertAnswer(other.firstInstance(), 3)

  def test_set_first_vertex(self) -> None:
    """What 'setFirstVertex' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setFirstVertex(int firstVertex)
    one.setFirstVertex(2)
    self.assertAnswer(one.firstVertex(), 2)
    other.setFirstVertex(3)
    self.assertAnswer(other.firstVertex(), 3)

  def test_set_index_buffer_byte_offset(self) -> None:
    """What 'setIndexBufferByteOffset' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setIndexBufferByteOffset(int
    #      offset)
    one.setIndexBufferByteOffset(2)
    self.assertAnswer(one.indexBufferByteOffset(), 2)
    other.setIndexBufferByteOffset(3)
    self.assertAnswer(other.indexBufferByteOffset(), 3)

  def test_set_restart_index_value(self) -> None:
    """What 'setRestartIndexValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setRestartIndexValue(int index)
    one.setRestartIndexValue(2)
    self.assertAnswer(one.restartIndexValue(), 2)
    other.setRestartIndexValue(3)
    self.assertAnswer(other.restartIndexValue(), 3)

  def test_set_vertices_per_patch(self) -> None:
    """What 'setVerticesPerPatch' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setVerticesPerPatch(int
    #      verticesPerPatch)
    one.setVerticesPerPatch(2)
    self.assertAnswer(one.verticesPerPatch(), 2)
    other.setVerticesPerPatch(3)
    self.assertAnswer(other.verticesPerPatch(), 3)

  def test_set_primitive_restart_enabled(self) -> None:
    """What 'setPrimitiveRestartEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setPrimitiveRestartEnabled(bool
    #      enabled)
    one.setPrimitiveRestartEnabled(True)
    self.assertAnswer(one.primitiveRestartEnabled(), True)
    other.setPrimitiveRestartEnabled(False)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setGeometry(Qt3DCore::QGeometry
    #      *geometry)
    geometry = QGeometry()
    one.setGeometry(geometry)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    geometry2 = QGeometry()
    other.setGeometry(geometry2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_primitive_type(self) -> None:
    """What 'setPrimitiveType' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setPrimitiveType(PrimitiveType
    #      primitiveType)
    one.setPrimitiveType(QGeometryRenderer.PrimitiveType.Lines)
    self.assertAnswer(
        one.primitiveType(), QGeometryRenderer.PrimitiveType.Lines)
    other.setPrimitiveType(QGeometryRenderer.PrimitiveType.Patches)
    self.assertAnswer(
        other.primitiveType(), QGeometryRenderer.PrimitiveType.Patches)

  def test_set_sort_index(self) -> None:
    """What 'setSortIndex' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::setSortIndex(float sortIndex)
    one.setSortIndex(1.5)
    self.assertAnswer(one.sortIndex(), 1.5)
    other.setSortIndex(0.25)
    self.assertAnswer(other.sortIndex(), 0.25)

  def test_made(self) -> None:
    """What a new QGeometryRenderer answers."""
    #  Qt3DRender::QGeometryRenderer::QGeometryRenderer(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QGeometryRenderer(parent)
    parent2 = QNode()
    made = QGeometryRenderer(parent2)
    made = QGeometryRenderer()

  def test_instance_count_changed(self) -> None:
    """What 'instanceCountChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::instanceCountChanged(int
    #      instanceCount)
    self.assertEmits(one.instanceCountChanged, (2,), (2,))
    self.assertEmits(other.instanceCountChanged, (3,), (3,))

  def test_vertex_count_changed(self) -> None:
    """What 'vertexCountChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::vertexCountChanged(int
    #      vertexCount)
    self.assertEmits(one.vertexCountChanged, (2,), (2,))
    self.assertEmits(other.vertexCountChanged, (3,), (3,))

  def test_index_offset_changed(self) -> None:
    """What 'indexOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::indexOffsetChanged(int
    #      indexOffset)
    self.assertEmits(one.indexOffsetChanged, (2,), (2,))
    self.assertEmits(other.indexOffsetChanged, (3,), (3,))

  def test_first_instance_changed(self) -> None:
    """What 'firstInstanceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::firstInstanceChanged(int
    #      firstInstance)
    self.assertEmits(one.firstInstanceChanged, (2,), (2,))
    self.assertEmits(other.firstInstanceChanged, (3,), (3,))

  def test_first_vertex_changed(self) -> None:
    """What 'firstVertexChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::firstVertexChanged(int
    #      firstVertex)
    self.assertEmits(one.firstVertexChanged, (2,), (2,))
    self.assertEmits(other.firstVertexChanged, (3,), (3,))

  def test_index_buffer_byte_offset_changed(self) -> None:
    """What 'indexBufferByteOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::indexBufferByteOffsetChanged(int
    #      offset)
    self.assertEmits(one.indexBufferByteOffsetChanged, (2,), (2,))
    self.assertEmits(other.indexBufferByteOffsetChanged, (3,), (3,))

  def test_restart_index_value_changed(self) -> None:
    """What 'restartIndexValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::restartIndexValueChanged(int
    #      restartIndexValue)
    self.assertEmits(one.restartIndexValueChanged, (2,), (2,))
    self.assertEmits(other.restartIndexValueChanged, (3,), (3,))

  def test_vertices_per_patch_changed(self) -> None:
    """What 'verticesPerPatchChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::verticesPerPatchChanged(int
    #      verticesPerPatch)
    self.assertEmits(one.verticesPerPatchChanged, (2,), (2,))
    self.assertEmits(other.verticesPerPatchChanged, (3,), (3,))

  def test_primitive_restart_enabled_changed(self) -> None:
    """What 'primitiveRestartEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QGeometryRenderer::primitiveRestartEnabledChanged(bool
    #      primitiveRestartEnabled)
    self.assertEmits(one.primitiveRestartEnabledChanged, (True,), (True,))
    self.assertEmits(
        other.primitiveRestartEnabledChanged, (False,), (False,))

  def test_geometry_changed(self) -> None:
    """What 'geometryChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QGeometryRenderer::geometryChanged(Qt3DCore::QGeometry
    #      *geometry)
    geometry = QGeometry()
    self.assertEmits(one.geometryChanged, (geometry,), (geometry,))
    geometry2 = QGeometry()
    self.assertEmits(other.geometryChanged, (geometry2,), (geometry2,))

  def test_primitive_type_changed(self) -> None:
    """What 'primitiveTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::primitiveTypeChanged(PrimitiveType
    #      primitiveType)
    self.assertEmits(
        one.primitiveTypeChanged,
        (QGeometryRenderer.PrimitiveType.Lines,),
        (QGeometryRenderer.PrimitiveType.Lines,))
    self.assertEmits(
        other.primitiveTypeChanged,
        (QGeometryRenderer.PrimitiveType.Patches,),
        (QGeometryRenderer.PrimitiveType.Patches,))

  def test_sort_index_changed(self) -> None:
    """What 'sortIndexChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGeometryRenderer::sortIndexChanged(float sortIndex)
    self.assertEmits(one.sortIndexChanged, (1.5,), (1.5,))
    self.assertEmits(other.sortIndexChanged, (0.25,), (0.25,))
