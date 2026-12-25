"""
TestQSocketDescriptor asks each function of QSocketDescriptor what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSocketDescriptor

from tests.charon_test import CharonTest


class TestQSocketDescriptor(CharonTest):
  """The functions of QSocketDescriptor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSocketDescriptor()
    self.other = QSocketDescriptor()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSocketDescriptor::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_int(self) -> None:
    """What 'operator int' answers."""
    one, other = self.one, self.other
    #  DescriptorType QSocketDescriptor::operator int() const
    self.assertAnswer(int(one), -1)
    self.assertAnswer(int(other), -1)

  def test_index(self) -> None:
    """What 'operator int' answers."""
    one, other = self.one, self.other
    #  DescriptorType QSocketDescriptor::operator int() const
    self.assertAnswer(one.__index__(), -1)
    self.assertAnswer(other.__index__(), -1)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSocketDescriptor &lhs, const QSocketDescriptor
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSocketDescriptor(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSocketDescriptor &lhs, const QSocketDescriptor
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSocketDescriptor(), False)

  def test_made(self) -> None:
    """What a new QSocketDescriptor answers."""
    one, other = self.one, self.other
    #  QSocketDescriptor::QSocketDescriptor(const QSocketDescriptor &other)
    made = QSocketDescriptor(other)
    made = QSocketDescriptor(one)
