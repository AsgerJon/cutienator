"""
TestQHashSeed asks each function of QHashSeed what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHashSeed

from tests.charon_test import CharonTest


class TestQHashSeed(CharonTest):
  """The functions of QHashSeed."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHashSeed(2)
    self.other = QHashSeed()

  def test_global_seed(self) -> None:
    """What 'globalSeed' answers."""
    #  QHashSeed QHashSeed::globalSeed()
    given = QHashSeed.globalSeed()
    self.assertIs(type(given), QHashSeed)

  def test_made(self) -> None:
    """What a new QHashSeed answers."""
    one, other = self.one, self.other
    #  QHashSeed::QHashSeed(size_t d)
    made = QHashSeed(2)
    made = QHashSeed(3)
    made = QHashSeed()
    #  QHashSeed::QHashSeed(const QHashSeed &other)
    made = QHashSeed(other)
    made = QHashSeed(one)
