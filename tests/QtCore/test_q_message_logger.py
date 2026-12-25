"""
TestQMessageLogger asks each function of QMessageLogger what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMessageLogger

from tests.charon_test import CharonTest


class TestQMessageLogger(CharonTest):
  """The functions of QMessageLogger."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMessageLogger()
    self.other = QMessageLogger()

  def test_made(self) -> None:
    """What a new QMessageLogger answers."""
    #  QMessageLogger::QMessageLogger()
    made = QMessageLogger()
    #  QMessageLogger::QMessageLogger(const char *file, int line, const char
    #      *function)
    made = QMessageLogger('Hello World', 2, 'abcdefgh')
    made = QMessageLogger('abcdefgh', 3, 'x=1; y=2')
    #  QMessageLogger::QMessageLogger(const char *file, int line, const char
    #      *function, const char *category)
    made = QMessageLogger('Hello World', 2, 'abcdefgh', 'x=1; y=2')
    made = QMessageLogger('abcdefgh', 3, 'x=1; y=2', 'Hello World')
