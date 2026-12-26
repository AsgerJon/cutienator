"""
TestQFontInfo asks each function of QFontInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QFont, QFontInfo, QGuiApplication

from tests.charon_test import CharonTest


class TestQFontInfo(CharonTest):
  """The functions of QFontInfo."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFontInfo(QFont('Hello World', 12))
    self.other = QFontInfo(QFont('abcdefgh', 9, 75))

  def test_italic(self) -> None:
    """What 'italic' answers."""
    one, other = self.one, self.other
    #  bool QFontInfo::italic() const
    self.assertAnswer(one.italic(), False)
    self.assertAnswer(other.italic(), False)

  def test_style(self) -> None:
    """What 'style' answers."""
    one, other = self.one, self.other
    #  QFont::Style QFontInfo::style() const
    self.assertAnswer(one.style(), QFont.Style.StyleNormal)
    self.assertAnswer(other.style(), QFont.Style.StyleNormal)

  def test_bold(self) -> None:
    """What 'bold' answers."""
    one, other = self.one, self.other
    #  bool QFontInfo::bold() const
    self.assertAnswer(one.bold(), False)
    self.assertAnswer(other.bold(), False)

  def test_underline(self) -> None:
    """What 'underline' answers."""
    one, other = self.one, self.other
    #  bool QFontInfo::underline() const
    self.assertAnswer(one.underline(), False)
    self.assertAnswer(other.underline(), False)

  def test_overline(self) -> None:
    """What 'overline' answers."""
    one, other = self.one, self.other
    #  bool QFontInfo::overline() const
    self.assertAnswer(one.overline(), False)
    self.assertAnswer(other.overline(), False)

  def test_strike_out(self) -> None:
    """What 'strikeOut' answers."""
    one, other = self.one, self.other
    #  bool QFontInfo::strikeOut() const
    self.assertAnswer(one.strikeOut(), False)
    self.assertAnswer(other.strikeOut(), False)

  def test_style_hint(self) -> None:
    """What 'styleHint' answers."""
    one, other = self.one, self.other
    #  QFont::StyleHint QFontInfo::styleHint() const
    self.assertAnswer(one.styleHint(), QFont.StyleHint.AnyStyle)
    self.assertAnswer(other.styleHint(), QFont.StyleHint.AnyStyle)

  def test_variable_axes(self) -> None:
    """What 'variableAxes' answers."""
    one, other = self.one, self.other
    #  QList<QFontVariableAxis> QFontInfo::variableAxes() const
    self.assertEqual(len(one.variableAxes()), 0)
    self.assertEqual(len(other.variableAxes()), 0)

  def test_exact_match(self) -> None:
    """What 'exactMatch' answers."""
    one, other = self.one, self.other
    #  bool QFontInfo::exactMatch() const
    self.assertAnswer(one.exactMatch(), False)
    self.assertAnswer(other.exactMatch(), False)

  def test_made(self) -> None:
    """What a new QFontInfo answers."""
    one, other = self.one, self.other
    #  QFontInfo::QFontInfo(const QFont &a0)
    made = QFontInfo(QFont('Hello World', 12))
    made = QFontInfo(QFont('abcdefgh', 9, 75))
    #  QFontInfo::QFontInfo(const QFontInfo &a0)
    made = QFontInfo(other)
    made = QFontInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFontInfo::swap(QFontInfo &other)
    one.swap(other)
    other.swap(one)
