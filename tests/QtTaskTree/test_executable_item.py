"""
TestExecutableItem asks each function of ExecutableItem what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import ExecutableItem, Group

from tests.charon_test import CharonTest


class TestExecutableItem(CharonTest):
  """The functions of ExecutableItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ExecutableItem()
    self.other = ExecutableItem()

  def test_with_log(self) -> None:
    """What 'withLog' answers."""
    one, other = self.one, self.other
    #  Group QtTaskTree::ExecutableItem::withLog(const QString &logName)
    #      const
    given = one.withLog('Hello World')
    self.assertIs(type(given), Group)
    given = other.withLog('abcdefgh')
    self.assertIs(type(given), Group)

  def test_made(self) -> None:
    """What a new ExecutableItem answers."""
    one, other = self.one, self.other
    #  QtTaskTree::ExecutableItem::ExecutableItem()
    made = ExecutableItem()
    #  QtTaskTree::ExecutableItem::ExecutableItem(const
    #      QtTaskTree::ExecutableItem &other)
    made = ExecutableItem(other)
    made = ExecutableItem(one)
