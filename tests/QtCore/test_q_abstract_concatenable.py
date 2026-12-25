"""
TestQAbstractConcatenable asks each function of QAbstractConcatenable what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractConcatenable

from tests.charon_test import CharonTest


class TestQAbstractConcatenable(CharonTest):
  """The functions of QAbstractConcatenable."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractConcatenable()
    self.other = QAbstractConcatenable()

  def test_made(self) -> None:
    """What a new QAbstractConcatenable answers."""
    one, other = self.one, self.other
    #  QAbstractConcatenable::QAbstractConcatenable()
    made = QAbstractConcatenable()
    #  QAbstractConcatenable::QAbstractConcatenable(const
    #      QAbstractConcatenable &other)
    made = QAbstractConcatenable(other)
    made = QAbstractConcatenable(one)
