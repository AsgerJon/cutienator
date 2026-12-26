"""
TestQTextEdit asks each function of QTextEdit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPoint, QPointF, QRect
from cutienator.QtCore import QRegularExpression, QSize, QTimerEvent
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QColor, QContextMenuEvent, QDragEnterEvent
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QFocusEvent, QFont, QInputMethodEvent, QKeyEvent
from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
from cutienator.QtGui import QShowEvent, QTextCharFormat, QTextCursor
from cutienator.QtGui import QTextDocument, QTextFormat, QTextOption
from cutienator.QtGui import QWheelEvent
from cutienator.QtWidgets import QApplication, QMenu, QTextEdit, QWidget

from tests.charon_test import CharonTest


class TestQTextEdit(CharonTest):
  """The functions of QTextEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextEdit()
    self.other = QTextEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTextEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QTextDocument *QTextEdit::document() const
    self.assertIs(type(one.document()), QTextDocument)
    self.assertIs(type(other.document()), QTextDocument)

  def test_placeholder_text(self) -> None:
    """What 'placeholderText' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::placeholderText() const
    self.assertAnswer(one.placeholderText(), '')
    self.assertAnswer(other.placeholderText(), '')

  def test_text_cursor(self) -> None:
    """What 'textCursor' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextEdit::textCursor() const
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
    #  bool QTextEdit::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_text_interaction_flags(self) -> None:
    """What 'textInteractionFlags' answers."""
    one, other = self.one, self.other
    #  Qt::TextInteractionFlags QTextEdit::textInteractionFlags() const
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextEditorInteraction)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.TextEditorInteraction)

  def test_font_point_size(self) -> None:
    """What 'fontPointSize' answers."""
    one, other = self.one, self.other
    #  qreal QTextEdit::fontPointSize() const
    self.assertAnswer(one.fontPointSize(), 0.0)
    self.assertAnswer(other.fontPointSize(), 0.0)

  def test_font_family(self) -> None:
    """What 'fontFamily' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::fontFamily() const
    self.assertAnswer(one.fontFamily(), '')
    self.assertAnswer(other.fontFamily(), '')

  def test_font_weight(self) -> None:
    """What 'fontWeight' answers."""
    one, other = self.one, self.other
    #  int QTextEdit::fontWeight() const
    self.assertAnswer(one.fontWeight(), 400)
    self.assertAnswer(other.fontWeight(), 400)

  def test_font_underline(self) -> None:
    """What 'fontUnderline' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::fontUnderline() const
    self.assertAnswer(one.fontUnderline(), False)
    self.assertAnswer(other.fontUnderline(), False)

  def test_font_italic(self) -> None:
    """What 'fontItalic' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::fontItalic() const
    self.assertAnswer(one.fontItalic(), False)
    self.assertAnswer(other.fontItalic(), False)

  def test_text_color(self) -> None:
    """What 'textColor' answers."""
    one, other = self.one, self.other
    #  QColor QTextEdit::textColor() const
    self.assertAnswer(one.textColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.textColor(), QColor(0, 0, 0, 255))

  def test_text_background_color(self) -> None:
    """What 'textBackgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QTextEdit::textBackgroundColor() const
    self.assertAnswer(one.textBackgroundColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.textBackgroundColor(), QColor(0, 0, 0, 0))

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QTextEdit::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignLeft)

  def test_current_char_format(self) -> None:
    """What 'currentCharFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QTextEdit::currentCharFormat() const
    given = one.currentCharFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.currentCharFormat()
    self.assertIs(type(given), QTextCharFormat)

  def test_auto_formatting(self) -> None:
    """What 'autoFormatting' answers."""
    one, other = self.one, self.other
    #  AutoFormatting QTextEdit::autoFormatting() const
    self.assertAnswer(
        one.autoFormatting(), QTextEdit.AutoFormatting.AutoNone)
    self.assertAnswer(
        other.autoFormatting(), QTextEdit.AutoFormatting.AutoNone)

  def test_tab_changes_focus(self) -> None:
    """What 'tabChangesFocus' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::tabChangesFocus() const
    self.assertAnswer(one.tabChangesFocus(), False)
    self.assertAnswer(other.tabChangesFocus(), False)

  def test_document_title(self) -> None:
    """What 'documentTitle' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::documentTitle() const
    self.assertAnswer(one.documentTitle(), '')
    self.assertAnswer(other.documentTitle(), '')

  def test_is_undo_redo_enabled(self) -> None:
    """What 'isUndoRedoEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::isUndoRedoEnabled() const
    self.assertAnswer(one.isUndoRedoEnabled(), True)
    self.assertAnswer(other.isUndoRedoEnabled(), True)

  def test_line_wrap_mode(self) -> None:
    """What 'lineWrapMode' answers."""
    one, other = self.one, self.other
    #  LineWrapMode QTextEdit::lineWrapMode() const
    self.assertAnswer(one.lineWrapMode(), QTextEdit.LineWrapMode.WidgetWidth)
    self.assertAnswer(
        other.lineWrapMode(), QTextEdit.LineWrapMode.WidgetWidth)

  def test_line_wrap_column_or_width(self) -> None:
    """What 'lineWrapColumnOrWidth' answers."""
    one, other = self.one, self.other
    #  int QTextEdit::lineWrapColumnOrWidth() const
    self.assertAnswer(one.lineWrapColumnOrWidth(), 0)
    self.assertAnswer(other.lineWrapColumnOrWidth(), 0)

  def test_word_wrap_mode(self) -> None:
    """What 'wordWrapMode' answers."""
    one, other = self.one, self.other
    #  QTextOption::WrapMode QTextEdit::wordWrapMode() const
    self.assertAnswer(
        one.wordWrapMode(),
        QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    self.assertAnswer(
        other.wordWrapMode(),
        QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)

  def test_to_plain_text(self) -> None:
    """What 'toPlainText' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::toPlainText() const
    self.assertAnswer(one.toPlainText(), '')
    self.assertAnswer(other.toPlainText(), '')

  def test_to_html(self) -> None:
    """What 'toHtml' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::toHtml() const
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')

  def test_to_markdown(self) -> None:
    """What 'toMarkdown' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::toMarkdown(QTextDocument::MarkdownFeatures
    #      features) const
    self.assertAnswer(
        one.toMarkdown(QTextDocument.MarkdownFeatures.MarkdownNoHTML), '')
    self.assertAnswer(
        other.toMarkdown(
            QTextDocument.MarkdownFeatures.MarkdownDialectGitHub),
        '')
    self.assertAnswer(one.toMarkdown(), '')

  def test_cursor_for_position(self) -> None:
    """What 'cursorForPosition' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextEdit::cursorForPosition(const QPoint &pos) const
    given = one.cursorForPosition(QPoint(3, -4))
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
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
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)

  def test_cursor_rect(self) -> None:
    """What 'cursorRect' answers."""
    one, other = self.one, self.other
    #  QRect QTextEdit::cursorRect(const QTextCursor &cursor) const
    self.assertAnswer(one.cursorRect(QTextCursor()), QRect(0, 0, 0, 0))
    self.assertAnswer(other.cursorRect(QTextCursor()), QRect(0, 0, 0, 0))
    #  QRect QTextEdit::cursorRect() const
    self.assertAnswer(one.cursorRect(), QRect(0, 0, 1, 10))
    self.assertAnswer(other.cursorRect(), QRect(0, 0, 1, 10))

  def test_anchor_at(self) -> None:
    """What 'anchorAt' answers."""
    one, other = self.one, self.other
    #  QString QTextEdit::anchorAt(const QPoint &pos) const
    self.assertAnswer(one.anchorAt(QPoint(3, -4)), '')
    self.assertAnswer(other.anchorAt(QPoint(-7, 5)), '')

  def test_overwrite_mode(self) -> None:
    """What 'overwriteMode' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::overwriteMode() const
    self.assertAnswer(one.overwriteMode(), False)
    self.assertAnswer(other.overwriteMode(), False)

  def test_tab_stop_distance(self) -> None:
    """What 'tabStopDistance' answers."""
    one, other = self.one, self.other
    #  qreal QTextEdit::tabStopDistance() const
    self.assertAnswer(one.tabStopDistance(), 80.0)
    self.assertAnswer(other.tabStopDistance(), 80.0)

  def test_cursor_width(self) -> None:
    """What 'cursorWidth' answers."""
    one, other = self.one, self.other
    #  int QTextEdit::cursorWidth() const
    self.assertAnswer(one.cursorWidth(), 1)
    self.assertAnswer(other.cursorWidth(), 1)

  def test_accept_rich_text(self) -> None:
    """What 'acceptRichText' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::acceptRichText() const
    self.assertAnswer(one.acceptRichText(), True)
    self.assertAnswer(other.acceptRichText(), True)

  def test_extra_selections(self) -> None:
    """What 'extraSelections' answers."""
    one, other = self.one, self.other
    #  QList<ExtraSelection> QTextEdit::extraSelections() const
    self.assertEqual(len(one.extraSelections()), 0)
    self.assertEqual(len(other.extraSelections()), 0)

  def test_can_paste(self) -> None:
    """What 'canPaste' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::canPaste() const
    self.assertAnswer(one.canPaste(), False)
    self.assertAnswer(other.canPaste(), False)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QTextEdit::inputMethodQuery(Qt::InputMethodQuery property)
    #      const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())
    #  QVariant QTextEdit::inputMethodQuery(Qt::InputMethodQuery query,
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
    #  QMimeData *QTextEdit::createMimeDataFromSelection() const
    self.assertIs(type(one.createMimeDataFromSelection()), QMimeData)
    self.assertIs(type(other.createMimeDataFromSelection()), QMimeData)

  def test_can_insert_from_mime_data(self) -> None:
    """What 'canInsertFromMimeData' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::canInsertFromMimeData(const QMimeData *source) const
    source = QMimeData()
    self.assertAnswer(one.canInsertFromMimeData(source), False)
    source2 = QMimeData()
    self.assertAnswer(other.canInsertFromMimeData(source2), False)
    source3 = QMimeData()
    self.assertAnswer(one.canInsertFromMimeData(source3), False)
    source4 = QMimeData()
    self.assertAnswer(other.canInsertFromMimeData(source4), False)

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setDocument(QTextDocument *document)
    document = QTextDocument()
    one.setDocument(document)
    document2 = QTextDocument()
    other.setDocument(document2)

  def test_set_placeholder_text(self) -> None:
    """What 'setPlaceholderText' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setPlaceholderText(const QString &placeholderText)
    one.setPlaceholderText('Hello World')
    self.assertAnswer(one.placeholderText(), 'Hello World')
    other.setPlaceholderText('abcdefgh')
    self.assertAnswer(other.placeholderText(), 'abcdefgh')

  def test_set_text_cursor(self) -> None:
    """What 'setTextCursor' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setTextCursor(const QTextCursor &cursor)
    one.setTextCursor(QTextCursor())
    other.setTextCursor(QTextCursor())

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setReadOnly(bool ro)
    one.setReadOnly(True)
    self.assertAnswer(one.isReadOnly(), True)
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextSelectableByMouse)
    other.setReadOnly(False)

  def test_set_text_interaction_flags(self) -> None:
    """What 'setTextInteractionFlags' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setTextInteractionFlags(Qt::TextInteractionFlags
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
    #  void QTextEdit::setCurrentCharFormat(const QTextCharFormat &format)
    one.setCurrentCharFormat(QTextCharFormat(QTextFormat(2)))
    other.setCurrentCharFormat(QTextCharFormat())

  def test_set_auto_formatting(self) -> None:
    """What 'setAutoFormatting' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setAutoFormatting(AutoFormatting features)
    one.setAutoFormatting(QTextEdit.AutoFormatting.AutoBulletList)
    self.assertAnswer(
        one.autoFormatting(), QTextEdit.AutoFormatting.AutoBulletList)
    other.setAutoFormatting(QTextEdit.AutoFormatting.AutoAll)
    self.assertAnswer(
        other.autoFormatting(), QTextEdit.AutoFormatting.AutoAll)

  def test_set_tab_changes_focus(self) -> None:
    """What 'setTabChangesFocus' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setTabChangesFocus(bool b)
    one.setTabChangesFocus(True)
    self.assertAnswer(one.tabChangesFocus(), True)
    other.setTabChangesFocus(False)

  def test_set_document_title(self) -> None:
    """What 'setDocumentTitle' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setDocumentTitle(const QString &title)
    one.setDocumentTitle('Hello World')
    self.assertAnswer(one.documentTitle(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><title>Hello World</title><st'
        'yle type="text/css">\np, li { white-space: pre-wrap; }\nhr { heigh'
        't: 1px; border-width: 0; }\nli.unchecked::marker { content: "\\261'
        '0"; }\nli.checked::marker { content: "\\2612"; }\n</style></head><'
        'body style=" font-family:\'Sans Serif\'; font-size:9pt; font-weigh'
        't:400; font-style:normal;">\n<p style="-qt-paragraph-type:empty; m'
        'argin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0p'
        'x; -qt-block-indent:0; text-indent:0px;"><br /></p></body></html>')
    other.setDocumentTitle('abcdefgh')
    self.assertAnswer(other.documentTitle(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><title>abcdefgh</title><style'
        ' type="text/css">\np, li { white-space: pre-wrap; }\nhr { height: '
        '1px; border-width: 0; }\nli.unchecked::marker { content: "\\2610";'
        ' }\nli.checked::marker { content: "\\2612"; }\n</style></head><bod'
        'y style=" font-family:\'Sans Serif\'; font-size:9pt; font-weight:4'
        '00; font-style:normal;">\n<p style="-qt-paragraph-type:empty; marg'
        'in-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; '
        '-qt-block-indent:0; text-indent:0px;"><br /></p></body></html>')

  def test_set_undo_redo_enabled(self) -> None:
    """What 'setUndoRedoEnabled' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setUndoRedoEnabled(bool enable)
    one.setUndoRedoEnabled(True)
    other.setUndoRedoEnabled(False)
    self.assertAnswer(other.isUndoRedoEnabled(), False)

  def test_set_line_wrap_mode(self) -> None:
    """What 'setLineWrapMode' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setLineWrapMode(LineWrapMode mode)
    one.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)
    other.setLineWrapMode(QTextEdit.LineWrapMode.FixedColumnWidth)
    self.assertAnswer(
        other.lineWrapMode(), QTextEdit.LineWrapMode.FixedColumnWidth)

  def test_set_line_wrap_column_or_width(self) -> None:
    """What 'setLineWrapColumnOrWidth' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setLineWrapColumnOrWidth(int w)
    one.setLineWrapColumnOrWidth(2)
    self.assertAnswer(one.lineWrapColumnOrWidth(), 2)
    other.setLineWrapColumnOrWidth(3)
    self.assertAnswer(other.lineWrapColumnOrWidth(), 3)

  def test_set_word_wrap_mode(self) -> None:
    """What 'setWordWrapMode' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setWordWrapMode(QTextOption::WrapMode policy)
    one.setWordWrapMode(QTextOption.WrapMode.WordWrap)
    other.setWordWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)

  def test_set_overwrite_mode(self) -> None:
    """What 'setOverwriteMode' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setOverwriteMode(bool overwrite)
    one.setOverwriteMode(True)
    self.assertAnswer(one.overwriteMode(), True)
    other.setOverwriteMode(False)

  def test_set_tab_stop_distance(self) -> None:
    """What 'setTabStopDistance' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setTabStopDistance(qreal distance)
    one.setTabStopDistance(1.5)
    self.assertAnswer(one.tabStopDistance(), 1.5)
    other.setTabStopDistance(0.25)
    self.assertAnswer(other.tabStopDistance(), 0.25)

  def test_set_cursor_width(self) -> None:
    """What 'setCursorWidth' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setCursorWidth(int width)
    one.setCursorWidth(2)
    self.assertAnswer(one.cursorWidth(), 2)
    other.setCursorWidth(3)
    self.assertAnswer(other.cursorWidth(), 3)

  def test_set_accept_rich_text(self) -> None:
    """What 'setAcceptRichText' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setAcceptRichText(bool accept)
    one.setAcceptRichText(True)
    other.setAcceptRichText(False)
    self.assertAnswer(other.acceptRichText(), False)

  def test_set_font_point_size(self) -> None:
    """What 'setFontPointSize' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setFontPointSize(qreal s)
    one.setFontPointSize(1.5)
    self.assertAnswer(one.fontPointSize(), 1.5)
    other.setFontPointSize(0.25)
    self.assertAnswer(other.fontPointSize(), 0.25)

  def test_set_font_family(self) -> None:
    """What 'setFontFamily' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setFontFamily(const QString &fontFamily)
    one.setFontFamily('Hello World')
    self.assertAnswer(one.fontFamily(), 'Hello World')
    self.assertAnswer(one.currentFont(), QFont('Hello World', 9, 400, False))
    other.setFontFamily('abcdefgh')
    self.assertAnswer(other.fontFamily(), 'abcdefgh')
    self.assertAnswer(other.currentFont(), QFont('abcdefgh', 9, 400, False))

  def test_set_font_weight(self) -> None:
    """What 'setFontWeight' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setFontWeight(int w)
    one.setFontWeight(2)
    self.assertAnswer(one.fontWeight(), 2)
    other.setFontWeight(3)
    self.assertAnswer(other.fontWeight(), 3)

  def test_set_font_underline(self) -> None:
    """What 'setFontUnderline' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setFontUnderline(bool b)
    one.setFontUnderline(True)
    self.assertAnswer(one.fontUnderline(), True)
    other.setFontUnderline(False)

  def test_set_font_italic(self) -> None:
    """What 'setFontItalic' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setFontItalic(bool b)
    one.setFontItalic(True)
    self.assertAnswer(one.fontItalic(), True)
    other.setFontItalic(False)

  def test_set_text_color(self) -> None:
    """What 'setTextColor' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setTextColor(const QColor &c)
    one.setTextColor(QColor(12, 34, 56))
    self.assertAnswer(one.textColor(), QColor(12, 34, 56, 255))
    other.setTextColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.textColor(), QColor(200, 100, 50, 128))

  def test_set_text_background_color(self) -> None:
    """What 'setTextBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setTextBackgroundColor(const QColor &c)
    one.setTextBackgroundColor(QColor(12, 34, 56))
    self.assertAnswer(one.textBackgroundColor(), QColor(12, 34, 56, 255))
    other.setTextBackgroundColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.textBackgroundColor(), QColor(200, 100, 50, 128))

  def test_set_current_font(self) -> None:
    """What 'setCurrentFont' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setCurrentFont(const QFont &f)
    one.setCurrentFont(QFont('Hello World', 12))
    self.assertAnswer(one.fontPointSize(), 12.0)
    self.assertAnswer(one.fontFamily(), 'Hello World')
    self.assertAnswer(
        one.currentFont(), QFont('Hello World', 12, 400, False))
    other.setCurrentFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.fontPointSize(), 9.0)
    self.assertAnswer(other.fontFamily(), 'abcdefgh')
    self.assertAnswer(other.fontWeight(), 75)
    self.assertAnswer(other.currentFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setAlignment(Qt::Alignment a)
    one.setAlignment(Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p align="center" style="-qt-paragraph-type:empty; margin-top:'
        '0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-blo'
        'ck-indent:0; text-indent:0px;"><br /></p></body></html>')

  def test_set_plain_text(self) -> None:
    """What 'setPlainText' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setPlainText(const QString &text)
    one.setPlainText('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.setPlainText('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_set_html(self) -> None:
    """What 'setHtml' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setHtml(const QString &text)
    one.setHtml('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.setHtml('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_set_markdown(self) -> None:
    """What 'setMarkdown' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setMarkdown(const QString &markdown)
    one.setMarkdown('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:6px; margin-bottom:6px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.setMarkdown('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:6px; margin-bottom:6px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.setText('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_made(self) -> None:
    """What a new QTextEdit answers."""
    #  QTextEdit::QTextEdit(QWidget *parent)
    parent = QWidget()
    made = QTextEdit(parent)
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
    made = QTextEdit(parent2)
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
    made = QTextEdit()
    #  QTextEdit::QTextEdit(const QString &text, QWidget *parent)
    parent3 = QWidget()
    made = QTextEdit('Hello World', parent3)
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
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
    made = QTextEdit('abcdefgh', parent4)
    self.assertAnswer(made.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')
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
    made = QTextEdit('Hello World')
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')

  def test_merge_current_char_format(self) -> None:
    """What 'mergeCurrentCharFormat' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::mergeCurrentCharFormat(const QTextCharFormat
    #      &modifier)
    one.mergeCurrentCharFormat(QTextCharFormat(QTextFormat(2)))
    other.mergeCurrentCharFormat(QTextCharFormat())

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::find(const QString &exp, QTextDocument::FindFlags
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
    #  bool QTextEdit::find(const QRegularExpression &exp,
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
    #  void QTextEdit::ensureCursorVisible()
    one.ensureCursorVisible()
    other.ensureCursorVisible()

  def test_create_standard_context_menu(self) -> None:
    """What 'createStandardContextMenu' answers."""
    one, other = self.one, self.other
    #  QMenu *QTextEdit::createStandardContextMenu()
    self.assertIs(type(one.createStandardContextMenu()), QMenu)
    self.assertEqual(len(one.children()), 5)
    self.assertIs(type(other.createStandardContextMenu()), QMenu)
    self.assertEqual(len(other.children()), 5)
    #  QMenu *QTextEdit::createStandardContextMenu(const QPoint &position)
    self.assertIs(type(one.createStandardContextMenu(QPoint(3, -4))), QMenu)
    self.assertEqual(len(one.children()), 6)
    self.assertIs(
        type(other.createStandardContextMenu(QPoint(-7, 5))), QMenu)
    self.assertEqual(len(other.children()), 6)

  def test_move_cursor(self) -> None:
    """What 'moveCursor' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::moveCursor(QTextCursor::MoveOperation operation,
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
    #  void QTextEdit::cut()
    one.cut()
    other.cut()

  def test_copy(self) -> None:
    """What 'copy' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::copy()
    one.copy()
    other.copy()

  def test_paste(self) -> None:
    """What 'paste' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::paste()
    one.paste()
    other.paste()

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::redo()
    one.redo()
    other.redo()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::clear()
    one.clear()
    other.clear()

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::selectAll()
    one.selectAll()
    other.selectAll()

  def test_insert_plain_text(self) -> None:
    """What 'insertPlainText' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::insertPlainText(const QString &text)
    one.insertPlainText('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.insertPlainText('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_insert_html(self) -> None:
    """What 'insertHtml' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::insertHtml(const QString &text)
    one.insertHtml('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.insertHtml('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::append(const QString &text)
    one.append('Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    other.append('abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')

  def test_scroll_to_anchor(self) -> None:
    """What 'scrollToAnchor' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::scrollToAnchor(const QString &name)
    one.scrollToAnchor('Hello World')
    other.scrollToAnchor('abcdefgh')

  def test_zoom_in(self) -> None:
    """What 'zoomIn' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::zoomIn(int range)
    one.zoomIn(2)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:11pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    other.zoomIn(3)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:12pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    one.zoomIn()
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:12pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')

  def test_zoom_out(self) -> None:
    """What 'zoomOut' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::zoomOut(int range)
    one.zoomOut(2)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:7pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(one.viewportSizeHint(), QSize(60, 40))
    other.zoomOut(3)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:6pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(other.viewportSizeHint(), QSize(60, 40))
    one.zoomOut()
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:6pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::textChanged()
    self.assertEmits(one.textChanged, (), ())
    self.assertEmits(other.textChanged, (), ())

  def test_undo_available(self) -> None:
    """What 'undoAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::undoAvailable(bool b)
    self.assertEmits(one.undoAvailable, (True,), (True,))
    self.assertEmits(other.undoAvailable, (False,), (False,))

  def test_redo_available(self) -> None:
    """What 'redoAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::redoAvailable(bool b)
    self.assertEmits(one.redoAvailable, (True,), (True,))
    self.assertEmits(other.redoAvailable, (False,), (False,))

  def test_copy_available(self) -> None:
    """What 'copyAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::copyAvailable(bool b)
    self.assertEmits(one.copyAvailable, (True,), (True,))
    self.assertEmits(other.copyAvailable, (False,), (False,))

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_cursor_position_changed(self) -> None:
    """What 'cursorPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::cursorPositionChanged()
    self.assertEmits(one.cursorPositionChanged, (), ())
    self.assertEmits(other.cursorPositionChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QTextEdit::event(QEvent *e)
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
    #  void QTextEdit::timerEvent(QTimerEvent *e)
    e = QTimerEvent(3)
    one.timerEvent(e)
    e = QTimerEvent(5)
    other.timerEvent(e)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::keyPressEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(e)
    self.assertAnswer(one.toPlainText(), ' ')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;"> </p></bo'
        'dy></html>')
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(e)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::keyReleaseEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(e)
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(e)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::resizeEvent(QResizeEvent *e)
    e = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(e)
    e = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(e)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::mousePressEvent(QMouseEvent *e)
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
    #  void QTextEdit::mouseMoveEvent(QMouseEvent *e)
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
    #  void QTextEdit::mouseReleaseEvent(QMouseEvent *e)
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
    #  void QTextEdit::mouseDoubleClickEvent(QMouseEvent *e)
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
    #  bool QTextEdit::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::contextMenuEvent(QContextMenuEvent *e)
    e = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(e)
    e = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(e)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::dragEnterEvent(QDragEnterEvent *e)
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
    #  void QTextEdit::dragLeaveEvent(QDragLeaveEvent *e)
    e = QDragLeaveEvent()
    one.dragLeaveEvent(e)
    e = QDragLeaveEvent()
    other.dragLeaveEvent(e)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::dragMoveEvent(QDragMoveEvent *e)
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
    #  void QTextEdit::dropEvent(QDropEvent *e)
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
    #  void QTextEdit::focusInEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(e)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::focusOutEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(e)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    a0 = QShowEvent()
    other.showEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::changeEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.changeEvent(e)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::wheelEvent(QWheelEvent *e)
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
    #  void QTextEdit::insertFromMimeData(const QMimeData *source)
    source = QMimeData()
    one.insertFromMimeData(source)
    source2 = QMimeData()
    other.insertFromMimeData(source2)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::inputMethodEvent(QInputMethodEvent *a0)
    a0 = QInputMethodEvent()
    one.inputMethodEvent(a0)
    a0 = QInputMethodEvent()
    other.inputMethodEvent(a0)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_do_set_text_cursor(self) -> None:
    """What 'doSetTextCursor' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::doSetTextCursor(const QTextCursor &cursor)
    one.doSetTextCursor(QTextCursor())
    other.doSetTextCursor(QTextCursor())

  def test_zoom_in_f(self) -> None:
    """What 'zoomInF' answers."""
    one, other = self.one, self.other
    #  void QTextEdit::zoomInF(float range)
    one.zoomInF(1.5)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:10.5pt; font-weight:400; font-style:normal"
        ';">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bo'
        'ttom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; t'
        'ext-indent:0px;"><br /></p></body></html>')
    other.zoomInF(0.25)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9.25pt; font-weight:400; font-style:normal"
        ';">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bo'
        'ttom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; t'
        'ext-indent:0px;"><br /></p></body></html>')

class TestQTextEditOfQt(TestQTextEdit):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
