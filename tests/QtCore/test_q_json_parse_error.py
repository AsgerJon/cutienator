"""
TestQJsonParseError asks each function of QJsonParseError what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QJsonParseError

from tests.charon_test import CharonTest


class TestQJsonParseError(CharonTest):
  """The functions of QJsonParseError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJsonParseError()
    self.other = QJsonParseError()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QJsonParseError::errorString() const
    self.assertAnswer(one.errorString(), 'no error occurred')
    self.assertAnswer(other.errorString(), 'no error occurred')

  def test_made(self) -> None:
    """What a new QJsonParseError answers."""
    one, other = self.one, self.other
    #  QJsonParseError::QJsonParseError()
    made = QJsonParseError()
    #  QJsonParseError::QJsonParseError(const QJsonParseError &other)
    made = QJsonParseError(other)
    made = QJsonParseError(one)
