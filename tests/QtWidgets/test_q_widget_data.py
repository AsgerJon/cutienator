"""
TestQWidgetData asks each function of QWidgetData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QWidgetData

from tests.charon_test import CharonTest


class TestQWidgetData(CharonTest):
  """The functions of QWidgetData."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWidgetData()
    self.other = QWidgetData()

  def test_made(self) -> None:
    """What a new QWidgetData answers."""
    one, other = self.one, self.other
    #  QWidgetData::QWidgetData()
    made = QWidgetData()
    #  QWidgetData::QWidgetData(const QWidgetData &other)
    made = QWidgetData(other)
    made = QWidgetData(one)
