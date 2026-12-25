"""
TestDomConnectionHints asks each function of DomConnectionHints what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomConnectionHints
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomConnectionHints(CharonTest):
  """The functions of DomConnectionHints."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomConnectionHints()
    self.other = DomConnectionHints()

  def test_made(self) -> None:
    """What a new DomConnectionHints answers."""
    #  DomConnectionHints::DomConnectionHints()
    made = DomConnectionHints()
