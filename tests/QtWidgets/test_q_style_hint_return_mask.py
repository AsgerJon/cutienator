"""
TestQStyleHintReturnMask asks each function of QStyleHintReturnMask what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleHintReturnMask

from tests.charon_test import CharonTest


class TestQStyleHintReturnMask(CharonTest):
  """The functions of QStyleHintReturnMask."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleHintReturnMask()
    self.other = QStyleHintReturnMask()

  def test_made(self) -> None:
    """What a new QStyleHintReturnMask answers."""
    one, other = self.one, self.other
    #  QStyleHintReturnMask::QStyleHintReturnMask()
    made = QStyleHintReturnMask()
    #  QStyleHintReturnMask::QStyleHintReturnMask(const QStyleHintReturnMask
    #      &other)
    made = QStyleHintReturnMask(other)
    made = QStyleHintReturnMask(one)
