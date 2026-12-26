"""
TestQStyleOptionComboBox asks each function of QStyleOptionComboBox what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionComboBox

from tests.charon_test import CharonTest


class TestQStyleOptionComboBox(CharonTest):
  """The functions of QStyleOptionComboBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionComboBox()
    self.other = QStyleOptionComboBox()

  def test_made(self) -> None:
    """What a new QStyleOptionComboBox answers."""
    one, other = self.one, self.other
    #  QStyleOptionComboBox::QStyleOptionComboBox()
    made = QStyleOptionComboBox()
    #  QStyleOptionComboBox::QStyleOptionComboBox(const QStyleOptionComboBox
    #      &other)
    made = QStyleOptionComboBox(other)
    made = QStyleOptionComboBox(one)
    #  QStyleOptionComboBox::QStyleOptionComboBox(int version)
    made = QStyleOptionComboBox(2)
    made = QStyleOptionComboBox(3)
