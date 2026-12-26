"""
TestQPauseAnimation asks each function of QPauseAnimation what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPauseAnimation

from tests.charon_test import CharonTest


class TestQPauseAnimation(CharonTest):
  """The functions of QPauseAnimation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPauseAnimation()
    self.other = QPauseAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPauseAnimation::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPauseAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPauseAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPauseAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPauseAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPauseAnimation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QPauseAnimation::duration() const
    self.assertAnswer(one.duration(), 250)
    self.assertAnswer(other.duration(), 250)

  def test_set_duration(self) -> None:
    """What 'setDuration' answers."""
    one, other = self.one, self.other
    #  void QPauseAnimation::setDuration(int msecs)
    one.setDuration(2)
    self.assertAnswer(one.duration(), 2)
    self.assertAnswer(one.totalDuration(), 2)
    other.setDuration(3)
    self.assertAnswer(other.duration(), 3)
    self.assertAnswer(other.totalDuration(), 3)

  def test_made(self) -> None:
    """What a new QPauseAnimation answers."""
    #  QPauseAnimation::QPauseAnimation(QObject *parent)
    parent = QObject()
    made = QPauseAnimation(parent)
    parent2 = QObject()
    made = QPauseAnimation(parent2)
    made = QPauseAnimation()
    #  QPauseAnimation::QPauseAnimation(int msecs, QObject *parent)
    parent3 = QObject()
    made = QPauseAnimation(2, parent3)
    self.assertAnswer(made.duration(), 2)
    self.assertAnswer(made.totalDuration(), 2)
    parent4 = QObject()
    made = QPauseAnimation(3, parent4)
    self.assertAnswer(made.duration(), 3)
    self.assertAnswer(made.totalDuration(), 3)
    made = QPauseAnimation(2)
    self.assertAnswer(made.duration(), 2)
    self.assertAnswer(made.totalDuration(), 2)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QPauseAnimation::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

  def test_update_current_time(self) -> None:
    """What 'updateCurrentTime' answers."""
    one, other = self.one, self.other
    #  void QPauseAnimation::updateCurrentTime(int a0)
    one.updateCurrentTime(2)
    other.updateCurrentTime(3)

class TestQPauseAnimationOfQt(TestQPauseAnimation):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
