"""
TestQFormDataPartBuilder asks each function of QFormDataPartBuilder what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QFormDataPartBuilder

from tests.charon_test import CharonTest


class TestQFormDataPartBuilder(CharonTest):
  """The functions of QFormDataPartBuilder."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFormDataPartBuilder()
    self.other = QFormDataPartBuilder()

  def test_made(self) -> None:
    """What a new QFormDataPartBuilder answers."""
    one, other = self.one, self.other
    #  QFormDataPartBuilder::QFormDataPartBuilder()
    made = QFormDataPartBuilder()
    #  QFormDataPartBuilder::QFormDataPartBuilder(const QFormDataPartBuilder
    #      &other)
    made = QFormDataPartBuilder(other)
    made = QFormDataPartBuilder(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFormDataPartBuilder::swap(QFormDataPartBuilder &other)
    one.swap(other)
    other.swap(one)
