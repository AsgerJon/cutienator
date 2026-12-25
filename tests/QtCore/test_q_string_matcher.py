"""
TestQStringMatcher asks each function of QStringMatcher what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringMatcher, Qt

from tests.charon_test import CharonTest


class TestQStringMatcher(CharonTest):
  """The functions of QStringMatcher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringMatcher()
    self.other = QStringMatcher()

  def test_index_in(self) -> None:
    """What 'indexIn' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringMatcher::indexIn(const QString &str, qsizetype from)
    #      const
    self.assertAnswer(one.indexIn('Hello World', 2), 2)
    self.assertAnswer(other.indexIn('abcdefgh', 3), 3)
    self.assertAnswer(one.indexIn('Hello World'), 0)

  def test_pattern(self) -> None:
    """What 'pattern' answers."""
    one, other = self.one, self.other
    #  QString QStringMatcher::pattern() const
    self.assertAnswer(one.pattern(), '')
    self.assertAnswer(other.pattern(), '')

  def test_pattern_view(self) -> None:
    """What 'patternView' answers."""
    one, other = self.one, self.other
    #  QStringView QStringMatcher::patternView() const
    self.assertAnswer(one.patternView(), '')
    self.assertAnswer(other.patternView(), '')

  def test_case_sensitivity(self) -> None:
    """What 'caseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QStringMatcher::caseSensitivity() const
    self.assertAnswer(
        one.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_set_pattern(self) -> None:
    """What 'setPattern' answers."""
    one, other = self.one, self.other
    #  void QStringMatcher::setPattern(const QString &pattern)
    one.setPattern('Hello World')
    self.assertAnswer(one.pattern(), 'Hello World')
    self.assertAnswer(one.patternView(), 'Hello World')
    other.setPattern('abcdefgh')
    self.assertAnswer(other.pattern(), 'abcdefgh')
    self.assertAnswer(other.patternView(), 'abcdefgh')

  def test_set_case_sensitivity(self) -> None:
    """What 'setCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QStringMatcher::setCaseSensitivity(Qt::CaseSensitivity cs)
    one.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_made(self) -> None:
    """What a new QStringMatcher answers."""
    one, other = self.one, self.other
    #  QStringMatcher::QStringMatcher()
    made = QStringMatcher()
    #  QStringMatcher::QStringMatcher(const QString &pattern,
    #      Qt::CaseSensitivity cs)
    made = QStringMatcher('Hello World', Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(made.pattern(), 'Hello World')
    self.assertAnswer(made.patternView(), 'Hello World')
    made = QStringMatcher('abcdefgh', Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(made.pattern(), 'abcdefgh')
    self.assertAnswer(made.patternView(), 'abcdefgh')
    made = QStringMatcher('Hello World')
    self.assertAnswer(made.pattern(), 'Hello World')
    self.assertAnswer(made.patternView(), 'Hello World')
    #  QStringMatcher::QStringMatcher(const QStringMatcher &other)
    made = QStringMatcher(other)
    made = QStringMatcher(one)
