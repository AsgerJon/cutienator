"""
TestQStyleOptionRubberBand asks each function of QStyleOptionRubberBand what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionRubberBand

from tests.charon_test import CharonTest


class TestQStyleOptionRubberBand(CharonTest):
  """The functions of QStyleOptionRubberBand."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionRubberBand()
    self.other = QStyleOptionRubberBand()

  def test_made(self) -> None:
    """What a new QStyleOptionRubberBand answers."""
    one, other = self.one, self.other
    #  QStyleOptionRubberBand::QStyleOptionRubberBand()
    made = QStyleOptionRubberBand()
    #  QStyleOptionRubberBand::QStyleOptionRubberBand(const
    #      QStyleOptionRubberBand &other)
    made = QStyleOptionRubberBand(other)
    made = QStyleOptionRubberBand(one)
    #  QStyleOptionRubberBand::QStyleOptionRubberBand(int version)
    made = QStyleOptionRubberBand(2)
    made = QStyleOptionRubberBand(3)
