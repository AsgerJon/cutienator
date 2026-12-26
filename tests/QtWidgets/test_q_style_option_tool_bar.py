"""
TestQStyleOptionToolBar asks each function of QStyleOptionToolBar what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionToolBar

from tests.charon_test import CharonTest


class TestQStyleOptionToolBar(CharonTest):
  """The functions of QStyleOptionToolBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionToolBar()
    self.other = QStyleOptionToolBar()

  def test_made(self) -> None:
    """What a new QStyleOptionToolBar answers."""
    one, other = self.one, self.other
    #  QStyleOptionToolBar::QStyleOptionToolBar()
    made = QStyleOptionToolBar()
    #  QStyleOptionToolBar::QStyleOptionToolBar(const QStyleOptionToolBar
    #      &other)
    made = QStyleOptionToolBar(other)
    made = QStyleOptionToolBar(one)
    #  QStyleOptionToolBar::QStyleOptionToolBar(int version)
    made = QStyleOptionToolBar(2)
    made = QStyleOptionToolBar(3)
