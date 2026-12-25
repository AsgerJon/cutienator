"""
TestQAttribute asks each function of QAttribute what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QBuffer, QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAttribute(CharonTest):
  """The functions of QAttribute."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAttribute()
    self.other = QAttribute()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QAttribute::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAttribute.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAttribute.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAttribute.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAttribute.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_default_position_attribute_name(self) -> None:
    """What 'defaultPositionAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultPositionAttributeName()
    self.assertAnswer(
        QAttribute.defaultPositionAttributeName(), 'vertexPosition')

  def test_default_normal_attribute_name(self) -> None:
    """What 'defaultNormalAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultNormalAttributeName()
    self.assertAnswer(
        QAttribute.defaultNormalAttributeName(), 'vertexNormal')

  def test_default_color_attribute_name(self) -> None:
    """What 'defaultColorAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultColorAttributeName()
    self.assertAnswer(QAttribute.defaultColorAttributeName(), 'vertexColor')

  def test_default_texture_coordinate_attribute_name(self) -> None:
    """What 'defaultTextureCoordinateAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultTextureCoordinateAttributeName()
    self.assertAnswer(
        QAttribute.defaultTextureCoordinateAttributeName(), 'vertexTexCoord')

  def test_default_tangent_attribute_name(self) -> None:
    """What 'defaultTangentAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultTangentAttributeName()
    self.assertAnswer(
        QAttribute.defaultTangentAttributeName(), 'vertexTangent')

  def test_default_joint_indices_attribute_name(self) -> None:
    """What 'defaultJointIndicesAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultJointIndicesAttributeName()
    self.assertAnswer(
        QAttribute.defaultJointIndicesAttributeName(), 'vertexJointIndices')

  def test_default_joint_weights_attribute_name(self) -> None:
    """What 'defaultJointWeightsAttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultJointWeightsAttributeName()
    self.assertAnswer(
        QAttribute.defaultJointWeightsAttributeName(), 'vertexJointWeights')

  def test_default_texture_coordinate1_attribute_name(self) -> None:
    """What 'defaultTextureCoordinate1AttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultTextureCoordinate1AttributeName()
    self.assertAnswer(
        QAttribute.defaultTextureCoordinate1AttributeName(),
        'vertexTexCoord1')

  def test_default_texture_coordinate2_attribute_name(self) -> None:
    """What 'defaultTextureCoordinate2AttributeName' answers."""
    #  QString Qt3DCore::QAttribute::defaultTextureCoordinate2AttributeName()
    self.assertAnswer(
        QAttribute.defaultTextureCoordinate2AttributeName(),
        'vertexTexCoord2')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QAttribute::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_buffer(self) -> None:
    """What 'buffer' answers."""
    one, other = self.one, self.other
    #  QBuffer *Qt3DCore::QAttribute::buffer() const
    self.assertIsNone(one.buffer())
    self.assertIsNone(other.buffer())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DCore::QAttribute::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_vertex_base_type(self) -> None:
    """What 'vertexBaseType' answers."""
    one, other = self.one, self.other
    #  VertexBaseType Qt3DCore::QAttribute::vertexBaseType() const
    self.assertAnswer(one.vertexBaseType(), QAttribute.VertexBaseType.Float)
    self.assertAnswer(
        other.vertexBaseType(), QAttribute.VertexBaseType.Float)

  def test_vertex_size(self) -> None:
    """What 'vertexSize' answers."""
    one, other = self.one, self.other
    #  uint Qt3DCore::QAttribute::vertexSize() const
    self.assertAnswer(one.vertexSize(), 1)
    self.assertAnswer(other.vertexSize(), 1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  uint Qt3DCore::QAttribute::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_byte_stride(self) -> None:
    """What 'byteStride' answers."""
    one, other = self.one, self.other
    #  uint Qt3DCore::QAttribute::byteStride() const
    self.assertAnswer(one.byteStride(), 0)
    self.assertAnswer(other.byteStride(), 0)

  def test_byte_offset(self) -> None:
    """What 'byteOffset' answers."""
    one, other = self.one, self.other
    #  uint Qt3DCore::QAttribute::byteOffset() const
    self.assertAnswer(one.byteOffset(), 0)
    self.assertAnswer(other.byteOffset(), 0)

  def test_divisor(self) -> None:
    """What 'divisor' answers."""
    one, other = self.one, self.other
    #  uint Qt3DCore::QAttribute::divisor() const
    self.assertAnswer(one.divisor(), 0)
    self.assertAnswer(other.divisor(), 0)

  def test_attribute_type(self) -> None:
    """What 'attributeType' answers."""
    one, other = self.one, self.other
    #  AttributeType Qt3DCore::QAttribute::attributeType() const
    self.assertAnswer(
        one.attributeType(), QAttribute.AttributeType.VertexAttribute)
    self.assertAnswer(
        other.attributeType(), QAttribute.AttributeType.VertexAttribute)

  def test_set_buffer(self) -> None:
    """What 'setBuffer' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setBuffer(QBuffer *buffer)
    buffer = QBuffer()
    one.setBuffer(buffer)
    buffer2 = QBuffer()
    other.setBuffer(buffer2)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_vertex_base_type(self) -> None:
    """What 'setVertexBaseType' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setVertexBaseType(VertexBaseType type)
    one.setVertexBaseType(QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(
        one.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    other.setVertexBaseType(QAttribute.VertexBaseType.Double)
    self.assertAnswer(
        other.vertexBaseType(), QAttribute.VertexBaseType.Double)

  def test_set_vertex_size(self) -> None:
    """What 'setVertexSize' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setVertexSize(uint size)
    one.setVertexSize(2)
    self.assertAnswer(one.vertexSize(), 2)
    other.setVertexSize(3)
    self.assertAnswer(other.vertexSize(), 3)

  def test_set_count(self) -> None:
    """What 'setCount' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setCount(uint count)
    one.setCount(2)
    self.assertAnswer(one.count(), 2)
    other.setCount(3)
    self.assertAnswer(other.count(), 3)

  def test_set_byte_stride(self) -> None:
    """What 'setByteStride' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setByteStride(uint byteStride)
    one.setByteStride(2)
    self.assertAnswer(one.byteStride(), 2)
    other.setByteStride(3)
    self.assertAnswer(other.byteStride(), 3)

  def test_set_byte_offset(self) -> None:
    """What 'setByteOffset' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setByteOffset(uint byteOffset)
    one.setByteOffset(2)
    self.assertAnswer(one.byteOffset(), 2)
    other.setByteOffset(3)
    self.assertAnswer(other.byteOffset(), 3)

  def test_set_divisor(self) -> None:
    """What 'setDivisor' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setDivisor(uint divisor)
    one.setDivisor(2)
    self.assertAnswer(one.divisor(), 2)
    other.setDivisor(3)
    self.assertAnswer(other.divisor(), 3)

  def test_set_attribute_type(self) -> None:
    """What 'setAttributeType' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::setAttributeType(AttributeType
    #      attributeType)
    one.setAttributeType(QAttribute.AttributeType.IndexAttribute)
    self.assertAnswer(
        one.attributeType(), QAttribute.AttributeType.IndexAttribute)
    other.setAttributeType(QAttribute.AttributeType.DrawIndirectAttribute)
    self.assertAnswer(
        other.attributeType(),
        QAttribute.AttributeType.DrawIndirectAttribute)

  def test_made(self) -> None:
    """What a new QAttribute answers."""
    #  Qt3DCore::QAttribute::QAttribute(QNode *parent)
    parent = QNode()
    made = QAttribute(parent)
    parent2 = QNode()
    made = QAttribute(parent2)
    made = QAttribute()
    #  Qt3DCore::QAttribute::QAttribute(QBuffer *buf, VertexBaseType
    #      vertexBaseType, uint vertexSize, uint count, uint offset, uint
    #      stride, QNode *parent)
    buf5 = QBuffer()
    parent3 = QNode()
    made = QAttribute(
        buf5, QAttribute.VertexBaseType.UnsignedByte, 2, 3, 5, 7, parent3)
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.byteStride(), 7)
    self.assertAnswer(made.byteOffset(), 5)
    buf6 = QBuffer()
    parent4 = QNode()
    made = QAttribute(
        buf6, QAttribute.VertexBaseType.Double, 3, 5, 7, 2, parent4)
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.Double)
    self.assertAnswer(made.vertexSize(), 3)
    self.assertAnswer(made.count(), 5)
    self.assertAnswer(made.byteStride(), 2)
    self.assertAnswer(made.byteOffset(), 7)
    buf7 = QBuffer()
    made = QAttribute(buf7, QAttribute.VertexBaseType.UnsignedByte, 2, 3)
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    buf8 = QBuffer()
    made = QAttribute(buf8, QAttribute.VertexBaseType.UnsignedByte, 2, 3, 5)
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.byteOffset(), 5)
    buf9 = QBuffer()
    made = QAttribute(
        buf9, QAttribute.VertexBaseType.UnsignedByte, 2, 3, 5, 7)
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.byteStride(), 7)
    self.assertAnswer(made.byteOffset(), 5)
    #  Qt3DCore::QAttribute::QAttribute(QBuffer *buf, const QString &name,
    #      VertexBaseType vertexBaseType, uint vertexSize, uint count, uint
    #      offset, uint stride, QNode *parent)
    buf10 = QBuffer()
    parent5 = QNode()
    made = QAttribute(
        buf10,
        'Hello World',
        QAttribute.VertexBaseType.UnsignedByte,
        2,
        3,
        5,
        7,
        parent5)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.byteStride(), 7)
    self.assertAnswer(made.byteOffset(), 5)
    buf11 = QBuffer()
    parent6 = QNode()
    made = QAttribute(
        buf11,
        'abcdefgh',
        QAttribute.VertexBaseType.Double,
        3,
        5,
        7,
        2,
        parent6)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.Double)
    self.assertAnswer(made.vertexSize(), 3)
    self.assertAnswer(made.count(), 5)
    self.assertAnswer(made.byteStride(), 2)
    self.assertAnswer(made.byteOffset(), 7)
    buf12 = QBuffer()
    made = QAttribute(
        buf12, 'Hello World', QAttribute.VertexBaseType.UnsignedByte, 2, 3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    buf13 = QBuffer()
    made = QAttribute(
        buf13,
        'Hello World',
        QAttribute.VertexBaseType.UnsignedByte,
        2,
        3,
        5)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.byteOffset(), 5)
    buf14 = QBuffer()
    made = QAttribute(
        buf14,
        'Hello World',
        QAttribute.VertexBaseType.UnsignedByte,
        2,
        3,
        5,
        7)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(
        made.vertexBaseType(), QAttribute.VertexBaseType.UnsignedByte)
    self.assertAnswer(made.vertexSize(), 2)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.byteStride(), 7)
    self.assertAnswer(made.byteOffset(), 5)

  def test_buffer_changed(self) -> None:
    """What 'bufferChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::bufferChanged(QBuffer *buffer)
    buffer = QBuffer()
    self.assertEmits(one.bufferChanged, (buffer,), (buffer,))
    buffer2 = QBuffer()
    self.assertEmits(other.bufferChanged, (buffer2,), (buffer2,))

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_vertex_base_type_changed(self) -> None:
    """What 'vertexBaseTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::vertexBaseTypeChanged(VertexBaseType
    #      vertexBaseType)
    self.assertEmits(
        one.vertexBaseTypeChanged,
        (QAttribute.VertexBaseType.UnsignedByte,),
        (QAttribute.VertexBaseType.UnsignedByte,))
    self.assertEmits(
        other.vertexBaseTypeChanged,
        (QAttribute.VertexBaseType.Double,),
        (QAttribute.VertexBaseType.Double,))

  def test_vertex_size_changed(self) -> None:
    """What 'vertexSizeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::vertexSizeChanged(uint vertexSize)
    self.assertEmits(one.vertexSizeChanged, (2,), (2,))
    self.assertEmits(other.vertexSizeChanged, (3,), (3,))

  def test_data_type_changed(self) -> None:
    """What 'dataTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::dataTypeChanged(VertexBaseType
    #      vertexBaseType)
    self.assertEmits(
        one.dataTypeChanged,
        (QAttribute.VertexBaseType.UnsignedByte,),
        (QAttribute.VertexBaseType.UnsignedByte,))
    self.assertEmits(
        other.dataTypeChanged,
        (QAttribute.VertexBaseType.Double,),
        (QAttribute.VertexBaseType.Double,))

  def test_data_size_changed(self) -> None:
    """What 'dataSizeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::dataSizeChanged(uint vertexSize)
    self.assertEmits(one.dataSizeChanged, (2,), (2,))
    self.assertEmits(other.dataSizeChanged, (3,), (3,))

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::countChanged(uint count)
    self.assertEmits(one.countChanged, (2,), (2,))
    self.assertEmits(other.countChanged, (3,), (3,))

  def test_byte_stride_changed(self) -> None:
    """What 'byteStrideChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::byteStrideChanged(uint byteStride)
    self.assertEmits(one.byteStrideChanged, (2,), (2,))
    self.assertEmits(other.byteStrideChanged, (3,), (3,))

  def test_byte_offset_changed(self) -> None:
    """What 'byteOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::byteOffsetChanged(uint byteOffset)
    self.assertEmits(one.byteOffsetChanged, (2,), (2,))
    self.assertEmits(other.byteOffsetChanged, (3,), (3,))

  def test_divisor_changed(self) -> None:
    """What 'divisorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::divisorChanged(uint divisor)
    self.assertEmits(one.divisorChanged, (2,), (2,))
    self.assertEmits(other.divisorChanged, (3,), (3,))

  def test_attribute_type_changed(self) -> None:
    """What 'attributeTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAttribute::attributeTypeChanged(AttributeType
    #      attributeType)
    self.assertEmits(
        one.attributeTypeChanged,
        (QAttribute.AttributeType.IndexAttribute,),
        (QAttribute.AttributeType.IndexAttribute,))
    self.assertEmits(
        other.attributeTypeChanged,
        (QAttribute.AttributeType.DrawIndirectAttribute,),
        (QAttribute.AttributeType.DrawIndirectAttribute,))
