"""
TestQTextBlock asks each function of QTextBlock what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextBlock, QTextBlockFormat
from cutienator.QtGui import QTextCharFormat

from tests.charon_test import CharonTest


class TestQTextBlock(CharonTest):
  """The functions of QTextBlock."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBlock()
    self.other = QTextBlock()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextBlock::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::position() const
    self.assertAnswer(one.position(), 0)
    self.assertAnswer(other.position(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QTextBlock::contains(int position) const
    self.assertAnswer(one.contains(2), False)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), False)
    self.assertAnswer(other.contains(7), False)

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QTextLayout *QTextBlock::layout() const
    self.assertIsNone(one.layout())
    self.assertIsNone(other.layout())

  def test_block_format(self) -> None:
    """What 'blockFormat' answers."""
    one, other = self.one, self.other
    #  QTextBlockFormat QTextBlock::blockFormat() const
    given = one.blockFormat()
    self.assertIs(type(given), QTextBlockFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.isBlockFormat(), False)
    given = other.blockFormat()
    self.assertIs(type(given), QTextBlockFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.isBlockFormat(), False)

  def test_block_format_index(self) -> None:
    """What 'blockFormatIndex' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::blockFormatIndex() const
    self.assertAnswer(one.blockFormatIndex(), -1)
    self.assertAnswer(other.blockFormatIndex(), -1)

  def test_char_format(self) -> None:
    """What 'charFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QTextBlock::charFormat() const
    given = one.charFormat()
    self.assertIs(type(given), QTextCharFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.isCharFormat(), False)
    given = other.charFormat()
    self.assertIs(type(given), QTextCharFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.isCharFormat(), False)

  def test_char_format_index(self) -> None:
    """What 'charFormatIndex' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::charFormatIndex() const
    self.assertAnswer(one.charFormatIndex(), -1)
    self.assertAnswer(other.charFormatIndex(), -1)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QTextBlock::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_text_formats(self) -> None:
    """What 'textFormats' answers."""
    one, other = self.one, self.other
    #  QList<QTextLayout::FormatRange> QTextBlock::textFormats() const
    self.assertEqual(len(one.textFormats()), 0)
    self.assertEqual(len(other.textFormats()), 0)

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  const QTextDocument *QTextBlock::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_text_list(self) -> None:
    """What 'textList' answers."""
    one, other = self.one, self.other
    #  QTextList *QTextBlock::textList() const
    self.assertIsNone(one.textList())
    self.assertIsNone(other.textList())

  def test_user_data(self) -> None:
    """What 'userData' answers."""
    one, other = self.one, self.other
    #  QTextBlockUserData *QTextBlock::userData() const
    self.assertIsNone(one.userData())
    self.assertIsNone(other.userData())

  def test_user_state(self) -> None:
    """What 'userState' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::userState() const
    self.assertAnswer(one.userState(), -1)
    self.assertAnswer(other.userState(), -1)

  def test_revision(self) -> None:
    """What 'revision' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::revision() const
    self.assertAnswer(one.revision(), -1)
    self.assertAnswer(other.revision(), -1)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QTextBlock::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_block_number(self) -> None:
    """What 'blockNumber' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::blockNumber() const
    self.assertAnswer(one.blockNumber(), -1)
    self.assertAnswer(other.blockNumber(), -1)

  def test_first_line_number(self) -> None:
    """What 'firstLineNumber' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::firstLineNumber() const
    self.assertAnswer(one.firstLineNumber(), -1)
    self.assertAnswer(other.firstLineNumber(), -1)

  def test_line_count(self) -> None:
    """What 'lineCount' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::lineCount() const
    self.assertAnswer(one.lineCount(), -1)
    self.assertAnswer(other.lineCount(), -1)

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextBlock::next() const
    given = one.next()
    self.assertIs(type(given), QTextBlock)
    given = other.next()
    self.assertIs(type(given), QTextBlock)

  def test_previous(self) -> None:
    """What 'previous' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextBlock::previous() const
    given = one.previous()
    self.assertIs(type(given), QTextBlock)
    given = other.previous()
    self.assertIs(type(given), QTextBlock)

  def test_fragment_index(self) -> None:
    """What 'fragmentIndex' answers."""
    one, other = self.one, self.other
    #  int QTextBlock::fragmentIndex() const
    self.assertAnswer(one.fragmentIndex(), 0)
    self.assertAnswer(other.fragmentIndex(), 0)

  def test_set_user_state(self) -> None:
    """What 'setUserState' answers."""
    one, other = self.one, self.other
    #  void QTextBlock::setUserState(int state)
    one.setUserState(2)
    other.setUserState(3)

  def test_set_revision(self) -> None:
    """What 'setRevision' answers."""
    one, other = self.one, self.other
    #  void QTextBlock::setRevision(int rev)
    one.setRevision(2)
    other.setRevision(3)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QTextBlock::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)

  def test_set_line_count(self) -> None:
    """What 'setLineCount' answers."""
    one, other = self.one, self.other
    #  void QTextBlock::setLineCount(int count)
    one.setLineCount(2)
    other.setLineCount(3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QTextBlock::operator==(const QTextBlock &o) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTextBlock(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QTextBlock::operator!=(const QTextBlock &o) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTextBlock(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QTextBlock::operator<(const QTextBlock &o) const
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QTextBlock(), False)

  def test_made(self) -> None:
    """What a new QTextBlock answers."""
    one, other = self.one, self.other
    #  QTextBlock::QTextBlock()
    made = QTextBlock()
    #  QTextBlock::QTextBlock(const QTextBlock &o)
    made = QTextBlock(other)
    made = QTextBlock(one)

  def test_clear_layout(self) -> None:
    """What 'clearLayout' answers."""
    one, other = self.one, self.other
    #  void QTextBlock::clearLayout()
    one.clearLayout()
    other.clearLayout()
