"""
TestParallelLimit asks each function of ParallelLimit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ParallelLimit

from tests.charon_test import CharonTest


class TestParallelLimit(CharonTest):
  """The functions of ParallelLimit."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ParallelLimit(2)
    self.other = ParallelLimit(3)

  def test_made(self) -> None:
    """What a new ParallelLimit answers."""
    one, other = self.one, self.other
    #  QtTaskTree::ParallelLimit::ParallelLimit(int limit)
    made = ParallelLimit(2)
    made = ParallelLimit(3)
    #  QtTaskTree::ParallelLimit::ParallelLimit(const
    #      QtTaskTree::ParallelLimit &other)
    made = ParallelLimit(other)
    made = ParallelLimit(one)
