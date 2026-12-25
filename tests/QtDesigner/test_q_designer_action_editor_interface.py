"""
TestQDesignerActionEditorInterface asks each function of
QDesignerActionEditorInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDesigner import QDesignerActionEditorInterface
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQDesignerActionEditorInterface(CharonTest):
  """The functions of QDesignerActionEditorInterface."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerActionEditorInterface::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QDesignerActionEditorInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerActionEditorInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerActionEditorInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerActionEditorInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')
