"""
TestQCborValueConstRef asks each function of QCborValueConstRef what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCborValueConstRef

from tests.charon_test import CharonTest


class TestQCborValueConstRef(CharonTest):
  """The functions of QCborValueConstRef."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborValueConstRef()
    self.other = QCborValueConstRef()

  def test_made(self) -> None:
    """What a new QCborValueConstRef answers."""
    one, other = self.one, self.other
    #  QCborValueConstRef::QCborValueConstRef(const QCborValueConstRef &a0)
    made = QCborValueConstRef(other)
    made = QCborValueConstRef(one)
    #  QCborValueConstRef::QCborValueConstRef()
    made = QCborValueConstRef()
