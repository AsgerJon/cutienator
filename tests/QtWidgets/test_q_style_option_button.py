"""
TestQStyleOptionButton asks each function of QStyleOptionButton what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionButton

from tests.charon_test import CharonTest


class TestQStyleOptionButton(CharonTest):
  """The functions of QStyleOptionButton."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionButton()
    self.other = QStyleOptionButton()

  def test_made(self) -> None:
    """What a new QStyleOptionButton answers."""
    one, other = self.one, self.other
    #  QStyleOptionButton::QStyleOptionButton()
    made = QStyleOptionButton()
    #  QStyleOptionButton::QStyleOptionButton(const QStyleOptionButton
    #      &other)
    made = QStyleOptionButton(other)
    made = QStyleOptionButton(one)
    #  QStyleOptionButton::QStyleOptionButton(int version)
    made = QStyleOptionButton(2)
    made = QStyleOptionButton(3)
