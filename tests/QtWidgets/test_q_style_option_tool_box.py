"""
TestQStyleOptionToolBox asks each function of QStyleOptionToolBox what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionToolBox

from tests.charon_test import CharonTest


class TestQStyleOptionToolBox(CharonTest):
  """The functions of QStyleOptionToolBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionToolBox()
    self.other = QStyleOptionToolBox()

  def test_made(self) -> None:
    """What a new QStyleOptionToolBox answers."""
    one, other = self.one, self.other
    #  QStyleOptionToolBox::QStyleOptionToolBox()
    made = QStyleOptionToolBox()
    #  QStyleOptionToolBox::QStyleOptionToolBox(const QStyleOptionToolBox
    #      &other)
    made = QStyleOptionToolBox(other)
    made = QStyleOptionToolBox(one)
    #  QStyleOptionToolBox::QStyleOptionToolBox(int version)
    made = QStyleOptionToolBox(2)
    made = QStyleOptionToolBox(3)
