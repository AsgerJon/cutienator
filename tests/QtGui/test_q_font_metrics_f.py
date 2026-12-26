"""
TestQFontMetricsF asks each function of QFontMetricsF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChar, Qt
from cutienator.QtGui import QFont, QFontMetrics, QFontMetricsF
from cutienator.QtGui import QGuiApplication, QPicture

from tests.charon_test import CharonTest


class TestQFontMetricsF(CharonTest):
  """The functions of QFontMetricsF."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFontMetricsF(QFont('Hello World', 12))
    self.other = QFontMetricsF(QFont('abcdefgh', 9, 75))

  def test_in_font_ucs4(self) -> None:
    """What 'inFontUcs4' answers."""
    one, other = self.one, self.other
    #  bool QFontMetricsF::inFontUcs4(uint ucs4) const
    self.assertAnswer(one.inFontUcs4(2), False)
    self.assertAnswer(other.inFontUcs4(3), False)
    self.assertAnswer(one.inFontUcs4(5), False)
    self.assertAnswer(other.inFontUcs4(7), False)

  def test_left_bearing(self) -> None:
    """What 'leftBearing' answers."""
    other = self.other
    #  qreal QFontMetricsF::leftBearing(QChar a0) const
    self.assertAnswer(other.leftBearing(QChar('b')), 0.0)

  def test_right_bearing(self) -> None:
    """What 'rightBearing' answers."""
    other = self.other
    #  qreal QFontMetricsF::rightBearing(QChar a0) const
    self.assertAnswer(other.rightBearing(QChar('b')), 0.0)

  def test_elided_text(self) -> None:
    """What 'elidedText' answers."""
    one, other = self.one, self.other
    #  QString QFontMetricsF::elidedText(const QString &text,
    #      Qt::TextElideMode mode, qreal width, int flags) const
    self.assertAnswer(
        one.elidedText('Hello World', Qt.TextElideMode.ElideRight, 1.5, 2),
        '')
    self.assertAnswer(
        other.elidedText('abcdefgh', Qt.TextElideMode.ElideNone, 0.25, 3),
        'abcdefgh')
    self.assertAnswer(
        one.elidedText('Hello World', Qt.TextElideMode.ElideRight, 1.5), '')

  def test_line_width(self) -> None:
    """What 'lineWidth' answers."""
    one, other = self.one, self.other
    #  qreal QFontMetricsF::lineWidth() const
    self.assertAnswer(one.lineWidth(), 1.0)
    self.assertAnswer(other.lineWidth(), 1.0)

  def test_font_dpi(self) -> None:
    """What 'fontDpi' answers."""
    one, other = self.one, self.other
    #  qreal QFontMetricsF::fontDpi() const
    self.assertAnswer(one.fontDpi(), 96.0)
    self.assertAnswer(other.fontDpi(), 96.0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QFontMetricsF::operator==(const QFontMetricsF &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QFontMetricsF(QFont('Hello World', 12)), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QFontMetricsF::operator!=(const QFontMetricsF &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QFontMetricsF(QFont('Hello World', 12)), True)

  def test_made(self) -> None:
    """What a new QFontMetricsF answers."""
    one, other = self.one, self.other
    #  QFontMetricsF::QFontMetricsF(const QFont &font)
    made = QFontMetricsF(QFont('Hello World', 12))
    made = QFontMetricsF(QFont('abcdefgh', 9, 75))
    self.assertAnswer(made.height(), 12.0)
    #  QFontMetricsF::QFontMetricsF(const QFont &font, const QPaintDevice
    #      *pd)
    pd3 = QPicture()
    made = QFontMetricsF(QFont('Hello World', 12), pd3)
    pd4 = QPicture()
    made = QFontMetricsF(QFont('abcdefgh', 9, 75), pd4)
    self.assertAnswer(made.height(), 12.0)
    #  QFontMetricsF::QFontMetricsF(const QFontMetrics &a0)
    made = QFontMetricsF(QFontMetrics(QFont('Hello World', 12)))
    made = QFontMetricsF(QFontMetrics(QFont('abcdefgh', 9, 75)))
    self.assertAnswer(made.height(), 12.0)
    #  QFontMetricsF::QFontMetricsF(const QFontMetricsF &a0)
    made = QFontMetricsF(other)
    self.assertAnswer(made.height(), 12.0)
    made = QFontMetricsF(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFontMetricsF::swap(QFontMetricsF &other)
    one.swap(other)
    self.assertAnswer(one.height(), 12.0)
    other.swap(one)
