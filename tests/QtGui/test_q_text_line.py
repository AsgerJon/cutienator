"""
TestQTextLine asks each function of QTextLine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextLine

from tests.charon_test import CharonTest


class TestQTextLine(CharonTest):
  """The functions of QTextLine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextLine()
    self.other = QTextLine()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextLine::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_line_number(self) -> None:
    """What 'lineNumber' answers."""
    one, other = self.one, self.other
    #  int QTextLine::lineNumber() const
    self.assertAnswer(one.lineNumber(), 0)
    self.assertAnswer(other.lineNumber(), 0)

  def test_made(self) -> None:
    """What a new QTextLine answers."""
    one, other = self.one, self.other
    #  QTextLine::QTextLine()
    made = QTextLine()
    #  QTextLine::QTextLine(const QTextLine &other)
    made = QTextLine(other)
    made = QTextLine(one)
