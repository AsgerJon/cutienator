"""
TestQLockFile asks each function of QLockFile what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLockFile

from tests.charon_test import CharonTest


class TestQLockFile(CharonTest):
  """The functions of QLockFile."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLockFile('Hello World')
    self.other = QLockFile('abcdefgh')

  def test_stale_lock_time(self) -> None:
    """What 'staleLockTime' answers."""
    one, other = self.one, self.other
    #  int QLockFile::staleLockTime() const
    self.assertAnswer(one.staleLockTime(), 30000)
    self.assertAnswer(other.staleLockTime(), 30000)

  def test_set_stale_lock_time(self) -> None:
    """What 'setStaleLockTime' answers."""
    one, other = self.one, self.other
    #  void QLockFile::setStaleLockTime(int a0)
    one.setStaleLockTime(2)
    self.assertAnswer(one.staleLockTime(), 2)
    other.setStaleLockTime(3)
    self.assertAnswer(other.staleLockTime(), 3)

  def test_made(self) -> None:
    """What a new QLockFile answers."""
    #  QLockFile::QLockFile(const QString &fileName)
    made = QLockFile('Hello World')
    made = QLockFile('abcdefgh')
