"""
TestQIncompatibleFlag asks each function of QIncompatibleFlag what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QIncompatibleFlag

from tests.charon_test import CharonTest


class TestQIncompatibleFlag(CharonTest):
  """The functions of QIncompatibleFlag."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIncompatibleFlag(2)
    self.other = QIncompatibleFlag(3)

  def test_int(self) -> None:
    """What 'operator int' answers."""
    one, other = self.one, self.other
    #  int QIncompatibleFlag::operator int() const
    self.assertAnswer(int(one), 2)
    self.assertAnswer(int(other), 3)

  def test_index(self) -> None:
    """What 'operator int' answers."""
    one, other = self.one, self.other
    #  int QIncompatibleFlag::operator int() const
    self.assertAnswer(one.__index__(), 2)
    self.assertAnswer(other.__index__(), 3)

  def test_made(self) -> None:
    """What a new QIncompatibleFlag answers."""
    one, other = self.one, self.other
    #  QIncompatibleFlag::QIncompatibleFlag(int i)
    made = QIncompatibleFlag(2)
    made = QIncompatibleFlag(3)
    #  QIncompatibleFlag::QIncompatibleFlag(const QIncompatibleFlag &other)
    made = QIncompatibleFlag(other)
    made = QIncompatibleFlag(one)
