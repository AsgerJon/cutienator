"""
TestQGeometry asks each function of QGeometry what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QGeometry, QNode
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQGeometry(CharonTest):
  """The functions of QGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeometry()
    self.other = QGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QGeometry::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(QGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  QList<QAttribute *> Qt3DCore::QGeometry::attributes() const
    self.assertEqual(len(one.attributes()), 0)
    self.assertEqual(len(other.attributes()), 0)

  def test_bounding_volume_position_attribute(self) -> None:
    """What 'boundingVolumePositionAttribute' answers."""
    one, other = self.one, self.other
    #  QAttribute *Qt3DCore::QGeometry::boundingVolumePositionAttribute()
    #      const
    self.assertIsNone(one.boundingVolumePositionAttribute())
    self.assertIsNone(other.boundingVolumePositionAttribute())

  def test_min_extent(self) -> None:
    """What 'minExtent' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QGeometry::minExtent() const
    self.assertAnswer(one.minExtent(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.minExtent(), QVector3D(0.0, 0.0, 0.0))

  def test_max_extent(self) -> None:
    """What 'maxExtent' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QGeometry::maxExtent() const
    self.assertAnswer(one.maxExtent(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.maxExtent(), QVector3D(0.0, 0.0, 0.0))

  def test_set_bounding_volume_position_attribute(self) -> None:
    """What 'setBoundingVolumePositionAttribute' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DCore::QGeometry::setBoundingVolumePositionAttribute(QAttribute
    #      *boundingVolumePositionAttribute)
    boundingVolumePositionAttribute = QAttribute()
    one.setBoundingVolumePositionAttribute(boundingVolumePositionAttribute)
    boundingVolumePositionAttribute2 = QAttribute()
    other.setBoundingVolumePositionAttribute(
        boundingVolumePositionAttribute2)

  def test_made(self) -> None:
    """What a new QGeometry answers."""
    #  Qt3DCore::QGeometry::QGeometry(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QGeometry(parent)
    parent2 = QNode()
    made = QGeometry(parent2)
    made = QGeometry()

  def test_add_attribute(self) -> None:
    """What 'addAttribute' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QGeometry::addAttribute(Qt3DCore::QAttribute
    #      *attribute)
    attribute = QAttribute()
    one.addAttribute(attribute)
    self.assertEqual(len(one.attributes()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    attribute2 = QAttribute()
    other.addAttribute(attribute2)
    self.assertEqual(len(other.attributes()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_attribute(self) -> None:
    """What 'removeAttribute' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QGeometry::removeAttribute(Qt3DCore::QAttribute
    #      *attribute)
    attribute = QAttribute()
    one.removeAttribute(attribute)
    attribute2 = QAttribute()
    other.removeAttribute(attribute2)

  def test_bounding_volume_position_attribute_changed(self) -> None:
    """What 'boundingVolumePositionAttributeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QGeometry::boundingVolumePositionAttributeChanged(
    #      QAttribute *boundingVolumePositionAttribute)
    boundingVolumePositionAttribute = QAttribute()
    self.assertEmits(
        one.boundingVolumePositionAttributeChanged,
        (boundingVolumePositionAttribute,),
        (boundingVolumePositionAttribute,))
    boundingVolumePositionAttribute2 = QAttribute()
    self.assertEmits(
        other.boundingVolumePositionAttributeChanged,
        (boundingVolumePositionAttribute2,),
        (boundingVolumePositionAttribute2,))

  def test_min_extent_changed(self) -> None:
    """What 'minExtentChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QGeometry::minExtentChanged(const QVector3D &minExtent)
    self.assertEmits(
        one.minExtentChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.minExtentChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_max_extent_changed(self) -> None:
    """What 'maxExtentChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QGeometry::maxExtentChanged(const QVector3D &maxExtent)
    self.assertEmits(
        one.maxExtentChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.maxExtentChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))
