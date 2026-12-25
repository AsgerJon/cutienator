"""
TestQBindingStatus asks each function of QBindingStatus what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBindingStatus

from tests.charon_test import CharonTest


class TestQBindingStatus(CharonTest):
  """The functions of QBindingStatus."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBindingStatus()
    self.other = QBindingStatus()

  def test_made(self) -> None:
    """What a new QBindingStatus answers."""
    one, other = self.one, self.other
    #  QBindingStatus::QBindingStatus()
    made = QBindingStatus()
    #  QBindingStatus::QBindingStatus(const QBindingStatus &other)
    made = QBindingStatus(other)
    made = QBindingStatus(one)
