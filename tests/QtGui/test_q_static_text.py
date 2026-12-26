"""
TestQStaticText asks each function of QStaticText what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QFont, QGuiApplication, QStaticText, QTextOption
from cutienator.QtGui import QTransform

from tests.charon_test import CharonTest


class TestQStaticText(CharonTest):
  """The functions of QStaticText."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStaticText('Hello World')
    self.other = QStaticText()

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QStaticText::text() const
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(other.text(), '')

  def test_text_format(self) -> None:
    """What 'textFormat' answers."""
    one, other = self.one, self.other
    #  Qt::TextFormat QStaticText::textFormat() const
    self.assertAnswer(one.textFormat(), Qt.TextFormat.AutoText)
    self.assertAnswer(other.textFormat(), Qt.TextFormat.AutoText)

  def test_text_width(self) -> None:
    """What 'textWidth' answers."""
    one, other = self.one, self.other
    #  qreal QStaticText::textWidth() const
    self.assertAnswer(one.textWidth(), -1.0)
    self.assertAnswer(other.textWidth(), -1.0)

  def test_text_option(self) -> None:
    """What 'textOption' answers."""
    one, other = self.one, self.other
    #  QTextOption QStaticText::textOption() const
    given = one.textOption()
    self.assertIs(type(given), QTextOption)
    given = other.textOption()
    self.assertIs(type(given), QTextOption)

  def test_performance_hint(self) -> None:
    """What 'performanceHint' answers."""
    one, other = self.one, self.other
    #  PerformanceHint QStaticText::performanceHint() const
    self.assertAnswer(
        one.performanceHint(), QStaticText.PerformanceHint.ModerateCaching)
    self.assertAnswer(
        other.performanceHint(), QStaticText.PerformanceHint.ModerateCaching)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QStaticText::setText(const QString &text)
    one.setText('Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_text_format(self) -> None:
    """What 'setTextFormat' answers."""
    one, other = self.one, self.other
    #  void QStaticText::setTextFormat(Qt::TextFormat textFormat)
    one.setTextFormat(Qt.TextFormat.RichText)
    self.assertAnswer(one.textFormat(), Qt.TextFormat.RichText)
    other.setTextFormat(Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.textFormat(), Qt.TextFormat.MarkdownText)

  def test_set_text_width(self) -> None:
    """What 'setTextWidth' answers."""
    one, other = self.one, self.other
    #  void QStaticText::setTextWidth(qreal textWidth)
    one.setTextWidth(1.5)
    self.assertAnswer(one.textWidth(), 1.5)
    other.setTextWidth(0.25)
    self.assertAnswer(other.textWidth(), 0.25)

  def test_set_text_option(self) -> None:
    """What 'setTextOption' answers."""
    one, other = self.one, self.other
    #  void QStaticText::setTextOption(const QTextOption &textOption)
    one.setTextOption(QTextOption(Qt.AlignmentFlag.AlignRight))
    other.setTextOption(QTextOption(Qt.AlignmentFlag.AlignHCenter))

  def test_set_performance_hint(self) -> None:
    """What 'setPerformanceHint' answers."""
    one, other = self.one, self.other
    #  void QStaticText::setPerformanceHint(PerformanceHint performanceHint)
    one.setPerformanceHint(QStaticText.PerformanceHint.AggressiveCaching)
    self.assertAnswer(
        one.performanceHint(), QStaticText.PerformanceHint.AggressiveCaching)
    other.setPerformanceHint(QStaticText.PerformanceHint.AggressiveCaching)
    self.assertAnswer(
        other.performanceHint(),
        QStaticText.PerformanceHint.AggressiveCaching)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QStaticText::operator==(const QStaticText &a0) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QStaticText('Hello World'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QStaticText::operator!=(const QStaticText &a0) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QStaticText('Hello World'), True)

  def test_made(self) -> None:
    """What a new QStaticText answers."""
    one, other = self.one, self.other
    #  QStaticText::QStaticText()
    made = QStaticText()
    self.assertAnswer(made.text(), '')
    #  QStaticText::QStaticText(const QString &text)
    made = QStaticText('Hello World')
    made = QStaticText('abcdefgh')
    self.assertAnswer(made.text(), 'abcdefgh')
    #  QStaticText::QStaticText(const QStaticText &other)
    made = QStaticText(other)
    self.assertAnswer(made.text(), '')
    made = QStaticText(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QStaticText::swap(QStaticText &other)
    one.swap(other)
    self.assertAnswer(one.text(), '')
    other.swap(one)

  def test_prepare(self) -> None:
    """What 'prepare' answers."""
    one, other = self.one, self.other
    #  void QStaticText::prepare(const QTransform &matrix, const QFont &font)
    one.prepare(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
        QFont('Hello World', 12))
    other.prepare(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0),
        QFont('abcdefgh', 9, 75))
    one.prepare()
    one.prepare(QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
