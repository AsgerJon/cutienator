"""
TestElseIf asks each function of ElseIf what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ElseIf, ExecutableItem

from tests.charon_test import CharonTest


class TestElseIf(CharonTest):
  """The functions of ElseIf."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ElseIf(ExecutableItem())
    self.other = ElseIf(ExecutableItem())

  def test_made(self) -> None:
    """What a new ElseIf answers."""
    #  QtTaskTree::ElseIf::ElseIf(const ExecutableItem &condition)
    made = ElseIf(ExecutableItem())
    made = ElseIf(ExecutableItem())
