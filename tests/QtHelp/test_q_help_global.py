"""
TestQHelpGlobal asks each function of QHelpGlobal what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtHelp import QHelpGlobal
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpGlobal(CharonTest):
  """The functions of QHelpGlobal."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpGlobal()
    self.other = QHelpGlobal()

  def test_document_title(self) -> None:
    """What 'documentTitle' answers."""
    #  QString QHelpGlobal::documentTitle(const QString &content)
    self.assertAnswer(QHelpGlobal.documentTitle('Hello World'), 'Untitled')
    self.assertAnswer(QHelpGlobal.documentTitle('abcdefgh'), 'Untitled')

  def test_made(self) -> None:
    """What a new QHelpGlobal answers."""
    one, other = self.one, self.other
    #  QHelpGlobal::QHelpGlobal()
    made = QHelpGlobal()
    #  QHelpGlobal::QHelpGlobal(const QHelpGlobal &other)
    made = QHelpGlobal(other)
    made = QHelpGlobal(one)
