"""
TestRepeatIterator asks each function of RepeatIterator what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import RepeatIterator

from tests.charon_test import CharonTest


class TestRepeatIterator(CharonTest):
  """The functions of RepeatIterator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = RepeatIterator(2)
    self.other = RepeatIterator(3)

  def test_made(self) -> None:
    """What a new RepeatIterator answers."""
    one, other = self.one, self.other
    #  QtTaskTree::RepeatIterator::RepeatIterator(qsizetype count)
    made = RepeatIterator(2)
    made = RepeatIterator(3)
    #  QtTaskTree::RepeatIterator::RepeatIterator(const
    #      QtTaskTree::RepeatIterator &other)
    made = RepeatIterator(other)
    made = RepeatIterator(one)
