"""
TestQWidgetItem asks each function of QWidgetItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QWidget, QWidgetItem

from tests.charon_test import CharonTest


class TestQWidgetItem(CharonTest):
  """The functions of QWidgetItem."""

  __needed_application__ = QApplication


  def test_made(self) -> None:
    """What a new QWidgetItem answers."""
    #  QWidgetItem::QWidgetItem(QWidget *w)
    w3 = QWidget()
    QWidgetItem(w3)
    w4 = QWidget()
    QWidgetItem(w4)
