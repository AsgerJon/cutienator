"""
TestNoType asks each function of NoType what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore.QtMocHelpers import NoType

from tests.charon_test import CharonTest


class TestNoType(CharonTest):
  """The functions of NoType."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = NoType()
    self.other = NoType()

  def test_made(self) -> None:
    """What a new NoType answers."""
    one, other = self.one, self.other
    #  QtMocHelpers::NoType::NoType()
    made = NoType()
    #  QtMocHelpers::NoType::NoType(const QtMocHelpers::NoType &other)
    made = NoType(other)
    made = NoType(one)
