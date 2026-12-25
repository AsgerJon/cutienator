"""
TestQJSValueIterator asks each function of QJSValueIterator what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSValue, QJSValueIterator

from tests.charon_test import CharonTest


class TestQJSValueIterator(CharonTest):
  """The functions of QJSValueIterator."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSValueIterator(
        QJSValue(QJSValue.SpecialValue.UndefinedValue))
    self.other = QJSValueIterator(QJSValue())

  def test_has_next(self) -> None:
    """What 'hasNext' answers."""
    one, other = self.one, self.other
    #  bool QJSValueIterator::hasNext() const
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(other.hasNext(), False)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QJSValueIterator::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QJSValue QJSValueIterator::value() const
    given = one.value()
    self.assertIs(type(given), QJSValue)
    given = other.value()
    self.assertIs(type(given), QJSValue)

  def test_made(self) -> None:
    """What a new QJSValueIterator answers."""
    #  QJSValueIterator::QJSValueIterator(const QJSValue &value)
    made = QJSValueIterator(QJSValue(QJSValue.SpecialValue.UndefinedValue))
    made = QJSValueIterator(QJSValue())

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  bool QJSValueIterator::next()
    self.assertAnswer(one.next(), False)
    self.assertAnswer(other.next(), False)
