"""
TestQLevelOfDetailBoundingSphere asks each function of
QLevelOfDetailBoundingSphere what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QLevelOfDetailBoundingSphere
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQLevelOfDetailBoundingSphere(CharonTest):
  """The functions of QLevelOfDetailBoundingSphere."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLevelOfDetailBoundingSphere()
    self.other = QLevelOfDetailBoundingSphere()

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QLevelOfDetailBoundingSphere::center() const
    self.assertAnswer(one.center(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.center(), QVector3D(0.0, 0.0, 0.0))

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QLevelOfDetailBoundingSphere::radius() const
    self.assertAnswer(one.radius(), 1.0)
    self.assertAnswer(other.radius(), 1.0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QLevelOfDetailBoundingSphere::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
