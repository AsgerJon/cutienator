"""
TestQDesignerWidgetBoxInterface asks each function of
QDesignerWidgetBoxInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import QDesignerWidgetBoxInterface
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQDesignerWidgetBoxInterface(CharonTest):
  """The functions of QDesignerWidgetBoxInterface."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerWidgetBoxInterface::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QDesignerWidgetBoxInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerWidgetBoxInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerWidgetBoxInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerWidgetBoxInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')
