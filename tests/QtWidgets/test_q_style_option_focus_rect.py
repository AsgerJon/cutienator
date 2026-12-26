"""
TestQStyleOptionFocusRect asks each function of QStyleOptionFocusRect what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionFocusRect

from tests.charon_test import CharonTest


class TestQStyleOptionFocusRect(CharonTest):
  """The functions of QStyleOptionFocusRect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionFocusRect()
    self.other = QStyleOptionFocusRect()

  def test_made(self) -> None:
    """What a new QStyleOptionFocusRect answers."""
    one, other = self.one, self.other
    #  QStyleOptionFocusRect::QStyleOptionFocusRect()
    made = QStyleOptionFocusRect()
    #  QStyleOptionFocusRect::QStyleOptionFocusRect(const
    #      QStyleOptionFocusRect &other)
    made = QStyleOptionFocusRect(other)
    made = QStyleOptionFocusRect(one)
    #  QStyleOptionFocusRect::QStyleOptionFocusRect(int version)
    made = QStyleOptionFocusRect(2)
    made = QStyleOptionFocusRect(3)
