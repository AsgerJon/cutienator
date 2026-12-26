"""
TestQRegExp asks each function of QRegExp what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList, Qt
from cutienator.QtCore5Compat import QRegExp

from tests.charon_test import CharonTest


class TestQRegExp(CharonTest):
  """The functions of QRegExp."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRegExp(
        'Hello World',
        Qt.CaseSensitivity.CaseSensitive,
        QRegExp.PatternSyntax.Wildcard)
    self.other = QRegExp()

  def test_escape(self) -> None:
    """What 'escape' answers."""
    #  QString QRegExp::escape(const QString &str)
    self.assertAnswer(QRegExp.escape('Hello World'), 'Hello World')
    self.assertAnswer(QRegExp.escape('abcdefgh'), 'abcdefgh')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_pattern(self) -> None:
    """What 'pattern' answers."""
    one, other = self.one, self.other
    #  QString QRegExp::pattern() const
    self.assertAnswer(one.pattern(), 'Hello World')
    self.assertAnswer(other.pattern(), '')

  def test_case_sensitivity(self) -> None:
    """What 'caseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QRegExp::caseSensitivity() const
    self.assertAnswer(
        one.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_pattern_syntax(self) -> None:
    """What 'patternSyntax' answers."""
    one, other = self.one, self.other
    #  PatternSyntax QRegExp::patternSyntax() const
    self.assertAnswer(one.patternSyntax(), QRegExp.PatternSyntax.Wildcard)
    self.assertAnswer(other.patternSyntax(), QRegExp.PatternSyntax.RegExp)

  def test_is_minimal(self) -> None:
    """What 'isMinimal' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::isMinimal() const
    self.assertAnswer(one.isMinimal(), False)
    self.assertAnswer(other.isMinimal(), False)

  def test_exact_match(self) -> None:
    """What 'exactMatch' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::exactMatch(const QString &str) const
    self.assertAnswer(one.exactMatch('Hello World'), True)
    self.assertAnswer(other.exactMatch('abcdefgh'), False)
    self.assertAnswer(one.exactMatch('x=1; y=2'), False)
    self.assertAnswer(other.exactMatch('Hello World'), False)

  def test_index_in(self) -> None:
    """What 'indexIn' answers."""
    one, other = self.one, self.other
    #  int QRegExp::indexIn(const QString &str, int offset, CaretMode
    #      caretMode) const
    self.assertAnswer(
        one.indexIn('Hello World', 2, QRegExp.CaretMode.CaretAtOffset), -1)
    self.assertAnswer(
        other.indexIn('abcdefgh', 3, QRegExp.CaretMode.CaretWontMatch), 3)
    self.assertAnswer(one.indexIn('Hello World'), 0)
    self.assertAnswer(one.indexIn('Hello World', 2), -1)
    #  int QRegExp::indexIn(const QStringList &list, int from) const
    self.assertAnswer(
        one.indexIn(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
            2),
        -1)
    self.assertAnswer(
        other.indexIn(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']), 3),
        -1)

  def test_last_index_in(self) -> None:
    """What 'lastIndexIn' answers."""
    one, other = self.one, self.other
    #  int QRegExp::lastIndexIn(const QString &str, int offset, CaretMode
    #      caretMode) const
    self.assertAnswer(
        one.lastIndexIn('Hello World', 2, QRegExp.CaretMode.CaretAtOffset),
        0)
    self.assertAnswer(
        other.lastIndexIn('abcdefgh', 3, QRegExp.CaretMode.CaretWontMatch),
        3)
    self.assertAnswer(one.lastIndexIn('Hello World'), 0)
    self.assertAnswer(one.lastIndexIn('Hello World', 2), 0)
    #  int QRegExp::lastIndexIn(const QStringList &list, int from) const
    self.assertAnswer(
        one.lastIndexIn(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
            2),
        -1)
    self.assertAnswer(
        other.lastIndexIn(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']), 3),
        -1)

  def test_matched_length(self) -> None:
    """What 'matchedLength' answers."""
    one, other = self.one, self.other
    #  int QRegExp::matchedLength() const
    self.assertAnswer(one.matchedLength(), -1)
    self.assertAnswer(other.matchedLength(), -1)

  def test_capture_count(self) -> None:
    """What 'captureCount' answers."""
    one, other = self.one, self.other
    #  int QRegExp::captureCount() const
    self.assertAnswer(one.captureCount(), 0)
    self.assertAnswer(other.captureCount(), 0)

  def test_captured_texts(self) -> None:
    """What 'capturedTexts' answers."""
    one, other = self.one, self.other
    #  QStringList QRegExp::capturedTexts() const
    self.assertAnswer(one.capturedTexts(), QStringList(['']))
    self.assertAnswer(other.capturedTexts(), QStringList(['']))

  def test_cap(self) -> None:
    """What 'cap' answers."""
    one, other = self.one, self.other
    #  QString QRegExp::cap(int nth) const
    self.assertAnswer(one.cap(2), '')
    self.assertAnswer(other.cap(3), '')
    self.assertAnswer(one.cap(), '')

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  int QRegExp::pos(int nth) const
    self.assertAnswer(one.pos(2), -1)
    self.assertAnswer(other.pos(3), -1)
    self.assertAnswer(one.pos(), -1)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QRegExp::errorString() const
    self.assertAnswer(one.errorString(), 'no error occurred')
    self.assertAnswer(other.errorString(), 'no error occurred')

  def test_replace_in(self) -> None:
    """What 'replaceIn' answers."""
    one, other = self.one, self.other
    #  QString QRegExp::replaceIn(const QString &str, const QString &after)
    #      const
    self.assertAnswer(one.replaceIn('Hello World', 'abcdefgh'), 'abcdefgh')
    self.assertAnswer(
        other.replaceIn('abcdefgh', 'x=1; y=2'),
        'x=1; y=2ax=1; y=2bx=1; y=2cx=1; y=2dx=1; y=2ex=1; y=2fx=1; y=2gx=1'
        '; y=2hx=1; y=2')
    #  QStringList QRegExp::replaceIn(const QStringList &stringList, const
    #      QString &after) const
    self.assertAnswer(
        one.replaceIn(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
            'Hello World'),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        other.replaceIn(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
            'abcdefgh'),
        QStringList(
            [
                'abcdefghxabcdefgh',
                'abcdefghgabcdefghhabcdefgh',
                'abcdefghyabcdefghzabcdefgh',
                'abcdefghaabcdefgh',
                'abcdefghbabcdefghbabcdefgh',
                'abcdefghcabcdefghcabcdefghcabcdefgh',
                'abcdefghdabcdefgh',
                'abcdefgheabcdefgh']))

  def test_contained_in(self) -> None:
    """What 'containedIn' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::containedIn(const QString &str) const
    self.assertAnswer(one.containedIn('Hello World'), True)
    self.assertAnswer(other.containedIn('abcdefgh'), True)
    self.assertAnswer(one.containedIn('x=1; y=2'), False)
    self.assertAnswer(other.containedIn('Hello World'), True)

  def test_count_in(self) -> None:
    """What 'countIn' answers."""
    one, other = self.one, self.other
    #  int QRegExp::countIn(const QString &str) const
    self.assertAnswer(one.countIn('Hello World'), 1)
    self.assertAnswer(other.countIn('abcdefgh'), 8)

  def test_split_string(self) -> None:
    """What 'splitString' answers."""
    one, other = self.one, self.other
    #  QStringList QRegExp::splitString(const QString &str, Qt::SplitBehavior
    #      behavior) const
    self.assertAnswer(
        one.splitString('Hello World', Qt.SplitBehavior.SkipEmptyParts),
        QStringList([]))
    self.assertAnswer(
        other.splitString('abcdefgh', Qt.SplitBehavior.SkipEmptyParts),
        QStringList(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']))
    self.assertAnswer(one.splitString('Hello World'), QStringList(['', '']))

  def test_filter_list(self) -> None:
    """What 'filterList' answers."""
    one, other = self.one, self.other
    #  QStringList QRegExp::filterList(const QStringList &stringList) const
    self.assertAnswer(
        one.filterList(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        QStringList([]))
    self.assertAnswer(
        other.filterList(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_pattern(self) -> None:
    """What 'setPattern' answers."""
    one, other = self.one, self.other
    #  void QRegExp::setPattern(const QString &pattern)
    one.setPattern('Hello World')
    other.setPattern('abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.pattern(), 'abcdefgh')

  def test_set_case_sensitivity(self) -> None:
    """What 'setCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QRegExp::setCaseSensitivity(Qt::CaseSensitivity cs)
    one.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_set_pattern_syntax(self) -> None:
    """What 'setPatternSyntax' answers."""
    one, other = self.one, self.other
    #  void QRegExp::setPatternSyntax(PatternSyntax syntax)
    one.setPatternSyntax(QRegExp.PatternSyntax.Wildcard)
    other.setPatternSyntax(QRegExp.PatternSyntax.W3CXmlSchema11)
    self.assertAnswer(
        other.patternSyntax(), QRegExp.PatternSyntax.W3CXmlSchema11)

  def test_set_minimal(self) -> None:
    """What 'setMinimal' answers."""
    one, other = self.one, self.other
    #  void QRegExp::setMinimal(bool minimal)
    one.setMinimal(True)
    self.assertAnswer(one.isMinimal(), True)
    other.setMinimal(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::operator==(const QRegExp &rx) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QRegExp(
            'Hello World',
            Qt.CaseSensitivity.CaseSensitive,
            QRegExp.PatternSyntax.Wildcard),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QRegExp::operator!=(const QRegExp &rx) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QRegExp(
            'Hello World',
            Qt.CaseSensitivity.CaseSensitive,
            QRegExp.PatternSyntax.Wildcard),
        True)

  def test_made(self) -> None:
    """What a new QRegExp answers."""
    one, other = self.one, self.other
    #  QRegExp::QRegExp()
    made = QRegExp()
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.pattern(), '')
    self.assertAnswer(made.patternSyntax(), QRegExp.PatternSyntax.RegExp)
    #  QRegExp::QRegExp(const QString &pattern, Qt::CaseSensitivity cs,
    #      PatternSyntax syntax)
    made = QRegExp(
        'Hello World',
        Qt.CaseSensitivity.CaseSensitive,
        QRegExp.PatternSyntax.Wildcard)
    made = QRegExp(
        'abcdefgh',
        Qt.CaseSensitivity.CaseSensitive,
        QRegExp.PatternSyntax.W3CXmlSchema11)
    self.assertAnswer(made.pattern(), 'abcdefgh')
    self.assertAnswer(
        made.patternSyntax(), QRegExp.PatternSyntax.W3CXmlSchema11)
    made = QRegExp('Hello World')
    self.assertAnswer(made.patternSyntax(), QRegExp.PatternSyntax.RegExp)
    made = QRegExp('Hello World', Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(made.patternSyntax(), QRegExp.PatternSyntax.RegExp)
    #  QRegExp::QRegExp(const QRegExp &rx)
    made = QRegExp(other)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.pattern(), '')
    self.assertAnswer(made.patternSyntax(), QRegExp.PatternSyntax.RegExp)
    made = QRegExp(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QRegExp::swap(QRegExp &other)
    one.swap(other)
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(one.pattern(), '')
    self.assertAnswer(one.patternSyntax(), QRegExp.PatternSyntax.RegExp)
    other.swap(one)
