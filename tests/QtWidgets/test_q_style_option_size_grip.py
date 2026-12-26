"""
TestQStyleOptionSizeGrip asks each function of QStyleOptionSizeGrip what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionSizeGrip

from tests.charon_test import CharonTest


class TestQStyleOptionSizeGrip(CharonTest):
  """The functions of QStyleOptionSizeGrip."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionSizeGrip()
    self.other = QStyleOptionSizeGrip()

  def test_made(self) -> None:
    """What a new QStyleOptionSizeGrip answers."""
    one, other = self.one, self.other
    #  QStyleOptionSizeGrip::QStyleOptionSizeGrip()
    made = QStyleOptionSizeGrip()
    #  QStyleOptionSizeGrip::QStyleOptionSizeGrip(const QStyleOptionSizeGrip
    #      &other)
    made = QStyleOptionSizeGrip(other)
    made = QStyleOptionSizeGrip(one)
    #  QStyleOptionSizeGrip::QStyleOptionSizeGrip(int version)
    made = QStyleOptionSizeGrip(2)
    made = QStyleOptionSizeGrip(3)
