"""
TestQAnimationController asks each function of QAnimationController what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationController, QAnimationGroup
from cutienator.Qt3DCore import QEntity
from cutienator.QtCore import QList, QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnimationController(CharonTest):
  """The functions of QAnimationController."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationController()
    self.other = QAnimationController()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAnimationController::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAnimationController.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAnimationController.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAnimationController.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAnimationController.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAnimationController::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_active_animation_group(self) -> None:
    """What 'activeAnimationGroup' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QAnimationController::activeAnimationGroup() const
    self.assertAnswer(one.activeAnimationGroup(), 0)
    self.assertAnswer(other.activeAnimationGroup(), 0)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAnimationController::position() const
    self.assertAnswer(one.position(), 0.0)
    self.assertAnswer(other.position(), 0.0)

  def test_position_scale(self) -> None:
    """What 'positionScale' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAnimationController::positionScale() const
    self.assertAnswer(one.positionScale(), 1.0)
    self.assertAnswer(other.positionScale(), 1.0)

  def test_position_offset(self) -> None:
    """What 'positionOffset' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAnimationController::positionOffset() const
    self.assertAnswer(one.positionOffset(), 0.0)
    self.assertAnswer(other.positionOffset(), 0.0)

  def test_entity(self) -> None:
    """What 'entity' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DAnimation::QAnimationController::entity() const
    self.assertIsNone(one.entity())
    self.assertIsNone(other.entity())

  def test_recursive(self) -> None:
    """What 'recursive' answers."""
    one, other = self.one, self.other
    #  bool Qt3DAnimation::QAnimationController::recursive() const
    self.assertAnswer(one.recursive(), True)
    self.assertAnswer(other.recursive(), True)

  def test_get_animation_index(self) -> None:
    """What 'getAnimationIndex' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QAnimationController::getAnimationIndex(const
    #      QString &name) const
    self.assertAnswer(one.getAnimationIndex('Hello World'), -1)
    self.assertAnswer(other.getAnimationIndex('abcdefgh'), -1)

  def test_set_animation_groups(self) -> None:
    """What 'setAnimationGroups' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setAnimationGroups(const
    #      QList<Qt3DAnimation::QAnimationGroup *> &animationGroups)
    one.setAnimationGroups(
        QList[QAnimationGroup]([QAnimationGroup(), QAnimationGroup()]))
    other.setAnimationGroups(
        QList[QAnimationGroup]([QAnimationGroup(), QAnimationGroup()]))

  def test_set_active_animation_group(self) -> None:
    """What 'setActiveAnimationGroup' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setActiveAnimationGroup(int
    #      index)
    one.setActiveAnimationGroup(2)
    self.assertAnswer(one.activeAnimationGroup(), 2)
    other.setActiveAnimationGroup(3)
    self.assertAnswer(other.activeAnimationGroup(), 3)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setPosition(float position)
    one.setPosition(1.5)
    self.assertAnswer(one.position(), 1.5)
    other.setPosition(0.25)
    self.assertAnswer(other.position(), 0.25)

  def test_set_position_scale(self) -> None:
    """What 'setPositionScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setPositionScale(float
    #      scale)
    one.setPositionScale(1.5)
    self.assertAnswer(one.positionScale(), 1.5)
    other.setPositionScale(0.25)
    self.assertAnswer(other.positionScale(), 0.25)

  def test_set_position_offset(self) -> None:
    """What 'setPositionOffset' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setPositionOffset(float
    #      offset)
    one.setPositionOffset(1.5)
    self.assertAnswer(one.positionOffset(), 1.5)
    other.setPositionOffset(0.25)
    self.assertAnswer(other.positionOffset(), 0.25)

  def test_set_entity(self) -> None:
    """What 'setEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setEntity(Qt3DCore::QEntity
    #      *entity)
    entity = QEntity()
    one.setEntity(entity)
    entity2 = QEntity()
    other.setEntity(entity2)

  def test_set_recursive(self) -> None:
    """What 'setRecursive' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::setRecursive(bool recursive)
    one.setRecursive(True)
    other.setRecursive(False)
    self.assertAnswer(other.recursive(), False)

  def test_made(self) -> None:
    """What a new QAnimationController answers."""
    #  Qt3DAnimation::QAnimationController::QAnimationController(QObject
    #      *parent)
    parent = QObject()
    made = QAnimationController(parent)
    parent2 = QObject()
    made = QAnimationController(parent2)
    made = QAnimationController()

  def test_animation_group_list(self) -> None:
    """What 'animationGroupList' answers."""
    one, other = self.one, self.other
    #  QList<Qt3DAnimation::QAnimationGroup *>
    #      Qt3DAnimation::QAnimationController::animationGroupList()
    self.assertEqual(len(one.animationGroupList()), 0)
    self.assertEqual(len(other.animationGroupList()), 0)

  def test_add_animation_group(self) -> None:
    """What 'addAnimationGroup' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::addAnimationGroup(
    #      Qt3DAnimation::QAnimationGroup *animationGroups)
    animationGroups = QAnimationGroup()
    one.addAnimationGroup(animationGroups)
    animationGroups2 = QAnimationGroup()
    other.addAnimationGroup(animationGroups2)

  def test_remove_animation_group(self) -> None:
    """What 'removeAnimationGroup' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::removeAnimationGroup(
    #      Qt3DAnimation::QAnimationGroup *animationGroups)
    animationGroups = QAnimationGroup()
    one.removeAnimationGroup(animationGroups)
    animationGroups2 = QAnimationGroup()
    other.removeAnimationGroup(animationGroups2)

  def test_active_animation_group_changed(self) -> None:
    """What 'activeAnimationGroupChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::activeAnimationGroupChanged(
    #      int index)
    self.assertEmits(one.activeAnimationGroupChanged, (2,), (2,))
    self.assertEmits(other.activeAnimationGroupChanged, (3,), (3,))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::positionChanged(float
    #      position)
    self.assertEmits(one.positionChanged, (1.5,), (1.5,))
    self.assertEmits(other.positionChanged, (0.25,), (0.25,))

  def test_position_scale_changed(self) -> None:
    """What 'positionScaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::positionScaleChanged(float
    #      scale)
    self.assertEmits(one.positionScaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.positionScaleChanged, (0.25,), (0.25,))

  def test_position_offset_changed(self) -> None:
    """What 'positionOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::positionOffsetChanged(float
    #      offset)
    self.assertEmits(one.positionOffsetChanged, (1.5,), (1.5,))
    self.assertEmits(other.positionOffsetChanged, (0.25,), (0.25,))

  def test_entity_changed(self) -> None:
    """What 'entityChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DAnimation::QAnimationController::entityChanged(Qt3DCore::QEnti
    #      ty *entity)
    entity = QEntity()
    self.assertEmits(one.entityChanged, (entity,), (entity,))
    entity2 = QEntity()
    self.assertEmits(other.entityChanged, (entity2,), (entity2,))

  def test_recursive_changed(self) -> None:
    """What 'recursiveChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationController::recursiveChanged(bool
    #      recursive)
    self.assertEmits(one.recursiveChanged, (True,), (True,))
    self.assertEmits(other.recursiveChanged, (False,), (False,))
