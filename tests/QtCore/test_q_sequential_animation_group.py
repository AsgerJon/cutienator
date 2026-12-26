"""
TestQSequentialAnimationGroup asks each function of QSequentialAnimationGroup
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractAnimation, QEvent, QObject
from cutienator.QtCore import QPauseAnimation, QSequentialAnimationGroup

from tests.charon_test import CharonTest


class TestQSequentialAnimationGroup(CharonTest):
  """The functions of QSequentialAnimationGroup."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSequentialAnimationGroup()
    self.other = QSequentialAnimationGroup()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSequentialAnimationGroup::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSequentialAnimationGroup.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QSequentialAnimationGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QSequentialAnimationGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSequentialAnimationGroup.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSequentialAnimationGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_animation(self) -> None:
    """What 'currentAnimation' answers."""
    one, other = self.one, self.other
    #  QAbstractAnimation *QSequentialAnimationGroup::currentAnimation()
    #      const
    self.assertIsNone(one.currentAnimation())
    self.assertIsNone(other.currentAnimation())

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QSequentialAnimationGroup::duration() const
    self.assertAnswer(one.duration(), 0)
    self.assertAnswer(other.duration(), 0)

  def test_made(self) -> None:
    """What a new QSequentialAnimationGroup answers."""
    #  QSequentialAnimationGroup::QSequentialAnimationGroup(QObject *parent)
    parent = QObject()
    made = QSequentialAnimationGroup(parent)
    parent2 = QObject()
    made = QSequentialAnimationGroup(parent2)
    made = QSequentialAnimationGroup()

  def test_add_pause(self) -> None:
    """What 'addPause' answers."""
    one, other = self.one, self.other
    #  QPauseAnimation *QSequentialAnimationGroup::addPause(int msecs)
    self.assertIs(type(one.addPause(2)), QPauseAnimation)
    self.assertAnswer(one.duration(), 2)
    self.assertAnswer(one.animationCount(), 1)
    self.assertAnswer(one.totalDuration(), 2)
    self.assertEqual(len(one.children()), 1)
    self.assertIs(type(other.addPause(3)), QPauseAnimation)
    self.assertAnswer(other.duration(), 3)
    self.assertAnswer(other.animationCount(), 1)
    self.assertAnswer(other.totalDuration(), 3)
    self.assertEqual(len(other.children()), 1)

  def test_insert_pause(self) -> None:
    """What 'insertPause' answers."""
    one, other = self.one, self.other
    #  QPauseAnimation *QSequentialAnimationGroup::insertPause(int index, int
    #      msecs)
    self.assertIsNone(one.insertPause(2, 3))
    self.assertIsNone(other.insertPause(3, 5))

  def test_current_animation_changed(self) -> None:
    """What 'currentAnimationChanged' answers."""
    one, other = self.one, self.other
    #  void QSequentialAnimationGroup::currentAnimationChanged(
    #      QAbstractAnimation *current)
    current = QPauseAnimation(100)
    self.assertEmits(one.currentAnimationChanged, (current,), (current,))
    current2 = QPauseAnimation(250)
    self.assertEmits(other.currentAnimationChanged, (current2,), (current2,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSequentialAnimationGroup::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_update_current_time(self) -> None:
    """What 'updateCurrentTime' answers."""
    one, other = self.one, self.other
    #  void QSequentialAnimationGroup::updateCurrentTime(int a0)
    one.updateCurrentTime(2)
    other.updateCurrentTime(3)

  def test_update_state(self) -> None:
    """What 'updateState' answers."""
    one, other = self.one, self.other
    #  void QSequentialAnimationGroup::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    one.updateState(
        QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running)
    other.updateState(
        QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused)

  def test_update_direction(self) -> None:
    """What 'updateDirection' answers."""
    one, other = self.one, self.other
    #  void QSequentialAnimationGroup::updateDirection(QAbstractAnimation::Di
    #      rection direction)
    one.updateDirection(QAbstractAnimation.Direction.Backward)
    other.updateDirection(QAbstractAnimation.Direction.Backward)

class TestQSequentialAnimationGroupOfQt(TestQSequentialAnimationGroup):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
