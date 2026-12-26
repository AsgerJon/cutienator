"""
TestQStyleOptionTab asks each function of QStyleOptionTab what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionTab

from tests.charon_test import CharonTest


class TestQStyleOptionTab(CharonTest):
  """The functions of QStyleOptionTab."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionTab()
    self.other = QStyleOptionTab()

  def test_made(self) -> None:
    """What a new QStyleOptionTab answers."""
    one, other = self.one, self.other
    #  QStyleOptionTab::QStyleOptionTab()
    made = QStyleOptionTab()
    #  QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab &other)
    made = QStyleOptionTab(other)
    made = QStyleOptionTab(one)
    #  QStyleOptionTab::QStyleOptionTab(int version)
    made = QStyleOptionTab(2)
    made = QStyleOptionTab(3)
