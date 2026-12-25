"""
TestQContiguousCacheData asks each function of QContiguousCacheData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QContiguousCacheData

from tests.charon_test import CharonTest


class TestQContiguousCacheData(CharonTest):
  """The functions of QContiguousCacheData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QContiguousCacheData()
    self.other = QContiguousCacheData()

  def test_made(self) -> None:
    """What a new QContiguousCacheData answers."""
    #  QContiguousCacheData::QContiguousCacheData()
    made = QContiguousCacheData()
