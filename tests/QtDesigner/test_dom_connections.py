"""
TestDomConnections asks each function of DomConnections what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomConnections
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomConnections(CharonTest):
  """The functions of DomConnections."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomConnections()
    self.other = DomConnections()

  def test_made(self) -> None:
    """What a new DomConnections answers."""
    #  DomConnections::DomConnections()
    made = DomConnections()
