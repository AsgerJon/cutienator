"""
TestIterator asks each function of Iterator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ForeverIterator, Iterator

from tests.charon_test import CharonTest


class TestIterator(CharonTest):
  """The functions of Iterator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ForeverIterator()
    self.other = ForeverIterator()

  def test_iteration(self) -> None:
    """What 'iteration' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::Iterator::iteration() const
    self.assertAnswer(one.iteration(), -1)
    self.assertAnswer(other.iteration(), -1)
