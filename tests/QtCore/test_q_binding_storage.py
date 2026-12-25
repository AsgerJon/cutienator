"""
TestQBindingStorage asks each function of QBindingStorage what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBindingStorage

from tests.charon_test import CharonTest


class TestQBindingStorage(CharonTest):
  """The functions of QBindingStorage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBindingStorage()
    self.other = QBindingStorage()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QBindingStorage::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_made(self) -> None:
    """What a new QBindingStorage answers."""
    one, other = self.one, self.other
    #  QBindingStorage::QBindingStorage()
    made = QBindingStorage()
    #  QBindingStorage::QBindingStorage(const QBindingStorage &other)
    made = QBindingStorage(other)
    made = QBindingStorage(one)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QBindingStorage::isEmpty()
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)
