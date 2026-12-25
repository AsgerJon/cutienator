"""
TestQLatin1StringMatcher asks each function of QLatin1StringMatcher what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1String, QLatin1StringMatcher, Qt

from tests.charon_test import CharonTest


class TestQLatin1StringMatcher(CharonTest):
  """The functions of QLatin1StringMatcher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLatin1StringMatcher()
    self.other = QLatin1StringMatcher()

  def test_pattern(self) -> None:
    """What 'pattern' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView QLatin1StringMatcher::pattern() const
    self.assertAnswer(one.pattern(), QLatin1String(''))
    self.assertAnswer(other.pattern(), QLatin1String(''))

  def test_case_sensitivity(self) -> None:
    """What 'caseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QLatin1StringMatcher::caseSensitivity() const
    self.assertAnswer(
        one.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_index_in(self) -> None:
    """What 'indexIn' answers."""
    one, other = self.one, self.other
    #  qsizetype QLatin1StringMatcher::indexIn(QLatin1StringView haystack,
    #      qsizetype from) const
    self.assertAnswer(one.indexIn(QLatin1String('Hello World'), 2), 2)
    self.assertAnswer(other.indexIn(QLatin1String('abcdefgh'), 3), 3)
    self.assertAnswer(one.indexIn(QLatin1String('Hello World')), 0)
    #  qsizetype QLatin1StringMatcher::indexIn(QStringView haystack,
    #      qsizetype from) const
    self.assertAnswer(one.indexIn('Hello World', 2), 2)
    self.assertAnswer(other.indexIn('abcdefgh', 3), 3)
    self.assertAnswer(one.indexIn('Hello World'), 0)

  def test_set_pattern(self) -> None:
    """What 'setPattern' answers."""
    one, other = self.one, self.other
    #  void QLatin1StringMatcher::setPattern(QLatin1StringView pattern)
    one.setPattern(QLatin1String('Hello World'))
    self.assertAnswer(one.pattern(), QLatin1String('Hello World'))
    other.setPattern(QLatin1String('abcdefgh'))
    self.assertAnswer(other.pattern(), QLatin1String('abcdefgh'))

  def test_set_case_sensitivity(self) -> None:
    """What 'setCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QLatin1StringMatcher::setCaseSensitivity(Qt::CaseSensitivity cs)
    one.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_made(self) -> None:
    """What a new QLatin1StringMatcher answers."""
    one, other = self.one, self.other
    #  QLatin1StringMatcher::QLatin1StringMatcher()
    made = QLatin1StringMatcher()
    #  QLatin1StringMatcher::QLatin1StringMatcher(QLatin1StringView pattern,
    #      Qt::CaseSensitivity cs)
    made = QLatin1StringMatcher(
        QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(made.pattern(), QLatin1String('Hello World'))
    made = QLatin1StringMatcher(
        QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(made.pattern(), QLatin1String('abcdefgh'))
    made = QLatin1StringMatcher(QLatin1String('Hello World'))
    self.assertAnswer(made.pattern(), QLatin1String('Hello World'))
    #  QLatin1StringMatcher::QLatin1StringMatcher(const QLatin1StringMatcher
    #      &other)
    made = QLatin1StringMatcher(other)
    made = QLatin1StringMatcher(one)
