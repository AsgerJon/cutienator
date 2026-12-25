"""
TestQPropertyObserver asks each function of QPropertyObserver what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPropertyObserver

from tests.charon_test import CharonTest


class TestQPropertyObserver(CharonTest):
  """The functions of QPropertyObserver."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyObserver()
    self.other = QPropertyObserver()

  def test_made(self) -> None:
    """What a new QPropertyObserver answers."""
    #  QPropertyObserver::QPropertyObserver()
    made = QPropertyObserver()
