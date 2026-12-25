"""
TestQChar asks each function of QChar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChar

from tests.charon_test import CharonTest


class TestQChar(CharonTest):
  """The functions of QChar."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChar('l')
    self.other = QChar('b')
    self.empty = QChar()

  def test_from_ucs2(self) -> None:
    """What 'fromUcs2' answers."""
    #  QChar QChar::fromUcs2(char16_t c)
    self.assertAnswer(QChar.fromUcs2(ord('l')), QChar('l'))
    self.assertAnswer(QChar.fromUcs2(ord('b')), QChar('b'))

  def test_from_latin1(self) -> None:
    """What 'fromLatin1' answers."""
    #  QChar QChar::fromLatin1(char c)
    self.assertAnswer(QChar.fromLatin1('l'), QChar('l'))
    self.assertAnswer(QChar.fromLatin1('b'), QChar('b'))

  def test_requires_surrogates(self) -> None:
    """What 'requiresSurrogates' answers."""
    #  bool QChar::requiresSurrogates(char32_t ucs4)
    self.assertAnswer(QChar.requiresSurrogates(ord('l')), False)
    self.assertAnswer(QChar.requiresSurrogates(ord('b')), False)
    self.assertAnswer(QChar.requiresSurrogates(ord('=')), False)
    self.assertAnswer(QChar.requiresSurrogates(ord('l')), False)

  def test_surrogate_to_ucs4(self) -> None:
    """What 'surrogateToUcs4' answers."""
    #  char32_t QChar::surrogateToUcs4(char16_t high, char16_t low)
    self.assertAnswer(QChar.surrogateToUcs4(ord('l'), ord('b')), 4238464098)
    self.assertAnswer(QChar.surrogateToUcs4(ord('b'), ord('=')), 4238453821)
    #  char32_t QChar::surrogateToUcs4(QChar high, QChar low)
    self.assertAnswer(
        QChar.surrogateToUcs4(QChar('b'), QChar('=')), 4238453821)
    self.assertAnswer(
        QChar.surrogateToUcs4(QChar('='), QChar('l')), 4238415980)

  def test_high_surrogate(self) -> None:
    """What 'highSurrogate' answers."""
    #  char16_t QChar::highSurrogate(char32_t ucs4)
    self.assertAnswer(QChar.highSurrogate(ord('l')), 55232)
    self.assertAnswer(QChar.highSurrogate(ord('b')), 55232)

  def test_low_surrogate(self) -> None:
    """What 'lowSurrogate' answers."""
    #  char16_t QChar::lowSurrogate(char32_t ucs4)
    self.assertAnswer(QChar.lowSurrogate(ord('l')), 56428)
    self.assertAnswer(QChar.lowSurrogate(ord('b')), 56418)

  def test_current_unicode_version(self) -> None:
    """What 'currentUnicodeVersion' answers."""
    #  UnicodeVersion QChar::currentUnicodeVersion()
    self.assertAnswer(
        QChar.currentUnicodeVersion(), QChar.UnicodeVersion.Unicode_17_0)

  def test_category(self) -> None:
    """What 'category' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Category QChar::category() const
    self.assertAnswer(one.category(), QChar.Category.Letter_Lowercase)
    self.assertAnswer(other.category(), QChar.Category.Letter_Lowercase)
    self.assertAnswer(empty.category(), QChar.Category.Other_Control)
    #  Category QChar::category(char32_t ucs4)
    self.assertAnswer(
        QChar.category(ord('l')), QChar.Category.Letter_Lowercase)
    self.assertAnswer(
        QChar.category(ord('b')), QChar.Category.Letter_Lowercase)

  def test_direction(self) -> None:
    """What 'direction' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Direction QChar::direction() const
    self.assertAnswer(one.direction(), QChar.Direction.DirL)
    self.assertAnswer(other.direction(), QChar.Direction.DirL)
    self.assertAnswer(empty.direction(), QChar.Direction.DirBN)
    #  Direction QChar::direction(char32_t ucs4)
    self.assertAnswer(QChar.direction(ord('l')), QChar.Direction.DirL)
    self.assertAnswer(QChar.direction(ord('b')), QChar.Direction.DirL)

  def test_joining_type(self) -> None:
    """What 'joiningType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  JoiningType QChar::joiningType() const
    self.assertAnswer(one.joiningType(), QChar.JoiningType.Joining_None)
    self.assertAnswer(other.joiningType(), QChar.JoiningType.Joining_None)
    self.assertAnswer(empty.joiningType(), QChar.JoiningType.Joining_None)
    #  JoiningType QChar::joiningType(char32_t ucs4)
    self.assertAnswer(
        QChar.joiningType(ord('l')), QChar.JoiningType.Joining_None)
    self.assertAnswer(
        QChar.joiningType(ord('b')), QChar.JoiningType.Joining_None)

  def test_combining_class(self) -> None:
    """What 'combiningClass' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  unsigned char QChar::combiningClass() const
    self.assertAnswer(one.combiningClass(), 0)
    self.assertAnswer(other.combiningClass(), 0)
    self.assertAnswer(empty.combiningClass(), 0)
    #  unsigned char QChar::combiningClass(char32_t ucs4)
    self.assertAnswer(QChar.combiningClass(ord('l')), 0)
    self.assertAnswer(QChar.combiningClass(ord('b')), 0)

  def test_mirrored_char(self) -> None:
    """What 'mirroredChar' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QChar QChar::mirroredChar() const
    self.assertAnswer(one.mirroredChar(), QChar('l'))
    self.assertAnswer(other.mirroredChar(), QChar('b'))
    self.assertAnswer(empty.mirroredChar(), QChar())
    #  char32_t QChar::mirroredChar(char32_t ucs4)
    self.assertAnswer(QChar.mirroredChar(ord('l')), 108)
    self.assertAnswer(QChar.mirroredChar(ord('b')), 98)

  def test_has_mirrored(self) -> None:
    """What 'hasMirrored' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::hasMirrored() const
    self.assertAnswer(one.hasMirrored(), False)
    self.assertAnswer(other.hasMirrored(), False)
    self.assertAnswer(empty.hasMirrored(), False)
    #  bool QChar::hasMirrored(char32_t ucs4)
    self.assertAnswer(QChar.hasMirrored(ord('l')), False)
    self.assertAnswer(QChar.hasMirrored(ord('b')), False)
    self.assertAnswer(QChar.hasMirrored(ord('=')), False)
    self.assertAnswer(QChar.hasMirrored(ord('l')), False)

  def test_decomposition(self) -> None:
    """What 'decomposition' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QChar::decomposition() const
    self.assertAnswer(one.decomposition(), '')
    self.assertAnswer(other.decomposition(), '')
    self.assertAnswer(empty.decomposition(), '')
    #  QString QChar::decomposition(char32_t ucs4)
    self.assertAnswer(QChar.decomposition(ord('l')), '')
    self.assertAnswer(QChar.decomposition(ord('b')), '')

  def test_decomposition_tag(self) -> None:
    """What 'decompositionTag' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Decomposition QChar::decompositionTag() const
    self.assertAnswer(
        one.decompositionTag(), QChar.Decomposition.NoDecomposition)
    self.assertAnswer(
        other.decompositionTag(), QChar.Decomposition.NoDecomposition)
    self.assertAnswer(
        empty.decompositionTag(), QChar.Decomposition.NoDecomposition)
    #  Decomposition QChar::decompositionTag(char32_t ucs4)
    self.assertAnswer(
        QChar.decompositionTag(ord('l')),
        QChar.Decomposition.NoDecomposition)
    self.assertAnswer(
        QChar.decompositionTag(ord('b')),
        QChar.Decomposition.NoDecomposition)

  def test_digit_value(self) -> None:
    """What 'digitValue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QChar::digitValue() const
    self.assertAnswer(one.digitValue(), -1)
    self.assertAnswer(other.digitValue(), -1)
    self.assertAnswer(empty.digitValue(), -1)
    #  int QChar::digitValue(char32_t ucs4)
    self.assertAnswer(QChar.digitValue(ord('l')), -1)
    self.assertAnswer(QChar.digitValue(ord('b')), -1)

  def test_to_lower(self) -> None:
    """What 'toLower' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QChar QChar::toLower() const
    self.assertAnswer(one.toLower(), QChar('l'))
    self.assertAnswer(other.toLower(), QChar('b'))
    self.assertAnswer(empty.toLower(), QChar())
    #  char32_t QChar::toLower(char32_t ucs4)
    self.assertAnswer(QChar.toLower(ord('l')), 108)
    self.assertAnswer(QChar.toLower(ord('b')), 98)

  def test_to_upper(self) -> None:
    """What 'toUpper' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QChar QChar::toUpper() const
    self.assertAnswer(one.toUpper(), QChar('L'))
    self.assertAnswer(other.toUpper(), QChar('B'))
    self.assertAnswer(empty.toUpper(), QChar())
    #  char32_t QChar::toUpper(char32_t ucs4)
    self.assertAnswer(QChar.toUpper(ord('l')), 76)
    self.assertAnswer(QChar.toUpper(ord('b')), 66)

  def test_to_title_case(self) -> None:
    """What 'toTitleCase' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QChar QChar::toTitleCase() const
    self.assertAnswer(one.toTitleCase(), QChar('L'))
    self.assertAnswer(other.toTitleCase(), QChar('B'))
    self.assertAnswer(empty.toTitleCase(), QChar())
    #  char32_t QChar::toTitleCase(char32_t ucs4)
    self.assertAnswer(QChar.toTitleCase(ord('l')), 76)
    self.assertAnswer(QChar.toTitleCase(ord('b')), 66)

  def test_to_case_folded(self) -> None:
    """What 'toCaseFolded' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QChar QChar::toCaseFolded() const
    self.assertAnswer(one.toCaseFolded(), QChar('l'))
    self.assertAnswer(other.toCaseFolded(), QChar('b'))
    self.assertAnswer(empty.toCaseFolded(), QChar())
    #  char32_t QChar::toCaseFolded(char32_t ucs4)
    self.assertAnswer(QChar.toCaseFolded(ord('l')), 108)
    self.assertAnswer(QChar.toCaseFolded(ord('b')), 98)

  def test_script(self) -> None:
    """What 'script' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Script QChar::script() const
    self.assertAnswer(one.script(), QChar.Script.Script_Latin)
    self.assertAnswer(other.script(), QChar.Script.Script_Latin)
    self.assertAnswer(empty.script(), QChar.Script.Script_Common)
    #  Script QChar::script(char32_t ucs4)
    self.assertAnswer(QChar.script(ord('l')), QChar.Script.Script_Latin)
    self.assertAnswer(QChar.script(ord('b')), QChar.Script.Script_Latin)

  def test_unicode_version(self) -> None:
    """What 'unicodeVersion' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  UnicodeVersion QChar::unicodeVersion() const
    self.assertAnswer(one.unicodeVersion(), QChar.UnicodeVersion.Unicode_1_1)
    self.assertAnswer(
        other.unicodeVersion(), QChar.UnicodeVersion.Unicode_1_1)
    self.assertAnswer(
        empty.unicodeVersion(), QChar.UnicodeVersion.Unicode_1_1)
    #  UnicodeVersion QChar::unicodeVersion(char32_t ucs4)
    self.assertAnswer(
        QChar.unicodeVersion(ord('l')), QChar.UnicodeVersion.Unicode_1_1)
    self.assertAnswer(
        QChar.unicodeVersion(ord('b')), QChar.UnicodeVersion.Unicode_1_1)

  def test_to_latin1(self) -> None:
    """What 'toLatin1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  char QChar::toLatin1() const
    self.assertAnswer(one.toLatin1(), 'l')
    self.assertAnswer(other.toLatin1(), 'b')
    self.assertAnswer(empty.toLatin1(), '\x00')

  def test_unicode(self) -> None:
    """What 'unicode' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  char16_t QChar::unicode() const
    self.assertAnswer(one.unicode(), 108)
    self.assertAnswer(other.unicode(), 98)
    self.assertAnswer(empty.unicode(), 0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_print(self) -> None:
    """What 'isPrint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isPrint() const
    self.assertAnswer(one.isPrint(), True)
    self.assertAnswer(other.isPrint(), True)
    self.assertAnswer(empty.isPrint(), False)
    #  bool QChar::isPrint(char32_t ucs4)
    self.assertAnswer(QChar.isPrint(ord('l')), True)
    self.assertAnswer(QChar.isPrint(ord('b')), True)
    self.assertAnswer(QChar.isPrint(ord('=')), True)
    self.assertAnswer(QChar.isPrint(ord('l')), True)

  def test_is_space(self) -> None:
    """What 'isSpace' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isSpace() const
    self.assertAnswer(one.isSpace(), False)
    self.assertAnswer(other.isSpace(), False)
    self.assertAnswer(empty.isSpace(), False)
    #  bool QChar::isSpace(char32_t ucs4)
    self.assertAnswer(QChar.isSpace(ord('l')), False)
    self.assertAnswer(QChar.isSpace(ord('b')), False)
    self.assertAnswer(QChar.isSpace(ord('=')), False)
    self.assertAnswer(QChar.isSpace(ord('l')), False)

  def test_is_mark(self) -> None:
    """What 'isMark' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isMark() const
    self.assertAnswer(one.isMark(), False)
    self.assertAnswer(other.isMark(), False)
    self.assertAnswer(empty.isMark(), False)
    #  bool QChar::isMark(char32_t ucs4)
    self.assertAnswer(QChar.isMark(ord('l')), False)
    self.assertAnswer(QChar.isMark(ord('b')), False)
    self.assertAnswer(QChar.isMark(ord('=')), False)
    self.assertAnswer(QChar.isMark(ord('l')), False)

  def test_is_punct(self) -> None:
    """What 'isPunct' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isPunct() const
    self.assertAnswer(one.isPunct(), False)
    self.assertAnswer(other.isPunct(), False)
    self.assertAnswer(empty.isPunct(), False)
    #  bool QChar::isPunct(char32_t ucs4)
    self.assertAnswer(QChar.isPunct(ord('l')), False)
    self.assertAnswer(QChar.isPunct(ord('b')), False)
    self.assertAnswer(QChar.isPunct(ord('=')), False)
    self.assertAnswer(QChar.isPunct(ord('l')), False)

  def test_is_symbol(self) -> None:
    """What 'isSymbol' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isSymbol() const
    self.assertAnswer(one.isSymbol(), False)
    self.assertAnswer(other.isSymbol(), False)
    self.assertAnswer(empty.isSymbol(), False)
    #  bool QChar::isSymbol(char32_t ucs4)
    self.assertAnswer(QChar.isSymbol(ord('l')), False)
    self.assertAnswer(QChar.isSymbol(ord('b')), False)
    self.assertAnswer(QChar.isSymbol(ord('=')), True)
    self.assertAnswer(QChar.isSymbol(ord('l')), False)

  def test_is_letter(self) -> None:
    """What 'isLetter' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isLetter() const
    self.assertAnswer(one.isLetter(), True)
    self.assertAnswer(other.isLetter(), True)
    self.assertAnswer(empty.isLetter(), False)
    #  bool QChar::isLetter(char32_t ucs4)
    self.assertAnswer(QChar.isLetter(ord('l')), True)
    self.assertAnswer(QChar.isLetter(ord('b')), True)
    self.assertAnswer(QChar.isLetter(ord('=')), False)
    self.assertAnswer(QChar.isLetter(ord('l')), True)

  def test_is_number(self) -> None:
    """What 'isNumber' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isNumber() const
    self.assertAnswer(one.isNumber(), False)
    self.assertAnswer(other.isNumber(), False)
    self.assertAnswer(empty.isNumber(), False)
    #  bool QChar::isNumber(char32_t ucs4)
    self.assertAnswer(QChar.isNumber(ord('l')), False)
    self.assertAnswer(QChar.isNumber(ord('b')), False)
    self.assertAnswer(QChar.isNumber(ord('=')), False)
    self.assertAnswer(QChar.isNumber(ord('l')), False)

  def test_is_letter_or_number(self) -> None:
    """What 'isLetterOrNumber' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isLetterOrNumber() const
    self.assertAnswer(one.isLetterOrNumber(), True)
    self.assertAnswer(other.isLetterOrNumber(), True)
    self.assertAnswer(empty.isLetterOrNumber(), False)
    #  bool QChar::isLetterOrNumber(char32_t ucs4)
    self.assertAnswer(QChar.isLetterOrNumber(ord('l')), True)
    self.assertAnswer(QChar.isLetterOrNumber(ord('b')), True)
    self.assertAnswer(QChar.isLetterOrNumber(ord('=')), False)
    self.assertAnswer(QChar.isLetterOrNumber(ord('l')), True)

  def test_is_digit(self) -> None:
    """What 'isDigit' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isDigit() const
    self.assertAnswer(one.isDigit(), False)
    self.assertAnswer(other.isDigit(), False)
    self.assertAnswer(empty.isDigit(), False)
    #  bool QChar::isDigit(char32_t ucs4)
    self.assertAnswer(QChar.isDigit(ord('l')), False)
    self.assertAnswer(QChar.isDigit(ord('b')), False)
    self.assertAnswer(QChar.isDigit(ord('=')), False)
    self.assertAnswer(QChar.isDigit(ord('l')), False)

  def test_is_lower(self) -> None:
    """What 'isLower' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isLower() const
    self.assertAnswer(one.isLower(), True)
    self.assertAnswer(other.isLower(), True)
    self.assertAnswer(empty.isLower(), False)
    #  bool QChar::isLower(char32_t ucs4)
    self.assertAnswer(QChar.isLower(ord('l')), True)
    self.assertAnswer(QChar.isLower(ord('b')), True)
    self.assertAnswer(QChar.isLower(ord('=')), False)
    self.assertAnswer(QChar.isLower(ord('l')), True)

  def test_is_upper(self) -> None:
    """What 'isUpper' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isUpper() const
    self.assertAnswer(one.isUpper(), False)
    self.assertAnswer(other.isUpper(), False)
    self.assertAnswer(empty.isUpper(), False)
    #  bool QChar::isUpper(char32_t ucs4)
    self.assertAnswer(QChar.isUpper(ord('l')), False)
    self.assertAnswer(QChar.isUpper(ord('b')), False)
    self.assertAnswer(QChar.isUpper(ord('=')), False)
    self.assertAnswer(QChar.isUpper(ord('l')), False)

  def test_is_title_case(self) -> None:
    """What 'isTitleCase' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isTitleCase() const
    self.assertAnswer(one.isTitleCase(), False)
    self.assertAnswer(other.isTitleCase(), False)
    self.assertAnswer(empty.isTitleCase(), False)
    #  bool QChar::isTitleCase(char32_t ucs4)
    self.assertAnswer(QChar.isTitleCase(ord('l')), False)
    self.assertAnswer(QChar.isTitleCase(ord('b')), False)
    self.assertAnswer(QChar.isTitleCase(ord('=')), False)
    self.assertAnswer(QChar.isTitleCase(ord('l')), False)

  def test_is_non_character(self) -> None:
    """What 'isNonCharacter' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isNonCharacter() const
    self.assertAnswer(one.isNonCharacter(), False)
    self.assertAnswer(other.isNonCharacter(), False)
    self.assertAnswer(empty.isNonCharacter(), False)
    #  bool QChar::isNonCharacter(char32_t ucs4)
    self.assertAnswer(QChar.isNonCharacter(ord('l')), False)
    self.assertAnswer(QChar.isNonCharacter(ord('b')), False)
    self.assertAnswer(QChar.isNonCharacter(ord('=')), False)
    self.assertAnswer(QChar.isNonCharacter(ord('l')), False)

  def test_is_high_surrogate(self) -> None:
    """What 'isHighSurrogate' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isHighSurrogate() const
    self.assertAnswer(one.isHighSurrogate(), False)
    self.assertAnswer(other.isHighSurrogate(), False)
    self.assertAnswer(empty.isHighSurrogate(), False)
    #  bool QChar::isHighSurrogate(char32_t ucs4)
    self.assertAnswer(QChar.isHighSurrogate(ord('l')), False)
    self.assertAnswer(QChar.isHighSurrogate(ord('b')), False)
    self.assertAnswer(QChar.isHighSurrogate(ord('=')), False)
    self.assertAnswer(QChar.isHighSurrogate(ord('l')), False)

  def test_is_low_surrogate(self) -> None:
    """What 'isLowSurrogate' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isLowSurrogate() const
    self.assertAnswer(one.isLowSurrogate(), False)
    self.assertAnswer(other.isLowSurrogate(), False)
    self.assertAnswer(empty.isLowSurrogate(), False)
    #  bool QChar::isLowSurrogate(char32_t ucs4)
    self.assertAnswer(QChar.isLowSurrogate(ord('l')), False)
    self.assertAnswer(QChar.isLowSurrogate(ord('b')), False)
    self.assertAnswer(QChar.isLowSurrogate(ord('=')), False)
    self.assertAnswer(QChar.isLowSurrogate(ord('l')), False)

  def test_is_surrogate(self) -> None:
    """What 'isSurrogate' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QChar::isSurrogate() const
    self.assertAnswer(one.isSurrogate(), False)
    self.assertAnswer(other.isSurrogate(), False)
    self.assertAnswer(empty.isSurrogate(), False)
    #  bool QChar::isSurrogate(char32_t ucs4)
    self.assertAnswer(QChar.isSurrogate(ord('l')), False)
    self.assertAnswer(QChar.isSurrogate(ord('b')), False)
    self.assertAnswer(QChar.isSurrogate(ord('=')), False)
    self.assertAnswer(QChar.isSurrogate(ord('l')), False)

  def test_cell(self) -> None:
    """What 'cell' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  uchar QChar::cell() const
    self.assertAnswer(one.cell(), 108)
    self.assertAnswer(other.cell(), 98)
    self.assertAnswer(empty.cell(), 0)

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  uchar QChar::row() const
    self.assertAnswer(one.row(), 0)
    self.assertAnswer(other.row(), 0)
    self.assertAnswer(empty.row(), 0)

  def test_set_cell(self) -> None:
    """What 'setCell' answers."""
    one, other = self.one, self.other
    #  void QChar::setCell(uchar acell)
    one.setCell(2)
    self.assertAnswer(one, QChar('\x02'))
    other.setCell(3)
    self.assertAnswer(other, QChar('\x03'))

  def test_set_row(self) -> None:
    """What 'setRow' answers."""
    one, other = self.one, self.other
    #  void QChar::setRow(uchar arow)
    one.setRow(2)
    self.assertAnswer(one, QChar('ɬ'))
    other.setRow(3)
    self.assertAnswer(other, QChar('͢'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QChar &lhs, const QChar &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QChar('b'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QChar &lhs, const QChar &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QChar('b'), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QChar &lhs, const QChar &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QChar('b'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QChar &lhs, const QChar &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QChar('b'), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QChar &lhs, const QChar &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QChar('b'), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QChar &lhs, const QChar &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QChar('b'), True)

  def test_made(self) -> None:
    """What a new QChar answers."""
    #  QChar::QChar()
    self.assertAnswer(QChar(), QChar())
    #  QChar::QChar(uchar c, uchar r)
    self.assertAnswer(QChar(2, 3), QChar('̂'))
    self.assertAnswer(QChar(3, 5), QChar('ԃ'))
    #  QChar::QChar(const QChar &other)
    self.assertAnswer(QChar(QChar('b')), QChar('b'))
    self.assertAnswer(QChar(QChar('=')), QChar('='))
