"""
TestIf asks each function of If what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ExecutableItem, If

from tests.charon_test import CharonTest


class TestIf(CharonTest):
  """The functions of If."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = If(ExecutableItem())
    self.other = If(ExecutableItem())

  def test_made(self) -> None:
    """What a new If answers."""
    #  QtTaskTree::If::If(const ExecutableItem &condition)
    made = If(ExecutableItem())
    made = If(ExecutableItem())
