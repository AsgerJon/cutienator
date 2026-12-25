"""
TestQGraphsThemeDirtyBitField asks each function of QGraphsThemeDirtyBitField
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGraphs import QGraphsThemeDirtyBitField
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQGraphsThemeDirtyBitField(CharonTest):
  """The functions of QGraphsThemeDirtyBitField."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphsThemeDirtyBitField()
    self.other = QGraphsThemeDirtyBitField()

  def test_made(self) -> None:
    """What a new QGraphsThemeDirtyBitField answers."""
    one, other = self.one, self.other
    #  QGraphsThemeDirtyBitField::QGraphsThemeDirtyBitField()
    made = QGraphsThemeDirtyBitField()
    #  QGraphsThemeDirtyBitField::QGraphsThemeDirtyBitField(const
    #      QGraphsThemeDirtyBitField &other)
    made = QGraphsThemeDirtyBitField(other)
    made = QGraphsThemeDirtyBitField(one)
