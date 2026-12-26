"""
TestQPlainTextDocumentLayout asks each function of QPlainTextDocumentLayout
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, QSizeF, Qt
from cutienator.QtGui import QTextBlock, QTextDocument, QTextFrame
from cutienator.QtWidgets import QApplication, QPlainTextDocumentLayout

from tests.charon_test import CharonTest


class TestQPlainTextDocumentLayout(CharonTest):
  """The functions of QPlainTextDocumentLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlainTextDocumentLayout(QTextDocument())
    self.other = QPlainTextDocumentLayout(QTextDocument())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlainTextDocumentLayout::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlainTextDocumentLayout.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlainTextDocumentLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_hit_test(self) -> None:
    """What 'hitTest' answers."""
    one, other = self.one, self.other
    #  int QPlainTextDocumentLayout::hitTest(const QPointF &a0,
    #      Qt::HitTestAccuracy a1) const
    self.assertAnswer(
        one.hitTest(QPointF(1.5, -2.0), Qt.HitTestAccuracy.FuzzyHit), -1)
    self.assertAnswer(
        other.hitTest(QPointF(-0.75, 3.25), Qt.HitTestAccuracy.FuzzyHit), -1)

  def test_page_count(self) -> None:
    """What 'pageCount' answers."""
    one, other = self.one, self.other
    #  int QPlainTextDocumentLayout::pageCount() const
    self.assertAnswer(one.pageCount(), 1)
    self.assertAnswer(other.pageCount(), 1)

  def test_document_size(self) -> None:
    """What 'documentSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QPlainTextDocumentLayout::documentSize() const
    self.assertAnswer(one.documentSize(), QSizeF(0.0, 1.0))
    self.assertAnswer(other.documentSize(), QSizeF(0.0, 1.0))

  def test_frame_bounding_rect(self) -> None:
    """What 'frameBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPlainTextDocumentLayout::frameBoundingRect(QTextFrame *a0)
    #      const
    a0 = QTextFrame(QTextDocument())
    self.assertAnswer(
        one.frameBoundingRect(a0), QRectF(0.0, 0.0, 0.0, 2147483647.0))
    a02 = QTextFrame(QTextDocument())
    self.assertAnswer(
        other.frameBoundingRect(a02), QRectF(0.0, 0.0, 0.0, 2147483647.0))

  def test_block_bounding_rect(self) -> None:
    """What 'blockBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPlainTextDocumentLayout::blockBoundingRect(const QTextBlock
    #      &block) const
    self.assertAnswer(
        one.blockBoundingRect(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.blockBoundingRect(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_cursor_width(self) -> None:
    """What 'cursorWidth' answers."""
    one, other = self.one, self.other
    #  int QPlainTextDocumentLayout::cursorWidth() const
    self.assertAnswer(one.cursorWidth(), 1)
    self.assertAnswer(other.cursorWidth(), 1)

  def test_set_cursor_width(self) -> None:
    """What 'setCursorWidth' answers."""
    one, other = self.one, self.other
    #  void QPlainTextDocumentLayout::setCursorWidth(int width)
    one.setCursorWidth(2)
    self.assertAnswer(one.cursorWidth(), 2)
    other.setCursorWidth(3)
    self.assertAnswer(other.cursorWidth(), 3)

  def test_made(self) -> None:
    """What a new QPlainTextDocumentLayout answers."""
    #  QPlainTextDocumentLayout::QPlainTextDocumentLayout(QTextDocument
    #      *document)
    document3 = QTextDocument()
    made = QPlainTextDocumentLayout(document3)
    document4 = QTextDocument()
    made = QPlainTextDocumentLayout(document4)

  def test_ensure_block_layout(self) -> None:
    """What 'ensureBlockLayout' answers."""
    one, other = self.one, self.other
    #  void QPlainTextDocumentLayout::ensureBlockLayout(const QTextBlock
    #      &block) const
    one.ensureBlockLayout(QTextBlock())
    other.ensureBlockLayout(QTextBlock())

  def test_request_update(self) -> None:
    """What 'requestUpdate' answers."""
    one, other = self.one, self.other
    #  void QPlainTextDocumentLayout::requestUpdate()
    one.requestUpdate()
    other.requestUpdate()

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPlainTextDocumentLayout::documentChanged(int from, int a1, int
    #      charsAdded)
    one.documentChanged(2, 3, 5)
    other.documentChanged(3, 5, 7)

class TestQPlainTextDocumentLayoutOfQt(TestQPlainTextDocumentLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
