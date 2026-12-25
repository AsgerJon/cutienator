"""
TestTaskStartParameters asks each function of TaskStartParameters what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtConcurrent import TaskStartParameters

from tests.charon_test import CharonTest


class TestTaskStartParameters(CharonTest):
  """The functions of TaskStartParameters."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = TaskStartParameters()
    self.other = TaskStartParameters()

  def test_made(self) -> None:
    """What a new TaskStartParameters answers."""
    one, other = self.one, self.other
    #  QtConcurrent::TaskStartParameters::TaskStartParameters()
    made = TaskStartParameters()
    #  QtConcurrent::TaskStartParameters::TaskStartParameters(const
    #      QtConcurrent::TaskStartParameters &other)
    made = TaskStartParameters(other)
    made = TaskStartParameters(one)
