"""
TestDomProperty asks each function of DomProperty what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import DomProperty
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestDomProperty(CharonTest):
  """The functions of DomProperty."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DomProperty()
    self.other = DomProperty()

  def test_made(self) -> None:
    """What a new DomProperty answers."""
    #  DomProperty::DomProperty()
    made = DomProperty()
