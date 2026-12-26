"""
TestQAbstractAnimation asks each function of QAbstractAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractAnimation, QKeyframeAnimation
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractAnimation(CharonTest):
  """The functions of QAbstractAnimation."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyframeAnimation()
    self.other = QKeyframeAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAbstractAnimation::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAbstractAnimation::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_animation_name(self) -> None:
    """What 'animationName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QAbstractAnimation::animationName() const
    self.assertAnswer(one.animationName(), '')
    self.assertAnswer(other.animationName(), '')

  def test_animation_type(self) -> None:
    """What 'animationType' answers."""
    one, other = self.one, self.other
    #  QAbstractAnimation::AnimationType
    #      Qt3DAnimation::QAbstractAnimation::animationType() const
    self.assertAnswer(
        one.animationType(),
        QAbstractAnimation.AnimationType.KeyframeAnimation)
    self.assertAnswer(
        other.animationType(),
        QAbstractAnimation.AnimationType.KeyframeAnimation)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAbstractAnimation::position() const
    self.assertAnswer(one.position(), 0.0)
    self.assertAnswer(other.position(), 0.0)

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAbstractAnimation::duration() const
    self.assertAnswer(one.duration(), 0.0)
    self.assertAnswer(other.duration(), 0.0)

  def test_set_animation_name(self) -> None:
    """What 'setAnimationName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimation::setAnimationName(const QString
    #      &name)
    one.setAnimationName('Hello World')
    self.assertAnswer(one.animationName(), 'Hello World')
    other.setAnimationName('abcdefgh')
    self.assertAnswer(other.animationName(), 'abcdefgh')

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimation::setPosition(float position)
    one.setPosition(1.5)
    self.assertAnswer(one.position(), 1.5)
    other.setPosition(0.25)
    self.assertAnswer(other.position(), 0.25)

  def test_set_duration(self) -> None:
    """What 'setDuration' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimation::setDuration(float duration)
    one.setDuration(1.5)
    self.assertAnswer(one.duration(), 1.5)
    other.setDuration(0.25)
    self.assertAnswer(other.duration(), 0.25)

  def test_animation_name_changed(self) -> None:
    """What 'animationNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimation::animationNameChanged(const
    #      QString &name)
    self.assertEmits(
        one.animationNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.animationNameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimation::positionChanged(float
    #      position)
    self.assertEmits(one.positionChanged, (1.5,), (1.5,))
    self.assertEmits(other.positionChanged, (0.25,), (0.25,))

  def test_duration_changed(self) -> None:
    """What 'durationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimation::durationChanged(float
    #      duration)
    self.assertEmits(one.durationChanged, (1.5,), (1.5,))
    self.assertEmits(other.durationChanged, (0.25,), (0.25,))
