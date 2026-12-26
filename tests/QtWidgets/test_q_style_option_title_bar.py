"""
TestQStyleOptionTitleBar asks each function of QStyleOptionTitleBar what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionTitleBar

from tests.charon_test import CharonTest


class TestQStyleOptionTitleBar(CharonTest):
  """The functions of QStyleOptionTitleBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionTitleBar()
    self.other = QStyleOptionTitleBar()

  def test_made(self) -> None:
    """What a new QStyleOptionTitleBar answers."""
    one, other = self.one, self.other
    #  QStyleOptionTitleBar::QStyleOptionTitleBar()
    made = QStyleOptionTitleBar()
    #  QStyleOptionTitleBar::QStyleOptionTitleBar(const QStyleOptionTitleBar
    #      &other)
    made = QStyleOptionTitleBar(other)
    made = QStyleOptionTitleBar(one)
    #  QStyleOptionTitleBar::QStyleOptionTitleBar(int version)
    made = QStyleOptionTitleBar(2)
    made = QStyleOptionTitleBar(3)
