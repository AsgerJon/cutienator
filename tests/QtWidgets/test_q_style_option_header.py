"""
TestQStyleOptionHeader asks each function of QStyleOptionHeader what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionHeader

from tests.charon_test import CharonTest


class TestQStyleOptionHeader(CharonTest):
  """The functions of QStyleOptionHeader."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionHeader()
    self.other = QStyleOptionHeader()

  def test_made(self) -> None:
    """What a new QStyleOptionHeader answers."""
    one, other = self.one, self.other
    #  QStyleOptionHeader::QStyleOptionHeader()
    made = QStyleOptionHeader()
    #  QStyleOptionHeader::QStyleOptionHeader(const QStyleOptionHeader
    #      &other)
    made = QStyleOptionHeader(other)
    made = QStyleOptionHeader(one)
    #  QStyleOptionHeader::QStyleOptionHeader(int version)
    made = QStyleOptionHeader(2)
    made = QStyleOptionHeader(3)
