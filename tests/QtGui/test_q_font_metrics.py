"""
TestQFontMetrics asks each function of QFontMetrics what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChar, Qt
from cutienator.QtGui import QFont, QFontMetrics, QGuiApplication, QPicture

from tests.charon_test import CharonTest


class TestQFontMetrics(CharonTest):
  """The functions of QFontMetrics."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFontMetrics(QFont('Hello World', 12))
    self.other = QFontMetrics(QFont('abcdefgh', 9, 75))

  def test_in_font_ucs4(self) -> None:
    """What 'inFontUcs4' answers."""
    one, other = self.one, self.other
    #  bool QFontMetrics::inFontUcs4(uint ucs4) const
    self.assertAnswer(one.inFontUcs4(2), False)
    self.assertAnswer(other.inFontUcs4(3), False)
    self.assertAnswer(one.inFontUcs4(5), False)
    self.assertAnswer(other.inFontUcs4(7), False)

  def test_left_bearing(self) -> None:
    """What 'leftBearing' answers."""
    other = self.other
    #  int QFontMetrics::leftBearing(QChar a0) const
    self.assertAnswer(other.leftBearing(QChar('b')), 0)

  def test_right_bearing(self) -> None:
    """What 'rightBearing' answers."""
    other = self.other
    #  int QFontMetrics::rightBearing(QChar a0) const
    self.assertAnswer(other.rightBearing(QChar('b')), 0)

  def test_elided_text(self) -> None:
    """What 'elidedText' answers."""
    one, other = self.one, self.other
    #  QString QFontMetrics::elidedText(const QString &text,
    #      Qt::TextElideMode mode, int width, int flags) const
    self.assertAnswer(
        one.elidedText('Hello World', Qt.TextElideMode.ElideRight, 2, 3), '')
    self.assertAnswer(
        other.elidedText('abcdefgh', Qt.TextElideMode.ElideNone, 3, 5),
        'abcdefgh')
    self.assertAnswer(
        one.elidedText('Hello World', Qt.TextElideMode.ElideRight, 2), '')

  def test_line_width(self) -> None:
    """What 'lineWidth' answers."""
    one, other = self.one, self.other
    #  int QFontMetrics::lineWidth() const
    self.assertAnswer(one.lineWidth(), 1)
    self.assertAnswer(other.lineWidth(), 1)

  def test_font_dpi(self) -> None:
    """What 'fontDpi' answers."""
    one, other = self.one, self.other
    #  qreal QFontMetrics::fontDpi() const
    self.assertAnswer(one.fontDpi(), 96.0)
    self.assertAnswer(other.fontDpi(), 96.0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QFontMetrics::operator==(const QFontMetrics &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QFontMetrics(QFont('Hello World', 12)), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QFontMetrics::operator!=(const QFontMetrics &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QFontMetrics(QFont('Hello World', 12)), True)

  def test_made(self) -> None:
    """What a new QFontMetrics answers."""
    one, other = self.one, self.other
    #  QFontMetrics::QFontMetrics(const QFont &a0)
    made = QFontMetrics(QFont('Hello World', 12))
    made = QFontMetrics(QFont('abcdefgh', 9, 75))
    self.assertAnswer(made.height(), 12)
    #  QFontMetrics::QFontMetrics(const QFont &font, const QPaintDevice *pd)
    pd3 = QPicture()
    made = QFontMetrics(QFont('Hello World', 12), pd3)
    pd4 = QPicture()
    made = QFontMetrics(QFont('abcdefgh', 9, 75), pd4)
    self.assertAnswer(made.height(), 12)
    #  QFontMetrics::QFontMetrics(const QFontMetrics &a0)
    made = QFontMetrics(other)
    self.assertAnswer(made.height(), 12)
    made = QFontMetrics(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFontMetrics::swap(QFontMetrics &other)
    one.swap(other)
    self.assertAnswer(one.height(), 12)
    other.swap(one)
