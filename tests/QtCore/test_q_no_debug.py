"""
TestQNoDebug asks each function of QNoDebug what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QNoDebug

from tests.charon_test import CharonTest


class TestQNoDebug(CharonTest):
  """The functions of QNoDebug."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNoDebug()
    self.other = QNoDebug()

  def test_made(self) -> None:
    """What a new QNoDebug answers."""
    one, other = self.one, self.other
    #  QNoDebug::QNoDebug()
    made = QNoDebug()
    #  QNoDebug::QNoDebug(const QNoDebug &other)
    made = QNoDebug(other)
    made = QNoDebug(one)
