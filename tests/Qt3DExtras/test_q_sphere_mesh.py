"""
TestQSphereMesh asks each function of QSphereMesh what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QSphereMesh
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSphereMesh(CharonTest):
  """The functions of QSphereMesh."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSphereMesh()
    self.other = QSphereMesh()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QSphereMesh::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QSphereMesh.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSphereMesh.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSphereMesh.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSphereMesh.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QSphereMesh::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rings(self) -> None:
    """What 'rings' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSphereMesh::rings() const
    self.assertAnswer(one.rings(), 16)
    self.assertAnswer(other.rings(), 16)

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSphereMesh::slices() const
    self.assertAnswer(one.slices(), 16)
    self.assertAnswer(other.slices(), 16)

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QSphereMesh::radius() const
    self.assertAnswer(one.radius(), 1.0)
    self.assertAnswer(other.radius(), 1.0)

  def test_generate_tangents(self) -> None:
    """What 'generateTangents' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QSphereMesh::generateTangents() const
    self.assertAnswer(one.generateTangents(), False)
    self.assertAnswer(other.generateTangents(), False)

  def test_set_rings(self) -> None:
    """What 'setRings' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::setRings(int rings)
    one.setRings(2)
    self.assertAnswer(one.rings(), 2)
    other.setRings(3)
    self.assertAnswer(other.rings(), 3)

  def test_set_slices(self) -> None:
    """What 'setSlices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::setSlices(int slices)
    one.setSlices(2)
    self.assertAnswer(one.slices(), 2)
    other.setSlices(3)
    self.assertAnswer(other.slices(), 3)

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::setRadius(float radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)

  def test_set_generate_tangents(self) -> None:
    """What 'setGenerateTangents' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::setGenerateTangents(bool gen)
    one.setGenerateTangents(True)
    self.assertAnswer(one.generateTangents(), True)
    other.setGenerateTangents(False)

  def test_made(self) -> None:
    """What a new QSphereMesh answers."""
    #  Qt3DExtras::QSphereMesh::QSphereMesh(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSphereMesh(parent)
    parent2 = QNode()
    made = QSphereMesh(parent2)
    made = QSphereMesh()

  def test_radius_changed(self) -> None:
    """What 'radiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::radiusChanged(float radius)
    self.assertEmits(one.radiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.radiusChanged, (0.25,), (0.25,))

  def test_rings_changed(self) -> None:
    """What 'ringsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::ringsChanged(int rings)
    self.assertEmits(one.ringsChanged, (2,), (2,))
    self.assertEmits(other.ringsChanged, (3,), (3,))

  def test_slices_changed(self) -> None:
    """What 'slicesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::slicesChanged(int slices)
    self.assertEmits(one.slicesChanged, (2,), (2,))
    self.assertEmits(other.slicesChanged, (3,), (3,))

  def test_generate_tangents_changed(self) -> None:
    """What 'generateTangentsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSphereMesh::generateTangentsChanged(bool
    #      generateTangents)
    self.assertEmits(one.generateTangentsChanged, (True,), (True,))
    self.assertEmits(other.generateTangentsChanged, (False,), (False,))
