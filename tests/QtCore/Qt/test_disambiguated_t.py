"""
TestDisambiguated_t asks each function of Disambiguated_t what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore.Qt import Disambiguated_t

from tests.charon_test import CharonTest


class TestDisambiguated_t(CharonTest):
  """The functions of Disambiguated_t."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Disambiguated_t()
    self.other = Disambiguated_t()

  def test_made(self) -> None:
    """What a new Disambiguated_t answers."""
    one, other = self.one, self.other
    #  Qt::Disambiguated_t::Disambiguated_t()
    made = Disambiguated_t()
    #  Qt::Disambiguated_t::Disambiguated_t(const Qt::Disambiguated_t &other)
    made = Disambiguated_t(other)
    made = Disambiguated_t(one)
