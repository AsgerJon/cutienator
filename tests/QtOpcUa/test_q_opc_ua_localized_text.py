"""
TestQOpcUaLocalizedText asks each function of QOpcUaLocalizedText what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaLocalizedText

from tests.charon_test import CharonTest


class TestQOpcUaLocalizedText(CharonTest):
  """The functions of QOpcUaLocalizedText."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaLocalizedText('Hello World', 'abcdefgh')
    self.other = QOpcUaLocalizedText()

  def test_locale(self) -> None:
    """What 'locale' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaLocalizedText::locale() const
    self.assertAnswer(one.locale(), 'Hello World')
    self.assertAnswer(other.locale(), '')

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaLocalizedText::text() const
    self.assertAnswer(one.text(), 'abcdefgh')
    self.assertAnswer(other.text(), '')

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QOpcUaLocalizedText::setLocale(const QString &locale)
    one.setLocale('Hello World')
    other.setLocale('abcdefgh')
    self.assertAnswer(other.locale(), 'abcdefgh')

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QOpcUaLocalizedText::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaLocalizedText::operator==(const QOpcUaLocalizedText &rhs)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaLocalizedText('Hello World', 'abcdefgh'), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QOpcUaLocalizedText &lt)
    self.assertAnswer(
        self.debugged(one),
        'QOpcUaLocalizedText("Hello World", "abcdefgh") ')
    self.assertAnswer(self.debugged(other), 'QOpcUaLocalizedText("", "") ')

  def test_made(self) -> None:
    """What a new QOpcUaLocalizedText answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText::QOpcUaLocalizedText()
    made = QOpcUaLocalizedText()
    self.assertAnswer(made.locale(), '')
    self.assertAnswer(made.text(), '')
    #  QOpcUaLocalizedText::QOpcUaLocalizedText(const QOpcUaLocalizedText
    #      &a0)
    made = QOpcUaLocalizedText(other)
    self.assertAnswer(made.locale(), '')
    self.assertAnswer(made.text(), '')
    made = QOpcUaLocalizedText(one)
    #  QOpcUaLocalizedText::QOpcUaLocalizedText(const QString &locale, const
    #      QString &text)
    made = QOpcUaLocalizedText('Hello World', 'abcdefgh')
    made = QOpcUaLocalizedText('abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.locale(), 'abcdefgh')
    self.assertAnswer(made.text(), 'x=1; y=2')
