"""
TestQProcessTaskDeleter asks each function of QProcessTaskDeleter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import QProcessTaskDeleter

from tests.charon_test import CharonTest


class TestQProcessTaskDeleter(CharonTest):
  """The functions of QProcessTaskDeleter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProcessTaskDeleter()
    self.other = QProcessTaskDeleter()

  def test_made(self) -> None:
    """What a new QProcessTaskDeleter answers."""
    one, other = self.one, self.other
    #  QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter()
    made = QProcessTaskDeleter()
    #  QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter(const
    #      QtTaskTree::QProcessTaskDeleter &other)
    made = QProcessTaskDeleter(other)
    made = QProcessTaskDeleter(one)
