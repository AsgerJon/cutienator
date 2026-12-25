"""
TestQMethodRawArguments asks each function of QMethodRawArguments what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMethodRawArguments

from tests.charon_test import CharonTest


class TestQMethodRawArguments(CharonTest):
  """The functions of QMethodRawArguments."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMethodRawArguments()
    self.other = QMethodRawArguments()

  def test_made(self) -> None:
    """What a new QMethodRawArguments answers."""
    one, other = self.one, self.other
    #  QMethodRawArguments::QMethodRawArguments()
    made = QMethodRawArguments()
    #  QMethodRawArguments::QMethodRawArguments(const QMethodRawArguments
    #      &other)
    made = QMethodRawArguments(other)
    made = QMethodRawArguments(one)
