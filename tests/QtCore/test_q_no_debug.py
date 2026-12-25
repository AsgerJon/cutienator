"""
TestQNoDebug asks each function of QNoDebug what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QNoDebug

from tests.charon_test import CharonTest


class TestQNoDebug(CharonTest):
  """The functions of QNoDebug."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNoDebug()
    self.other = QNoDebug()

  def test_made(self) -> None:
    """What a new QNoDebug answers."""
    one, other = self.one, self.other
    #  QNoDebug::QNoDebug()
    made = QNoDebug()
    #  QNoDebug::QNoDebug(const QNoDebug &other)
    made = QNoDebug(other)
    made = QNoDebug(one)

  def test_space(self) -> None:
    """What 'space' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::space()
    one.space()
    other.space()

  def test_nospace(self) -> None:
    """What 'nospace' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::nospace()
    one.nospace()
    other.nospace()

  def test_maybe_space(self) -> None:
    """What 'maybeSpace' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::maybeSpace()
    one.maybeSpace()
    other.maybeSpace()

  def test_quote(self) -> None:
    """What 'quote' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::quote()
    one.quote()
    other.quote()

  def test_noquote(self) -> None:
    """What 'noquote' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::noquote()
    one.noquote()
    other.noquote()

  def test_maybe_quote(self) -> None:
    """What 'maybeQuote' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::maybeQuote(const char a0)
    one.maybeQuote('l')
    other.maybeQuote('b')
    one.maybeQuote()

  def test_verbosity(self) -> None:
    """What 'verbosity' answers."""
    one, other = self.one, self.other
    #  QNoDebug &QNoDebug::verbosity(int a0)
    one.verbosity(2)
    other.verbosity(3)
