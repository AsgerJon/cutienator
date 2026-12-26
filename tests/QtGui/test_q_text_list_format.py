"""
TestQTextListFormat asks each function of QTextListFormat what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtGui import QGuiApplication, QTextFormat, QTextListFormat

from tests.charon_test import CharonTest


class TestQTextListFormat(CharonTest):
  """The functions of QTextListFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextListFormat(QTextFormat(2))
    self.other = QTextListFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextListFormat::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), True)

  def test_style(self) -> None:
    """What 'style' answers."""
    one, other = self.one, self.other
    #  Style QTextListFormat::style() const
    self.assertAnswer(one.style(), QTextListFormat.Style.ListStyleUndefined)
    self.assertAnswer(
        other.style(), QTextListFormat.Style.ListStyleUndefined)

  def test_indent(self) -> None:
    """What 'indent' answers."""
    one, other = self.one, self.other
    #  int QTextListFormat::indent() const
    self.assertAnswer(one.indent(), 0)
    self.assertAnswer(other.indent(), 1)

  def test_number_prefix(self) -> None:
    """What 'numberPrefix' answers."""
    one, other = self.one, self.other
    #  QString QTextListFormat::numberPrefix() const
    self.assertAnswer(one.numberPrefix(), '')
    self.assertAnswer(other.numberPrefix(), '')

  def test_number_suffix(self) -> None:
    """What 'numberSuffix' answers."""
    one, other = self.one, self.other
    #  QString QTextListFormat::numberSuffix() const
    self.assertAnswer(one.numberSuffix(), '')
    self.assertAnswer(other.numberSuffix(), '')

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  int QTextListFormat::start() const
    self.assertAnswer(one.start(), 0)
    self.assertAnswer(other.start(), 1)

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QTextListFormat::setStyle(Style style)
    one.setStyle(QTextListFormat.Style.ListDisc)
    self.assertAnswer(one.style(), QTextListFormat.Style.ListDisc)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({12288: QVariant(-1)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setStyle(QTextListFormat.Style.ListUpperRoman)
    self.assertAnswer(other.style(), QTextListFormat.Style.ListUpperRoman)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {12288: QVariant(-8), 12289: QVariant(1), 12292: QVariant(1)}))
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_indent(self) -> None:
    """What 'setIndent' answers."""
    one, other = self.one, self.other
    #  void QTextListFormat::setIndent(int indent)
    one.setIndent(2)
    self.assertAnswer(one.indent(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({12289: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setIndent(3)
    self.assertAnswer(other.indent(), 3)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12289: QVariant(3), 12292: QVariant(1)}))

  def test_set_number_prefix(self) -> None:
    """What 'setNumberPrefix' answers."""
    one, other = self.one, self.other
    #  void QTextListFormat::setNumberPrefix(const QString &numberPrefix)
    one.setNumberPrefix('Hello World')
    self.assertAnswer(one.numberPrefix(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({12290: QVariant('Hello World')}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setNumberPrefix('abcdefgh')
    self.assertAnswer(other.numberPrefix(), 'abcdefgh')
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                12289: QVariant(1),
                12290: QVariant('abcdefgh'),
                12292: QVariant(1)}))
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_number_suffix(self) -> None:
    """What 'setNumberSuffix' answers."""
    one, other = self.one, self.other
    #  void QTextListFormat::setNumberSuffix(const QString &numberSuffix)
    one.setNumberSuffix('Hello World')
    self.assertAnswer(one.numberSuffix(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(),
        QMap[int, QVariant]({12291: QVariant('Hello World')}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setNumberSuffix('abcdefgh')
    self.assertAnswer(other.numberSuffix(), 'abcdefgh')
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant](
            {
                12289: QVariant(1),
                12291: QVariant('abcdefgh'),
                12292: QVariant(1)}))
    self.assertAnswer(other.propertyCount(), 3)

  def test_set_start(self) -> None:
    """What 'setStart' answers."""
    one, other = self.one, self.other
    #  void QTextListFormat::setStart(int indent)
    one.setStart(2)
    self.assertAnswer(one.start(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({12292: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setStart(3)
    self.assertAnswer(other.start(), 3)
    self.assertAnswer(
        other.properties(),
        QMap[int, QVariant]({12289: QVariant(1), 12292: QVariant(3)}))

  def test_made(self) -> None:
    """What a new QTextListFormat answers."""
    one, other = self.one, self.other
    #  QTextListFormat::QTextListFormat()
    made = QTextListFormat()
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.indent(), 1)
    self.assertAnswer(made.start(), 1)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.type(), 3)
    self.assertAnswer(
        made.properties(),
        QMap[int, QVariant]({12289: QVariant(1), 12292: QVariant(1)}))
    self.assertAnswer(made.propertyCount(), 2)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isListFormat(), True)
    #  QTextListFormat::QTextListFormat(const QTextListFormat &other)
    made = QTextListFormat(other)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.indent(), 1)
    self.assertAnswer(made.start(), 1)
    self.assertAnswer(made.isEmpty(), False)
    self.assertAnswer(made.type(), 3)
    self.assertAnswer(
        made.properties(),
        QMap[int, QVariant]({12289: QVariant(1), 12292: QVariant(1)}))
    self.assertAnswer(made.propertyCount(), 2)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isListFormat(), True)
    made = QTextListFormat(one)
    #  QTextListFormat::QTextListFormat(const QTextFormat &fmt)
    made = QTextListFormat(QTextFormat(2))
    made = QTextListFormat(QTextFormat(1))
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
