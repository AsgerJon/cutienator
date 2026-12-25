"""
TestMatchCandidate asks each function of MatchCandidate what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtRepParser import MatchCandidate

from tests.charon_test import CharonTest


class TestMatchCandidate(CharonTest):
  """The functions of MatchCandidate."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = MatchCandidate('Hello World', 'abcdefgh', 2)
    self.other = MatchCandidate('abcdefgh', 'x=1; y=2', 3)

  def test_made(self) -> None:
    """What a new MatchCandidate answers."""
    one, other = self.one, self.other
    #  MatchCandidate::MatchCandidate(const QString &n, const QString &t, int
    #      i)
    made = MatchCandidate('Hello World', 'abcdefgh', 2)
    made = MatchCandidate('abcdefgh', 'x=1; y=2', 3)
    #  MatchCandidate::MatchCandidate(const MatchCandidate &other)
    made = MatchCandidate(other)
    made = MatchCandidate(one)
