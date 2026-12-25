"""
TestQJSListForInIterator asks each function of QJSListForInIterator what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSListForInIterator

from tests.charon_test import CharonTest


class TestQJSListForInIterator(CharonTest):
  """The functions of QJSListForInIterator."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSListForInIterator()
    self.other = QJSListForInIterator()

  def test_has_next(self) -> None:
    """What 'hasNext' answers."""
    one, other = self.one, self.other
    #  bool QJSListForInIterator::hasNext() const
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(other.hasNext(), False)

  def test_made(self) -> None:
    """What a new QJSListForInIterator answers."""
    one, other = self.one, self.other
    #  QJSListForInIterator::QJSListForInIterator()
    made = QJSListForInIterator()
    #  QJSListForInIterator::QJSListForInIterator(const QJSListForInIterator
    #      &other)
    made = QJSListForInIterator(other)
    made = QJSListForInIterator(one)

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  qsizetype QJSListForInIterator::next()
    self.assertAnswer(one.next(), 0)
    self.assertAnswer(other.next(), 0)
