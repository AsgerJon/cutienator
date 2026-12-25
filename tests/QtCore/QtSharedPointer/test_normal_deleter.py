"""
TestNormalDeleter asks each function of NormalDeleter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore.QtSharedPointer import NormalDeleter

from tests.charon_test import CharonTest


class TestNormalDeleter(CharonTest):
  """The functions of NormalDeleter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = NormalDeleter()
    self.other = NormalDeleter()

  def test_made(self) -> None:
    """What a new NormalDeleter answers."""
    one, other = self.one, self.other
    #  QtSharedPointer::NormalDeleter::NormalDeleter()
    made = NormalDeleter()
    #  QtSharedPointer::NormalDeleter::NormalDeleter(const
    #      QtSharedPointer::NormalDeleter &other)
    made = NormalDeleter(other)
    made = NormalDeleter(one)
