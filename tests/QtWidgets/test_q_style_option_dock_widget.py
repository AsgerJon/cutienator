"""
TestQStyleOptionDockWidget asks each function of QStyleOptionDockWidget what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionDockWidget

from tests.charon_test import CharonTest


class TestQStyleOptionDockWidget(CharonTest):
  """The functions of QStyleOptionDockWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionDockWidget()
    self.other = QStyleOptionDockWidget()

  def test_made(self) -> None:
    """What a new QStyleOptionDockWidget answers."""
    one, other = self.one, self.other
    #  QStyleOptionDockWidget::QStyleOptionDockWidget()
    made = QStyleOptionDockWidget()
    #  QStyleOptionDockWidget::QStyleOptionDockWidget(const
    #      QStyleOptionDockWidget &other)
    made = QStyleOptionDockWidget(other)
    made = QStyleOptionDockWidget(one)
    #  QStyleOptionDockWidget::QStyleOptionDockWidget(int version)
    made = QStyleOptionDockWidget(2)
    made = QStyleOptionDockWidget(3)
