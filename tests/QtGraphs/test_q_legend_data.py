"""
TestQLegendData asks each function of QLegendData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGraphs import QLegendData
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLegendData(CharonTest):
  """The functions of QLegendData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLegendData()
    self.other = QLegendData()

  def test_made(self) -> None:
    """What a new QLegendData answers."""
    one, other = self.one, self.other
    #  QLegendData::QLegendData()
    made = QLegendData()
    #  QLegendData::QLegendData(const QLegendData &other)
    made = QLegendData(other)
    made = QLegendData(one)
