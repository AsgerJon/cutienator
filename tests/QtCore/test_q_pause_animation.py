"""
TestQPauseAnimation asks each function of QPauseAnimation what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPauseAnimation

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
