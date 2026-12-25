"""
TestQTextDocument asks each function of QTextDocument what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChar, QObject, QRegularExpression, QSizeF
from cutienator.QtCore import QUrl, QVariant, Qt
from cutienator.QtGui import QAbstractTextDocumentLayout, QFont
from cutienator.QtGui import QGuiApplication, QTextBlock, QTextCursor
from cutienator.QtGui import QTextDocument, QTextFormat, QTextFrame
from cutienator.QtGui import QTextOption

from tests.charon_test import CharonTest


class TestQTextDocument(CharonTest):
  """The functions of QTextDocument."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextDocument()
    self.other = QTextDocument()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextDocument::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextDocument.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextDocument.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextDocument.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextDocument.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextDocument::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QTextDocument *QTextDocument::clone(QObject *parent) const
    parent = QObject()
    self.assertIs(type(one.clone(parent)), QTextDocument)
    parent2 = QObject()
    self.assertIs(type(other.clone(parent2)), QTextDocument)
    self.assertIs(type(one.clone()), QTextDocument)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_undo_redo_enabled(self) -> None:
    """What 'isUndoRedoEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::isUndoRedoEnabled() const
    self.assertAnswer(one.isUndoRedoEnabled(), True)
    self.assertAnswer(other.isUndoRedoEnabled(), True)

  def test_is_undo_available(self) -> None:
    """What 'isUndoAvailable' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::isUndoAvailable() const
    self.assertAnswer(one.isUndoAvailable(), False)
    self.assertAnswer(other.isUndoAvailable(), False)

  def test_is_redo_available(self) -> None:
    """What 'isRedoAvailable' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::isRedoAvailable() const
    self.assertAnswer(one.isRedoAvailable(), False)
    self.assertAnswer(other.isRedoAvailable(), False)

  def test_available_undo_steps(self) -> None:
    """What 'availableUndoSteps' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::availableUndoSteps() const
    self.assertAnswer(one.availableUndoSteps(), 0)
    self.assertAnswer(other.availableUndoSteps(), 0)

  def test_available_redo_steps(self) -> None:
    """What 'availableRedoSteps' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::availableRedoSteps() const
    self.assertAnswer(one.availableRedoSteps(), 0)
    self.assertAnswer(other.availableRedoSteps(), 0)

  def test_revision(self) -> None:
    """What 'revision' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::revision() const
    self.assertAnswer(one.revision(), 0)
    self.assertAnswer(other.revision(), 0)

  def test_document_layout(self) -> None:
    """What 'documentLayout' answers."""
    one, other = self.one, self.other
    #  QAbstractTextDocumentLayout *QTextDocument::documentLayout() const
    self.assertIs(type(one.documentLayout()), QAbstractTextDocumentLayout)
    self.assertIs(type(other.documentLayout()), QAbstractTextDocumentLayout)

  def test_meta_information(self) -> None:
    """What 'metaInformation' answers."""
    one, other = self.one, self.other
    #  QString QTextDocument::metaInformation(MetaInformation info) const
    self.assertAnswer(
        one.metaInformation(QTextDocument.MetaInformation.DocumentUrl), '')
    self.assertAnswer(
        other.metaInformation(QTextDocument.MetaInformation.FrontMatter), '')

  def test_to_html(self) -> None:
    """What 'toHtml' answers."""
    one, other = self.one, self.other
    #  QString QTextDocument::toHtml() const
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
    #  QString QTextDocument::toMarkdown(MarkdownFeatures features) const
    self.assertAnswer(
        one.toMarkdown(QTextDocument.MarkdownFeatures.MarkdownNoHTML), '')
    self.assertAnswer(
        other.toMarkdown(
            QTextDocument.MarkdownFeatures.MarkdownDialectGitHub),
        '')
    self.assertAnswer(one.toMarkdown(), '')

  def test_to_raw_text(self) -> None:
    """What 'toRawText' answers."""
    one, other = self.one, self.other
    #  QString QTextDocument::toRawText() const
    self.assertAnswer(one.toRawText(), '')
    self.assertAnswer(other.toRawText(), '')

  def test_to_plain_text(self) -> None:
    """What 'toPlainText' answers."""
    one, other = self.one, self.other
    #  QString QTextDocument::toPlainText() const
    self.assertAnswer(one.toPlainText(), '')
    self.assertAnswer(other.toPlainText(), '')

  def test_character_at(self) -> None:
    """What 'characterAt' answers."""
    one, other = self.one, self.other
    #  QChar QTextDocument::characterAt(int pos) const
    self.assertAnswer(one.characterAt(2), QChar())
    self.assertAnswer(other.characterAt(3), QChar())

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextDocument::find(const QString &subString, int from,
    #      FindFlags options) const
    given = one.find('Hello World', 2, QTextDocument.FindFlags.FindBackward)
    self.assertIs(type(given), QTextCursor)
    given = other.find('abcdefgh', 3, QTextDocument.FindFlags.FindWholeWords)
    self.assertIs(type(given), QTextCursor)
    given = one.find('Hello World')
    self.assertIs(type(given), QTextCursor)
    given = one.find('Hello World', 2)
    self.assertIs(type(given), QTextCursor)
    #  QTextCursor QTextDocument::find(const QString &subString, const
    #      QTextCursor &cursor, FindFlags options) const
    given = one.find(
        'Hello World', QTextCursor(), QTextDocument.FindFlags.FindBackward)
    self.assertIs(type(given), QTextCursor)
    given = other.find(
        'abcdefgh', QTextCursor(), QTextDocument.FindFlags.FindWholeWords)
    self.assertIs(type(given), QTextCursor)
    given = one.find('Hello World', QTextCursor())
    self.assertIs(type(given), QTextCursor)
    #  QTextCursor QTextDocument::find(const QRegularExpression &expr, int
    #      from, FindFlags options) const
    given = one.find(
        QRegularExpression('l+(o)'), 2, QTextDocument.FindFlags.FindBackward)
    self.assertIs(type(given), QTextCursor)
    given = other.find(
        QRegularExpression('[a-e]+'),
        3,
        QTextDocument.FindFlags.FindWholeWords)
    self.assertIs(type(given), QTextCursor)
    given = one.find(QRegularExpression('l+(o)'))
    self.assertIs(type(given), QTextCursor)
    given = one.find(QRegularExpression('l+(o)'), 2)
    self.assertIs(type(given), QTextCursor)
    #  QTextCursor QTextDocument::find(const QRegularExpression &expr, const
    #      QTextCursor &cursor, FindFlags options) const
    given = one.find(
        QRegularExpression('l+(o)'),
        QTextCursor(),
        QTextDocument.FindFlags.FindBackward)
    self.assertIs(type(given), QTextCursor)
    given = other.find(
        QRegularExpression('[a-e]+'),
        QTextCursor(),
        QTextDocument.FindFlags.FindWholeWords)
    self.assertIs(type(given), QTextCursor)
    given = one.find(QRegularExpression('l+(o)'), QTextCursor())
    self.assertIs(type(given), QTextCursor)

  def test_frame_at(self) -> None:
    """What 'frameAt' answers."""
    one, other = self.one, self.other
    #  QTextFrame *QTextDocument::frameAt(int pos) const
    self.assertIs(type(one.frameAt(2)), QTextFrame)
    self.assertIs(type(other.frameAt(3)), QTextFrame)

  def test_root_frame(self) -> None:
    """What 'rootFrame' answers."""
    one, other = self.one, self.other
    #  QTextFrame *QTextDocument::rootFrame() const
    self.assertIs(type(one.rootFrame()), QTextFrame)
    self.assertIs(type(other.rootFrame()), QTextFrame)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QTextObject *QTextDocument::object(int objectIndex) const
    self.assertIsNone(one.object(2))
    self.assertIsNone(other.object(3))

  def test_object_for_format(self) -> None:
    """What 'objectForFormat' answers."""
    one, other = self.one, self.other
    #  QTextObject *QTextDocument::objectForFormat(const QTextFormat &a0)
    #      const
    self.assertIsNone(one.objectForFormat(QTextFormat(2)))
    self.assertIsNone(other.objectForFormat(QTextFormat(1)))

  def test_find_block(self) -> None:
    """What 'findBlock' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::findBlock(int pos) const
    given = one.findBlock(2)
    self.assertIs(type(given), QTextBlock)
    given = other.findBlock(3)
    self.assertIs(type(given), QTextBlock)

  def test_find_block_by_number(self) -> None:
    """What 'findBlockByNumber' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::findBlockByNumber(int blockNumber) const
    given = one.findBlockByNumber(2)
    self.assertIs(type(given), QTextBlock)
    given = other.findBlockByNumber(3)
    self.assertIs(type(given), QTextBlock)

  def test_find_block_by_line_number(self) -> None:
    """What 'findBlockByLineNumber' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::findBlockByLineNumber(int blockNumber) const
    given = one.findBlockByLineNumber(2)
    self.assertIs(type(given), QTextBlock)
    given = other.findBlockByLineNumber(3)
    self.assertIs(type(given), QTextBlock)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::begin() const
    given = one.begin()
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
    given = other.begin()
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

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::end() const
    given = one.end()
    self.assertIs(type(given), QTextBlock)
    given = other.end()
    self.assertIs(type(given), QTextBlock)

  def test_first_block(self) -> None:
    """What 'firstBlock' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::firstBlock() const
    given = one.firstBlock()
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
    given = other.firstBlock()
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

  def test_last_block(self) -> None:
    """What 'lastBlock' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextDocument::lastBlock() const
    given = one.lastBlock()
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
    given = other.lastBlock()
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

  def test_page_size(self) -> None:
    """What 'pageSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QTextDocument::pageSize() const
    self.assertAnswer(one.pageSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.pageSize(), QSizeF(-1.0, -1.0))

  def test_default_font(self) -> None:
    """What 'defaultFont' answers."""
    one, other = self.one, self.other
    #  QFont QTextDocument::defaultFont() const
    given = one.defaultFont()
    self.assertIs(type(given), QFont)
    given = other.defaultFont()
    self.assertIs(type(given), QFont)

  def test_super_script_baseline(self) -> None:
    """What 'superScriptBaseline' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::superScriptBaseline() const
    self.assertAnswer(one.superScriptBaseline(), 50.0)
    self.assertAnswer(other.superScriptBaseline(), 50.0)

  def test_sub_script_baseline(self) -> None:
    """What 'subScriptBaseline' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::subScriptBaseline() const
    self.assertAnswer(one.subScriptBaseline(), 16.666666666666668)
    self.assertAnswer(other.subScriptBaseline(), 16.666666666666668)

  def test_baseline_offset(self) -> None:
    """What 'baselineOffset' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::baselineOffset() const
    self.assertAnswer(one.baselineOffset(), 0.0)
    self.assertAnswer(other.baselineOffset(), 0.0)

  def test_page_count(self) -> None:
    """What 'pageCount' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::pageCount() const
    self.assertAnswer(one.pageCount(), 1)
    self.assertAnswer(other.pageCount(), 1)

  def test_is_modified(self) -> None:
    """What 'isModified' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::isModified() const
    self.assertAnswer(one.isModified(), False)
    self.assertAnswer(other.isModified(), False)

  def test_resource(self) -> None:
    """What 'resource' answers."""
    one, other = self.one, self.other
    #  QVariant QTextDocument::resource(int type, const QUrl &name) const
    self.assertAnswer(
        one.resource(
            2, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QVariant())
    self.assertAnswer(
        other.resource(3, QUrl('file:///home/me/notes.txt')), QVariant())

  def test_use_design_metrics(self) -> None:
    """What 'useDesignMetrics' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::useDesignMetrics() const
    self.assertAnswer(one.useDesignMetrics(), False)
    self.assertAnswer(other.useDesignMetrics(), False)

  def test_is_layout_enabled(self) -> None:
    """What 'isLayoutEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTextDocument::isLayoutEnabled() const
    self.assertAnswer(one.isLayoutEnabled(), True)
    self.assertAnswer(other.isLayoutEnabled(), True)

  def test_text_width(self) -> None:
    """What 'textWidth' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::textWidth() const
    self.assertAnswer(one.textWidth(), -1.0)
    self.assertAnswer(other.textWidth(), -1.0)

  def test_ideal_width(self) -> None:
    """What 'idealWidth' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::idealWidth() const
    self.assertAnswer(one.idealWidth(), 8.0)
    self.assertAnswer(other.idealWidth(), 8.0)

  def test_indent_width(self) -> None:
    """What 'indentWidth' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::indentWidth() const
    self.assertAnswer(one.indentWidth(), 40.0)
    self.assertAnswer(other.indentWidth(), 40.0)

  def test_document_margin(self) -> None:
    """What 'documentMargin' answers."""
    one, other = self.one, self.other
    #  qreal QTextDocument::documentMargin() const
    self.assertAnswer(one.documentMargin(), 4.0)
    self.assertAnswer(other.documentMargin(), 4.0)

  def test_block_count(self) -> None:
    """What 'blockCount' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::blockCount() const
    self.assertAnswer(one.blockCount(), 1)
    self.assertAnswer(other.blockCount(), 1)

  def test_line_count(self) -> None:
    """What 'lineCount' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::lineCount() const
    self.assertAnswer(one.lineCount(), 1)
    self.assertAnswer(other.lineCount(), 1)

  def test_character_count(self) -> None:
    """What 'characterCount' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::characterCount() const
    self.assertAnswer(one.characterCount(), 1)
    self.assertAnswer(other.characterCount(), 1)

  def test_default_style_sheet(self) -> None:
    """What 'defaultStyleSheet' answers."""
    one, other = self.one, self.other
    #  QString QTextDocument::defaultStyleSheet() const
    self.assertAnswer(one.defaultStyleSheet(), '')
    self.assertAnswer(other.defaultStyleSheet(), '')

  def test_maximum_block_count(self) -> None:
    """What 'maximumBlockCount' answers."""
    one, other = self.one, self.other
    #  int QTextDocument::maximumBlockCount() const
    self.assertAnswer(one.maximumBlockCount(), 0)
    self.assertAnswer(other.maximumBlockCount(), 0)

  def test_default_text_option(self) -> None:
    """What 'defaultTextOption' answers."""
    one, other = self.one, self.other
    #  QTextOption QTextDocument::defaultTextOption() const
    given = one.defaultTextOption()
    self.assertIs(type(given), QTextOption)
    self.assertAnswer(
        given.wrapMode(), QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    self.assertAnswer(given.tabStopDistance(), 80.0)
    given = other.defaultTextOption()
    self.assertIs(type(given), QTextOption)
    self.assertAnswer(
        given.wrapMode(), QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    self.assertAnswer(given.tabStopDistance(), 80.0)

  def test_base_url(self) -> None:
    """What 'baseUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QTextDocument::baseUrl() const
    self.assertAnswer(one.baseUrl(), QUrl())
    self.assertAnswer(other.baseUrl(), QUrl())

  def test_default_cursor_move_style(self) -> None:
    """What 'defaultCursorMoveStyle' answers."""
    one, other = self.one, self.other
    #  Qt::CursorMoveStyle QTextDocument::defaultCursorMoveStyle() const
    self.assertAnswer(
        one.defaultCursorMoveStyle(), Qt.CursorMoveStyle.LogicalMoveStyle)
    self.assertAnswer(
        other.defaultCursorMoveStyle(), Qt.CursorMoveStyle.LogicalMoveStyle)

  def test_set_undo_redo_enabled(self) -> None:
    """What 'setUndoRedoEnabled' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setUndoRedoEnabled(bool enable)
    one.setUndoRedoEnabled(True)
    other.setUndoRedoEnabled(False)
    self.assertAnswer(other.isUndoRedoEnabled(), False)

  def test_set_meta_information(self) -> None:
    """What 'setMetaInformation' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setMetaInformation(MetaInformation info, const
    #      QString &a1)
    one.setMetaInformation(
        QTextDocument.MetaInformation.DocumentUrl, 'Hello World')
    other.setMetaInformation(
        QTextDocument.MetaInformation.FrontMatter, 'abcdefgh')

  def test_set_html(self) -> None:
    """What 'setHtml' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setHtml(const QString &html)
    one.setHtml('Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.revision(), 1)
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
    self.assertAnswer(one.toRawText(), 'Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(one.isModified(), True)
    self.assertAnswer(one.characterCount(), 12)
    other.setHtml('abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.revision(), 1)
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
    self.assertAnswer(other.toRawText(), 'abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(other.isModified(), True)
    self.assertAnswer(other.characterCount(), 9)

  def test_set_markdown(self) -> None:
    """What 'setMarkdown' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setMarkdown(const QString &markdown,
    #      MarkdownFeatures features)
    one.setMarkdown(
        'Hello World', QTextDocument.MarkdownFeatures.MarkdownNoHTML)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.isUndoAvailable(), True)
    self.assertAnswer(one.availableUndoSteps(), 2)
    self.assertAnswer(one.revision(), 2)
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
    self.assertAnswer(one.toRawText(), 'Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(one.isModified(), True)
    self.assertAnswer(one.characterCount(), 12)
    other.setMarkdown(
        'abcdefgh', QTextDocument.MarkdownFeatures.MarkdownDialectGitHub)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.isUndoAvailable(), True)
    self.assertAnswer(other.availableUndoSteps(), 2)
    self.assertAnswer(other.revision(), 2)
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
    self.assertAnswer(other.toRawText(), 'abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(other.isModified(), True)
    self.assertAnswer(other.characterCount(), 9)
    one.setMarkdown('Hello World')
    self.assertAnswer(one.revision(), 4)

  def test_set_plain_text(self) -> None:
    """What 'setPlainText' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setPlainText(const QString &text)
    one.setPlainText('Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.revision(), 1)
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
    self.assertAnswer(one.toRawText(), 'Hello World')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertAnswer(one.isModified(), True)
    self.assertAnswer(one.characterCount(), 12)
    other.setPlainText('abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.revision(), 1)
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
    self.assertAnswer(other.toRawText(), 'abcdefgh')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertAnswer(other.isModified(), True)
    self.assertAnswer(other.characterCount(), 9)

  def test_set_page_size(self) -> None:
    """What 'setPageSize' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setPageSize(const QSizeF &size)
    one.setPageSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.pageSize(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.pageCount(), 6)
    self.assertAnswer(one.textWidth(), 2.5)
    other.setPageSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.pageSize(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.textWidth(), 6.25)

  def test_set_default_font(self) -> None:
    """What 'setDefaultFont' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setDefaultFont(const QFont &font)
    one.setDefaultFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Hello World'; font-size:12pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    other.setDefaultFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        '\'abcdefgh\'; font-size:9pt; font-weight:75; font-style:normal;">'
        '\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-botto'
        'm:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text'
        '-indent:0px;"><br /></p></body></html>')

  def test_set_super_script_baseline(self) -> None:
    """What 'setSuperScriptBaseline' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setSuperScriptBaseline(qreal baseline)
    one.setSuperScriptBaseline(1.5)
    self.assertAnswer(one.superScriptBaseline(), 1.5)
    other.setSuperScriptBaseline(0.25)
    self.assertAnswer(other.superScriptBaseline(), 0.25)

  def test_set_sub_script_baseline(self) -> None:
    """What 'setSubScriptBaseline' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setSubScriptBaseline(qreal baseline)
    one.setSubScriptBaseline(1.5)
    self.assertAnswer(one.subScriptBaseline(), 1.5)
    other.setSubScriptBaseline(0.25)
    self.assertAnswer(other.subScriptBaseline(), 0.25)

  def test_set_baseline_offset(self) -> None:
    """What 'setBaselineOffset' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setBaselineOffset(qreal baseline)
    one.setBaselineOffset(1.5)
    self.assertAnswer(one.baselineOffset(), 1.5)
    other.setBaselineOffset(0.25)
    self.assertAnswer(other.baselineOffset(), 0.25)

  def test_set_use_design_metrics(self) -> None:
    """What 'setUseDesignMetrics' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setUseDesignMetrics(bool b)
    one.setUseDesignMetrics(True)
    self.assertAnswer(one.useDesignMetrics(), True)
    other.setUseDesignMetrics(False)

  def test_set_layout_enabled(self) -> None:
    """What 'setLayoutEnabled' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setLayoutEnabled(bool b)
    one.setLayoutEnabled(True)
    other.setLayoutEnabled(False)
    self.assertAnswer(other.isLayoutEnabled(), False)
    self.assertAnswer(other.idealWidth(), 0.0)
    self.assertAnswer(other.size(), QSizeF(0.0, 0.0))

  def test_set_text_width(self) -> None:
    """What 'setTextWidth' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setTextWidth(qreal width)
    one.setTextWidth(1.5)
    self.assertAnswer(one.pageSize(), QSizeF(1.5, -1.0))
    self.assertAnswer(one.textWidth(), 1.5)
    other.setTextWidth(0.25)
    self.assertAnswer(other.pageSize(), QSizeF(0.25, -1.0))
    self.assertAnswer(other.textWidth(), 0.25)

  def test_set_indent_width(self) -> None:
    """What 'setIndentWidth' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setIndentWidth(qreal width)
    one.setIndentWidth(1.5)
    self.assertAnswer(one.indentWidth(), 1.5)
    other.setIndentWidth(0.25)
    self.assertAnswer(other.indentWidth(), 0.25)

  def test_set_document_margin(self) -> None:
    """What 'setDocumentMargin' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setDocumentMargin(qreal margin)
    one.setDocumentMargin(1.5)
    self.assertAnswer(one.isUndoAvailable(), True)
    self.assertAnswer(one.availableUndoSteps(), 1)
    self.assertAnswer(one.revision(), 1)
    self.assertAnswer(one.isModified(), True)
    self.assertAnswer(one.idealWidth(), 4.0)
    self.assertAnswer(one.documentMargin(), 1.5)
    other.setDocumentMargin(0.25)
    self.assertAnswer(other.isUndoAvailable(), True)
    self.assertAnswer(other.availableUndoSteps(), 1)
    self.assertAnswer(other.revision(), 1)
    self.assertAnswer(other.isModified(), True)
    self.assertAnswer(other.idealWidth(), 0.0)
    self.assertAnswer(other.documentMargin(), 0.25)

  def test_set_default_style_sheet(self) -> None:
    """What 'setDefaultStyleSheet' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setDefaultStyleSheet(const QString &sheet)
    one.setDefaultStyleSheet('Hello World')
    self.assertAnswer(one.defaultStyleSheet(), 'Hello World')
    other.setDefaultStyleSheet('abcdefgh')
    self.assertAnswer(other.defaultStyleSheet(), 'abcdefgh')

  def test_set_maximum_block_count(self) -> None:
    """What 'setMaximumBlockCount' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setMaximumBlockCount(int maximum)
    one.setMaximumBlockCount(2)
    self.assertAnswer(one.isUndoRedoEnabled(), False)
    self.assertAnswer(one.maximumBlockCount(), 2)
    other.setMaximumBlockCount(3)
    self.assertAnswer(other.isUndoRedoEnabled(), False)
    self.assertAnswer(other.maximumBlockCount(), 3)

  def test_set_default_text_option(self) -> None:
    """What 'setDefaultTextOption' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setDefaultTextOption(const QTextOption &option)
    one.setDefaultTextOption(QTextOption(Qt.AlignmentFlag.AlignRight))
    other.setDefaultTextOption(QTextOption(Qt.AlignmentFlag.AlignHCenter))

  def test_set_base_url(self) -> None:
    """What 'setBaseUrl' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setBaseUrl(const QUrl &url)
    one.setBaseUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.baseUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setBaseUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.baseUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_default_cursor_move_style(self) -> None:
    """What 'setDefaultCursorMoveStyle' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setDefaultCursorMoveStyle(Qt::CursorMoveStyle
    #      style)
    one.setDefaultCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
    self.assertAnswer(
        one.defaultCursorMoveStyle(), Qt.CursorMoveStyle.VisualMoveStyle)
    other.setDefaultCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
    self.assertAnswer(
        other.defaultCursorMoveStyle(), Qt.CursorMoveStyle.VisualMoveStyle)

  def test_set_modified(self) -> None:
    """What 'setModified' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::setModified(bool m)
    one.setModified(True)
    self.assertAnswer(one.isModified(), True)
    other.setModified(False)
    one.setModified()

  def test_made(self) -> None:
    """What a new QTextDocument answers."""
    #  QTextDocument::QTextDocument(QObject *parent)
    parent = QObject()
    made = QTextDocument(parent)
    parent2 = QObject()
    made = QTextDocument(parent2)
    made = QTextDocument()
    #  QTextDocument::QTextDocument(const QString &text, QObject *parent)
    parent3 = QObject()
    made = QTextDocument('Hello World', parent3)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.isUndoAvailable(), True)
    self.assertAnswer(made.availableUndoSteps(), 1)
    self.assertAnswer(made.revision(), 1)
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
    self.assertAnswer(made.toRawText(), 'Hello World')
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertAnswer(made.isModified(), True)
    self.assertAnswer(made.characterCount(), 12)
    parent4 = QObject()
    made = QTextDocument('abcdefgh', parent4)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.isUndoAvailable(), True)
    self.assertAnswer(made.availableUndoSteps(), 1)
    self.assertAnswer(made.revision(), 1)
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
    self.assertAnswer(made.toRawText(), 'abcdefgh')
    self.assertAnswer(made.toPlainText(), 'abcdefgh')
    self.assertAnswer(made.isModified(), True)
    self.assertAnswer(made.characterCount(), 9)
    made = QTextDocument('Hello World')
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.isUndoAvailable(), True)
    self.assertAnswer(made.availableUndoSteps(), 1)
    self.assertAnswer(made.revision(), 1)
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
    self.assertAnswer(made.toRawText(), 'Hello World')
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertAnswer(made.isModified(), True)
    self.assertAnswer(made.characterCount(), 12)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::clear()
    one.clear()
    self.assertAnswer(one.revision(), 1)
    other.clear()
    self.assertAnswer(other.revision(), 1)

  def test_add_resource(self) -> None:
    """What 'addResource' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::addResource(int type, const QUrl &name, const
    #      QVariant &resource)
    one.addResource(
        2,
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QVariant(5))
    other.addResource(3, QUrl('file:///home/me/notes.txt'), QVariant('12'))

  def test_mark_contents_dirty(self) -> None:
    """What 'markContentsDirty' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::markContentsDirty(int from, int length)
    one.markContentsDirty(2, 3)
    other.markContentsDirty(3, 5)

  def test_adjust_size(self) -> None:
    """What 'adjustSize' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::adjustSize()
    one.adjustSize()
    self.assertAnswer(one.pageSize(), QSizeF(8.0, -1.0))
    self.assertAnswer(one.textWidth(), 8.0)
    other.adjustSize()
    self.assertAnswer(other.pageSize(), QSizeF(8.0, -1.0))
    self.assertAnswer(other.textWidth(), 8.0)

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::redo()
    one.redo()
    other.redo()

  def test_clear_undo_redo_stacks(self) -> None:
    """What 'clearUndoRedoStacks' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::clearUndoRedoStacks(Stacks historyToClear)
    one.clearUndoRedoStacks(QTextDocument.Stacks.UndoStack)
    other.clearUndoRedoStacks(QTextDocument.Stacks.UndoAndRedoStacks)
    one.clearUndoRedoStacks()

  def test_contents_change(self) -> None:
    """What 'contentsChange' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::contentsChange(int from, int charsRemoved, int
    #      charsAdded)
    self.assertEmits(one.contentsChange, (2, 3, 5), (2, 3, 5))
    self.assertEmits(other.contentsChange, (3, 5, 7), (3, 5, 7))

  def test_contents_changed(self) -> None:
    """What 'contentsChanged' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::contentsChanged()
    self.assertEmits(one.contentsChanged, (), ())
    self.assertEmits(other.contentsChanged, (), ())

  def test_undo_available(self) -> None:
    """What 'undoAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::undoAvailable(bool a0)
    self.assertEmits(one.undoAvailable, (True,), (True,))
    self.assertEmits(other.undoAvailable, (False,), (False,))

  def test_redo_available(self) -> None:
    """What 'redoAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::redoAvailable(bool a0)
    self.assertEmits(one.redoAvailable, (True,), (True,))
    self.assertEmits(other.redoAvailable, (False,), (False,))

  def test_undo_command_added(self) -> None:
    """What 'undoCommandAdded' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::undoCommandAdded()
    self.assertEmits(one.undoCommandAdded, (), ())
    self.assertEmits(other.undoCommandAdded, (), ())

  def test_modification_changed(self) -> None:
    """What 'modificationChanged' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::modificationChanged(bool m)
    self.assertEmits(one.modificationChanged, (True,), (True,))
    self.assertEmits(other.modificationChanged, (False,), (False,))

  def test_block_count_changed(self) -> None:
    """What 'blockCountChanged' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::blockCountChanged(int newBlockCount)
    self.assertEmits(one.blockCountChanged, (2,), (2,))
    self.assertEmits(other.blockCountChanged, (3,), (3,))

  def test_base_url_changed(self) -> None:
    """What 'baseUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::baseUrlChanged(const QUrl &url)
    self.assertEmits(
        one.baseUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.baseUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_document_layout_changed(self) -> None:
    """What 'documentLayoutChanged' answers."""
    one, other = self.one, self.other
    #  void QTextDocument::documentLayoutChanged()
    self.assertEmits(one.documentLayoutChanged, (), ())
    self.assertEmits(other.documentLayoutChanged, (), ())

  def test_create_object(self) -> None:
    """What 'createObject' answers."""
    one, other = self.one, self.other
    #  QTextObject *QTextDocument::createObject(const QTextFormat &f)
    self.assertIsNone(one.createObject(QTextFormat(2)))
    self.assertIsNone(other.createObject(QTextFormat(1)))
