"""
TestQRayCasterHit asks each function of QRayCasterHit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNodeId
from cutienator.Qt3DRender import QRayCasterHit
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQRayCasterHit(CharonTest):
  """The functions of QRayCasterHit."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRayCasterHit()
    self.other = QRayCasterHit()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  HitType Qt3DRender::QRayCasterHit::type() const
    self.assertAnswer(one.type(), QRayCasterHit.HitType.EntityHit)
    self.assertAnswer(other.type(), QRayCasterHit.HitType.EntityHit)

  def test_entity_id(self) -> None:
    """What 'entityId' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QNodeId Qt3DRender::QRayCasterHit::entityId() const
    given = one.entityId()
    self.assertIs(type(given), QNodeId)
    given = other.entityId()
    self.assertIs(type(given), QNodeId)

  def test_entity(self) -> None:
    """What 'entity' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DRender::QRayCasterHit::entity() const
    self.assertIsNone(one.entity())
    self.assertIsNone(other.entity())

  def test_distance(self) -> None:
    """What 'distance' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QRayCasterHit::distance() const
    self.assertAnswer(one.distance(), 0.0)
    self.assertAnswer(other.distance(), 0.0)

  def test_local_intersection(self) -> None:
    """What 'localIntersection' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QRayCasterHit::localIntersection() const
    self.assertAnswer(one.localIntersection(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.localIntersection(), QVector3D(0.0, 0.0, 0.0))

  def test_world_intersection(self) -> None:
    """What 'worldIntersection' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QRayCasterHit::worldIntersection() const
    self.assertAnswer(one.worldIntersection(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.worldIntersection(), QVector3D(0.0, 0.0, 0.0))

  def test_primitive_index(self) -> None:
    """What 'primitiveIndex' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QRayCasterHit::primitiveIndex() const
    self.assertAnswer(one.primitiveIndex(), 0)
    self.assertAnswer(other.primitiveIndex(), 0)

  def test_vertex1_index(self) -> None:
    """What 'vertex1Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QRayCasterHit::vertex1Index() const
    self.assertAnswer(one.vertex1Index(), 0)
    self.assertAnswer(other.vertex1Index(), 0)

  def test_vertex2_index(self) -> None:
    """What 'vertex2Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QRayCasterHit::vertex2Index() const
    self.assertAnswer(one.vertex2Index(), 0)
    self.assertAnswer(other.vertex2Index(), 0)

  def test_vertex3_index(self) -> None:
    """What 'vertex3Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QRayCasterHit::vertex3Index() const
    self.assertAnswer(one.vertex3Index(), 0)
    self.assertAnswer(other.vertex3Index(), 0)

  def test_made(self) -> None:
    """What a new QRayCasterHit answers."""
    #  Qt3DRender::QRayCasterHit::QRayCasterHit()
    made = QRayCasterHit()
    #  Qt3DRender::QRayCasterHit::QRayCasterHit(const QRayCasterHit &other)
    made = QRayCasterHit(QRayCasterHit())
    made = QRayCasterHit(QRayCasterHit())

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString Qt3DRender::QRayCasterHit::toString()
    self.assertAnswer(one.toString(), '{}')
    self.assertAnswer(other.toString(), '{}')
