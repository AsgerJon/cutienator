"""
TestDomWidget asks each function of DomWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomWidget
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomWidget(CharonTest):
  """The functions of DomWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomWidget()
    self.other = DomWidget()

  def test_made(self) -> None:
    """What a new DomWidget answers."""
    #  DomWidget::DomWidget()
    made = DomWidget()
