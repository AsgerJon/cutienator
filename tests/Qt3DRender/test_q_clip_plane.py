"""
TestQClipPlane asks each function of QClipPlane what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QClipPlane
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQClipPlane(CharonTest):
  """The functions of QClipPlane."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QClipPlane()
    self.other = QClipPlane()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QClipPlane::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QClipPlane.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QClipPlane.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QClipPlane.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QClipPlane.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QClipPlane::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_plane_index(self) -> None:
    """What 'planeIndex' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QClipPlane::planeIndex() const
    self.assertAnswer(one.planeIndex(), 0)
    self.assertAnswer(other.planeIndex(), 0)

  def test_normal(self) -> None:
    """What 'normal' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QClipPlane::normal() const
    self.assertAnswer(one.normal(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.normal(), QVector3D(0.0, 0.0, 0.0))

  def test_distance(self) -> None:
    """What 'distance' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QClipPlane::distance() const
    self.assertAnswer(one.distance(), 0.0)
    self.assertAnswer(other.distance(), 0.0)

  def test_set_plane_index(self) -> None:
    """What 'setPlaneIndex' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClipPlane::setPlaneIndex(int a0)
    one.setPlaneIndex(2)
    self.assertAnswer(one.planeIndex(), 2)
    other.setPlaneIndex(3)
    self.assertAnswer(other.planeIndex(), 3)

  def test_set_normal(self) -> None:
    """What 'setNormal' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClipPlane::setNormal(QVector3D a0)
    one.setNormal(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.normal(), QVector3D(1.5, -2.0, 0.5))
    other.setNormal(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.normal(), QVector3D(0.25, 3.0, 1.0))

  def test_set_distance(self) -> None:
    """What 'setDistance' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClipPlane::setDistance(float a0)
    one.setDistance(1.5)
    self.assertAnswer(one.distance(), 1.5)
    other.setDistance(0.25)
    self.assertAnswer(other.distance(), 0.25)

  def test_made(self) -> None:
    """What a new QClipPlane answers."""
    #  Qt3DRender::QClipPlane::QClipPlane(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QClipPlane(parent)
    parent2 = QNode()
    made = QClipPlane(parent2)
    made = QClipPlane()

  def test_plane_index_changed(self) -> None:
    """What 'planeIndexChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClipPlane::planeIndexChanged(int planeIndex)
    self.assertEmits(one.planeIndexChanged, (2,), (2,))
    self.assertEmits(other.planeIndexChanged, (3,), (3,))

  def test_normal_changed(self) -> None:
    """What 'normalChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClipPlane::normalChanged(QVector3D normal)
    self.assertEmits(
        one.normalChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.normalChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_distance_changed(self) -> None:
    """What 'distanceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClipPlane::distanceChanged(float distance)
    self.assertEmits(one.distanceChanged, (1.5,), (1.5,))
    self.assertEmits(other.distanceChanged, (0.25,), (0.25,))
