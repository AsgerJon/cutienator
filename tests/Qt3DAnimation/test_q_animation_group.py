"""
TestQAnimationGroup asks each function of QAnimationGroup what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractAnimation, QAnimationGroup
from cutienator.Qt3DAnimation import QKeyframeAnimation
from cutienator.QtCore import QList, QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnimationGroup(CharonTest):
  """The functions of QAnimationGroup."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationGroup()
    self.other = QAnimationGroup()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAnimationGroup::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QAnimationGroup.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAnimationGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAnimationGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAnimationGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAnimationGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QAnimationGroup::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAnimationGroup::position() const
    self.assertAnswer(one.position(), 0.0)
    self.assertAnswer(other.position(), 0.0)

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAnimationGroup::duration() const
    self.assertAnswer(one.duration(), 0.0)
    self.assertAnswer(other.duration(), 0.0)

  def test_set_animations(self) -> None:
    """What 'setAnimations' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::setAnimations(const
    #      QList<Qt3DAnimation::QAbstractAnimation *> &animations)
    one.setAnimations(
        QList[QAbstractAnimation](
            [QKeyframeAnimation(), QKeyframeAnimation()]))
    other.setAnimations(
        QList[QAbstractAnimation](
            [QKeyframeAnimation(), QKeyframeAnimation()]))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::setPosition(float position)
    one.setPosition(1.5)
    self.assertAnswer(one.position(), 1.5)
    other.setPosition(0.25)
    self.assertAnswer(other.position(), 0.25)

  def test_made(self) -> None:
    """What a new QAnimationGroup answers."""
    #  Qt3DAnimation::QAnimationGroup::QAnimationGroup(QObject *parent)
    parent = QObject()
    made = QAnimationGroup(parent)
    parent2 = QObject()
    made = QAnimationGroup(parent2)
    made = QAnimationGroup()

  def test_animation_list(self) -> None:
    """What 'animationList' answers."""
    one, other = self.one, self.other
    #  QList<Qt3DAnimation::QAbstractAnimation *>
    #      Qt3DAnimation::QAnimationGroup::animationList()
    self.assertEqual(len(one.animationList()), 0)
    self.assertEqual(len(other.animationList()), 0)

  def test_add_animation(self) -> None:
    """What 'addAnimation' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::addAnimation(Qt3DAnimation::QAbst
    #      ractAnimation *animation)
    animation = QKeyframeAnimation()
    one.addAnimation(animation)
    animation2 = QKeyframeAnimation()
    other.addAnimation(animation2)

  def test_remove_animation(self) -> None:
    """What 'removeAnimation' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::removeAnimation(Qt3DAnimation::QA
    #      bstractAnimation *animation)
    animation = QKeyframeAnimation()
    one.removeAnimation(animation)
    animation2 = QKeyframeAnimation()
    other.removeAnimation(animation2)

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::positionChanged(float position)
    self.assertEmits(one.positionChanged, (1.5,), (1.5,))
    self.assertEmits(other.positionChanged, (0.25,), (0.25,))

  def test_duration_changed(self) -> None:
    """What 'durationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationGroup::durationChanged(float duration)
    self.assertEmits(one.durationChanged, (1.5,), (1.5,))
    self.assertEmits(other.durationChanged, (0.25,), (0.25,))
