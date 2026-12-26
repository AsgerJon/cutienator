"""
TestQStyleOptionToolButton asks each function of QStyleOptionToolButton what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionToolButton

from tests.charon_test import CharonTest


class TestQStyleOptionToolButton(CharonTest):
  """The functions of QStyleOptionToolButton."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionToolButton()
    self.other = QStyleOptionToolButton()

  def test_made(self) -> None:
    """What a new QStyleOptionToolButton answers."""
    one, other = self.one, self.other
    #  QStyleOptionToolButton::QStyleOptionToolButton()
    made = QStyleOptionToolButton()
    #  QStyleOptionToolButton::QStyleOptionToolButton(const
    #      QStyleOptionToolButton &other)
    made = QStyleOptionToolButton(other)
    made = QStyleOptionToolButton(one)
    #  QStyleOptionToolButton::QStyleOptionToolButton(int version)
    made = QStyleOptionToolButton(2)
    made = QStyleOptionToolButton(3)
