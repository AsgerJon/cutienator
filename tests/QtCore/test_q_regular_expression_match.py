"""
TestQRegularExpressionMatch asks each function of QRegularExpressionMatch
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRegularExpression, QRegularExpressionMatch
from cutienator.QtCore import QStringList

from tests.charon_test import CharonTest


class TestQRegularExpressionMatch(CharonTest):
  """The functions of QRegularExpressionMatch."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRegularExpression('l+(o)').match('Hello World')
    self.other = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')

  def test_regular_expression(self) -> None:
    """What 'regularExpression' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QRegularExpressionMatch::regularExpression() const
    self.assertAnswer(
        one.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.regularExpression(),
        QRegularExpression(
            '(?<abcdefgh>[a-c]+)', QRegularExpression.PatternOption(0)))

  def test_match_type(self) -> None:
    """What 'matchType' answers."""
    one, other = self.one, self.other
    #  QRegularExpression::MatchType QRegularExpressionMatch::matchType()
    #      const
    self.assertAnswer(
        one.matchType(), QRegularExpression.MatchType.NormalMatch)
    self.assertAnswer(
        other.matchType(), QRegularExpression.MatchType.NormalMatch)

  def test_match_options(self) -> None:
    """What 'matchOptions' answers."""
    one, other = self.one, self.other
    #  QRegularExpression::MatchOptions
    #      QRegularExpressionMatch::matchOptions() const
    self.assertAnswer(
        one.matchOptions(), QRegularExpression.MatchOptions.NoMatchOption)
    self.assertAnswer(
        other.matchOptions(), QRegularExpression.MatchOptions.NoMatchOption)

  def test_has_match(self) -> None:
    """What 'hasMatch' answers."""
    one, other = self.one, self.other
    #  bool QRegularExpressionMatch::hasMatch() const
    self.assertAnswer(one.hasMatch(), True)
    self.assertAnswer(other.hasMatch(), True)

  def test_has_partial_match(self) -> None:
    """What 'hasPartialMatch' answers."""
    one, other = self.one, self.other
    #  bool QRegularExpressionMatch::hasPartialMatch() const
    self.assertAnswer(one.hasPartialMatch(), False)
    self.assertAnswer(other.hasPartialMatch(), False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QRegularExpressionMatch::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_last_captured_index(self) -> None:
    """What 'lastCapturedIndex' answers."""
    one, other = self.one, self.other
    #  int QRegularExpressionMatch::lastCapturedIndex() const
    self.assertAnswer(one.lastCapturedIndex(), 1)
    self.assertAnswer(other.lastCapturedIndex(), 1)

  def test_has_captured(self) -> None:
    """What 'hasCaptured' answers."""
    one, other = self.one, self.other
    #  bool QRegularExpressionMatch::hasCaptured(QAnyStringView name) const
    self.assertAnswer(one.hasCaptured('Hello World'), False)
    self.assertAnswer(other.hasCaptured('abcdefgh'), True)
    self.assertAnswer(one.hasCaptured('x=1; y=2'), False)
    self.assertAnswer(other.hasCaptured('Hello World'), False)
    #  bool QRegularExpressionMatch::hasCaptured(int nth) const
    self.assertAnswer(one.hasCaptured(2), False)
    self.assertAnswer(other.hasCaptured(3), False)
    self.assertAnswer(one.hasCaptured(5), False)
    self.assertAnswer(other.hasCaptured(7), False)

  def test_captured(self) -> None:
    """What 'captured' answers."""
    one, other = self.one, self.other
    #  QString QRegularExpressionMatch::captured(int nth) const
    self.assertAnswer(one.captured(2), '')
    self.assertAnswer(other.captured(3), '')
    self.assertAnswer(one.captured(), 'llo')
    #  QString QRegularExpressionMatch::captured(QAnyStringView name) const
    self.assertAnswer(one.captured('Hello World'), '')
    self.assertAnswer(other.captured('abcdefgh'), 'abc')

  def test_captured_view(self) -> None:
    """What 'capturedView' answers."""
    one, other = self.one, self.other
    #  QStringView QRegularExpressionMatch::capturedView(int nth) const
    self.assertAnswer(one.capturedView(2), '')
    self.assertAnswer(other.capturedView(3), '')
    self.assertAnswer(one.capturedView(), 'llo')
    #  QStringView QRegularExpressionMatch::capturedView(QAnyStringView name)
    #      const
    self.assertAnswer(one.capturedView('Hello World'), '')
    self.assertAnswer(other.capturedView('abcdefgh'), 'abc')

  def test_captured_texts(self) -> None:
    """What 'capturedTexts' answers."""
    one, other = self.one, self.other
    #  QStringList QRegularExpressionMatch::capturedTexts() const
    self.assertAnswer(one.capturedTexts(), QStringList(['llo', 'o']))
    self.assertAnswer(other.capturedTexts(), QStringList(['abc', 'abc']))

  def test_captured_start(self) -> None:
    """What 'capturedStart' answers."""
    one, other = self.one, self.other
    #  qsizetype QRegularExpressionMatch::capturedStart(int nth) const
    self.assertAnswer(one.capturedStart(2), -1)
    self.assertAnswer(other.capturedStart(3), -1)
    self.assertAnswer(one.capturedStart(), 2)
    #  qsizetype QRegularExpressionMatch::capturedStart(QAnyStringView name)
    #      const
    self.assertAnswer(one.capturedStart('Hello World'), -1)
    self.assertAnswer(other.capturedStart('abcdefgh'), 1)

  def test_captured_length(self) -> None:
    """What 'capturedLength' answers."""
    one, other = self.one, self.other
    #  qsizetype QRegularExpressionMatch::capturedLength(int nth) const
    self.assertAnswer(one.capturedLength(2), 0)
    self.assertAnswer(other.capturedLength(3), 0)
    self.assertAnswer(one.capturedLength(), 3)
    #  qsizetype QRegularExpressionMatch::capturedLength(QAnyStringView name)
    #      const
    self.assertAnswer(one.capturedLength('Hello World'), 0)
    self.assertAnswer(other.capturedLength('abcdefgh'), 3)

  def test_captured_end(self) -> None:
    """What 'capturedEnd' answers."""
    one, other = self.one, self.other
    #  qsizetype QRegularExpressionMatch::capturedEnd(int nth) const
    self.assertAnswer(one.capturedEnd(2), -1)
    self.assertAnswer(other.capturedEnd(3), -1)
    self.assertAnswer(one.capturedEnd(), 5)
    #  qsizetype QRegularExpressionMatch::capturedEnd(QAnyStringView name)
    #      const
    self.assertAnswer(one.capturedEnd('Hello World'), -1)
    self.assertAnswer(other.capturedEnd('abcdefgh'), 4)

  def test_made(self) -> None:
    """What a new QRegularExpressionMatch answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatch::QRegularExpressionMatch()
    made = QRegularExpressionMatch()
    self.assertAnswer(
        made.regularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(made.matchType(), QRegularExpression.MatchType.NoMatch)
    self.assertAnswer(made.hasMatch(), False)
    self.assertAnswer(made.lastCapturedIndex(), -1)
    self.assertAnswer(made.capturedTexts(), QStringList([]))
    #  QRegularExpressionMatch::QRegularExpressionMatch(const
    #      QRegularExpressionMatch &match)
    made = QRegularExpressionMatch(other)
    self.assertAnswer(
        made.regularExpression(),
        QRegularExpression(
            '(?<abcdefgh>[a-c]+)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(made.capturedTexts(), QStringList(['abc', 'abc']))
    made = QRegularExpressionMatch(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QRegularExpressionMatch::swap(QRegularExpressionMatch &other)
    one.swap(other)
    self.assertAnswer(
        one.regularExpression(),
        QRegularExpression(
            '(?<abcdefgh>[a-c]+)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(one.capturedTexts(), QStringList(['abc', 'abc']))
    other.swap(one)
