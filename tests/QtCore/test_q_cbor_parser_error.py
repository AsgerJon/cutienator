"""
TestQCborParserError asks each function of QCborParserError what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCborParserError

from tests.charon_test import CharonTest


class TestQCborParserError(CharonTest):
  """The functions of QCborParserError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborParserError()
    self.other = QCborParserError()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QCborParserError::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_made(self) -> None:
    """What a new QCborParserError answers."""
    one, other = self.one, self.other
    #  QCborParserError::QCborParserError()
    made = QCborParserError()
    #  QCborParserError::QCborParserError(const QCborParserError &other)
    made = QCborParserError(other)
    made = QCborParserError(one)
