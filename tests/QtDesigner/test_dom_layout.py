"""
TestDomLayout asks each function of DomLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomLayout
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomLayout(CharonTest):
  """The functions of DomLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomLayout()
    self.other = DomLayout()

  def test_made(self) -> None:
    """What a new DomLayout answers."""
    #  DomLayout::DomLayout()
    made = DomLayout()
