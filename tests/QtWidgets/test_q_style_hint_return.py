"""
TestQStyleHintReturn asks each function of QStyleHintReturn what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleHintReturn

from tests.charon_test import CharonTest


class TestQStyleHintReturn(CharonTest):
  """The functions of QStyleHintReturn."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleHintReturn(2, 3)
    self.other = QStyleHintReturn()

  def test_made(self) -> None:
    """What a new QStyleHintReturn answers."""
    one, other = self.one, self.other
    #  QStyleHintReturn::QStyleHintReturn(int version, int type)
    made = QStyleHintReturn(2, 3)
    made = QStyleHintReturn(3, 5)
    made = QStyleHintReturn()
    made = QStyleHintReturn(2)
    #  QStyleHintReturn::QStyleHintReturn(const QStyleHintReturn &other)
    made = QStyleHintReturn(other)
    made = QStyleHintReturn(one)
