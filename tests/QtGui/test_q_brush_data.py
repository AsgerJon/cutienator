"""
TestQBrushData asks each function of QBrushData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QBrushData, QGuiApplication

from tests.charon_test import CharonTest


class TestQBrushData(CharonTest):
  """The functions of QBrushData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBrushData()
    self.other = QBrushData()

  def test_made(self) -> None:
    """What a new QBrushData answers."""
    one, other = self.one, self.other
    #  QBrushData::QBrushData()
    made = QBrushData()
    #  QBrushData::QBrushData(const QBrushData &a0)
    made = QBrushData(other)
    made = QBrushData(one)
