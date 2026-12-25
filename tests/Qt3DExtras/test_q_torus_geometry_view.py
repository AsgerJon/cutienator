"""
TestQTorusGeometryView asks each function of QTorusGeometryView what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QTorusGeometryView
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTorusGeometryView(CharonTest):
  """The functions of QTorusGeometryView."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTorusGeometryView()
    self.other = QTorusGeometryView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QTorusGeometryView::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QTorusGeometryView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTorusGeometryView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTorusGeometryView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTorusGeometryView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QTorusGeometryView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rings(self) -> None:
    """What 'rings' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QTorusGeometryView::rings() const
    self.assertAnswer(one.rings(), 16)
    self.assertAnswer(other.rings(), 16)

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QTorusGeometryView::slices() const
    self.assertAnswer(one.slices(), 16)
    self.assertAnswer(other.slices(), 16)

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QTorusGeometryView::radius() const
    self.assertAnswer(one.radius(), 1.0)
    self.assertAnswer(other.radius(), 1.0)

  def test_minor_radius(self) -> None:
    """What 'minorRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QTorusGeometryView::minorRadius() const
    self.assertAnswer(one.minorRadius(), 1.0)
    self.assertAnswer(other.minorRadius(), 1.0)

  def test_set_rings(self) -> None:
    """What 'setRings' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::setRings(int rings)
    one.setRings(2)
    self.assertAnswer(one.rings(), 2)
    other.setRings(3)
    self.assertAnswer(other.rings(), 3)

  def test_set_slices(self) -> None:
    """What 'setSlices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::setSlices(int slices)
    one.setSlices(2)
    self.assertAnswer(one.slices(), 2)
    other.setSlices(3)
    self.assertAnswer(other.slices(), 3)

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::setRadius(float radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)

  def test_set_minor_radius(self) -> None:
    """What 'setMinorRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::setMinorRadius(float minorRadius)
    one.setMinorRadius(1.5)
    self.assertAnswer(one.minorRadius(), 1.5)
    other.setMinorRadius(0.25)
    self.assertAnswer(other.minorRadius(), 0.25)

  def test_made(self) -> None:
    """What a new QTorusGeometryView answers."""
    #  Qt3DExtras::QTorusGeometryView::QTorusGeometryView(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QTorusGeometryView(parent)
    parent2 = QNode()
    made = QTorusGeometryView(parent2)
    made = QTorusGeometryView()

  def test_radius_changed(self) -> None:
    """What 'radiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::radiusChanged(float radius)
    self.assertEmits(one.radiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.radiusChanged, (0.25,), (0.25,))

  def test_rings_changed(self) -> None:
    """What 'ringsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::ringsChanged(int rings)
    self.assertEmits(one.ringsChanged, (2,), (2,))
    self.assertEmits(other.ringsChanged, (3,), (3,))

  def test_slices_changed(self) -> None:
    """What 'slicesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::slicesChanged(int slices)
    self.assertEmits(one.slicesChanged, (2,), (2,))
    self.assertEmits(other.slicesChanged, (3,), (3,))

  def test_minor_radius_changed(self) -> None:
    """What 'minorRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QTorusGeometryView::minorRadiusChanged(float
    #      minorRadius)
    self.assertEmits(one.minorRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.minorRadiusChanged, (0.25,), (0.25,))
