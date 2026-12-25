"""
TestDomButtonGroup asks each function of DomButtonGroup what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomButtonGroup
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomButtonGroup(CharonTest):
  """The functions of DomButtonGroup."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomButtonGroup()
    self.other = DomButtonGroup()

  def test_made(self) -> None:
    """What a new DomButtonGroup answers."""
    #  DomButtonGroup::DomButtonGroup()
    made = DomButtonGroup()
