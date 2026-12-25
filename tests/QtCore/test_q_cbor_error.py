"""
TestQCborError asks each function of QCborError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCborError

from tests.charon_test import CharonTest


class TestQCborError(CharonTest):
  """The functions of QCborError."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborError()
    self.other = QCborError()

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QCborError::toString() const
    self.assertAnswer(one.toString(), '')
    self.assertAnswer(other.toString(), '')

  def test_made(self) -> None:
    """What a new QCborError answers."""
    one, other = self.one, self.other
    #  QCborError::QCborError()
    made = QCborError()
    #  QCborError::QCborError(const QCborError &other)
    made = QCborError(other)
    made = QCborError(one)
