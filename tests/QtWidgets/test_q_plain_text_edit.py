"""
TestQPlainTextEdit asks each function of QPlainTextEdit what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPoint, QPointF, QRect
from cutienator.QtCore import QRectF, QRegularExpression, QSize, QTimerEvent
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QContextMenuEvent, QDragEnterEvent
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QFocusEvent, QInputMethodEvent, QKeyEvent
from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
from cutienator.QtGui import QShowEvent, QTextBlock, QTextCharFormat
from cutienator.QtGui import QTextCursor, QTextDocument, QTextFormat
from cutienator.QtGui import QTextOption, QWheelEvent
from cutienator.QtWidgets import QApplication, QMenu, QPlainTextEdit, QWidget

from tests.charon_test import CharonTest


class TestQPlainTextEdit(CharonTest):
  """The functions of QPlainTextEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlainTextEdit()
    self.other = QPlainTextEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlainTextEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlainTextEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlainTextEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlainTextEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlainTextEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlainTextEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QTextDocument *QPlainTextEdit::document() const
    self.assertIs(type(one.document()), QTextDocument)
    self.assertIs(type(other.document()), QTextDocument)

  def test_placeholder_text(self) -> None:
    """What 'placeholderText' answers."""
    one, other = self.one, self.other
    #  QString QPlainTextEdit::placeholderText() const
    self.assertAnswer(one.placeholderText(), '')
    self.assertAnswer(other.placeholderText(), '')

  def test_text_cursor(self) -> None:
    """What 'textCursor' answers."""
    one, other = self.one, self.other
    #  QTextCursor QPlainTextEdit::textCursor() const
    given = one.textCursor()
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.verticalMovementX(), 0)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)
    given = other.textCursor()
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.verticalMovementX(), 0)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_text_interaction_flags(self) -> None:
    """What 'textInteractionFlags' answers."""
    one, other = self.one, self.other
    #  Qt::TextInteractionFlags QPlainTextEdit::textInteractionFlags() const
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextEditorInteraction)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.TextEditorInteraction)

  def test_current_char_format(self) -> None:
    """What 'currentCharFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QPlainTextEdit::currentCharFormat() const
    given = one.currentCharFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.currentCharFormat()
    self.assertIs(type(given), QTextCharFormat)

  def test_tab_changes_focus(self) -> None:
    """What 'tabChangesFocus' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::tabChangesFocus() const
    self.assertAnswer(one.tabChangesFocus(), False)
    self.assertAnswer(other.tabChangesFocus(), False)

  def test_document_title(self) -> None:
    """What 'documentTitle' answers."""
    one, other = self.one, self.other
    #  QString QPlainTextEdit::documentTitle() const
    self.assertAnswer(one.documentTitle(), '')
    self.assertAnswer(other.documentTitle(), '')

  def test_is_undo_redo_enabled(self) -> None:
    """What 'isUndoRedoEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::isUndoRedoEnabled() const
    self.assertAnswer(one.isUndoRedoEnabled(), True)
    self.assertAnswer(other.isUndoRedoEnabled(), True)

  def test_maximum_block_count(self) -> None:
    """What 'maximumBlockCount' answers."""
    one, other = self.one, self.other
    #  int QPlainTextEdit::maximumBlockCount() const
    self.assertAnswer(one.maximumBlockCount(), 0)
    self.assertAnswer(other.maximumBlockCount(), 0)

  def test_line_wrap_mode(self) -> None:
    """What 'lineWrapMode' answers."""
    one, other = self.one, self.other
    #  LineWrapMode QPlainTextEdit::lineWrapMode() const
    self.assertAnswer(
        one.lineWrapMode(), QPlainTextEdit.LineWrapMode.WidgetWidth)
    self.assertAnswer(
        other.lineWrapMode(), QPlainTextEdit.LineWrapMode.WidgetWidth)

  def test_word_wrap_mode(self) -> None:
    """What 'wordWrapMode' answers."""
    one, other = self.one, self.other
    #  QTextOption::WrapMode QPlainTextEdit::wordWrapMode() const
    self.assertAnswer(
        one.wordWrapMode(),
        QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    self.assertAnswer(
        other.wordWrapMode(),
        QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)

  def test_background_visible(self) -> None:
    """What 'backgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::backgroundVisible() const
    self.assertAnswer(one.backgroundVisible(), False)
    self.assertAnswer(other.backgroundVisible(), False)

  def test_center_on_scroll(self) -> None:
    """What 'centerOnScroll' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::centerOnScroll() const
    self.assertAnswer(one.centerOnScroll(), False)
    self.assertAnswer(other.centerOnScroll(), False)

  def test_to_plain_text(self) -> None:
    """What 'toPlainText' answers."""
    one, other = self.one, self.other
    #  QString QPlainTextEdit::toPlainText() const
    self.assertAnswer(one.toPlainText(), '')
    self.assertAnswer(other.toPlainText(), '')

  def test_cursor_for_position(self) -> None:
    """What 'cursorForPosition' answers."""
    one, other = self.one, self.other
    #  QTextCursor QPlainTextEdit::cursorForPosition(const QPoint &pos) const
    given = one.cursorForPosition(QPoint(3, -4))
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.verticalMovementX(), 4)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)
    given = other.cursorForPosition(QPoint(-7, 5))
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.verticalMovementX(), 4)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)

  def test_cursor_rect(self) -> None:
    """What 'cursorRect' answers."""
    one, other = self.one, self.other
    #  QRect QPlainTextEdit::cursorRect(const QTextCursor &cursor) const
    self.assertAnswer(one.cursorRect(QTextCursor()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.cursorRect(QTextCursor()), QRect(0, 0, 0, 0))

  def test_anchor_at(self) -> None:
    """What 'anchorAt' answers."""
    one, other = self.one, self.other
    #  QString QPlainTextEdit::anchorAt(const QPoint &pos) const
    self.assertAnswer(one.anchorAt(QPoint(3, -4)), '')
    self.assertAnswer(other.anchorAt(QPoint(-7, 5)), '')

  def test_overwrite_mode(self) -> None:
    """What 'overwriteMode' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::overwriteMode() const
    self.assertAnswer(one.overwriteMode(), False)
    self.assertAnswer(other.overwriteMode(), False)

  def test_tab_stop_distance(self) -> None:
    """What 'tabStopDistance' answers."""
    one, other = self.one, self.other
    #  qreal QPlainTextEdit::tabStopDistance() const
    self.assertAnswer(one.tabStopDistance(), 80.0)
    self.assertAnswer(other.tabStopDistance(), 80.0)

  def test_cursor_width(self) -> None:
    """What 'cursorWidth' answers."""
    one, other = self.one, self.other
    #  int QPlainTextEdit::cursorWidth() const
    self.assertAnswer(one.cursorWidth(), 1)
    self.assertAnswer(other.cursorWidth(), 1)

  def test_extra_selections(self) -> None:
    """What 'extraSelections' answers."""
    one, other = self.one, self.other
    #  QList<QTextEdit::ExtraSelection> QPlainTextEdit::extraSelections()
    #      const
    self.assertEqual(len(one.extraSelections()), 0)
    self.assertEqual(len(other.extraSelections()), 0)

  def test_can_paste(self) -> None:
    """What 'canPaste' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::canPaste() const
    self.assertAnswer(one.canPaste(), False)
    self.assertAnswer(other.canPaste(), False)

  def test_block_count(self) -> None:
    """What 'blockCount' answers."""
    one, other = self.one, self.other
    #  int QPlainTextEdit::blockCount() const
    self.assertAnswer(one.blockCount(), 1)
    self.assertAnswer(other.blockCount(), 1)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QPlainTextEdit::inputMethodQuery(Qt::InputMethodQuery
    #      property) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())
    #  QVariant QPlainTextEdit::inputMethodQuery(Qt::InputMethodQuery query,
    #      QVariant argument) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled, QVariant(5)),
        QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(
            Qt.InputMethodQuery.ImQueryAll, QVariant('12')),
        QVariant())

  def test_create_mime_data_from_selection(self) -> None:
    """What 'createMimeDataFromSelection' answers."""
    one, other = self.one, self.other
    #  QMimeData *QPlainTextEdit::createMimeDataFromSelection() const
    self.assertIs(type(one.createMimeDataFromSelection()), QMimeData)
    self.assertIs(type(other.createMimeDataFromSelection()), QMimeData)

  def test_can_insert_from_mime_data(self) -> None:
    """What 'canInsertFromMimeData' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::canInsertFromMimeData(const QMimeData *source)
    #      const
    source = QMimeData()
    self.assertAnswer(one.canInsertFromMimeData(source), False)
    source2 = QMimeData()
    self.assertAnswer(other.canInsertFromMimeData(source2), False)
    source3 = QMimeData()
    self.assertAnswer(one.canInsertFromMimeData(source3), False)
    source4 = QMimeData()
    self.assertAnswer(other.canInsertFromMimeData(source4), False)

  def test_first_visible_block(self) -> None:
    """What 'firstVisibleBlock' answers."""
    one, other = self.one, self.other
    #  QTextBlock QPlainTextEdit::firstVisibleBlock() const
    given = one.firstVisibleBlock()
    self.assertIs(type(given), QTextBlock)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.length(), 1)
    self.assertAnswer(given.blockFormatIndex(), 1)
    self.assertAnswer(given.charFormatIndex(), 0)
    self.assertAnswer(given.revision(), 0)
    self.assertAnswer(given.blockNumber(), 0)
    self.assertAnswer(given.firstLineNumber(), 0)
    self.assertAnswer(given.lineCount(), 1)
    self.assertAnswer(given.fragmentIndex(), 1)
    given = other.firstVisibleBlock()
    self.assertIs(type(given), QTextBlock)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.length(), 1)
    self.assertAnswer(given.blockFormatIndex(), 1)
    self.assertAnswer(given.charFormatIndex(), 0)
    self.assertAnswer(given.revision(), 0)
    self.assertAnswer(given.blockNumber(), 0)
    self.assertAnswer(given.firstLineNumber(), 0)
    self.assertAnswer(given.lineCount(), 1)
    self.assertAnswer(given.fragmentIndex(), 1)

  def test_content_offset(self) -> None:
    """What 'contentOffset' answers."""
    one, other = self.one, self.other
    #  QPointF QPlainTextEdit::contentOffset() const
    self.assertAnswer(one.contentOffset(), QPointF(0.0, 4.0))
    self.assertAnswer(other.contentOffset(), QPointF(0.0, 4.0))

  def test_block_bounding_rect(self) -> None:
    """What 'blockBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPlainTextEdit::blockBoundingRect(const QTextBlock &block)
    #      const
    self.assertAnswer(
        one.blockBoundingRect(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.blockBoundingRect(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_block_bounding_geometry(self) -> None:
    """What 'blockBoundingGeometry' answers."""
    one, other = self.one, self.other
    #  QRectF QPlainTextEdit::blockBoundingGeometry(const QTextBlock &block)
    #      const
    self.assertAnswer(
        one.blockBoundingGeometry(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.blockBoundingGeometry(QTextBlock()),
        QRectF(0.0, 0.0, 0.0, 0.0))

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setDocument(QTextDocument *document)
    document = QTextDocument()
    one.setDocument(document)
    document2 = QTextDocument()
    other.setDocument(document2)

  def test_set_placeholder_text(self) -> None:
    """What 'setPlaceholderText' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setPlaceholderText(const QString
    #      &placeholderText)
    one.setPlaceholderText('Hello World')
    self.assertAnswer(one.placeholderText(), 'Hello World')
    other.setPlaceholderText('abcdefgh')
    self.assertAnswer(other.placeholderText(), 'abcdefgh')

  def test_set_text_cursor(self) -> None:
    """What 'setTextCursor' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setTextCursor(const QTextCursor &cursor)
    one.setTextCursor(QTextCursor())
    other.setTextCursor(QTextCursor())

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setReadOnly(bool ro)
    one.setReadOnly(True)
    self.assertAnswer(one.isReadOnly(), True)
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextSelectableByMouse)
    other.setReadOnly(False)

  def test_set_text_interaction_flags(self) -> None:
    """What 'setTextInteractionFlags' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setTextInteractionFlags(Qt::TextInteractionFlags
    #      flags)
    one.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextSelectableByMouse)
    self.assertAnswer(one.isReadOnly(), True)
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextSelectableByMouse)
    other.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextBrowserInteraction)
    self.assertAnswer(other.isReadOnly(), True)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.TextBrowserInteraction)

  def test_set_current_char_format(self) -> None:
    """What 'setCurrentCharFormat' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setCurrentCharFormat(const QTextCharFormat
    #      &format)
    one.setCurrentCharFormat(QTextCharFormat(QTextFormat(2)))
    other.setCurrentCharFormat(QTextCharFormat())

  def test_set_tab_changes_focus(self) -> None:
    """What 'setTabChangesFocus' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setTabChangesFocus(bool b)
    one.setTabChangesFocus(True)
    self.assertAnswer(one.tabChangesFocus(), True)
    other.setTabChangesFocus(False)

  def test_set_document_title(self) -> None:
    """What 'setDocumentTitle' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setDocumentTitle(const QString &title)
    one.setDocumentTitle('Hello World')
    self.assertAnswer(one.documentTitle(), 'Hello World')
    other.setDocumentTitle('abcdefgh')
    self.assertAnswer(other.documentTitle(), 'abcdefgh')

  def test_set_undo_redo_enabled(self) -> None:
    """What 'setUndoRedoEnabled' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setUndoRedoEnabled(bool enable)
    one.setUndoRedoEnabled(True)
    other.setUndoRedoEnabled(False)
    self.assertAnswer(other.isUndoRedoEnabled(), False)

  def test_set_maximum_block_count(self) -> None:
    """What 'setMaximumBlockCount' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setMaximumBlockCount(int maximum)
    one.setMaximumBlockCount(2)
    self.assertAnswer(one.isUndoRedoEnabled(), False)
    self.assertAnswer(one.maximumBlockCount(), 2)
    other.setMaximumBlockCount(3)
    self.assertAnswer(other.isUndoRedoEnabled(), False)
    self.assertAnswer(other.maximumBlockCount(), 3)

  def test_set_line_wrap_mode(self) -> None:
    """What 'setLineWrapMode' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setLineWrapMode(LineWrapMode mode)
    one.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
    other.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)

  def test_set_word_wrap_mode(self) -> None:
    """What 'setWordWrapMode' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setWordWrapMode(QTextOption::WrapMode policy)
    one.setWordWrapMode(QTextOption.WrapMode.WordWrap)
    other.setWordWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)

  def test_set_background_visible(self) -> None:
    """What 'setBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setBackgroundVisible(bool visible)
    one.setBackgroundVisible(True)
    self.assertAnswer(one.backgroundVisible(), True)
    other.setBackgroundVisible(False)

  def test_set_center_on_scroll(self) -> None:
    """What 'setCenterOnScroll' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setCenterOnScroll(bool enabled)
    one.setCenterOnScroll(True)
    self.assertAnswer(one.centerOnScroll(), True)
    other.setCenterOnScroll(False)

  def test_set_overwrite_mode(self) -> None:
    """What 'setOverwriteMode' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setOverwriteMode(bool overwrite)
    one.setOverwriteMode(True)
    self.assertAnswer(one.overwriteMode(), True)
    other.setOverwriteMode(False)

  def test_set_tab_stop_distance(self) -> None:
    """What 'setTabStopDistance' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setTabStopDistance(qreal distance)
    one.setTabStopDistance(1.5)
    self.assertAnswer(one.tabStopDistance(), 1.5)
    other.setTabStopDistance(0.25)
    self.assertAnswer(other.tabStopDistance(), 0.25)

  def test_set_cursor_width(self) -> None:
    """What 'setCursorWidth' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setCursorWidth(int width)
    one.setCursorWidth(2)
    self.assertAnswer(one.cursorWidth(), 2)
    other.setCursorWidth(3)
    self.assertAnswer(other.cursorWidth(), 3)

  def test_set_plain_text(self) -> None:
    """What 'setPlainText' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::setPlainText(const QString &text)
    one.setPlainText('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    other.setPlainText('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QPlainTextEdit answers."""
    #  QPlainTextEdit::QPlainTextEdit(QWidget *parent)
    parent = QWidget()
    made = QPlainTextEdit(parent)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QPlainTextEdit(parent2)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QPlainTextEdit()
    #  QPlainTextEdit::QPlainTextEdit(const QString &text, QWidget *parent)
    parent3 = QWidget()
    made = QPlainTextEdit('Hello World', parent3)
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QPlainTextEdit('abcdefgh', parent4)
    self.assertAnswer(made.toPlainText(), 'abcdefgh')
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QPlainTextEdit('Hello World')
    self.assertAnswer(made.toPlainText(), 'Hello World')

  def test_merge_current_char_format(self) -> None:
    """What 'mergeCurrentCharFormat' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::mergeCurrentCharFormat(const QTextCharFormat
    #      &modifier)
    one.mergeCurrentCharFormat(QTextCharFormat(QTextFormat(2)))
    other.mergeCurrentCharFormat(QTextCharFormat())

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::find(const QString &exp, QTextDocument::FindFlags
    #      options)
    self.assertAnswer(
        one.find('Hello World', QTextDocument.FindFlags.FindBackward), False)
    self.assertAnswer(
        other.find('abcdefgh', QTextDocument.FindFlags.FindWholeWords),
        False)
    self.assertAnswer(
        one.find('x=1; y=2', QTextDocument.FindFlags.FindCaseSensitively),
        False)
    self.assertAnswer(
        other.find('Hello World', QTextDocument.FindFlags.FindBackward),
        False)
    self.assertAnswer(one.find('Hello World'), False)
    #  bool QPlainTextEdit::find(const QRegularExpression &exp,
    #      QTextDocument::FindFlags options)
    self.assertAnswer(
        one.find(
            QRegularExpression('l+(o)'),
            QTextDocument.FindFlags.FindBackward),
        False)
    self.assertAnswer(
        other.find(
            QRegularExpression('[a-e]+'),
            QTextDocument.FindFlags.FindWholeWords),
        False)
    self.assertAnswer(
        one.find(
            QRegularExpression('y='),
            QTextDocument.FindFlags.FindCaseSensitively),
        False)
    self.assertAnswer(
        other.find(
            QRegularExpression('l+(o)'),
            QTextDocument.FindFlags.FindBackward),
        False)
    self.assertAnswer(one.find(QRegularExpression('l+(o)')), False)

  def test_ensure_cursor_visible(self) -> None:
    """What 'ensureCursorVisible' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::ensureCursorVisible()
    one.ensureCursorVisible()
    other.ensureCursorVisible()

  def test_create_standard_context_menu(self) -> None:
    """What 'createStandardContextMenu' answers."""
    one, other = self.one, self.other
    #  QMenu *QPlainTextEdit::createStandardContextMenu()
    self.assertIs(type(one.createStandardContextMenu()), QMenu)
    self.assertEqual(len(one.children()), 5)
    self.assertIs(type(other.createStandardContextMenu()), QMenu)
    self.assertEqual(len(other.children()), 5)
    #  QMenu *QPlainTextEdit::createStandardContextMenu(const QPoint
    #      &position)
    self.assertIs(type(one.createStandardContextMenu(QPoint(3, -4))), QMenu)
    self.assertEqual(len(one.children()), 6)
    self.assertIs(
        type(other.createStandardContextMenu(QPoint(-7, 5))), QMenu)
    self.assertEqual(len(other.children()), 6)

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::moveCursor(QTextCursor::MoveOperation operation,
    #      QTextCursor::MoveMode mode)
    one.moveCursor(
        QTextCursor.MoveOperation.Start, QTextCursor.MoveMode.KeepAnchor)
    other.moveCursor(
        QTextCursor.MoveOperation.PreviousRow,
        QTextCursor.MoveMode.KeepAnchor)
    one.moveCursor(QTextCursor.MoveOperation.Start)

  def test_cut(self) -> None:
    """What 'cut' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::cut()
    one.cut()
    other.cut()

  def test_copy(self) -> None:
    """What 'copy' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::copy()
    one.copy()
    other.copy()

  def test_paste(self) -> None:
    """What 'paste' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::paste()
    one.paste()
    other.paste()

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::redo()
    one.redo()
    other.redo()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::clear()
    one.clear()
    other.clear()

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::selectAll()
    one.selectAll()
    other.selectAll()

  def test_insert_plain_text(self) -> None:
    """What 'insertPlainText' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::insertPlainText(const QString &text)
    one.insertPlainText('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    other.insertPlainText('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')

  def test_append_plain_text(self) -> None:
    """What 'appendPlainText' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::appendPlainText(const QString &text)
    one.appendPlainText('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    other.appendPlainText('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')

  def test_append_html(self) -> None:
    """What 'appendHtml' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::appendHtml(const QString &html)
    one.appendHtml('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    other.appendHtml('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')

  def test_center_cursor(self) -> None:
    """What 'centerCursor' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::centerCursor()
    one.centerCursor()
    other.centerCursor()

  def test_zoom_in(self) -> None:
    """What 'zoomIn' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::zoomIn(int range)
    one.zoomIn(2)
    other.zoomIn(3)
    one.zoomIn()

  def test_zoom_out(self) -> None:
    """What 'zoomOut' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::zoomOut(int range)
    one.zoomOut(2)
    self.assertAnswer(one.viewportSizeHint(), QSize(60, 40))
    other.zoomOut(3)
    self.assertAnswer(other.viewportSizeHint(), QSize(60, 40))
    one.zoomOut()

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::textChanged()
    self.assertEmits(one.textChanged, (), ())
    self.assertEmits(other.textChanged, (), ())

  def test_undo_available(self) -> None:
    """What 'undoAvailable' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::undoAvailable(bool b)
    self.assertEmits(one.undoAvailable, (True,), (True,))
    self.assertEmits(other.undoAvailable, (False,), (False,))

  def test_redo_available(self) -> None:
    """What 'redoAvailable' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::redoAvailable(bool b)
    self.assertEmits(one.redoAvailable, (True,), (True,))
    self.assertEmits(other.redoAvailable, (False,), (False,))

  def test_copy_available(self) -> None:
    """What 'copyAvailable' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::copyAvailable(bool b)
    self.assertEmits(one.copyAvailable, (True,), (True,))
    self.assertEmits(other.copyAvailable, (False,), (False,))

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_cursor_position_changed(self) -> None:
    """What 'cursorPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::cursorPositionChanged()
    self.assertEmits(one.cursorPositionChanged, (), ())
    self.assertEmits(other.cursorPositionChanged, (), ())

  def test_update_request(self) -> None:
    """What 'updateRequest' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::updateRequest(const QRect &rect, int dy)
    self.assertEmits(
        one.updateRequest,
        (QRect(2, 3, 40, 30), 2),
        (QRect(2, 3, 40, 30), 2))
    self.assertEmits(
        other.updateRequest,
        (QRect(-5, 10, 25, 15), 3),
        (QRect(-5, 10, 25, 15), 3))

  def test_block_count_changed(self) -> None:
    """What 'blockCountChanged' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::blockCountChanged(int newBlockCount)
    self.assertEmits(one.blockCountChanged, (2,), (2,))
    self.assertEmits(other.blockCountChanged, (3,), (3,))

  def test_modification_changed(self) -> None:
    """What 'modificationChanged' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::modificationChanged(bool a0)
    self.assertEmits(one.modificationChanged, (True,), (True,))
    self.assertEmits(other.modificationChanged, (False,), (False,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::timerEvent(QTimerEvent *e)
    e = QTimerEvent(3)
    one.timerEvent(e)
    e = QTimerEvent(5)
    other.timerEvent(e)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::keyPressEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(e)
    self.assertAnswer(one.toPlainText(), ' ')
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(e)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::keyReleaseEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(e)
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(e)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::resizeEvent(QResizeEvent *e)
    e = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(e)
    e = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(e)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::mousePressEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(e)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::mouseMoveEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(e)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::mouseReleaseEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(e)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::mouseDoubleClickEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(e)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QPlainTextEdit::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::contextMenuEvent(QContextMenuEvent *e)
    e = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(e)
    e = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(e)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::dragEnterEvent(QDragEnterEvent *e)
    e = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragEnterEvent(e)
    e = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragEnterEvent(e)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::dragLeaveEvent(QDragLeaveEvent *e)
    e = QDragLeaveEvent()
    one.dragLeaveEvent(e)
    e = QDragLeaveEvent()
    other.dragLeaveEvent(e)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::dragMoveEvent(QDragMoveEvent *e)
    e = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(e)
    e = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(e)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::dropEvent(QDropEvent *e)
    e = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(e)
    e = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(e)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::focusInEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(e)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::focusOutEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(e)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    a0 = QShowEvent()
    other.showEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::changeEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.changeEvent(e)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::wheelEvent(QWheelEvent *e)
    e = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(e)
    e = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(e)

  def test_insert_from_mime_data(self) -> None:
    """What 'insertFromMimeData' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::insertFromMimeData(const QMimeData *source)
    source = QMimeData()
    one.insertFromMimeData(source)
    source2 = QMimeData()
    other.insertFromMimeData(source2)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::inputMethodEvent(QInputMethodEvent *a0)
    a0 = QInputMethodEvent()
    one.inputMethodEvent(a0)
    a0 = QInputMethodEvent()
    other.inputMethodEvent(a0)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_do_set_text_cursor(self) -> None:
    """What 'doSetTextCursor' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::doSetTextCursor(const QTextCursor &cursor)
    one.doSetTextCursor(QTextCursor())
    other.doSetTextCursor(QTextCursor())

  def test_zoom_in_f(self) -> None:
    """What 'zoomInF' answers."""
    one, other = self.one, self.other
    #  void QPlainTextEdit::zoomInF(float range)
    one.zoomInF(1.5)
    other.zoomInF(0.25)

class TestQPlainTextEditOfQt(TestQPlainTextEdit):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
