"""
TestQStyleOptionViewItem asks each function of QStyleOptionViewItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionViewItem

from tests.charon_test import CharonTest


class TestQStyleOptionViewItem(CharonTest):
  """The functions of QStyleOptionViewItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionViewItem()
    self.other = QStyleOptionViewItem()

  def test_made(self) -> None:
    """What a new QStyleOptionViewItem answers."""
    one, other = self.one, self.other
    #  QStyleOptionViewItem::QStyleOptionViewItem()
    made = QStyleOptionViewItem()
    #  QStyleOptionViewItem::QStyleOptionViewItem(const QStyleOptionViewItem
    #      &other)
    made = QStyleOptionViewItem(other)
    made = QStyleOptionViewItem(one)
    #  QStyleOptionViewItem::QStyleOptionViewItem(int version)
    made = QStyleOptionViewItem(2)
    made = QStyleOptionViewItem(3)
