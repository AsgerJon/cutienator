"""
TestQAtomicInt asks each function of QAtomicInt what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAtomicInt

from tests.charon_test import CharonTest


class TestQAtomicInt(CharonTest):
  """The functions of QAtomicInt."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAtomicInt(2)
    self.other = QAtomicInt()

  def test_made(self) -> None:
    """What a new QAtomicInt answers."""
    one, other = self.one, self.other
    #  QAtomicInt::QAtomicInt(int value)
    made = QAtomicInt(2)
    made = QAtomicInt(3)
    made = QAtomicInt()
    #  QAtomicInt::QAtomicInt(const QAtomicInt &other)
    made = QAtomicInt(other)
    made = QAtomicInt(one)
