"""
TestQParallelAnimationGroup asks each function of QParallelAnimationGroup
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractAnimation, QEvent, QObject
from cutienator.QtCore import QParallelAnimationGroup

from tests.charon_test import CharonTest


class TestQParallelAnimationGroup(CharonTest):
  """The functions of QParallelAnimationGroup."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QParallelAnimationGroup()
    self.other = QParallelAnimationGroup()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QParallelAnimationGroup::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QParallelAnimationGroup.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QParallelAnimationGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QParallelAnimationGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QParallelAnimationGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QParallelAnimationGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QParallelAnimationGroup::duration() const
    self.assertAnswer(one.duration(), 0)
    self.assertAnswer(other.duration(), 0)

  def test_made(self) -> None:
    """What a new QParallelAnimationGroup answers."""
    #  QParallelAnimationGroup::QParallelAnimationGroup(QObject *parent)
    parent = QObject()
    made = QParallelAnimationGroup(parent)
    parent2 = QObject()
    made = QParallelAnimationGroup(parent2)
    made = QParallelAnimationGroup()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QParallelAnimationGroup::event(QEvent *event)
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
    #  void QParallelAnimationGroup::updateCurrentTime(int currentTime)
    one.updateCurrentTime(2)
    other.updateCurrentTime(3)

  def test_update_state(self) -> None:
    """What 'updateState' answers."""
    one, other = self.one, self.other
    #  void QParallelAnimationGroup::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    one.updateState(
        QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running)
    other.updateState(
        QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused)

  def test_update_direction(self) -> None:
    """What 'updateDirection' answers."""
    one, other = self.one, self.other
    #  void
    #      QParallelAnimationGroup::updateDirection(QAbstractAnimation::Direc
    #      tion direction)
    one.updateDirection(QAbstractAnimation.Direction.Backward)
    other.updateDirection(QAbstractAnimation.Direction.Backward)

class TestQParallelAnimationGroupOfQt(TestQParallelAnimationGroup):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
