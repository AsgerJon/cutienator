"""
TestQStyleOptionSlider asks each function of QStyleOptionSlider what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionSlider

from tests.charon_test import CharonTest


class TestQStyleOptionSlider(CharonTest):
  """The functions of QStyleOptionSlider."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionSlider()
    self.other = QStyleOptionSlider()

  def test_made(self) -> None:
    """What a new QStyleOptionSlider answers."""
    one, other = self.one, self.other
    #  QStyleOptionSlider::QStyleOptionSlider()
    made = QStyleOptionSlider()
    #  QStyleOptionSlider::QStyleOptionSlider(const QStyleOptionSlider
    #      &other)
    made = QStyleOptionSlider(other)
    made = QStyleOptionSlider(one)
    #  QStyleOptionSlider::QStyleOptionSlider(int version)
    made = QStyleOptionSlider(2)
    made = QStyleOptionSlider(3)
