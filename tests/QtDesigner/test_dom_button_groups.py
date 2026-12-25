"""
TestDomButtonGroups asks each function of DomButtonGroups what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomButtonGroups
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomButtonGroups(CharonTest):
  """The functions of DomButtonGroups."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomButtonGroups()
    self.other = DomButtonGroups()

  def test_made(self) -> None:
    """What a new DomButtonGroups answers."""
    #  DomButtonGroups::DomButtonGroups()
    made = DomButtonGroups()
