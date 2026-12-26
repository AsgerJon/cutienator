"""
TestQStyleOptionGroupBox asks each function of QStyleOptionGroupBox what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionGroupBox

from tests.charon_test import CharonTest


class TestQStyleOptionGroupBox(CharonTest):
  """The functions of QStyleOptionGroupBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionGroupBox()
    self.other = QStyleOptionGroupBox()

  def test_made(self) -> None:
    """What a new QStyleOptionGroupBox answers."""
    one, other = self.one, self.other
    #  QStyleOptionGroupBox::QStyleOptionGroupBox()
    made = QStyleOptionGroupBox()
    #  QStyleOptionGroupBox::QStyleOptionGroupBox(const QStyleOptionGroupBox
    #      &other)
    made = QStyleOptionGroupBox(other)
    made = QStyleOptionGroupBox(one)
    #  QStyleOptionGroupBox::QStyleOptionGroupBox(int version)
    made = QStyleOptionGroupBox(2)
    made = QStyleOptionGroupBox(3)
