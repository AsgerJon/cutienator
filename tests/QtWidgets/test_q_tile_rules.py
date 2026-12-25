"""
TestQTileRules asks each function of QTileRules what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QApplication, QTileRules

from tests.charon_test import CharonTest


class TestQTileRules(CharonTest):
  """The functions of QTileRules."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTileRules(Qt.TileRule.RepeatTile, Qt.TileRule.RoundTile)
    self.other = QTileRules()

  def test_made(self) -> None:
    """What a new QTileRules answers."""
    one, other = self.one, self.other
    #  QTileRules::QTileRules(Qt::TileRule horizontalRule, Qt::TileRule
    #      verticalRule)
    made = QTileRules(Qt.TileRule.RepeatTile, Qt.TileRule.RoundTile)
    made = QTileRules(Qt.TileRule.RoundTile, Qt.TileRule.RepeatTile)
    #  QTileRules::QTileRules(Qt::TileRule rule)
    made = QTileRules(Qt.TileRule.RepeatTile)
    made = QTileRules(Qt.TileRule.RoundTile)
    made = QTileRules()
    #  QTileRules::QTileRules(const QTileRules &other)
    made = QTileRules(other)
    made = QTileRules(one)
