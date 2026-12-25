"""
TestQSphereGeometry asks each function of QSphereGeometry what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QNode
from cutienator.Qt3DExtras import QSphereGeometry
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSphereGeometry(CharonTest):
  """The functions of QSphereGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSphereGeometry()
    self.other = QSphereGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QSphereGeometry::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSphereGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSphereGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSphereGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSphereGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QSphereGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_generate_tangents(self) -> None:
    """What 'generateTangents' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QSphereGeometry::generateTangents() const
    self.assertAnswer(one.generateTangents(), False)
    self.assertAnswer(other.generateTangents(), False)

  def test_rings(self) -> None:
    """What 'rings' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSphereGeometry::rings() const
    self.assertAnswer(one.rings(), 16)
    self.assertAnswer(other.rings(), 16)

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSphereGeometry::slices() const
    self.assertAnswer(one.slices(), 16)
    self.assertAnswer(other.slices(), 16)

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QSphereGeometry::radius() const
    self.assertAnswer(one.radius(), 1.0)
    self.assertAnswer(other.radius(), 1.0)

  def test_position_attribute(self) -> None:
    """What 'positionAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QSphereGeometry::positionAttribute()
    #      const
    self.assertIs(type(one.positionAttribute()), QAttribute)
    self.assertIs(type(other.positionAttribute()), QAttribute)

  def test_normal_attribute(self) -> None:
    """What 'normalAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QSphereGeometry::normalAttribute()
    #      const
    self.assertIs(type(one.normalAttribute()), QAttribute)
    self.assertIs(type(other.normalAttribute()), QAttribute)

  def test_tex_coord_attribute(self) -> None:
    """What 'texCoordAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QSphereGeometry::texCoordAttribute()
    #      const
    self.assertIs(type(one.texCoordAttribute()), QAttribute)
    self.assertIs(type(other.texCoordAttribute()), QAttribute)

  def test_tangent_attribute(self) -> None:
    """What 'tangentAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QSphereGeometry::tangentAttribute()
    #      const
    self.assertIs(type(one.tangentAttribute()), QAttribute)
    self.assertIs(type(other.tangentAttribute()), QAttribute)

  def test_index_attribute(self) -> None:
    """What 'indexAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QSphereGeometry::indexAttribute()
    #      const
    self.assertIs(type(one.indexAttribute()), QAttribute)
    self.assertIs(type(other.indexAttribute()), QAttribute)

  def test_set_rings(self) -> None:
    """What 'setRings' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::setRings(int rings)
    one.setRings(2)
    self.assertAnswer(one.rings(), 2)
    other.setRings(3)
    self.assertAnswer(other.rings(), 3)

  def test_set_slices(self) -> None:
    """What 'setSlices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::setSlices(int slices)
    one.setSlices(2)
    self.assertAnswer(one.slices(), 2)
    other.setSlices(3)
    self.assertAnswer(other.slices(), 3)

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::setRadius(float radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)

  def test_set_generate_tangents(self) -> None:
    """What 'setGenerateTangents' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::setGenerateTangents(bool gen)
    one.setGenerateTangents(True)
    self.assertAnswer(one.generateTangents(), True)
    self.assertEqual(len(one.attributes()), 5)
    other.setGenerateTangents(False)

  def test_made(self) -> None:
    """What a new QSphereGeometry answers."""
    #  Qt3DExtras::QSphereGeometry::QSphereGeometry(QNode *parent)
    parent = QNode()
    made = QSphereGeometry(parent)
    parent2 = QNode()
    made = QSphereGeometry(parent2)
    made = QSphereGeometry()

  def test_update_vertices(self) -> None:
    """What 'updateVertices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::updateVertices()
    one.updateVertices()
    other.updateVertices()

  def test_update_indices(self) -> None:
    """What 'updateIndices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::updateIndices()
    one.updateIndices()
    other.updateIndices()

  def test_radius_changed(self) -> None:
    """What 'radiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::radiusChanged(float radius)
    self.assertEmits(one.radiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.radiusChanged, (0.25,), (0.25,))

  def test_rings_changed(self) -> None:
    """What 'ringsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::ringsChanged(int rings)
    self.assertEmits(one.ringsChanged, (2,), (2,))
    self.assertEmits(other.ringsChanged, (3,), (3,))

  def test_slices_changed(self) -> None:
    """What 'slicesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::slicesChanged(int slices)
    self.assertEmits(one.slicesChanged, (2,), (2,))
    self.assertEmits(other.slicesChanged, (3,), (3,))

  def test_generate_tangents_changed(self) -> None:
    """What 'generateTangentsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereGeometry::generateTangentsChanged(bool
    #      generateTangents)
    self.assertEmits(one.generateTangentsChanged, (True,), (True,))
    self.assertEmits(other.generateTangentsChanged, (False,), (False,))
