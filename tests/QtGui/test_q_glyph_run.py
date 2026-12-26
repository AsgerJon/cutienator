"""
TestQGlyphRun asks each function of QGlyphRun what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPointF, QRectF
from cutienator.QtGui import QGlyphRun, QGuiApplication, QRawFont

from tests.charon_test import CharonTest


class TestQGlyphRun(CharonTest):
  """The functions of QGlyphRun."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGlyphRun()
    self.other = QGlyphRun()

  def test_raw_font(self) -> None:
    """What 'rawFont' answers."""
    one, other = self.one, self.other
    #  QRawFont QGlyphRun::rawFont() const
    given = one.rawFont()
    self.assertIs(type(given), QRawFont)
    given = other.rawFont()
    self.assertIs(type(given), QRawFont)

  def test_glyph_indexes(self) -> None:
    """What 'glyphIndexes' answers."""
    one, other = self.one, self.other
    #  QList<quint32> QGlyphRun::glyphIndexes() const
    self.assertAnswer(one.glyphIndexes(), QList['quint32']([]))
    self.assertAnswer(other.glyphIndexes(), QList['quint32']([]))

  def test_positions(self) -> None:
    """What 'positions' answers."""
    one, other = self.one, self.other
    #  QList<QPointF> QGlyphRun::positions() const
    self.assertAnswer(one.positions(), QList[QPointF]([]))
    self.assertAnswer(other.positions(), QList[QPointF]([]))

  def test_overline(self) -> None:
    """What 'overline' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::overline() const
    self.assertAnswer(one.overline(), False)
    self.assertAnswer(other.overline(), False)

  def test_underline(self) -> None:
    """What 'underline' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::underline() const
    self.assertAnswer(one.underline(), False)
    self.assertAnswer(other.underline(), False)

  def test_strike_out(self) -> None:
    """What 'strikeOut' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::strikeOut() const
    self.assertAnswer(one.strikeOut(), False)
    self.assertAnswer(other.strikeOut(), False)

  def test_is_right_to_left(self) -> None:
    """What 'isRightToLeft' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::isRightToLeft() const
    self.assertAnswer(one.isRightToLeft(), False)
    self.assertAnswer(other.isRightToLeft(), False)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  GlyphRunFlags QGlyphRun::flags() const
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags(0))
    self.assertAnswer(other.flags(), QGlyphRun.GlyphRunFlags(0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGlyphRun::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_string_indexes(self) -> None:
    """What 'stringIndexes' answers."""
    one, other = self.one, self.other
    #  QList<qsizetype> QGlyphRun::stringIndexes() const
    self.assertAnswer(one.stringIndexes(), QList['qsizetype']([]))
    self.assertAnswer(other.stringIndexes(), QList['qsizetype']([]))

  def test_source_string(self) -> None:
    """What 'sourceString' answers."""
    one, other = self.one, self.other
    #  QString QGlyphRun::sourceString() const
    self.assertAnswer(one.sourceString(), '')
    self.assertAnswer(other.sourceString(), '')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_raw_font(self) -> None:
    """What 'setRawFont' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setRawFont(const QRawFont &rawFont)
    one.setRawFont(QRawFont())
    other.setRawFont(QRawFont())

  def test_set_glyph_indexes(self) -> None:
    """What 'setGlyphIndexes' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setGlyphIndexes(const QList<quint32> &glyphIndexes)
    one.setGlyphIndexes(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.glyphIndexes(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.isEmpty(), False)
    other.setGlyphIndexes(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.glyphIndexes(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_positions(self) -> None:
    """What 'setPositions' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setPositions(const QList<QPointF> &positions)
    one.setPositions(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(
        one.positions(),
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(one.isEmpty(), False)
    other.setPositions(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(
        other.positions(),
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_overline(self) -> None:
    """What 'setOverline' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setOverline(bool overline)
    one.setOverline(True)
    self.assertAnswer(one.overline(), True)
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags.Overline)
    other.setOverline(False)

  def test_set_underline(self) -> None:
    """What 'setUnderline' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setUnderline(bool underline)
    one.setUnderline(True)
    self.assertAnswer(one.underline(), True)
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags.Underline)
    other.setUnderline(False)

  def test_set_strike_out(self) -> None:
    """What 'setStrikeOut' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setStrikeOut(bool strikeOut)
    one.setStrikeOut(True)
    self.assertAnswer(one.strikeOut(), True)
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags.StrikeOut)
    other.setStrikeOut(False)

  def test_set_right_to_left(self) -> None:
    """What 'setRightToLeft' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setRightToLeft(bool on)
    one.setRightToLeft(True)
    self.assertAnswer(one.isRightToLeft(), True)
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags.RightToLeft)
    other.setRightToLeft(False)

  def test_set_flag(self) -> None:
    """What 'setFlag' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setFlag(GlyphRunFlag flag, bool enabled)
    one.setFlag(QGlyphRun.GlyphRunFlag.Overline, True)
    self.assertAnswer(one.overline(), True)
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags.Overline)
    other.setFlag(QGlyphRun.GlyphRunFlag.SplitLigature, False)
    one.setFlag(QGlyphRun.GlyphRunFlag.Overline)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setFlags(GlyphRunFlags flags)
    one.setFlags(QGlyphRun.GlyphRunFlags.Overline)
    self.assertAnswer(one.overline(), True)
    self.assertAnswer(one.flags(), QGlyphRun.GlyphRunFlags.Overline)
    other.setFlags(QGlyphRun.GlyphRunFlags.SplitLigature)
    self.assertAnswer(other.flags(), QGlyphRun.GlyphRunFlags.SplitLigature)

  def test_set_bounding_rect(self) -> None:
    """What 'setBoundingRect' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setBoundingRect(const QRectF &boundingRect)
    one.setBoundingRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setBoundingRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.boundingRect(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_string_indexes(self) -> None:
    """What 'setStringIndexes' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setStringIndexes(const QList<qsizetype>
    #      &stringIndexes)
    one.setStringIndexes(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.stringIndexes(), QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.isEmpty(), False)
    other.setStringIndexes(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.stringIndexes(), QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_source_string(self) -> None:
    """What 'setSourceString' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::setSourceString(const QString &sourceString)
    one.setSourceString('Hello World')
    self.assertAnswer(one.sourceString(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setSourceString('abcdefgh')
    self.assertAnswer(other.sourceString(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::operator==(const QGlyphRun &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGlyphRun(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QGlyphRun::operator!=(const QGlyphRun &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGlyphRun(), False)

  def test_made(self) -> None:
    """What a new QGlyphRun answers."""
    one, other = self.one, self.other
    #  QGlyphRun::QGlyphRun()
    made = QGlyphRun()
    #  QGlyphRun::QGlyphRun(const QGlyphRun &other)
    made = QGlyphRun(other)
    made = QGlyphRun(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::swap(QGlyphRun &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QGlyphRun::clear()
    one.clear()
    other.clear()
