"""
TestDomRect asks each function of DomRect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomRect
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomRect(CharonTest):
  """The functions of DomRect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomRect()
    self.other = DomRect()

  def test_made(self) -> None:
    """What a new DomRect answers."""
    #  DomRect::DomRect()
    made = DomRect()
