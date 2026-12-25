"""
TestQHashDummyValue asks each function of QHashDummyValue what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHashDummyValue

from tests.charon_test import CharonTest


class TestQHashDummyValue(CharonTest):
  """The functions of QHashDummyValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHashDummyValue()
    self.other = QHashDummyValue()

  def test_made(self) -> None:
    """What a new QHashDummyValue answers."""
    one, other = self.one, self.other
    #  QHashDummyValue::QHashDummyValue()
    made = QHashDummyValue()
    #  QHashDummyValue::QHashDummyValue(const QHashDummyValue &other)
    made = QHashDummyValue(other)
    made = QHashDummyValue(one)
