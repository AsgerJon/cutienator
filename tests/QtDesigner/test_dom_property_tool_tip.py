"""
TestDomPropertyToolTip asks each function of DomPropertyToolTip what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomPropertyToolTip
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomPropertyToolTip(CharonTest):
  """The functions of DomPropertyToolTip."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomPropertyToolTip()
    self.other = DomPropertyToolTip()

  def test_made(self) -> None:
    """What a new DomPropertyToolTip answers."""
    #  DomPropertyToolTip::DomPropertyToolTip()
    made = DomPropertyToolTip()
