"""
TestMultiValue_t asks each function of MultiValue_t what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGrpc import MultiValue_t

from tests.charon_test import CharonTest


class TestMultiValue_t(CharonTest):
  """The functions of MultiValue_t."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = MultiValue_t()
    self.other = MultiValue_t()

  def test_made(self) -> None:
    """What a new MultiValue_t answers."""
    one, other = self.one, self.other
    #  QtGrpc::MultiValue_t::MultiValue_t()
    made = MultiValue_t()
    #  QtGrpc::MultiValue_t::MultiValue_t(const QtGrpc::MultiValue_t &other)
    made = MultiValue_t(other)
    made = MultiValue_t(one)
