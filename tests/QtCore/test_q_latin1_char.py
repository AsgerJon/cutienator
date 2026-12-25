"""
TestQLatin1Char asks each function of QLatin1Char what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1Char

from tests.charon_test import CharonTest


class TestQLatin1Char(CharonTest):
  """The functions of QLatin1Char."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLatin1Char('l')
    self.other = QLatin1Char('b')

  def test_to_latin1(self) -> None:
    """What 'toLatin1' answers."""
    one, other = self.one, self.other
    #  char QLatin1Char::toLatin1() const
    self.assertAnswer(one.toLatin1(), 'l')
    self.assertAnswer(other.toLatin1(), 'b')

  def test_unicode(self) -> None:
    """What 'unicode' answers."""
    one, other = self.one, self.other
    #  char16_t QLatin1Char::unicode() const
    self.assertAnswer(one.unicode(), 108)
    self.assertAnswer(other.unicode(), 98)

  def test_int(self) -> None:
    """What 'unicode' answers."""
    one, other = self.one, self.other
    #  char16_t QLatin1Char::unicode() const
    self.assertAnswer(int(one), 108)
    self.assertAnswer(int(other), 98)

  def test_index(self) -> None:
    """What 'unicode' answers."""
    one, other = self.one, self.other
    #  char16_t QLatin1Char::unicode() const
    self.assertAnswer(one.__index__(), 108)
    self.assertAnswer(other.__index__(), 98)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLatin1Char &lhs, const QLatin1Char &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLatin1Char('b'), True)
    #  bool operator==(const QLatin1Char &lhs, const char &rhs)
    self.assertAnswer(one == 'l', True)
    self.assertAnswer(other == 'b', True)
    self.assertAnswer(one == '=', False)
    self.assertAnswer(other == 'l', False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLatin1Char &lhs, const QLatin1Char &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLatin1Char('b'), False)
    #  bool operator!=(const QLatin1Char &lhs, const char &rhs)
    self.assertAnswer(one != 'l', False)
    self.assertAnswer(other != 'b', False)
    self.assertAnswer(one != '=', True)
    self.assertAnswer(other != 'l', True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QLatin1Char &lhs, const QLatin1Char &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QLatin1Char('b'), False)
    #  bool operator<(const QLatin1Char &lhs, const char &rhs)
    self.assertAnswer(one < 'l', False)
    self.assertAnswer(other < 'b', False)
    self.assertAnswer(one < '=', False)
    self.assertAnswer(other < 'l', True)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QLatin1Char &lhs, const QLatin1Char &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QLatin1Char('b'), False)
    #  bool operator>(const QLatin1Char &lhs, const char &rhs)
    self.assertAnswer(one > 'l', False)
    self.assertAnswer(other > 'b', False)
    self.assertAnswer(one > '=', True)
    self.assertAnswer(other > 'l', False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QLatin1Char &lhs, const QLatin1Char &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QLatin1Char('b'), True)
    #  bool operator<=(const QLatin1Char &lhs, const char &rhs)
    self.assertAnswer(one <= 'l', True)
    self.assertAnswer(other <= 'b', True)
    self.assertAnswer(one <= '=', False)
    self.assertAnswer(other <= 'l', True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QLatin1Char &lhs, const QLatin1Char &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QLatin1Char('b'), True)
    #  bool operator>=(const QLatin1Char &lhs, const char &rhs)
    self.assertAnswer(one >= 'l', True)
    self.assertAnswer(other >= 'b', True)
    self.assertAnswer(one >= '=', True)
    self.assertAnswer(other >= 'l', False)

  def test_made(self) -> None:
    """What a new QLatin1Char answers."""
    #  QLatin1Char::QLatin1Char(char c)
    self.assertAnswer(QLatin1Char('l'), QLatin1Char('l'))
    self.assertAnswer(QLatin1Char('b'), QLatin1Char('b'))
    #  QLatin1Char::QLatin1Char(const QLatin1Char &other)
    self.assertAnswer(QLatin1Char(QLatin1Char('b')), QLatin1Char('b'))
    self.assertAnswer(QLatin1Char(QLatin1Char('=')), QLatin1Char('='))
