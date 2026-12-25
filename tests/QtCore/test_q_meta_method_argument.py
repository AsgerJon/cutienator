"""
TestQMetaMethodArgument asks each function of QMetaMethodArgument what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaMethodArgument

from tests.charon_test import CharonTest


class TestQMetaMethodArgument(CharonTest):
  """The functions of QMetaMethodArgument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaMethodArgument()
    self.other = QMetaMethodArgument()

  def test_made(self) -> None:
    """What a new QMetaMethodArgument answers."""
    one, other = self.one, self.other
    #  QMetaMethodArgument::QMetaMethodArgument()
    made = QMetaMethodArgument()
    #  QMetaMethodArgument::QMetaMethodArgument(const QMetaMethodArgument
    #      &other)
    made = QMetaMethodArgument(other)
    made = QMetaMethodArgument(one)
