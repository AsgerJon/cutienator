"""
TestQConeGeometry asks each function of QConeGeometry what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QNode
from cutienator.Qt3DExtras import QConeGeometry
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQConeGeometry(CharonTest):
  """The functions of QConeGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QConeGeometry()
    self.other = QConeGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QConeGeometry::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QConeGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QConeGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QConeGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QConeGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QConeGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_has_top_endcap(self) -> None:
    """What 'hasTopEndcap' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QConeGeometry::hasTopEndcap() const
    self.assertAnswer(one.hasTopEndcap(), True)
    self.assertAnswer(other.hasTopEndcap(), True)

  def test_has_bottom_endcap(self) -> None:
    """What 'hasBottomEndcap' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QConeGeometry::hasBottomEndcap() const
    self.assertAnswer(one.hasBottomEndcap(), True)
    self.assertAnswer(other.hasBottomEndcap(), True)

  def test_top_radius(self) -> None:
    """What 'topRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QConeGeometry::topRadius() const
    self.assertAnswer(one.topRadius(), 0.0)
    self.assertAnswer(other.topRadius(), 0.0)

  def test_bottom_radius(self) -> None:
    """What 'bottomRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QConeGeometry::bottomRadius() const
    self.assertAnswer(one.bottomRadius(), 1.0)
    self.assertAnswer(other.bottomRadius(), 1.0)

  def test_rings(self) -> None:
    """What 'rings' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QConeGeometry::rings() const
    self.assertAnswer(one.rings(), 16)
    self.assertAnswer(other.rings(), 16)

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QConeGeometry::slices() const
    self.assertAnswer(one.slices(), 16)
    self.assertAnswer(other.slices(), 16)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QConeGeometry::length() const
    self.assertAnswer(one.length(), 1.0)
    self.assertAnswer(other.length(), 1.0)

  def test_position_attribute(self) -> None:
    """What 'positionAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QConeGeometry::positionAttribute()
    #      const
    self.assertIs(type(one.positionAttribute()), QAttribute)
    self.assertIs(type(other.positionAttribute()), QAttribute)

  def test_normal_attribute(self) -> None:
    """What 'normalAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QConeGeometry::normalAttribute()
    #      const
    self.assertIs(type(one.normalAttribute()), QAttribute)
    self.assertIs(type(other.normalAttribute()), QAttribute)

  def test_tex_coord_attribute(self) -> None:
    """What 'texCoordAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QConeGeometry::texCoordAttribute()
    #      const
    self.assertIs(type(one.texCoordAttribute()), QAttribute)
    self.assertIs(type(other.texCoordAttribute()), QAttribute)

  def test_index_attribute(self) -> None:
    """What 'indexAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QConeGeometry::indexAttribute()
    #      const
    self.assertIs(type(one.indexAttribute()), QAttribute)
    self.assertIs(type(other.indexAttribute()), QAttribute)

  def test_set_has_top_endcap(self) -> None:
    """What 'setHasTopEndcap' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setHasTopEndcap(bool hasTopEndcap)
    one.setHasTopEndcap(True)
    other.setHasTopEndcap(False)
    self.assertAnswer(other.hasTopEndcap(), False)

  def test_set_has_bottom_endcap(self) -> None:
    """What 'setHasBottomEndcap' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setHasBottomEndcap(bool
    #      hasBottomEndcap)
    one.setHasBottomEndcap(True)
    other.setHasBottomEndcap(False)
    self.assertAnswer(other.hasBottomEndcap(), False)

  def test_set_top_radius(self) -> None:
    """What 'setTopRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setTopRadius(float topRadius)
    one.setTopRadius(1.5)
    self.assertAnswer(one.topRadius(), 1.5)
    other.setTopRadius(0.25)
    self.assertAnswer(other.topRadius(), 0.25)

  def test_set_bottom_radius(self) -> None:
    """What 'setBottomRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setBottomRadius(float bottomRadius)
    one.setBottomRadius(1.5)
    self.assertAnswer(one.bottomRadius(), 1.5)
    other.setBottomRadius(0.25)
    self.assertAnswer(other.bottomRadius(), 0.25)

  def test_set_rings(self) -> None:
    """What 'setRings' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setRings(int rings)
    one.setRings(2)
    self.assertAnswer(one.rings(), 2)
    other.setRings(3)
    self.assertAnswer(other.rings(), 3)

  def test_set_slices(self) -> None:
    """What 'setSlices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setSlices(int slices)
    one.setSlices(2)
    self.assertAnswer(one.slices(), 2)
    other.setSlices(3)
    self.assertAnswer(other.slices(), 3)

  def test_set_length(self) -> None:
    """What 'setLength' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::setLength(float length)
    one.setLength(1.5)
    self.assertAnswer(one.length(), 1.5)
    other.setLength(0.25)
    self.assertAnswer(other.length(), 0.25)

  def test_made(self) -> None:
    """What a new QConeGeometry answers."""
    #  Qt3DExtras::QConeGeometry::QConeGeometry(QNode *parent)
    parent = QNode()
    made = QConeGeometry(parent)
    parent2 = QNode()
    made = QConeGeometry(parent2)
    made = QConeGeometry()

  def test_update_vertices(self) -> None:
    """What 'updateVertices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::updateVertices()
    one.updateVertices()
    other.updateVertices()

  def test_update_indices(self) -> None:
    """What 'updateIndices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::updateIndices()
    one.updateIndices()
    other.updateIndices()

  def test_has_top_endcap_changed(self) -> None:
    """What 'hasTopEndcapChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::hasTopEndcapChanged(bool hasTopEndcap)
    self.assertEmits(one.hasTopEndcapChanged, (True,), (True,))
    self.assertEmits(other.hasTopEndcapChanged, (False,), (False,))

  def test_has_bottom_endcap_changed(self) -> None:
    """What 'hasBottomEndcapChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::hasBottomEndcapChanged(bool
    #      hasBottomEndcap)
    self.assertEmits(one.hasBottomEndcapChanged, (True,), (True,))
    self.assertEmits(other.hasBottomEndcapChanged, (False,), (False,))

  def test_top_radius_changed(self) -> None:
    """What 'topRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::topRadiusChanged(float topRadius)
    self.assertEmits(one.topRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.topRadiusChanged, (0.25,), (0.25,))

  def test_bottom_radius_changed(self) -> None:
    """What 'bottomRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::bottomRadiusChanged(float
    #      bottomRadius)
    self.assertEmits(one.bottomRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.bottomRadiusChanged, (0.25,), (0.25,))

  def test_rings_changed(self) -> None:
    """What 'ringsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::ringsChanged(int rings)
    self.assertEmits(one.ringsChanged, (2,), (2,))
    self.assertEmits(other.ringsChanged, (3,), (3,))

  def test_slices_changed(self) -> None:
    """What 'slicesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::slicesChanged(int slices)
    self.assertEmits(one.slicesChanged, (2,), (2,))
    self.assertEmits(other.slicesChanged, (3,), (3,))

  def test_length_changed(self) -> None:
    """What 'lengthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeGeometry::lengthChanged(float length)
    self.assertEmits(one.lengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.lengthChanged, (0.25,), (0.25,))
