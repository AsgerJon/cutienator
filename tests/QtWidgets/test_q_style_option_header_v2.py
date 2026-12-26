"""
TestQStyleOptionHeaderV2 asks each function of QStyleOptionHeaderV2 what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionHeaderV2

from tests.charon_test import CharonTest


class TestQStyleOptionHeaderV2(CharonTest):
  """The functions of QStyleOptionHeaderV2."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionHeaderV2()
    self.other = QStyleOptionHeaderV2()

  def test_made(self) -> None:
    """What a new QStyleOptionHeaderV2 answers."""
    one, other = self.one, self.other
    #  QStyleOptionHeaderV2::QStyleOptionHeaderV2()
    made = QStyleOptionHeaderV2()
    #  QStyleOptionHeaderV2::QStyleOptionHeaderV2(const QStyleOptionHeaderV2
    #      &other)
    made = QStyleOptionHeaderV2(other)
    made = QStyleOptionHeaderV2(one)
    #  QStyleOptionHeaderV2::QStyleOptionHeaderV2(int version)
    made = QStyleOptionHeaderV2(2)
    made = QStyleOptionHeaderV2(3)
