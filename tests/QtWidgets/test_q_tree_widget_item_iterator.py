"""
TestQTreeWidgetItemIterator asks each function of QTreeWidgetItemIterator
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QTreeWidget
from cutienator.QtWidgets import QTreeWidgetItemIterator

from tests.charon_test import CharonTest


class TestQTreeWidgetItemIterator(CharonTest):
  """The functions of QTreeWidgetItemIterator."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTreeWidgetItemIterator(
        QTreeWidget(), QTreeWidgetItemIterator.IteratorFlags.Hidden)
    self.other = QTreeWidgetItemIterator(QTreeWidget())

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator+=(int n)
    one += 2
    other += 3

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator-=(int n)
    one -= 2
    other -= 3

  def test_made(self) -> None:
    """What a new QTreeWidgetItemIterator answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(const
    #      QTreeWidgetItemIterator &it)
    made = QTreeWidgetItemIterator(other)
    made = QTreeWidgetItemIterator(one)
    #  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidget *widget,
    #      IteratorFlags flags)
    widget3 = QTreeWidget()
    made = QTreeWidgetItemIterator(
        widget3, QTreeWidgetItemIterator.IteratorFlags.Hidden)
    widget4 = QTreeWidget()
    made = QTreeWidgetItemIterator(
        widget4, QTreeWidgetItemIterator.IteratorFlags.UserFlag)
    widget5 = QTreeWidget()
    made = QTreeWidgetItemIterator(widget5)
