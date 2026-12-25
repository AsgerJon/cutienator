"""
TestQConeMesh asks each function of QConeMesh what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QConeMesh
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQConeMesh(CharonTest):
  """The functions of QConeMesh."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QConeMesh()
    self.other = QConeMesh()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QConeMesh::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QConeMesh.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QConeMesh.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QConeMesh.tr('Hello World'), 'Hello World')
    self.assertAnswer(QConeMesh.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QConeMesh::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rings(self) -> None:
    """What 'rings' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QConeMesh::rings() const
    self.assertAnswer(one.rings(), 16)
    self.assertAnswer(other.rings(), 16)

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QConeMesh::slices() const
    self.assertAnswer(one.slices(), 16)
    self.assertAnswer(other.slices(), 16)

  def test_has_top_endcap(self) -> None:
    """What 'hasTopEndcap' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QConeMesh::hasTopEndcap() const
    self.assertAnswer(one.hasTopEndcap(), True)
    self.assertAnswer(other.hasTopEndcap(), True)

  def test_has_bottom_endcap(self) -> None:
    """What 'hasBottomEndcap' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QConeMesh::hasBottomEndcap() const
    self.assertAnswer(one.hasBottomEndcap(), True)
    self.assertAnswer(other.hasBottomEndcap(), True)

  def test_top_radius(self) -> None:
    """What 'topRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QConeMesh::topRadius() const
    self.assertAnswer(one.topRadius(), 0.0)
    self.assertAnswer(other.topRadius(), 0.0)

  def test_bottom_radius(self) -> None:
    """What 'bottomRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QConeMesh::bottomRadius() const
    self.assertAnswer(one.bottomRadius(), 1.0)
    self.assertAnswer(other.bottomRadius(), 1.0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QConeMesh::length() const
    self.assertAnswer(one.length(), 1.0)
    self.assertAnswer(other.length(), 1.0)

  def test_set_has_top_endcap(self) -> None:
    """What 'setHasTopEndcap' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setHasTopEndcap(bool hasTopEndcap)
    one.setHasTopEndcap(True)
    other.setHasTopEndcap(False)
    self.assertAnswer(other.hasTopEndcap(), False)

  def test_set_has_bottom_endcap(self) -> None:
    """What 'setHasBottomEndcap' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setHasBottomEndcap(bool hasBottomEndcap)
    one.setHasBottomEndcap(True)
    other.setHasBottomEndcap(False)
    self.assertAnswer(other.hasBottomEndcap(), False)

  def test_set_top_radius(self) -> None:
    """What 'setTopRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setTopRadius(float topRadius)
    one.setTopRadius(1.5)
    self.assertAnswer(one.topRadius(), 1.5)
    other.setTopRadius(0.25)
    self.assertAnswer(other.topRadius(), 0.25)

  def test_set_bottom_radius(self) -> None:
    """What 'setBottomRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setBottomRadius(float bottomRadius)
    one.setBottomRadius(1.5)
    self.assertAnswer(one.bottomRadius(), 1.5)
    other.setBottomRadius(0.25)
    self.assertAnswer(other.bottomRadius(), 0.25)

  def test_set_rings(self) -> None:
    """What 'setRings' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setRings(int rings)
    one.setRings(2)
    self.assertAnswer(one.rings(), 2)
    other.setRings(3)
    self.assertAnswer(other.rings(), 3)

  def test_set_slices(self) -> None:
    """What 'setSlices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setSlices(int slices)
    one.setSlices(2)
    self.assertAnswer(one.slices(), 2)
    other.setSlices(3)
    self.assertAnswer(other.slices(), 3)

  def test_set_length(self) -> None:
    """What 'setLength' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::setLength(float length)
    one.setLength(1.5)
    self.assertAnswer(one.length(), 1.5)
    other.setLength(0.25)
    self.assertAnswer(other.length(), 0.25)

  def test_made(self) -> None:
    """What a new QConeMesh answers."""
    #  Qt3DExtras::QConeMesh::QConeMesh(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QConeMesh(parent)
    parent2 = QNode()
    made = QConeMesh(parent2)
    made = QConeMesh()

  def test_has_top_endcap_changed(self) -> None:
    """What 'hasTopEndcapChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::hasTopEndcapChanged(bool hasTopEndcap)
    self.assertEmits(one.hasTopEndcapChanged, (True,), (True,))
    self.assertEmits(other.hasTopEndcapChanged, (False,), (False,))

  def test_has_bottom_endcap_changed(self) -> None:
    """What 'hasBottomEndcapChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::hasBottomEndcapChanged(bool
    #      hasBottomEndcap)
    self.assertEmits(one.hasBottomEndcapChanged, (True,), (True,))
    self.assertEmits(other.hasBottomEndcapChanged, (False,), (False,))

  def test_top_radius_changed(self) -> None:
    """What 'topRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::topRadiusChanged(float topRadius)
    self.assertEmits(one.topRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.topRadiusChanged, (0.25,), (0.25,))

  def test_bottom_radius_changed(self) -> None:
    """What 'bottomRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::bottomRadiusChanged(float bottomRadius)
    self.assertEmits(one.bottomRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.bottomRadiusChanged, (0.25,), (0.25,))

  def test_rings_changed(self) -> None:
    """What 'ringsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::ringsChanged(int rings)
    self.assertEmits(one.ringsChanged, (2,), (2,))
    self.assertEmits(other.ringsChanged, (3,), (3,))

  def test_slices_changed(self) -> None:
    """What 'slicesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::slicesChanged(int slices)
    self.assertEmits(one.slicesChanged, (2,), (2,))
    self.assertEmits(other.slicesChanged, (3,), (3,))

  def test_length_changed(self) -> None:
    """What 'lengthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QConeMesh::lengthChanged(float length)
    self.assertEmits(one.lengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.lengthChanged, (0.25,), (0.25,))
