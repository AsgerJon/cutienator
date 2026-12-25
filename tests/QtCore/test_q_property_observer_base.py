"""
TestQPropertyObserverBase asks each function of QPropertyObserverBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPropertyObserverBase

from tests.charon_test import CharonTest


class TestQPropertyObserverBase(CharonTest):
  """The functions of QPropertyObserverBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyObserverBase()
    self.other = QPropertyObserverBase()

  def test_made(self) -> None:
    """What a new QPropertyObserverBase answers."""
    one, other = self.one, self.other
    #  QPropertyObserverBase::QPropertyObserverBase()
    made = QPropertyObserverBase()
    #  QPropertyObserverBase::QPropertyObserverBase(const
    #      QPropertyObserverBase &other)
    made = QPropertyObserverBase(other)
    made = QPropertyObserverBase(one)
