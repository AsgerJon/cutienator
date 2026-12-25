"""
TestQParallelAnimationGroup asks each function of QParallelAnimationGroup
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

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

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QParallelAnimationGroup::duration() const
    self.assertAnswer(one.duration(), 0)
    self.assertAnswer(other.duration(), 0)
