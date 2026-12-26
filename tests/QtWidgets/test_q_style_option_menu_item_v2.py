"""
TestQStyleOptionMenuItemV2 asks each function of QStyleOptionMenuItemV2 what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionMenuItemV2

from tests.charon_test import CharonTest


class TestQStyleOptionMenuItemV2(CharonTest):
  """The functions of QStyleOptionMenuItemV2."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionMenuItemV2()
    self.other = QStyleOptionMenuItemV2()

  def test_made(self) -> None:
    """What a new QStyleOptionMenuItemV2 answers."""
    one, other = self.one, self.other
    #  QStyleOptionMenuItemV2::QStyleOptionMenuItemV2()
    made = QStyleOptionMenuItemV2()
    #  QStyleOptionMenuItemV2::QStyleOptionMenuItemV2(const
    #      QStyleOptionMenuItemV2 &other)
    made = QStyleOptionMenuItemV2(other)
    made = QStyleOptionMenuItemV2(one)
    #  QStyleOptionMenuItemV2::QStyleOptionMenuItemV2(int version)
    made = QStyleOptionMenuItemV2(2)
    made = QStyleOptionMenuItemV2(3)
