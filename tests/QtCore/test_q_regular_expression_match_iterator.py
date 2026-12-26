"""
TestQRegularExpressionMatchIterator asks each function of
QRegularExpressionMatchIterator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRegularExpression, QRegularExpressionMatch
from cutienator.QtCore import QRegularExpressionMatchIterator

from tests.charon_test import CharonTest


class TestQRegularExpressionMatchIterator(CharonTest):
  """The functions of QRegularExpressionMatchIterator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRegularExpressionMatchIterator()
    self.other = QRegularExpressionMatchIterator()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QRegularExpressionMatchIterator::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_has_next(self) -> None:
    """What 'hasNext' answers."""
    one, other = self.one, self.other
    #  bool QRegularExpressionMatchIterator::hasNext() const
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(other.hasNext(), False)

  def test_peek_next(self) -> None:
    """What 'peekNext' answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatch QRegularExpressionMatchIterator::peekNext()
    #      const
    given = one.peekNext()
    self.assertIs(type(given), QRegularExpressionMatch)
    given = other.peekNext()
    self.assertIs(type(given), QRegularExpressionMatch)

  def test_regular_expression(self) -> None:
    """What 'regularExpression' answers."""
    one, other = self.one, self.other
    #  QRegularExpression
    #      QRegularExpressionMatchIterator::regularExpression() const
    self.assertAnswer(
        one.regularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.regularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_match_type(self) -> None:
    """What 'matchType' answers."""
    one, other = self.one, self.other
    #  QRegularExpression::MatchType
    #      QRegularExpressionMatchIterator::matchType() const
    self.assertAnswer(one.matchType(), QRegularExpression.MatchType.NoMatch)
    self.assertAnswer(
        other.matchType(), QRegularExpression.MatchType.NoMatch)

  def test_match_options(self) -> None:
    """What 'matchOptions' answers."""
    one, other = self.one, self.other
    #  QRegularExpression::MatchOptions
    #      QRegularExpressionMatchIterator::matchOptions() const
    self.assertAnswer(
        one.matchOptions(), QRegularExpression.MatchOptions.NoMatchOption)
    self.assertAnswer(
        other.matchOptions(), QRegularExpression.MatchOptions.NoMatchOption)

  def test_made(self) -> None:
    """What a new QRegularExpressionMatchIterator answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatchIterator::QRegularExpressionMatchIterator()
    made = QRegularExpressionMatchIterator()
    #  QRegularExpressionMatchIterator::QRegularExpressionMatchIterator(const
    #      QRegularExpressionMatchIterator &iterator)
    made = QRegularExpressionMatchIterator(other)
    made = QRegularExpressionMatchIterator(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QRegularExpressionMatchIterator::swap(
    #      QRegularExpressionMatchIterator &other)
    one.swap(other)
    other.swap(one)

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatch QRegularExpressionMatchIterator::next()
    given = one.next()
    self.assertIs(type(given), QRegularExpressionMatch)
    given = other.next()
    self.assertIs(type(given), QRegularExpressionMatch)
