"""
TestQWidgetItemV2 asks each function of QWidgetItemV2 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QWidget, QWidgetItemV2

from tests.charon_test import CharonTest


class TestQWidgetItemV2(CharonTest):
  """The functions of QWidgetItemV2."""

  __needed_application__ = QApplication


  def test_made(self) -> None:
    """What a new QWidgetItemV2 answers."""
    #  QWidgetItemV2::QWidgetItemV2(QWidget *widget)
    widget3 = QWidget()
    QWidgetItemV2(widget3)
    widget4 = QWidget()
    QWidgetItemV2(widget4)
