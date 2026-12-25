"""
TestQLinkedListData asks each function of QLinkedListData what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QLinkedListData

from tests.charon_test import CharonTest


class TestQLinkedListData(CharonTest):
  """The functions of QLinkedListData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLinkedListData()
    self.other = QLinkedListData()

  def test_made(self) -> None:
    """What a new QLinkedListData answers."""
    #  QLinkedListData::QLinkedListData()
    made = QLinkedListData()
