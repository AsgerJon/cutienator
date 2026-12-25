"""
TestFor asks each function of For what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import For

from tests.charon_test import CharonTest


class TestFor(CharonTest):
  """The functions of For."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = For(2)
    self.other = For(3)

  def test_made(self) -> None:
    """What a new For answers."""
    #  QtTaskTree::For::For(qsizetype count)
    made = For(2)
    made = For(3)
    #  QtTaskTree::For::For(const For &other)
    made = For(For(2))
    made = For(For(3))
