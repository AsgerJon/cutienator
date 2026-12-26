"""
TestQHttpHeaderRangeSpec asks each function of QHttpHeaderRangeSpec what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QHttpHeaderRangeSpec

from tests.charon_test import CharonTest


class TestQHttpHeaderRangeSpec(CharonTest):
  """The functions of QHttpHeaderRangeSpec."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpHeaderRangeSpec()
    self.other = QHttpHeaderRangeSpec()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QHttpHeaderRangeSpec::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QHttpHeaderRangeSpec &range)
    self.assertAnswer(self.debugged(one), 'QHttpHeaderRangeSpec(bytes=-) ')
    self.assertAnswer(self.debugged(other), 'QHttpHeaderRangeSpec(bytes=-) ')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QHttpHeaderRangeSpec &lhs, const
    #      QHttpHeaderRangeSpec &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QHttpHeaderRangeSpec(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QHttpHeaderRangeSpec &lhs, const
    #      QHttpHeaderRangeSpec &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QHttpHeaderRangeSpec(), False)

  def test_made(self) -> None:
    """What a new QHttpHeaderRangeSpec answers."""
    one, other = self.one, self.other
    #  QHttpHeaderRangeSpec::QHttpHeaderRangeSpec()
    made = QHttpHeaderRangeSpec()
    #  QHttpHeaderRangeSpec::QHttpHeaderRangeSpec(const QHttpHeaderRangeSpec
    #      &other)
    made = QHttpHeaderRangeSpec(other)
    made = QHttpHeaderRangeSpec(one)
