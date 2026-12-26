"""
TestQTextLayout asks each function of QTextLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, Qt
from cutienator.QtGui import QFont, QGuiApplication, QPainter, QPicture
from cutienator.QtGui import QPixmap, QRawFont, QTextBlock, QTextLayout
from cutienator.QtGui import QTextLine, QTextOption

from tests.charon_test import CharonTest


class TestQTextLayout(CharonTest):
  """The functions of QTextLayout."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextLayout('Hello World')
    self.other = QTextLayout()

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QTextEngine *QTextLayout::engine() const
    self.assertIsNotNone(one.engine())
    self.assertIsNotNone(other.engine())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QTextLayout::text() const
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(other.text(), '')

  def test_text_option(self) -> None:
    """What 'textOption' answers."""
    one, other = self.one, self.other
    #  const QTextOption &QTextLayout::textOption() const
    given = one.textOption()
    self.assertIs(type(given), QTextOption)
    given = other.textOption()
    self.assertIs(type(given), QTextOption)

  def test_preedit_area_position(self) -> None:
    """What 'preeditAreaPosition' answers."""
    one, other = self.one, self.other
    #  int QTextLayout::preeditAreaPosition() const
    self.assertAnswer(one.preeditAreaPosition(), -1)
    self.assertAnswer(other.preeditAreaPosition(), -1)

  def test_preedit_area_text(self) -> None:
    """What 'preeditAreaText' answers."""
    one, other = self.one, self.other
    #  QString QTextLayout::preeditAreaText() const
    self.assertAnswer(one.preeditAreaText(), '')
    self.assertAnswer(other.preeditAreaText(), '')

  def test_formats(self) -> None:
    """What 'formats' answers."""
    one, other = self.one, self.other
    #  QList<FormatRange> QTextLayout::formats() const
    self.assertEqual(len(one.formats()), 0)
    self.assertEqual(len(other.formats()), 0)

  def test_cache_enabled(self) -> None:
    """What 'cacheEnabled' answers."""
    one, other = self.one, self.other
    #  bool QTextLayout::cacheEnabled() const
    self.assertAnswer(one.cacheEnabled(), False)
    self.assertAnswer(other.cacheEnabled(), False)

  def test_cursor_move_style(self) -> None:
    """What 'cursorMoveStyle' answers."""
    one, other = self.one, self.other
    #  Qt::CursorMoveStyle QTextLayout::cursorMoveStyle() const
    self.assertAnswer(
        one.cursorMoveStyle(), Qt.CursorMoveStyle.LogicalMoveStyle)
    self.assertAnswer(
        other.cursorMoveStyle(), Qt.CursorMoveStyle.LogicalMoveStyle)

  def test_line_count(self) -> None:
    """What 'lineCount' answers."""
    one, other = self.one, self.other
    #  int QTextLayout::lineCount() const
    self.assertAnswer(one.lineCount(), 0)
    self.assertAnswer(other.lineCount(), 0)

  def test_line_at(self) -> None:
    """What 'lineAt' answers."""
    one, other = self.one, self.other
    #  QTextLine QTextLayout::lineAt(int i) const
    given = one.lineAt(2)
    self.assertIs(type(given), QTextLine)
    given = other.lineAt(3)
    self.assertIs(type(given), QTextLine)

  def test_line_for_text_position(self) -> None:
    """What 'lineForTextPosition' answers."""
    one, other = self.one, self.other
    #  QTextLine QTextLayout::lineForTextPosition(int pos) const
    given = one.lineForTextPosition(2)
    self.assertIs(type(given), QTextLine)
    given = other.lineForTextPosition(3)
    self.assertIs(type(given), QTextLine)

  def test_is_valid_cursor_position(self) -> None:
    """What 'isValidCursorPosition' answers."""
    one, other = self.one, self.other
    #  bool QTextLayout::isValidCursorPosition(int pos) const
    self.assertAnswer(one.isValidCursorPosition(2), True)
    self.assertAnswer(other.isValidCursorPosition(3), False)
    self.assertAnswer(one.isValidCursorPosition(5), True)
    self.assertAnswer(other.isValidCursorPosition(7), False)

  def test_next_cursor_position(self) -> None:
    """What 'nextCursorPosition' answers."""
    one, other = self.one, self.other
    #  int QTextLayout::nextCursorPosition(int oldPos, CursorMode mode) const
    self.assertAnswer(
        one.nextCursorPosition(2, QTextLayout.CursorMode.SkipWords), 6)
    self.assertAnswer(
        other.nextCursorPosition(3, QTextLayout.CursorMode.SkipWords), 3)
    self.assertAnswer(one.nextCursorPosition(2), 3)

  def test_previous_cursor_position(self) -> None:
    """What 'previousCursorPosition' answers."""
    one, other = self.one, self.other
    #  int QTextLayout::previousCursorPosition(int oldPos, CursorMode mode)
    #      const
    self.assertAnswer(
        one.previousCursorPosition(2, QTextLayout.CursorMode.SkipWords), 0)
    self.assertAnswer(
        other.previousCursorPosition(3, QTextLayout.CursorMode.SkipWords), 3)
    self.assertAnswer(one.previousCursorPosition(2), 1)

  def test_left_cursor_position(self) -> None:
    """What 'leftCursorPosition' answers."""
    one, other = self.one, self.other
    #  int QTextLayout::leftCursorPosition(int oldPos) const
    self.assertAnswer(one.leftCursorPosition(2), 1)
    self.assertAnswer(other.leftCursorPosition(3), 3)

  def test_right_cursor_position(self) -> None:
    """What 'rightCursorPosition' answers."""
    one, other = self.one, self.other
    #  int QTextLayout::rightCursorPosition(int oldPos) const
    self.assertAnswer(one.rightCursorPosition(2), 3)
    self.assertAnswer(other.rightCursorPosition(3), 3)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QTextLayout::position() const
    self.assertAnswer(one.position(), QPointF(0.0, 0.0))
    self.assertAnswer(other.position(), QPointF(0.0, 0.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QTextLayout::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_minimum_width(self) -> None:
    """What 'minimumWidth' answers."""
    one, other = self.one, self.other
    #  qreal QTextLayout::minimumWidth() const
    self.assertAnswer(one.minimumWidth(), 0.0)
    self.assertAnswer(other.minimumWidth(), 0.0)

  def test_maximum_width(self) -> None:
    """What 'maximumWidth' answers."""
    one, other = self.one, self.other
    #  qreal QTextLayout::maximumWidth() const
    self.assertAnswer(one.maximumWidth(), 0.0)
    self.assertAnswer(other.maximumWidth(), 0.0)

  def test_glyph_runs(self) -> None:
    """What 'glyphRuns' answers."""
    one, other = self.one, self.other
    #  QList<QGlyphRun> QTextLayout::glyphRuns(int from, int length,
    #      GlyphRunRetrievalFlags flags) const
    self.assertEqual(
        len(
            one.glyphRuns(
                2,
                3,
                QTextLayout.GlyphRunRetrievalFlags.RetrieveGlyphIndexes)),
        0)
    self.assertEqual(
        len(
            other.glyphRuns(
                3, 5, QTextLayout.GlyphRunRetrievalFlags.RetrieveAll)),
        0)
    #  QList<QGlyphRun> QTextLayout::glyphRuns(int from, int length) const
    self.assertEqual(len(one.glyphRuns(2, 3)), 0)
    self.assertEqual(len(other.glyphRuns(3, 5)), 0)
    self.assertEqual(len(one.glyphRuns()), 0)
    self.assertEqual(len(one.glyphRuns(2)), 0)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setFont(const QFont &f)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_raw_font(self) -> None:
    """What 'setRawFont' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setRawFont(const QRawFont &rawFont)
    one.setRawFont(QRawFont())
    other.setRawFont(QRawFont())

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setText(const QString &string)
    one.setText('Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_text_option(self) -> None:
    """What 'setTextOption' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setTextOption(const QTextOption &option)
    one.setTextOption(QTextOption(Qt.AlignmentFlag.AlignRight))
    other.setTextOption(QTextOption(Qt.AlignmentFlag.AlignHCenter))

  def test_set_preedit_area(self) -> None:
    """What 'setPreeditArea' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setPreeditArea(int position, const QString &text)
    one.setPreeditArea(2, 'Hello World')
    self.assertAnswer(one.preeditAreaPosition(), 2)
    self.assertAnswer(one.preeditAreaText(), 'Hello World')
    other.setPreeditArea(3, 'abcdefgh')
    self.assertAnswer(other.preeditAreaPosition(), 3)
    self.assertAnswer(other.preeditAreaText(), 'abcdefgh')

  def test_set_cache_enabled(self) -> None:
    """What 'setCacheEnabled' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setCacheEnabled(bool enable)
    one.setCacheEnabled(True)
    self.assertAnswer(one.cacheEnabled(), True)
    other.setCacheEnabled(False)

  def test_set_cursor_move_style(self) -> None:
    """What 'setCursorMoveStyle' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setCursorMoveStyle(Qt::CursorMoveStyle style)
    one.setCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
    self.assertAnswer(
        one.cursorMoveStyle(), Qt.CursorMoveStyle.VisualMoveStyle)
    other.setCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
    self.assertAnswer(
        other.cursorMoveStyle(), Qt.CursorMoveStyle.VisualMoveStyle)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setPosition(const QPointF &p)
    one.setPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.position(), QPointF(1.5, -2.0))
    other.setPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.position(), QPointF(-0.75, 3.25))

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::setFlags(int flags)
    one.setFlags(2)
    other.setFlags(3)

  def test_made(self) -> None:
    """What a new QTextLayout answers."""
    #  QTextLayout::QTextLayout()
    made = QTextLayout()
    self.assertAnswer(made.text(), '')
    #  QTextLayout::QTextLayout(const QString &text)
    made = QTextLayout('Hello World')
    made = QTextLayout('abcdefgh')
    self.assertAnswer(made.text(), 'abcdefgh')
    #  QTextLayout::QTextLayout(const QString &text, const QFont &font, const
    #      QPaintDevice *paintdevice)
    paintdevice = QPicture()
    made = QTextLayout('Hello World', QFont('Hello World', 12), paintdevice)
    self.assertAnswer(made.font(), QFont('Hello World', 12, 400, False))
    paintdevice2 = QPicture()
    made = QTextLayout('abcdefgh', QFont('abcdefgh', 9, 75), paintdevice2)
    self.assertAnswer(made.font(), QFont('abcdefgh', 9, 75, False))
    self.assertAnswer(made.text(), 'abcdefgh')
    made = QTextLayout('Hello World', QFont('Hello World', 12))
    self.assertAnswer(made.font(), QFont('Hello World', 12, 400, False))
    #  QTextLayout::QTextLayout(const QTextBlock &b)
    made = QTextLayout(QTextBlock())
    self.assertAnswer(made.text(), '')
    made = QTextLayout(QTextBlock())
    self.assertAnswer(made.text(), '')

  def test_clear_formats(self) -> None:
    """What 'clearFormats' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::clearFormats()
    one.clearFormats()
    other.clearFormats()

  def test_begin_layout(self) -> None:
    """What 'beginLayout' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::beginLayout()
    one.beginLayout()
    other.beginLayout()

  def test_clear_layout(self) -> None:
    """What 'clearLayout' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::clearLayout()
    one.clearLayout()
    other.clearLayout()

  def test_draw_cursor(self) -> None:
    """What 'drawCursor' answers."""
    one, other = self.one, self.other
    #  void QTextLayout::drawCursor(QPainter *p, const QPointF &pos, int
    #      cursorPosition) const
    p = QPainter(QPixmap(40, 30))
    one.drawCursor(p, QPointF(1.5, -2.0), 2)
    p2 = QPainter(QPixmap(40, 30))
    other.drawCursor(p2, QPointF(-0.75, 3.25), 3)
    #  void QTextLayout::drawCursor(QPainter *p, const QPointF &pos, int
    #      cursorPosition, int width) const
    p3 = QPainter(QPixmap(40, 30))
    one.drawCursor(p3, QPointF(1.5, -2.0), 2, 3)
    p4 = QPainter(QPixmap(40, 30))
    other.drawCursor(p4, QPointF(-0.75, 3.25), 3, 5)
