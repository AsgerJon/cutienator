"""
TestDomPoint asks each function of DomPoint what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomPoint
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomPoint(CharonTest):
  """The functions of DomPoint."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomPoint()
    self.other = DomPoint()

  def test_made(self) -> None:
    """What a new DomPoint answers."""
    #  DomPoint::DomPoint()
    made = DomPoint()
