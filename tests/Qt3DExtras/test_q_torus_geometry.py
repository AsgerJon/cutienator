"""
TestQTorusGeometry asks each function of QTorusGeometry what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QNode
from cutienator.Qt3DExtras import QTorusGeometry
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTorusGeometry(CharonTest):
  """The functions of QTorusGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTorusGeometry()
    self.other = QTorusGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QTorusGeometry::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTorusGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTorusGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTorusGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTorusGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QTorusGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rings(self) -> None:
    """What 'rings' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QTorusGeometry::rings() const
    self.assertAnswer(one.rings(), 16)
    self.assertAnswer(other.rings(), 16)

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QTorusGeometry::slices() const
    self.assertAnswer(one.slices(), 16)
    self.assertAnswer(other.slices(), 16)

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QTorusGeometry::radius() const
    self.assertAnswer(one.radius(), 1.0)
    self.assertAnswer(other.radius(), 1.0)

  def test_minor_radius(self) -> None:
    """What 'minorRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QTorusGeometry::minorRadius() const
    self.assertAnswer(one.minorRadius(), 1.0)
    self.assertAnswer(other.minorRadius(), 1.0)

  def test_position_attribute(self) -> None:
    """What 'positionAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::positionAttribute()
    #      const
    self.assertIs(type(one.positionAttribute()), QAttribute)
    self.assertIs(type(other.positionAttribute()), QAttribute)

  def test_normal_attribute(self) -> None:
    """What 'normalAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::normalAttribute()
    #      const
    self.assertIs(type(one.normalAttribute()), QAttribute)
    self.assertIs(type(other.normalAttribute()), QAttribute)

  def test_tex_coord_attribute(self) -> None:
    """What 'texCoordAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::texCoordAttribute()
    #      const
    self.assertIs(type(one.texCoordAttribute()), QAttribute)
    self.assertIs(type(other.texCoordAttribute()), QAttribute)

  def test_index_attribute(self) -> None:
    """What 'indexAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QTorusGeometry::indexAttribute()
    #      const
    self.assertIs(type(one.indexAttribute()), QAttribute)
    self.assertIs(type(other.indexAttribute()), QAttribute)

  def test_set_rings(self) -> None:
    """What 'setRings' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::setRings(int rings)
    one.setRings(2)
    self.assertAnswer(one.rings(), 2)
    other.setRings(3)
    self.assertAnswer(other.rings(), 3)

  def test_set_slices(self) -> None:
    """What 'setSlices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::setSlices(int slices)
    one.setSlices(2)
    self.assertAnswer(one.slices(), 2)
    other.setSlices(3)
    self.assertAnswer(other.slices(), 3)

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::setRadius(float radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)

  def test_set_minor_radius(self) -> None:
    """What 'setMinorRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::setMinorRadius(float minorRadius)
    one.setMinorRadius(1.5)
    self.assertAnswer(one.minorRadius(), 1.5)
    other.setMinorRadius(0.25)
    self.assertAnswer(other.minorRadius(), 0.25)

  def test_made(self) -> None:
    """What a new QTorusGeometry answers."""
    #  Qt3DExtras::QTorusGeometry::QTorusGeometry(QNode *parent)
    parent = QNode()
    made = QTorusGeometry(parent)
    parent2 = QNode()
    made = QTorusGeometry(parent2)
    made = QTorusGeometry()

  def test_update_vertices(self) -> None:
    """What 'updateVertices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::updateVertices()
    one.updateVertices()
    other.updateVertices()

  def test_update_indices(self) -> None:
    """What 'updateIndices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::updateIndices()
    one.updateIndices()
    other.updateIndices()

  def test_radius_changed(self) -> None:
    """What 'radiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::radiusChanged(float radius)
    self.assertEmits(one.radiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.radiusChanged, (0.25,), (0.25,))

  def test_rings_changed(self) -> None:
    """What 'ringsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::ringsChanged(int rings)
    self.assertEmits(one.ringsChanged, (2,), (2,))
    self.assertEmits(other.ringsChanged, (3,), (3,))

  def test_slices_changed(self) -> None:
    """What 'slicesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::slicesChanged(int slices)
    self.assertEmits(one.slicesChanged, (2,), (2,))
    self.assertEmits(other.slicesChanged, (3,), (3,))

  def test_minor_radius_changed(self) -> None:
    """What 'minorRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometry::minorRadiusChanged(float minorRadius)
    self.assertEmits(one.minorRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.minorRadiusChanged, (0.25,), (0.25,))
