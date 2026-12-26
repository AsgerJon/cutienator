"""
TestExecutionMode asks each function of ExecutionMode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ExecutionMode, ParallelLimit

from tests.charon_test import CharonTest


class TestExecutionMode(CharonTest):
  """The functions of ExecutionMode."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ParallelLimit(2)
    self.other = ParallelLimit(3)

  def test_made(self) -> None:
    """What a new ExecutionMode answers."""
    one, other = self.one, self.other
    #  QtTaskTree::ExecutionMode::ExecutionMode(const
    #      QtTaskTree::ExecutionMode &other)
    made = ExecutionMode(other)
    made = ExecutionMode(one)
