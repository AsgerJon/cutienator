"""
TestQStyleOptionFrame asks each function of QStyleOptionFrame what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionFrame

from tests.charon_test import CharonTest


class TestQStyleOptionFrame(CharonTest):
  """The functions of QStyleOptionFrame."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionFrame()
    self.other = QStyleOptionFrame()

  def test_made(self) -> None:
    """What a new QStyleOptionFrame answers."""
    one, other = self.one, self.other
    #  QStyleOptionFrame::QStyleOptionFrame()
    made = QStyleOptionFrame()
    #  QStyleOptionFrame::QStyleOptionFrame(const QStyleOptionFrame &other)
    made = QStyleOptionFrame(other)
    made = QStyleOptionFrame(one)
    #  QStyleOptionFrame::QStyleOptionFrame(int version)
    made = QStyleOptionFrame(2)
    made = QStyleOptionFrame(3)
