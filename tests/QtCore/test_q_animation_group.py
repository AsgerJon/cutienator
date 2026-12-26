"""
TestQAnimationGroup asks each function of QAnimationGroup what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAnimationGroup, QEvent, QPauseAnimation
from cutienator.QtCore import QSequentialAnimationGroup

from tests.charon_test import CharonTest


class TestQAnimationGroup(CharonTest):
  """The functions of QAnimationGroup."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSequentialAnimationGroup()
    self.other = QSequentialAnimationGroup()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAnimationGroup::tr(const char *s, const char *c, int n)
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
    #  const QMetaObject *QAnimationGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_animation_at(self) -> None:
    """What 'animationAt' answers."""
    one, other = self.one, self.other
    #  QAbstractAnimation *QAnimationGroup::animationAt(int index) const
    self.assertIsNone(one.animationAt(2))
    self.assertIsNone(other.animationAt(3))

  def test_animation_count(self) -> None:
    """What 'animationCount' answers."""
    one, other = self.one, self.other
    #  int QAnimationGroup::animationCount() const
    self.assertAnswer(one.animationCount(), 0)
    self.assertAnswer(other.animationCount(), 0)

  def test_index_of_animation(self) -> None:
    """What 'indexOfAnimation' answers."""
    one, other = self.one, self.other
    #  int QAnimationGroup::indexOfAnimation(QAbstractAnimation *animation)
    #      const
    animation = QPauseAnimation(100)
    self.assertAnswer(one.indexOfAnimation(animation), -1)
    animation2 = QPauseAnimation(250)
    self.assertAnswer(other.indexOfAnimation(animation2), -1)

  def test_add_animation(self) -> None:
    """What 'addAnimation' answers."""
    one, other = self.one, self.other
    #  void QAnimationGroup::addAnimation(QAbstractAnimation *animation)
    animation = QPauseAnimation(100)
    one.addAnimation(animation)
    self.assertAnswer(one.animationCount(), 1)
    self.assertAnswer(one.duration(), 100)
    self.assertAnswer(one.totalDuration(), 100)
    self.assertEqual(len(one.children()), 1)
    animation2 = QPauseAnimation(250)
    other.addAnimation(animation2)
    self.assertAnswer(other.animationCount(), 1)
    self.assertAnswer(other.duration(), 250)
    self.assertAnswer(other.totalDuration(), 250)
    self.assertEqual(len(other.children()), 1)

  def test_insert_animation(self) -> None:
    """What 'insertAnimation' answers."""
    one, other = self.one, self.other
    #  void QAnimationGroup::insertAnimation(int index, QAbstractAnimation
    #      *animation)
    animation = QPauseAnimation(100)
    one.insertAnimation(2, animation)
    animation2 = QPauseAnimation(250)
    other.insertAnimation(3, animation2)

  def test_remove_animation(self) -> None:
    """What 'removeAnimation' answers."""
    one, other = self.one, self.other
    #  void QAnimationGroup::removeAnimation(QAbstractAnimation *animation)
    animation = QPauseAnimation(100)
    one.removeAnimation(animation)
    animation2 = QPauseAnimation(250)
    other.removeAnimation(animation2)

  def test_take_animation(self) -> None:
    """What 'takeAnimation' answers."""
    one, other = self.one, self.other
    #  QAbstractAnimation *QAnimationGroup::takeAnimation(int index)
    self.assertIsNone(one.takeAnimation(2))
    self.assertIsNone(other.takeAnimation(3))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QAnimationGroup::clear()
    one.clear()
    other.clear()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAnimationGroup::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQAnimationGroupOfQt(TestQAnimationGroup):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
