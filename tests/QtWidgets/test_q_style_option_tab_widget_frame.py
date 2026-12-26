"""
TestQStyleOptionTabWidgetFrame asks each function of
QStyleOptionTabWidgetFrame what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionTabWidgetFrame

from tests.charon_test import CharonTest


class TestQStyleOptionTabWidgetFrame(CharonTest):
  """The functions of QStyleOptionTabWidgetFrame."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionTabWidgetFrame()
    self.other = QStyleOptionTabWidgetFrame()

  def test_made(self) -> None:
    """What a new QStyleOptionTabWidgetFrame answers."""
    one, other = self.one, self.other
    #  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
    made = QStyleOptionTabWidgetFrame()
    #  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
    #      QStyleOptionTabWidgetFrame &other)
    made = QStyleOptionTabWidgetFrame(other)
    made = QStyleOptionTabWidgetFrame(one)
    #  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int version)
    made = QStyleOptionTabWidgetFrame(2)
    made = QStyleOptionTabWidgetFrame(3)
