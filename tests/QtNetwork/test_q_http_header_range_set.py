"""
TestQHttpHeaderRangeSet asks each function of QHttpHeaderRangeSet what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QHttpHeaderRangeSet

from tests.charon_test import CharonTest


class TestQHttpHeaderRangeSet(CharonTest):
  """The functions of QHttpHeaderRangeSet."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpHeaderRangeSet()
    self.other = QHttpHeaderRangeSet()

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QHttpHeaderRangeSet &ranges)
    self.assertAnswer(self.debugged(one), 'QHttpHeaderRangeSet(bytes=) ')
    self.assertAnswer(self.debugged(other), 'QHttpHeaderRangeSet(bytes=) ')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QHttpHeaderRangeSet &lhs, const
    #      QHttpHeaderRangeSet &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHttpHeaderRangeSet(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QHttpHeaderRangeSet &lhs, const
    #      QHttpHeaderRangeSet &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHttpHeaderRangeSet(), False)

  def test_made(self) -> None:
    """What a new QHttpHeaderRangeSet answers."""
    one, other = self.one, self.other
    #  QHttpHeaderRangeSet::QHttpHeaderRangeSet()
    made = QHttpHeaderRangeSet()
    #  QHttpHeaderRangeSet::QHttpHeaderRangeSet(const QHttpHeaderRangeSet
    #      &other)
    made = QHttpHeaderRangeSet(other)
    made = QHttpHeaderRangeSet(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaderRangeSet::swap(QHttpHeaderRangeSet &other)
    one.swap(other)
    other.swap(one)
