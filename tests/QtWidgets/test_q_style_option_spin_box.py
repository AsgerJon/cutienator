"""
TestQStyleOptionSpinBox asks each function of QStyleOptionSpinBox what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionSpinBox

from tests.charon_test import CharonTest


class TestQStyleOptionSpinBox(CharonTest):
  """The functions of QStyleOptionSpinBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionSpinBox()
    self.other = QStyleOptionSpinBox()

  def test_made(self) -> None:
    """What a new QStyleOptionSpinBox answers."""
    one, other = self.one, self.other
    #  QStyleOptionSpinBox::QStyleOptionSpinBox()
    made = QStyleOptionSpinBox()
    #  QStyleOptionSpinBox::QStyleOptionSpinBox(const QStyleOptionSpinBox
    #      &other)
    made = QStyleOptionSpinBox(other)
    made = QStyleOptionSpinBox(one)
    #  QStyleOptionSpinBox::QStyleOptionSpinBox(int version)
    made = QStyleOptionSpinBox(2)
    made = QStyleOptionSpinBox(3)
