"""
TestQAbstractTextDocumentLayout asks each function of
QAbstractTextDocumentLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QAbstractTextDocumentLayout, QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractTextDocumentLayout(CharonTest):
  """The functions of QAbstractTextDocumentLayout."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractTextDocumentLayout::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('Hello World', 'abcdefgh'),
        'Hello World')
