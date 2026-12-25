"""
TestQStyleHintReturnVariant asks each function of QStyleHintReturnVariant
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleHintReturnVariant

from tests.charon_test import CharonTest


class TestQStyleHintReturnVariant(CharonTest):
  """The functions of QStyleHintReturnVariant."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleHintReturnVariant()
    self.other = QStyleHintReturnVariant()

  def test_made(self) -> None:
    """What a new QStyleHintReturnVariant answers."""
    one, other = self.one, self.other
    #  QStyleHintReturnVariant::QStyleHintReturnVariant()
    made = QStyleHintReturnVariant()
    #  QStyleHintReturnVariant::QStyleHintReturnVariant(const
    #      QStyleHintReturnVariant &other)
    made = QStyleHintReturnVariant(other)
    made = QStyleHintReturnVariant(one)
