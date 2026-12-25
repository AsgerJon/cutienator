"""
TestDomGradient asks each function of DomGradient what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomGradient
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomGradient(CharonTest):
  """The functions of DomGradient."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomGradient()
    self.other = DomGradient()

  def test_made(self) -> None:
    """What a new DomGradient answers."""
    #  DomGradient::DomGradient()
    made = DomGradient()
