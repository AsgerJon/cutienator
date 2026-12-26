"""
TestQException asks each function of QException what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QException

from tests.charon_test import CharonTest


class TestQException(CharonTest):
  """The functions of QException."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QException()
    self.other = QException()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QException *QException::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_made(self) -> None:
    """What a new QException answers."""
    one, other = self.one, self.other
    #  QException::QException()
    made = QException()
    #  QException::QException(const QException &a0)
    made = QException(other)
    made = QException(one)

class TestQExceptionOfQt(TestQException):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
