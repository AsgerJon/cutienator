"""
TestQTextTable asks each function of QTextTable what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextDocument, QTextTable

from tests.charon_test import CharonTest


class TestQTextTable(CharonTest):
  """The functions of QTextTable."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextTable::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextTable.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextTable.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextTable.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextTable.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_made(self) -> None:
    """What a new QTextTable answers."""
    #  QTextTable::QTextTable(QTextDocument *doc)
    doc3 = QTextDocument()
    QTextTable(doc3)
    doc4 = QTextDocument()
    QTextTable(doc4)
