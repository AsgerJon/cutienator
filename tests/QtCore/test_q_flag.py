"""
TestQFlag asks each function of QFlag what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFlag

from tests.charon_test import CharonTest


class TestQFlag(CharonTest):
  """The functions of QFlag."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFlag(2)
    self.other = QFlag(3)

  def test_int(self) -> None:
    """What 'operator int' answers."""
    one, other = self.one, self.other
    #  int QFlag::operator int() const
    self.assertAnswer(int(one), 2)
    self.assertAnswer(int(other), 3)

  def test_index(self) -> None:
    """What 'operator int' answers."""
    one, other = self.one, self.other
    #  int QFlag::operator int() const
    self.assertAnswer(one.__index__(), 2)
    self.assertAnswer(other.__index__(), 3)

  def test_made(self) -> None:
    """What a new QFlag answers."""
    one, other = self.one, self.other
    #  QFlag::QFlag(int value)
    made = QFlag(2)
    made = QFlag(3)
    #  QFlag::QFlag(const QFlag &other)
    made = QFlag(other)
    made = QFlag(one)
