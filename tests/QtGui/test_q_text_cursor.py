"""
TestQTextCursor asks each function of QTextCursor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextBlock, QTextBlockFormat
from cutienator.QtGui import QTextCharFormat, QTextCursor, QTextDocument
from cutienator.QtGui import QTextDocumentFragment, QTextFormat, QTextFrame
from cutienator.QtGui import QTextFrameFormat, QTextImageFormat
from cutienator.QtGui import QTextListFormat, QTextTableFormat

from tests.charon_test import CharonTest


class TestQTextCursor(CharonTest):
  """The functions of QTextCursor."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextCursor()
    self.other = QTextCursor()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::position() const
    self.assertAnswer(one.position(), -1)
    self.assertAnswer(other.position(), -1)

  def test_position_in_block(self) -> None:
    """What 'positionInBlock' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::positionInBlock() const
    self.assertAnswer(one.positionInBlock(), 0)
    self.assertAnswer(other.positionInBlock(), 0)

  def test_anchor(self) -> None:
    """What 'anchor' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::anchor() const
    self.assertAnswer(one.anchor(), -1)
    self.assertAnswer(other.anchor(), -1)

  def test_visual_navigation(self) -> None:
    """What 'visualNavigation' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::visualNavigation() const
    self.assertAnswer(one.visualNavigation(), False)
    self.assertAnswer(other.visualNavigation(), False)

  def test_vertical_movement_x(self) -> None:
    """What 'verticalMovementX' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::verticalMovementX() const
    self.assertAnswer(one.verticalMovementX(), -1)
    self.assertAnswer(other.verticalMovementX(), -1)

  def test_keep_position_on_insert(self) -> None:
    """What 'keepPositionOnInsert' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::keepPositionOnInsert() const
    self.assertAnswer(one.keepPositionOnInsert(), False)
    self.assertAnswer(other.keepPositionOnInsert(), False)

  def test_has_selection(self) -> None:
    """What 'hasSelection' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::hasSelection() const
    self.assertAnswer(one.hasSelection(), False)
    self.assertAnswer(other.hasSelection(), False)

  def test_has_complex_selection(self) -> None:
    """What 'hasComplexSelection' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::hasComplexSelection() const
    self.assertAnswer(one.hasComplexSelection(), False)
    self.assertAnswer(other.hasComplexSelection(), False)

  def test_selection_start(self) -> None:
    """What 'selectionStart' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::selectionStart() const
    self.assertAnswer(one.selectionStart(), -1)
    self.assertAnswer(other.selectionStart(), -1)

  def test_selection_end(self) -> None:
    """What 'selectionEnd' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::selectionEnd() const
    self.assertAnswer(one.selectionEnd(), -1)
    self.assertAnswer(other.selectionEnd(), -1)

  def test_selected_text(self) -> None:
    """What 'selectedText' answers."""
    one, other = self.one, self.other
    #  QString QTextCursor::selectedText() const
    self.assertAnswer(one.selectedText(), '')
    self.assertAnswer(other.selectedText(), '')

  def test_selection(self) -> None:
    """What 'selection' answers."""
    one, other = self.one, self.other
    #  QTextDocumentFragment QTextCursor::selection() const
    given = one.selection()
    self.assertIs(type(given), QTextDocumentFragment)
    given = other.selection()
    self.assertIs(type(given), QTextDocumentFragment)

  def test_block(self) -> None:
    """What 'block' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextCursor::block() const
    given = one.block()
    self.assertIs(type(given), QTextBlock)
    given = other.block()
    self.assertIs(type(given), QTextBlock)

  def test_char_format(self) -> None:
    """What 'charFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QTextCursor::charFormat() const
    given = one.charFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.charFormat()
    self.assertIs(type(given), QTextCharFormat)

  def test_block_format(self) -> None:
    """What 'blockFormat' answers."""
    one, other = self.one, self.other
    #  QTextBlockFormat QTextCursor::blockFormat() const
    given = one.blockFormat()
    self.assertIs(type(given), QTextBlockFormat)
    given = other.blockFormat()
    self.assertIs(type(given), QTextBlockFormat)

  def test_block_char_format(self) -> None:
    """What 'blockCharFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QTextCursor::blockCharFormat() const
    given = one.blockCharFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.blockCharFormat()
    self.assertIs(type(given), QTextCharFormat)

  def test_at_block_start(self) -> None:
    """What 'atBlockStart' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::atBlockStart() const
    self.assertAnswer(one.atBlockStart(), False)
    self.assertAnswer(other.atBlockStart(), False)

  def test_at_block_end(self) -> None:
    """What 'atBlockEnd' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::atBlockEnd() const
    self.assertAnswer(one.atBlockEnd(), False)
    self.assertAnswer(other.atBlockEnd(), False)

  def test_at_start(self) -> None:
    """What 'atStart' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::atStart() const
    self.assertAnswer(one.atStart(), False)
    self.assertAnswer(other.atStart(), False)

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::atEnd() const
    self.assertAnswer(one.atEnd(), False)
    self.assertAnswer(other.atEnd(), False)

  def test_current_list(self) -> None:
    """What 'currentList' answers."""
    one, other = self.one, self.other
    #  QTextList *QTextCursor::currentList() const
    self.assertIsNone(one.currentList())
    self.assertIsNone(other.currentList())

  def test_current_table(self) -> None:
    """What 'currentTable' answers."""
    one, other = self.one, self.other
    #  QTextTable *QTextCursor::currentTable() const
    self.assertIsNone(one.currentTable())
    self.assertIsNone(other.currentTable())

  def test_current_frame(self) -> None:
    """What 'currentFrame' answers."""
    one, other = self.one, self.other
    #  QTextFrame *QTextCursor::currentFrame() const
    self.assertIsNone(one.currentFrame())
    self.assertIsNone(other.currentFrame())

  def test_is_copy_of(self) -> None:
    """What 'isCopyOf' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::isCopyOf(const QTextCursor &other) const
    self.assertAnswer(one.isCopyOf(other), True)
    self.assertAnswer(other.isCopyOf(one), True)
    self.assertAnswer(one.isCopyOf(one), True)
    self.assertAnswer(other.isCopyOf(QTextCursor()), True)

  def test_block_number(self) -> None:
    """What 'blockNumber' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::blockNumber() const
    self.assertAnswer(one.blockNumber(), 0)
    self.assertAnswer(other.blockNumber(), 0)

  def test_column_number(self) -> None:
    """What 'columnNumber' answers."""
    one, other = self.one, self.other
    #  int QTextCursor::columnNumber() const
    self.assertAnswer(one.columnNumber(), 0)
    self.assertAnswer(other.columnNumber(), 0)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setPosition(int pos, MoveMode mode)
    one.setPosition(2, QTextCursor.MoveMode.KeepAnchor)
    other.setPosition(3, QTextCursor.MoveMode.KeepAnchor)
    one.setPosition(2)

  def test_set_visual_navigation(self) -> None:
    """What 'setVisualNavigation' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setVisualNavigation(bool b)
    one.setVisualNavigation(True)
    other.setVisualNavigation(False)

  def test_set_vertical_movement_x(self) -> None:
    """What 'setVerticalMovementX' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setVerticalMovementX(int x)
    one.setVerticalMovementX(2)
    other.setVerticalMovementX(3)

  def test_set_keep_position_on_insert(self) -> None:
    """What 'setKeepPositionOnInsert' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setKeepPositionOnInsert(bool b)
    one.setKeepPositionOnInsert(True)
    other.setKeepPositionOnInsert(False)

  def test_set_char_format(self) -> None:
    """What 'setCharFormat' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setCharFormat(const QTextCharFormat &format)
    one.setCharFormat(QTextCharFormat(QTextFormat(2)))
    other.setCharFormat(QTextCharFormat())

  def test_set_block_format(self) -> None:
    """What 'setBlockFormat' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setBlockFormat(const QTextBlockFormat &format)
    one.setBlockFormat(QTextBlockFormat(QTextFormat(2)))
    other.setBlockFormat(QTextBlockFormat())

  def test_set_block_char_format(self) -> None:
    """What 'setBlockCharFormat' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::setBlockCharFormat(const QTextCharFormat &format)
    one.setBlockCharFormat(QTextCharFormat(QTextFormat(2)))
    other.setBlockCharFormat(QTextCharFormat())

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::operator!=(const QTextCursor &rhs) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTextCursor(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::operator<(const QTextCursor &rhs) const
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QTextCursor(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::operator<=(const QTextCursor &rhs) const
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QTextCursor(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::operator==(const QTextCursor &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTextCursor(), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::operator>=(const QTextCursor &rhs) const
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, False)
    self.assertAnswer(other >= QTextCursor(), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::operator>(const QTextCursor &rhs) const
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QTextCursor(), False)

  def test_made(self) -> None:
    """What a new QTextCursor answers."""
    one, other = self.one, self.other
    #  QTextCursor::QTextCursor()
    made = QTextCursor()
    #  QTextCursor::QTextCursor(QTextDocument *document)
    document3 = QTextDocument()
    made = QTextCursor(document3)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.position(), 0)
    self.assertAnswer(made.anchor(), 0)
    self.assertAnswer(made.verticalMovementX(), 0)
    self.assertAnswer(made.selectionStart(), 0)
    self.assertAnswer(made.selectionEnd(), 0)
    self.assertAnswer(made.atBlockStart(), True)
    self.assertAnswer(made.atBlockEnd(), True)
    self.assertAnswer(made.atStart(), True)
    self.assertAnswer(made.atEnd(), True)
    document4 = QTextDocument()
    made = QTextCursor(document4)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.position(), 0)
    self.assertAnswer(made.anchor(), 0)
    self.assertAnswer(made.verticalMovementX(), 0)
    self.assertAnswer(made.selectionStart(), 0)
    self.assertAnswer(made.selectionEnd(), 0)
    self.assertAnswer(made.atBlockStart(), True)
    self.assertAnswer(made.atBlockEnd(), True)
    self.assertAnswer(made.atStart(), True)
    self.assertAnswer(made.atEnd(), True)
    #  QTextCursor::QTextCursor(QTextFrame *frame)
    frame3 = QTextFrame(QTextDocument())
    made = QTextCursor(frame3)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.position(), 0)
    self.assertAnswer(made.anchor(), 0)
    self.assertAnswer(made.verticalMovementX(), 0)
    self.assertAnswer(made.selectionStart(), 0)
    self.assertAnswer(made.selectionEnd(), 0)
    self.assertAnswer(made.atBlockStart(), True)
    self.assertAnswer(made.atBlockEnd(), True)
    self.assertAnswer(made.atStart(), True)
    self.assertAnswer(made.atEnd(), True)
    frame4 = QTextFrame(QTextDocument())
    made = QTextCursor(frame4)
    self.assertAnswer(made.isNull(), False)
    self.assertAnswer(made.position(), 0)
    self.assertAnswer(made.anchor(), 0)
    self.assertAnswer(made.verticalMovementX(), 0)
    self.assertAnswer(made.selectionStart(), 0)
    self.assertAnswer(made.selectionEnd(), 0)
    self.assertAnswer(made.atBlockStart(), True)
    self.assertAnswer(made.atBlockEnd(), True)
    self.assertAnswer(made.atStart(), True)
    self.assertAnswer(made.atEnd(), True)
    #  QTextCursor::QTextCursor(const QTextCursor &cursor)
    made = QTextCursor(other)
    made = QTextCursor(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::swap(QTextCursor &other)
    one.swap(other)
    other.swap(one)

  def test_insert_text(self) -> None:
    """What 'insertText' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::insertText(const QString &text)
    one.insertText('Hello World')
    other.insertText('abcdefgh')
    #  void QTextCursor::insertText(const QString &text, const
    #      QTextCharFormat &format)
    one.insertText('Hello World', QTextCharFormat(QTextFormat(2)))
    other.insertText('abcdefgh', QTextCharFormat())

  def test_move_position(self) -> None:
    """What 'movePosition' answers."""
    one, other = self.one, self.other
    #  bool QTextCursor::movePosition(MoveOperation op, MoveMode a1, int n)
    self.assertAnswer(
        one.movePosition(
            QTextCursor.MoveOperation.Start,
            QTextCursor.MoveMode.KeepAnchor,
            2),
        False)
    self.assertAnswer(
        other.movePosition(
            QTextCursor.MoveOperation.PreviousRow,
            QTextCursor.MoveMode.KeepAnchor,
            3),
        False)
    self.assertAnswer(
        one.movePosition(
            QTextCursor.MoveOperation.EndOfLine,
            QTextCursor.MoveMode.KeepAnchor,
            5),
        False)
    self.assertAnswer(
        other.movePosition(
            QTextCursor.MoveOperation.Left,
            QTextCursor.MoveMode.KeepAnchor,
            7),
        False)
    self.assertAnswer(
        one.movePosition(QTextCursor.MoveOperation.Start), False)
    self.assertAnswer(
        one.movePosition(
            QTextCursor.MoveOperation.Start,
            QTextCursor.MoveMode.KeepAnchor),
        False)

  def test_delete_char(self) -> None:
    """What 'deleteChar' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::deleteChar()
    one.deleteChar()
    other.deleteChar()

  def test_delete_previous_char(self) -> None:
    """What 'deletePreviousChar' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::deletePreviousChar()
    one.deletePreviousChar()
    other.deletePreviousChar()

  def test_select(self) -> None:
    """What 'select' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::select(SelectionType selection)
    one.select(QTextCursor.SelectionType.LineUnderCursor)
    other.select(QTextCursor.SelectionType.Document)

  def test_remove_selected_text(self) -> None:
    """What 'removeSelectedText' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::removeSelectedText()
    one.removeSelectedText()
    other.removeSelectedText()

  def test_clear_selection(self) -> None:
    """What 'clearSelection' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::clearSelection()
    one.clearSelection()
    other.clearSelection()

  def test_selected_table_cells(self) -> None:
    """What 'selectedTableCells' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::selectedTableCells(int *firstRow, int *numRows, int
    #      *firstColumn, int *numColumns) const
    self.assertAnswer(one.selectedTableCells(), (-1, -1, -1, -1))
    self.assertAnswer(other.selectedTableCells(), (-1, -1, -1, -1))

  def test_merge_char_format(self) -> None:
    """What 'mergeCharFormat' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::mergeCharFormat(const QTextCharFormat &modifier)
    one.mergeCharFormat(QTextCharFormat(QTextFormat(2)))
    other.mergeCharFormat(QTextCharFormat())

  def test_merge_block_format(self) -> None:
    """What 'mergeBlockFormat' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::mergeBlockFormat(const QTextBlockFormat &modifier)
    one.mergeBlockFormat(QTextBlockFormat(QTextFormat(2)))
    other.mergeBlockFormat(QTextBlockFormat())

  def test_merge_block_char_format(self) -> None:
    """What 'mergeBlockCharFormat' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::mergeBlockCharFormat(const QTextCharFormat
    #      &modifier)
    one.mergeBlockCharFormat(QTextCharFormat(QTextFormat(2)))
    other.mergeBlockCharFormat(QTextCharFormat())

  def test_insert_block(self) -> None:
    """What 'insertBlock' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::insertBlock()
    one.insertBlock()
    other.insertBlock()
    #  void QTextCursor::insertBlock(const QTextBlockFormat &format)
    one.insertBlock(QTextBlockFormat(QTextFormat(2)))
    other.insertBlock(QTextBlockFormat())
    #  void QTextCursor::insertBlock(const QTextBlockFormat &format, const
    #      QTextCharFormat &charFormat)
    one.insertBlock(
        QTextBlockFormat(QTextFormat(2)), QTextCharFormat(QTextFormat(2)))
    other.insertBlock(QTextBlockFormat(), QTextCharFormat())

  def test_insert_list(self) -> None:
    """What 'insertList' answers."""
    one, other = self.one, self.other
    #  QTextList *QTextCursor::insertList(const QTextListFormat &format)
    self.assertIsNone(one.insertList(QTextListFormat(QTextFormat(2))))
    self.assertIsNone(other.insertList(QTextListFormat()))
    #  QTextList *QTextCursor::insertList(QTextListFormat::Style style)
    self.assertIsNone(one.insertList(QTextListFormat.Style.ListDisc))
    self.assertIsNone(other.insertList(QTextListFormat.Style.ListUpperRoman))

  def test_create_list(self) -> None:
    """What 'createList' answers."""
    one, other = self.one, self.other
    #  QTextList *QTextCursor::createList(const QTextListFormat &format)
    self.assertIsNone(one.createList(QTextListFormat(QTextFormat(2))))
    self.assertIsNone(other.createList(QTextListFormat()))
    #  QTextList *QTextCursor::createList(QTextListFormat::Style style)
    self.assertIsNone(one.createList(QTextListFormat.Style.ListDisc))
    self.assertIsNone(other.createList(QTextListFormat.Style.ListUpperRoman))

  def test_insert_table(self) -> None:
    """What 'insertTable' answers."""
    one, other = self.one, self.other
    #  QTextTable *QTextCursor::insertTable(int rows, int cols, const
    #      QTextTableFormat &format)
    self.assertIsNone(
        one.insertTable(2, 3, QTextTableFormat(QTextFormat(2))))
    self.assertIsNone(other.insertTable(3, 5, QTextTableFormat()))
    #  QTextTable *QTextCursor::insertTable(int rows, int cols)
    self.assertIsNone(one.insertTable(2, 3))
    self.assertIsNone(other.insertTable(3, 5))

  def test_insert_frame(self) -> None:
    """What 'insertFrame' answers."""
    one, other = self.one, self.other
    #  QTextFrame *QTextCursor::insertFrame(const QTextFrameFormat &format)
    self.assertIsNone(one.insertFrame(QTextFrameFormat(QTextFormat(2))))
    self.assertIsNone(other.insertFrame(QTextFrameFormat()))

  def test_insert_fragment(self) -> None:
    """What 'insertFragment' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::insertFragment(const QTextDocumentFragment
    #      &fragment)
    one.insertFragment(QTextDocumentFragment(QTextDocument()))
    other.insertFragment(QTextDocumentFragment())

  def test_insert_html(self) -> None:
    """What 'insertHtml' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::insertHtml(const QString &html)
    one.insertHtml('Hello World')
    other.insertHtml('abcdefgh')

  def test_insert_markdown(self) -> None:
    """What 'insertMarkdown' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::insertMarkdown(const QString &markdown,
    #      QTextDocument::MarkdownFeatures features)
    one.insertMarkdown(
        'Hello World', QTextDocument.MarkdownFeatures.MarkdownNoHTML)
    other.insertMarkdown(
        'abcdefgh', QTextDocument.MarkdownFeatures.MarkdownDialectGitHub)
    one.insertMarkdown('Hello World')

  def test_insert_image(self) -> None:
    """What 'insertImage' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::insertImage(const QTextImageFormat &format,
    #      QTextFrameFormat::Position alignment)
    one.insertImage(
        QTextImageFormat(QTextFormat(2)),
        QTextFrameFormat.Position.FloatLeft)
    other.insertImage(
        QTextImageFormat(), QTextFrameFormat.Position.FloatRight)
    #  void QTextCursor::insertImage(const QTextImageFormat &format)
    one.insertImage(QTextImageFormat(QTextFormat(2)))
    other.insertImage(QTextImageFormat())
    #  void QTextCursor::insertImage(const QString &name)
    one.insertImage('Hello World')
    other.insertImage('abcdefgh')

  def test_begin_edit_block(self) -> None:
    """What 'beginEditBlock' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::beginEditBlock()
    one.beginEditBlock()
    other.beginEditBlock()

  def test_join_previous_edit_block(self) -> None:
    """What 'joinPreviousEditBlock' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::joinPreviousEditBlock()
    one.joinPreviousEditBlock()
    other.joinPreviousEditBlock()

  def test_end_edit_block(self) -> None:
    """What 'endEditBlock' answers."""
    one, other = self.one, self.other
    #  void QTextCursor::endEditBlock()
    one.endEditBlock()
    other.endEditBlock()
