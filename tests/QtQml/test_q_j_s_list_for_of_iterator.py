"""
TestQJSListForOfIterator asks each function of QJSListForOfIterator what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSListForOfIterator

from tests.charon_test import CharonTest


class TestQJSListForOfIterator(CharonTest):
  """The functions of QJSListForOfIterator."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSListForOfIterator()
    self.other = QJSListForOfIterator()

  def test_made(self) -> None:
    """What a new QJSListForOfIterator answers."""
    one, other = self.one, self.other
    #  QJSListForOfIterator::QJSListForOfIterator()
    made = QJSListForOfIterator()
    #  QJSListForOfIterator::QJSListForOfIterator(const QJSListForOfIterator
    #      &other)
    made = QJSListForOfIterator(other)
    made = QJSListForOfIterator(one)

  def test_init(self) -> None:
    """What 'init' answers."""
    one, other = self.one, self.other
    #  void QJSListForOfIterator::init()
    one.init()
    other.init()
