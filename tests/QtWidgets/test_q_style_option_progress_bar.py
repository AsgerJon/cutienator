"""
TestQStyleOptionProgressBar asks each function of QStyleOptionProgressBar
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionProgressBar

from tests.charon_test import CharonTest


class TestQStyleOptionProgressBar(CharonTest):
  """The functions of QStyleOptionProgressBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionProgressBar()
    self.other = QStyleOptionProgressBar()

  def test_made(self) -> None:
    """What a new QStyleOptionProgressBar answers."""
    one, other = self.one, self.other
    #  QStyleOptionProgressBar::QStyleOptionProgressBar()
    made = QStyleOptionProgressBar()
    #  QStyleOptionProgressBar::QStyleOptionProgressBar(const
    #      QStyleOptionProgressBar &other)
    made = QStyleOptionProgressBar(other)
    made = QStyleOptionProgressBar(one)
    #  QStyleOptionProgressBar::QStyleOptionProgressBar(int version)
    made = QStyleOptionProgressBar(2)
    made = QStyleOptionProgressBar(3)
