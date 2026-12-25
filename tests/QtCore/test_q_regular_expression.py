"""
TestQRegularExpression asks each function of QRegularExpression what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRegularExpression, QRegularExpressionMatch
from cutienator.QtCore import QRegularExpressionMatchIterator, QStringList
from cutienator.QtCore import Qt

from tests.charon_test import CharonTest


class TestQRegularExpression(CharonTest):
  """The functions of QRegularExpression."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRegularExpression('l+(o)')
    self.other = QRegularExpression('[a-e]+')
    self.empty = QRegularExpression()

  def test_escape(self) -> None:
    """What 'escape' answers."""
    #  QString QRegularExpression::escape(const QString &str)
    self.assertAnswer(
        QRegularExpression.escape('Hello World'), 'Hello\\ World')
    self.assertAnswer(QRegularExpression.escape('abcdefgh'), 'abcdefgh')

  def test_wildcard_to_regular_expression(self) -> None:
    """What 'wildcardToRegularExpression' answers."""
    #  QString QRegularExpression::wildcardToRegularExpression(const QString
    #      &str, WildcardConversionOptions options)
    self.assertAnswer(
        QRegularExpression.wildcardToRegularExpression(
            'Hello World',
            QRegularExpression.WildcardConversionOptions
            .UnanchoredWildcardConversion),
        '(?s:Hello World)')
    self.assertAnswer(
        QRegularExpression.wildcardToRegularExpression(
            'abcdefgh',
            QRegularExpression.WildcardConversionOptions
            .NonPathWildcardConversion),
        '\\A(?:(?s:abcdefgh))\\z')
    self.assertAnswer(
        QRegularExpression.wildcardToRegularExpression('Hello World'),
        '\\A(?:(?s:Hello World))\\z')

  def test_anchored_pattern(self) -> None:
    """What 'anchoredPattern' answers."""
    #  QString QRegularExpression::anchoredPattern(const QString &expression)
    self.assertAnswer(
        QRegularExpression.anchoredPattern('Hello World'),
        '\\A(?:Hello World)\\z')
    self.assertAnswer(
        QRegularExpression.anchoredPattern('abcdefgh'), '\\A(?:abcdefgh)\\z')

  def test_from_wildcard(self) -> None:
    """What 'fromWildcard' answers."""
    #  QRegularExpression QRegularExpression::fromWildcard(QStringView
    #      pattern, Qt::CaseSensitivity cs, WildcardConversionOptions
    #      options)
    self.assertAnswer(
        QRegularExpression.fromWildcard(
            'Hello World',
            Qt.CaseSensitivity.CaseSensitive,
            QRegularExpression.WildcardConversionOptions
            .UnanchoredWildcardConversion),
        QRegularExpression(
            '(?s:Hello World)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        QRegularExpression.fromWildcard(
            'abcdefgh',
            Qt.CaseSensitivity.CaseSensitive,
            QRegularExpression.WildcardConversionOptions
            .NonPathWildcardConversion),
        QRegularExpression(
            '\\A(?:(?s:abcdefgh))\\z', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        QRegularExpression.fromWildcard('Hello World'),
        QRegularExpression(
            '\\A(?:(?s:Hello World))\\z',
            QRegularExpression.PatternOption(1)))
    self.assertAnswer(
        QRegularExpression.fromWildcard(
            'Hello World', Qt.CaseSensitivity.CaseSensitive),
        QRegularExpression(
            '\\A(?:(?s:Hello World))\\z',
            QRegularExpression.PatternOption(0)))

  def test_pattern_options(self) -> None:
    """What 'patternOptions' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  PatternOptions QRegularExpression::patternOptions() const
    self.assertAnswer(
        one.patternOptions(),
        QRegularExpression.PatternOptions.NoPatternOption)
    self.assertAnswer(
        other.patternOptions(),
        QRegularExpression.PatternOptions.NoPatternOption)
    self.assertAnswer(
        empty.patternOptions(),
        QRegularExpression.PatternOptions.NoPatternOption)

  def test_pattern(self) -> None:
    """What 'pattern' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QRegularExpression::pattern() const
    self.assertAnswer(one.pattern(), 'l+(o)')
    self.assertAnswer(other.pattern(), '[a-e]+')
    self.assertAnswer(empty.pattern(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRegularExpression::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), True)

  def test_pattern_error_offset(self) -> None:
    """What 'patternErrorOffset' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QRegularExpression::patternErrorOffset() const
    self.assertAnswer(one.patternErrorOffset(), -1)
    self.assertAnswer(other.patternErrorOffset(), -1)
    self.assertAnswer(empty.patternErrorOffset(), -1)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QRegularExpression::errorString() const
    self.assertAnswer(one.errorString(), 'no error')
    self.assertAnswer(other.errorString(), 'no error')
    self.assertAnswer(empty.errorString(), 'no error')

  def test_capture_count(self) -> None:
    """What 'captureCount' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRegularExpression::captureCount() const
    self.assertAnswer(one.captureCount(), 1)
    self.assertAnswer(other.captureCount(), 0)
    self.assertAnswer(empty.captureCount(), 0)

  def test_named_capture_groups(self) -> None:
    """What 'namedCaptureGroups' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QStringList QRegularExpression::namedCaptureGroups() const
    self.assertAnswer(one.namedCaptureGroups(), QStringList(['', '']))
    self.assertAnswer(other.namedCaptureGroups(), QStringList(['']))
    self.assertAnswer(empty.namedCaptureGroups(), QStringList(['']))

  def test_match(self) -> None:
    """What 'match' answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatch QRegularExpression::match(const QString
    #      &subject, qsizetype offset, MatchType matchType, MatchOptions
    #      matchOptions) const
    given = one.match(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch,
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))
    given = other.match(
        'abcdefgh',
        3,
        QRegularExpression.MatchType.NoMatch,
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    given = one.match('Hello World')
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))
    given = one.match('Hello World', 2)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))
    given = one.match(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))

  def test_match_view(self) -> None:
    """What 'matchView' answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatch QRegularExpression::matchView(QStringView
    #      subjectView, qsizetype offset, MatchType matchType, MatchOptions
    #      matchOptions) const
    given = one.matchView(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch,
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))
    given = other.matchView(
        'abcdefgh',
        3,
        QRegularExpression.MatchType.NoMatch,
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    given = one.matchView('Hello World')
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))
    given = one.matchView('Hello World', 2)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))
    given = one.matchView(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertIs(type(given), QRegularExpressionMatch)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertAnswer(given.hasMatch(), True)
    self.assertAnswer(given.lastCapturedIndex(), 1)
    self.assertAnswer(given.capturedTexts(), QStringList(['llo', 'o']))

  def test_global_match(self) -> None:
    """What 'globalMatch' answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatchIterator QRegularExpression::globalMatch(const
    #      QString &subject, qsizetype offset, MatchType matchType,
    #      MatchOptions matchOptions) const
    given = one.globalMatch(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch,
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    given = other.globalMatch(
        'abcdefgh',
        3,
        QRegularExpression.MatchType.NoMatch,
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    given = one.globalMatch('Hello World')
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    given = one.globalMatch('Hello World', 2)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    given = one.globalMatch(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)

  def test_global_match_view(self) -> None:
    """What 'globalMatchView' answers."""
    one, other = self.one, self.other
    #  QRegularExpressionMatchIterator
    #      QRegularExpression::globalMatchView(QStringView subjectView,
    #      qsizetype offset, MatchType matchType, MatchOptions matchOptions)
    #      const
    given = one.globalMatchView(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch,
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.AnchorAtOffsetMatchOption)
    given = other.globalMatchView(
        'abcdefgh',
        3,
        QRegularExpression.MatchType.NoMatch,
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchOptions(),
        QRegularExpression.MatchOptions.DontCheckSubjectStringMatchOption)
    given = one.globalMatchView('Hello World')
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    given = one.globalMatchView('Hello World', 2)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(), QRegularExpression.MatchType.NormalMatch)
    given = one.globalMatchView(
        'Hello World',
        2,
        QRegularExpression.MatchType.PartialPreferCompleteMatch)
    self.assertIs(type(given), QRegularExpressionMatchIterator)
    self.assertAnswer(given.hasNext(), True)
    self.assertAnswer(
        given.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given.matchType(),
        QRegularExpression.MatchType.PartialPreferCompleteMatch)

  def test_set_pattern_options(self) -> None:
    """What 'setPatternOptions' answers."""
    one, other = self.one, self.other
    #  void QRegularExpression::setPatternOptions(PatternOptions options)
    one.setPatternOptions(
        QRegularExpression.PatternOptions.CaseInsensitiveOption)
    self.assertAnswer(
        one,
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(1)))
    other.setPatternOptions(
        QRegularExpression.PatternOptions.UseUnicodePropertiesOption)
    self.assertAnswer(
        other,
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(64)))

  def test_set_pattern(self) -> None:
    """What 'setPattern' answers."""
    one, other = self.one, self.other
    #  void QRegularExpression::setPattern(const QString &pattern)
    one.setPattern('Hello World')
    self.assertAnswer(
        one,
        QRegularExpression(
            'Hello World', QRegularExpression.PatternOption(0)))
    other.setPattern('abcdefgh')
    self.assertAnswer(
        other,
        QRegularExpression('abcdefgh', QRegularExpression.PatternOption(0)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QRegularExpression &lhs, const
    #      QRegularExpression &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QRegularExpression('[a-e]+'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QRegularExpression &lhs, const
    #      QRegularExpression &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QRegularExpression('[a-e]+'), False)

  def test_made(self) -> None:
    """What a new QRegularExpression answers."""
    #  QRegularExpression::QRegularExpression()
    self.assertAnswer(
        QRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    #  QRegularExpression::QRegularExpression(const QString &pattern,
    #      PatternOptions options)
    self.assertAnswer(
        QRegularExpression(
            'Hello World',
            QRegularExpression.PatternOptions.CaseInsensitiveOption),
        QRegularExpression(
            'Hello World', QRegularExpression.PatternOption(1)))
    self.assertAnswer(
        QRegularExpression(
            'abcdefgh',
            QRegularExpression.PatternOptions.UseUnicodePropertiesOption),
        QRegularExpression('abcdefgh', QRegularExpression.PatternOption(64)))
    self.assertAnswer(
        QRegularExpression('Hello World'),
        QRegularExpression(
            'Hello World', QRegularExpression.PatternOption(0)))
    #  QRegularExpression::QRegularExpression(const QRegularExpression &re)
    self.assertAnswer(
        QRegularExpression(QRegularExpression('[a-e]+')),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        QRegularExpression(QRegularExpression('y=')),
        QRegularExpression('y=', QRegularExpression.PatternOption(0)))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QRegularExpression::swap(QRegularExpression &other)
    given = QRegularExpression('l+(o)')
    one.swap(given)
    self.assertAnswer(
        one,
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given,
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    given = QRegularExpression('[a-e]+')
    other.swap(given)
    self.assertAnswer(
        other,
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        given,
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_optimize(self) -> None:
    """What 'optimize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QRegularExpression::optimize() const
    one.optimize()
    other.optimize()
    empty.optimize()
