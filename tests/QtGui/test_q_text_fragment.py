"""
TestQTextFragment asks each function of QTextFragment what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextCharFormat, QTextFragment

from tests.charon_test import CharonTest


class TestQTextFragment(CharonTest):
  """The functions of QTextFragment."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextFragment()
    self.other = QTextFragment()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextFragment::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  int QTextFragment::position() const
    self.assertAnswer(one.position(), 0)
    self.assertAnswer(other.position(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QTextFragment::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QTextFragment::contains(int position) const
    self.assertAnswer(one.contains(2), False)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), False)
    self.assertAnswer(other.contains(7), False)

  def test_char_format(self) -> None:
    """What 'charFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QTextFragment::charFormat() const
    given = one.charFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.charFormat()
    self.assertIs(type(given), QTextCharFormat)

  def test_char_format_index(self) -> None:
    """What 'charFormatIndex' answers."""
    one, other = self.one, self.other
    #  int QTextFragment::charFormatIndex() const
    self.assertAnswer(one.charFormatIndex(), -1)
    self.assertAnswer(other.charFormatIndex(), -1)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QTextFragment::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_glyph_runs(self) -> None:
    """What 'glyphRuns' answers."""
    one, other = self.one, self.other
    #  QList<QGlyphRun> QTextFragment::glyphRuns(int from, int length) const
    self.assertEqual(len(one.glyphRuns(2, 3)), 0)
    self.assertEqual(len(other.glyphRuns(3, 5)), 0)
    self.assertEqual(len(one.glyphRuns()), 0)
    self.assertEqual(len(one.glyphRuns(2)), 0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QTextFragment::operator==(const QTextFragment &o) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTextFragment(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QTextFragment::operator!=(const QTextFragment &o) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTextFragment(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QTextFragment::operator<(const QTextFragment &o) const
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QTextFragment(), False)

  def test_made(self) -> None:
    """What a new QTextFragment answers."""
    one, other = self.one, self.other
    #  QTextFragment::QTextFragment()
    made = QTextFragment()
    #  QTextFragment::QTextFragment(const QTextFragment &o)
    made = QTextFragment(other)
    made = QTextFragment(one)
