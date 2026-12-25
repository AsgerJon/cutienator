"""
TestQDesignerNewFormWidgetInterface asks each function of
QDesignerNewFormWidgetInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import QDesignerNewFormWidgetInterface
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQDesignerNewFormWidgetInterface(CharonTest):
  """The functions of QDesignerNewFormWidgetInterface."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerNewFormWidgetInterface::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QDesignerNewFormWidgetInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerNewFormWidgetInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerNewFormWidgetInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerNewFormWidgetInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')
