"""
TestQAbstractTextDocumentLayout asks each function of
QAbstractTextDocumentLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, QRectF, QSizeF, Qt
from cutienator.QtGui import QAbstractTextDocumentLayout, QGuiApplication
from cutienator.QtGui import QPicture, QTextBlock, QTextCharFormat
from cutienator.QtGui import QTextDocument, QTextFormat, QTextFrame

from tests.charon_test import CharonTest


class TestQAbstractTextDocumentLayout(CharonTest):
  """The functions of QAbstractTextDocumentLayout."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QTextDocument('Hello World')
    otherHolder = self.otherHolder = QTextDocument('Hello World')
    self.one = oneHolder.documentLayout()
    self.other = otherHolder.documentLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractTextDocumentLayout::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractTextDocumentLayout.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractTextDocumentLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_hit_test(self) -> None:
    """What 'hitTest' answers."""
    one, other = self.one, self.other
    #  int QAbstractTextDocumentLayout::hitTest(const QPointF &point,
    #      Qt::HitTestAccuracy accuracy) const
    self.assertAnswer(
        one.hitTest(QPointF(1.5, -2.0), Qt.HitTestAccuracy.FuzzyHit), 0)
    self.assertAnswer(
        other.hitTest(QPointF(-0.75, 3.25), Qt.HitTestAccuracy.FuzzyHit), 0)

  def test_anchor_at(self) -> None:
    """What 'anchorAt' answers."""
    one, other = self.one, self.other
    #  QString QAbstractTextDocumentLayout::anchorAt(const QPointF &pos)
    #      const
    self.assertAnswer(one.anchorAt(QPointF(1.5, -2.0)), '')
    self.assertAnswer(other.anchorAt(QPointF(-0.75, 3.25)), '')

  def test_image_at(self) -> None:
    """What 'imageAt' answers."""
    one, other = self.one, self.other
    #  QString QAbstractTextDocumentLayout::imageAt(const QPointF &pos) const
    self.assertAnswer(one.imageAt(QPointF(1.5, -2.0)), '')
    self.assertAnswer(other.imageAt(QPointF(-0.75, 3.25)), '')

  def test_format_at(self) -> None:
    """What 'formatAt' answers."""
    one, other = self.one, self.other
    #  QTextFormat QAbstractTextDocumentLayout::formatAt(const QPointF &pos)
    #      const
    given = one.formatAt(QPointF(1.5, -2.0))
    self.assertIs(type(given), QTextFormat)
    given = other.formatAt(QPointF(-0.75, 3.25))
    self.assertIs(type(given), QTextFormat)

  def test_block_with_marker_at(self) -> None:
    """What 'blockWithMarkerAt' answers."""
    one, other = self.one, self.other
    #  QTextBlock QAbstractTextDocumentLayout::blockWithMarkerAt(const
    #      QPointF &pos) const
    given = one.blockWithMarkerAt(QPointF(1.5, -2.0))
    self.assertIs(type(given), QTextBlock)
    given = other.blockWithMarkerAt(QPointF(-0.75, 3.25))
    self.assertIs(type(given), QTextBlock)

  def test_page_count(self) -> None:
    """What 'pageCount' answers."""
    one, other = self.one, self.other
    #  int QAbstractTextDocumentLayout::pageCount() const
    self.assertAnswer(one.pageCount(), 1)
    self.assertAnswer(other.pageCount(), 1)

  def test_frame_bounding_rect(self) -> None:
    """What 'frameBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QAbstractTextDocumentLayout::frameBoundingRect(QTextFrame
    #      *frame) const
    frame = QTextFrame(QTextDocument())
    self.assertAnswer(
        one.frameBoundingRect(frame), QRectF(0.0, 0.0, 0.0, 0.0))
    frame2 = QTextFrame(QTextDocument())
    self.assertAnswer(
        other.frameBoundingRect(frame2), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_block_bounding_rect(self) -> None:
    """What 'blockBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QAbstractTextDocumentLayout::blockBoundingRect(const QTextBlock
    #      &block) const
    self.assertAnswer(
        one.blockBoundingRect(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.blockBoundingRect(QTextBlock()), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_paint_device(self) -> None:
    """What 'paintDevice' answers."""
    one, other = self.one, self.other
    #  QPaintDevice *QAbstractTextDocumentLayout::paintDevice() const
    self.assertIsNone(one.paintDevice())
    self.assertIsNone(other.paintDevice())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QTextDocument *QAbstractTextDocumentLayout::document() const
    self.assertIs(type(one.document()), QTextDocument)
    self.assertIs(type(other.document()), QTextDocument)

  def test_handler_for_object(self) -> None:
    """What 'handlerForObject' answers."""
    one, other = self.one, self.other
    #  QTextObjectInterface
    #      *QAbstractTextDocumentLayout::handlerForObject(int objectType)
    #      const
    self.assertIsNone(one.handlerForObject(2))
    self.assertIsNone(other.handlerForObject(3))

  def test_set_paint_device(self) -> None:
    """What 'setPaintDevice' answers."""
    one, other = self.one, self.other
    #  void QAbstractTextDocumentLayout::setPaintDevice(QPaintDevice *device)
    device = QPicture()
    one.setPaintDevice(device)
    device2 = QPicture()
    other.setPaintDevice(device2)

  def test_unregister_handler(self) -> None:
    """What 'unregisterHandler' answers."""
    one, other = self.one, self.other
    #  void QAbstractTextDocumentLayout::unregisterHandler(int objectType,
    #      QObject *component)
    component = QObject()
    one.unregisterHandler(2, component)
    component2 = QObject()
    other.unregisterHandler(3, component2)
    one.unregisterHandler(2)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QAbstractTextDocumentLayout::update(const QRectF &a0)
    self.assertEmits(
        one.update,
        (QRectF(1.5, 2.0, 40.0, 30.5),),
        (QRectF(1.5, 2.0, 40.0, 30.5),))
    self.assertEmits(
        other.update,
        (QRectF(-5.25, 10.0, 25.0, 15.0),),
        (QRectF(-5.25, 10.0, 25.0, 15.0),))
    self.assertEmits(one.update, (), (QRectF(0.0, 0.0, 1e+09, 1e+09),))

  def test_document_size_changed(self) -> None:
    """What 'documentSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractTextDocumentLayout::documentSizeChanged(const QSizeF
    #      &newSize)
    self.assertEmits(
        one.documentSizeChanged, (QSizeF(2.5, 4.0),), (QSizeF(2.5, 4.0),))
    self.assertEmits(
        other.documentSizeChanged,
        (QSizeF(6.25, 1.5),),
        (QSizeF(6.25, 1.5),))

  def test_page_count_changed(self) -> None:
    """What 'pageCountChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractTextDocumentLayout::pageCountChanged(int newPages)
    self.assertEmits(one.pageCountChanged, (2,), (2,))
    self.assertEmits(other.pageCountChanged, (3,), (3,))

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractTextDocumentLayout::documentChanged(int from, int
    #      charsRemoved, int charsAdded)
    one.documentChanged(2, 3, 5)
    other.documentChanged(3, 5, 7)

  def test_format_index(self) -> None:
    """What 'formatIndex' answers."""
    one, other = self.one, self.other
    #  int QAbstractTextDocumentLayout::formatIndex(int pos)
    self.assertAnswer(one.formatIndex(2), 0)
    self.assertAnswer(other.formatIndex(3), 0)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QAbstractTextDocumentLayout::format(int pos)
    given = one.format(2)
    self.assertIs(type(given), QTextCharFormat)
    given = other.format(3)
    self.assertIs(type(given), QTextCharFormat)
