"""
TestQPropertyBindingSourceLocation asks each function of
QPropertyBindingSourceLocation what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPropertyBindingSourceLocation

from tests.charon_test import CharonTest


class TestQPropertyBindingSourceLocation(CharonTest):
  """The functions of QPropertyBindingSourceLocation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyBindingSourceLocation()
    self.other = QPropertyBindingSourceLocation()

  def test_made(self) -> None:
    """What a new QPropertyBindingSourceLocation answers."""
    one, other = self.one, self.other
    #  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation()
    made = QPropertyBindingSourceLocation()
    #  QPropertyBindingSourceLocation::QPropertyBindingSourceLocation(const
    #      QPropertyBindingSourceLocation &other)
    made = QPropertyBindingSourceLocation(other)
    made = QPropertyBindingSourceLocation(one)
