"""
TestForeverIterator asks each function of ForeverIterator what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ForeverIterator

from tests.charon_test import CharonTest


class TestForeverIterator(CharonTest):
  """The functions of ForeverIterator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ForeverIterator()
    self.other = ForeverIterator()

  def test_made(self) -> None:
    """What a new ForeverIterator answers."""
    one, other = self.one, self.other
    #  QtTaskTree::ForeverIterator::ForeverIterator()
    made = ForeverIterator()
    #  QtTaskTree::ForeverIterator::ForeverIterator(const
    #      QtTaskTree::ForeverIterator &other)
    made = ForeverIterator(other)
    made = ForeverIterator(one)
