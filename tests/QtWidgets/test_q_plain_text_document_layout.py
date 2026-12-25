"""
TestQPlainTextDocumentLayout asks each function of QPlainTextDocumentLayout
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QTextDocument
from cutienator.QtWidgets import QApplication, QPlainTextDocumentLayout

from tests.charon_test import CharonTest


class TestQPlainTextDocumentLayout(CharonTest):
  """The functions of QPlainTextDocumentLayout."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlainTextDocumentLayout::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_made(self) -> None:
    """What a new QPlainTextDocumentLayout answers."""
    #  QPlainTextDocumentLayout::QPlainTextDocumentLayout(QTextDocument
    #      *document)
    document3 = QTextDocument()
    QPlainTextDocumentLayout(document3)
    document4 = QTextDocument()
    QPlainTextDocumentLayout(document4)
