"""
TestQPickingSettings asks each function of QPickingSettings what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QPickingSettings
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPickingSettings(CharonTest):
  """The functions of QPickingSettings."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPickingSettings()
    self.other = QPickingSettings()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPickingSettings::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPickingSettings.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPickingSettings.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPickingSettings.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPickingSettings.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPickingSettings::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_pick_method(self) -> None:
    """What 'pickMethod' answers."""
    one, other = self.one, self.other
    #  PickMethod Qt3DRender::QPickingSettings::pickMethod() const
    self.assertAnswer(
        one.pickMethod(), QPickingSettings.PickMethod.BoundingVolumePicking)
    self.assertAnswer(
        other.pickMethod(),
        QPickingSettings.PickMethod.BoundingVolumePicking)

  def test_pick_result_mode(self) -> None:
    """What 'pickResultMode' answers."""
    one, other = self.one, self.other
    #  PickResultMode Qt3DRender::QPickingSettings::pickResultMode() const
    self.assertAnswer(
        one.pickResultMode(), QPickingSettings.PickResultMode.NearestPick)
    self.assertAnswer(
        other.pickResultMode(), QPickingSettings.PickResultMode.NearestPick)

  def test_face_orientation_picking_mode(self) -> None:
    """What 'faceOrientationPickingMode' answers."""
    one, other = self.one, self.other
    #  FaceOrientationPickingMode
    #      Qt3DRender::QPickingSettings::faceOrientationPickingMode() const
    self.assertAnswer(
        one.faceOrientationPickingMode(),
        QPickingSettings.FaceOrientationPickingMode.FrontFace)
    self.assertAnswer(
        other.faceOrientationPickingMode(),
        QPickingSettings.FaceOrientationPickingMode.FrontFace)

  def test_world_space_tolerance(self) -> None:
    """What 'worldSpaceTolerance' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPickingSettings::worldSpaceTolerance() const
    self.assertAnswer(one.worldSpaceTolerance(), 0.10000000149011612)
    self.assertAnswer(other.worldSpaceTolerance(), 0.10000000149011612)

  def test_set_pick_method(self) -> None:
    """What 'setPickMethod' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickingSettings::setPickMethod(PickMethod
    #      pickMethod)
    one.setPickMethod(QPickingSettings.PickMethod.TrianglePicking)
    self.assertAnswer(
        one.pickMethod(), QPickingSettings.PickMethod.TrianglePicking)
    other.setPickMethod(QPickingSettings.PickMethod.PrimitivePicking)
    self.assertAnswer(
        other.pickMethod(), QPickingSettings.PickMethod.PrimitivePicking)

  def test_set_pick_result_mode(self) -> None:
    """What 'setPickResultMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickingSettings::setPickResultMode(PickResultMode
    #      pickResultMode)
    one.setPickResultMode(QPickingSettings.PickResultMode.AllPicks)
    self.assertAnswer(
        one.pickResultMode(), QPickingSettings.PickResultMode.AllPicks)
    other.setPickResultMode(
        QPickingSettings.PickResultMode.NearestPriorityPick)
    self.assertAnswer(
        other.pickResultMode(),
        QPickingSettings.PickResultMode.NearestPriorityPick)

  def test_set_face_orientation_picking_mode(self) -> None:
    """What 'setFaceOrientationPickingMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickingSettings::setFaceOrientationPickingMode(
    #      FaceOrientationPickingMode faceOrientationPickingMode)
    one.setFaceOrientationPickingMode(
        QPickingSettings.FaceOrientationPickingMode.FrontFace)
    other.setFaceOrientationPickingMode(
        QPickingSettings.FaceOrientationPickingMode.FrontAndBackFace)
    self.assertAnswer(
        other.faceOrientationPickingMode(),
        QPickingSettings.FaceOrientationPickingMode.FrontAndBackFace)

  def test_set_world_space_tolerance(self) -> None:
    """What 'setWorldSpaceTolerance' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickingSettings::setWorldSpaceTolerance(float
    #      worldSpaceTolerance)
    one.setWorldSpaceTolerance(1.5)
    self.assertAnswer(one.worldSpaceTolerance(), 1.5)
    other.setWorldSpaceTolerance(0.25)
    self.assertAnswer(other.worldSpaceTolerance(), 0.25)

  def test_made(self) -> None:
    """What a new QPickingSettings answers."""
    #  Qt3DRender::QPickingSettings::QPickingSettings(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QPickingSettings(parent)
    parent2 = QNode()
    made = QPickingSettings(parent2)
    made = QPickingSettings()

  def test_world_space_tolerance_changed(self) -> None:
    """What 'worldSpaceToleranceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickingSettings::worldSpaceToleranceChanged(float
    #      worldSpaceTolerance)
    self.assertEmits(one.worldSpaceToleranceChanged, (1.5,), (1.5,))
    self.assertEmits(other.worldSpaceToleranceChanged, (0.25,), (0.25,))
