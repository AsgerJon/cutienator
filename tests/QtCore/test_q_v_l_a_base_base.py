"""
TestQVLABaseBase asks each function of QVLABaseBase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVLABaseBase

from tests.charon_test import CharonTest


class TestQVLABaseBase(CharonTest):
  """The functions of QVLABaseBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVLABaseBase()
    self.other = QVLABaseBase()

  def test_capacity(self) -> None:
    """What 'capacity' answers."""
    one, other = self.one, self.other
    #  size_type QVLABaseBase::capacity() const
    self.assertAnswer(one.capacity(), 0)
    self.assertAnswer(other.capacity(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  size_type QVLABaseBase::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other = self.one, self.other
    #  bool QVLABaseBase::empty() const
    self.assertAnswer(one.empty(), True)
    self.assertAnswer(other.empty(), True)

  def test_made(self) -> None:
    """What a new QVLABaseBase answers."""
    one, other = self.one, self.other
    #  QVLABaseBase::QVLABaseBase()
    made = QVLABaseBase()
    #  QVLABaseBase::QVLABaseBase(const QVLABaseBase &a0)
    made = QVLABaseBase(other)
    made = QVLABaseBase(one)
