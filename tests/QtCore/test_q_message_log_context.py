"""
TestQMessageLogContext asks each function of QMessageLogContext what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMessageLogContext

from tests.charon_test import CharonTest


class TestQMessageLogContext(CharonTest):
  """The functions of QMessageLogContext."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMessageLogContext('Hello World', 2, 'abcdefgh', 'x=1; y=2')
    self.other = QMessageLogContext()

  def test_made(self) -> None:
    """What a new QMessageLogContext answers."""
    #  QMessageLogContext::QMessageLogContext()
    made = QMessageLogContext()
    #  QMessageLogContext::QMessageLogContext(const char *fileName, int
    #      lineNumber, const char *functionName, const char *categoryName)
    made = QMessageLogContext('Hello World', 2, 'abcdefgh', 'x=1; y=2')
    made = QMessageLogContext('abcdefgh', 3, 'x=1; y=2', 'Hello World')
