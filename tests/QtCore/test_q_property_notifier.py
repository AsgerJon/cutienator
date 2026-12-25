"""
TestQPropertyNotifier asks each function of QPropertyNotifier what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPropertyNotifier

from tests.charon_test import CharonTest


class TestQPropertyNotifier(CharonTest):
  """The functions of QPropertyNotifier."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyNotifier()
    self.other = QPropertyNotifier()

  def test_made(self) -> None:
    """What a new QPropertyNotifier answers."""
    #  QPropertyNotifier::QPropertyNotifier()
    made = QPropertyNotifier()
