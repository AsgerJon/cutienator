"""
TestQSGGeometry asks each function of QSGGeometry what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGGeometry, QSGSimpleRectNode

from tests.charon_test import CharonTest


class TestQSGGeometry(CharonTest):
  """The functions of QSGGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QSGSimpleRectNode()
    otherHolder = self.otherHolder = QSGSimpleRectNode()
    self.one = oneHolder.geometry()
    self.other = otherHolder.geometry()

  def test_drawing_mode(self) -> None:
    """What 'drawingMode' answers."""
    one, other = self.one, self.other
    #  unsigned int QSGGeometry::drawingMode() const
    self.assertAnswer(one.drawingMode(), 5)
    self.assertAnswer(other.drawingMode(), 5)

  def test_vertex_count(self) -> None:
    """What 'vertexCount' answers."""
    one, other = self.one, self.other
    #  int QSGGeometry::vertexCount() const
    self.assertAnswer(one.vertexCount(), 4)
    self.assertAnswer(other.vertexCount(), 4)

  def test_index_type(self) -> None:
    """What 'indexType' answers."""
    one, other = self.one, self.other
    #  int QSGGeometry::indexType() const
    self.assertAnswer(one.indexType(), 5123)
    self.assertAnswer(other.indexType(), 5123)

  def test_index_count(self) -> None:
    """What 'indexCount' answers."""
    one, other = self.one, self.other
    #  int QSGGeometry::indexCount() const
    self.assertAnswer(one.indexCount(), 0)
    self.assertAnswer(other.indexCount(), 0)

  def test_size_of_index(self) -> None:
    """What 'sizeOfIndex' answers."""
    one, other = self.one, self.other
    #  int QSGGeometry::sizeOfIndex() const
    self.assertAnswer(one.sizeOfIndex(), 2)
    self.assertAnswer(other.sizeOfIndex(), 2)

  def test_index_data_as_ushort(self) -> None:
    """What 'indexDataAsUShort' answers."""
    one, other = self.one, self.other
    #  quint16 *QSGGeometry::indexDataAsUShort()
    one.indexDataAsUShort()
    other.indexDataAsUShort()

  def test_attribute_count(self) -> None:
    """What 'attributeCount' answers."""
    one, other = self.one, self.other
    #  int QSGGeometry::attributeCount() const
    self.assertAnswer(one.attributeCount(), 1)
    self.assertAnswer(other.attributeCount(), 1)

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  const Attribute *QSGGeometry::attributes() const
    self.assertIsNotNone(one.attributes())
    self.assertIsNotNone(other.attributes())

  def test_size_of_vertex(self) -> None:
    """What 'sizeOfVertex' answers."""
    one, other = self.one, self.other
    #  int QSGGeometry::sizeOfVertex() const
    self.assertAnswer(one.sizeOfVertex(), 8)
    self.assertAnswer(other.sizeOfVertex(), 8)

  def test_index_data_pattern(self) -> None:
    """What 'indexDataPattern' answers."""
    one, other = self.one, self.other
    #  DataPattern QSGGeometry::indexDataPattern() const
    self.assertAnswer(
        one.indexDataPattern(), QSGGeometry.DataPattern.AlwaysUploadPattern)
    self.assertAnswer(
        other.indexDataPattern(),
        QSGGeometry.DataPattern.AlwaysUploadPattern)

  def test_vertex_data_pattern(self) -> None:
    """What 'vertexDataPattern' answers."""
    one, other = self.one, self.other
    #  DataPattern QSGGeometry::vertexDataPattern() const
    self.assertAnswer(
        one.vertexDataPattern(), QSGGeometry.DataPattern.AlwaysUploadPattern)
    self.assertAnswer(
        other.vertexDataPattern(),
        QSGGeometry.DataPattern.AlwaysUploadPattern)

  def test_line_width(self) -> None:
    """What 'lineWidth' answers."""
    one, other = self.one, self.other
    #  float QSGGeometry::lineWidth() const
    self.assertAnswer(one.lineWidth(), 1.0)
    self.assertAnswer(other.lineWidth(), 1.0)

  def test_set_drawing_mode(self) -> None:
    """What 'setDrawingMode' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::setDrawingMode(unsigned int mode)
    one.setDrawingMode(2)
    self.assertAnswer(one.drawingMode(), 2)
    other.setDrawingMode(3)
    self.assertAnswer(other.drawingMode(), 3)

  def test_set_index_data_pattern(self) -> None:
    """What 'setIndexDataPattern' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::setIndexDataPattern(DataPattern p)
    one.setIndexDataPattern(QSGGeometry.DataPattern.StreamPattern)
    self.assertAnswer(
        one.indexDataPattern(), QSGGeometry.DataPattern.StreamPattern)
    other.setIndexDataPattern(QSGGeometry.DataPattern.StaticPattern)
    self.assertAnswer(
        other.indexDataPattern(), QSGGeometry.DataPattern.StaticPattern)

  def test_set_vertex_data_pattern(self) -> None:
    """What 'setVertexDataPattern' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::setVertexDataPattern(DataPattern p)
    one.setVertexDataPattern(QSGGeometry.DataPattern.StreamPattern)
    self.assertAnswer(
        one.vertexDataPattern(), QSGGeometry.DataPattern.StreamPattern)
    other.setVertexDataPattern(QSGGeometry.DataPattern.StaticPattern)
    self.assertAnswer(
        other.vertexDataPattern(), QSGGeometry.DataPattern.StaticPattern)

  def test_set_line_width(self) -> None:
    """What 'setLineWidth' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::setLineWidth(float w)
    one.setLineWidth(1.5)
    self.assertAnswer(one.lineWidth(), 1.5)
    other.setLineWidth(0.25)
    self.assertAnswer(other.lineWidth(), 0.25)

  def test_allocate(self) -> None:
    """What 'allocate' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::allocate(int vertexCount, int indexCount)
    one.allocate(2, 3)
    self.assertAnswer(one.vertexCount(), 2)
    self.assertAnswer(one.indexCount(), 3)
    other.allocate(3, 5)
    self.assertAnswer(other.vertexCount(), 3)
    self.assertAnswer(other.indexCount(), 5)
    one.allocate(2)
    self.assertAnswer(one.indexCount(), 0)

  def test_vertex_data(self) -> None:
    """What 'vertexData' answers."""
    one, other = self.one, self.other
    #  void *QSGGeometry::vertexData()
    one.vertexData()
    other.vertexData()

  def test_index_data(self) -> None:
    """What 'indexData' answers."""
    one, other = self.one, self.other
    #  void *QSGGeometry::indexData()
    one.indexData()
    other.indexData()

  def test_mark_index_data_dirty(self) -> None:
    """What 'markIndexDataDirty' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::markIndexDataDirty()
    one.markIndexDataDirty()
    other.markIndexDataDirty()

  def test_mark_vertex_data_dirty(self) -> None:
    """What 'markVertexDataDirty' answers."""
    one, other = self.one, self.other
    #  void QSGGeometry::markVertexDataDirty()
    one.markVertexDataDirty()
    other.markVertexDataDirty()
