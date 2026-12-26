"""
TestQStyleOptionMenuItem asks each function of QStyleOptionMenuItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionMenuItem

from tests.charon_test import CharonTest


class TestQStyleOptionMenuItem(CharonTest):
  """The functions of QStyleOptionMenuItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionMenuItem()
    self.other = QStyleOptionMenuItem()

  def test_made(self) -> None:
    """What a new QStyleOptionMenuItem answers."""
    one, other = self.one, self.other
    #  QStyleOptionMenuItem::QStyleOptionMenuItem()
    made = QStyleOptionMenuItem()
    #  QStyleOptionMenuItem::QStyleOptionMenuItem(const QStyleOptionMenuItem
    #      &other)
    made = QStyleOptionMenuItem(other)
    made = QStyleOptionMenuItem(one)
    #  QStyleOptionMenuItem::QStyleOptionMenuItem(int version)
    made = QStyleOptionMenuItem(2)
    made = QStyleOptionMenuItem(3)
