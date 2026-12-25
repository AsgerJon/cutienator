"""
TestQSharedData asks each function of QSharedData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSharedData

from tests.charon_test import CharonTest


class TestQSharedData(CharonTest):
  """The functions of QSharedData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSharedData()
    self.other = QSharedData()

  def test_made(self) -> None:
    """What a new QSharedData answers."""
    one, other = self.one, self.other
    #  QSharedData::QSharedData()
    made = QSharedData()
    #  QSharedData::QSharedData(const QSharedData &a0)
    made = QSharedData(other)
    made = QSharedData(one)
