"""
TestQSyntaxHighlighter asks each function of QSyntaxHighlighter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QSyntaxHighlighter

from tests.charon_test import CharonTest


class TestQSyntaxHighlighter(CharonTest):
  """The functions of QSyntaxHighlighter."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSyntaxHighlighter::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSyntaxHighlighter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSyntaxHighlighter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSyntaxHighlighter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSyntaxHighlighter.tr('Hello World', 'abcdefgh'), 'Hello World')
