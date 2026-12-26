"""
TestQProtobufRepeatedIterator asks each function of QProtobufRepeatedIterator
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtProtobuf import QProtobufRepeatedIterator

from tests.charon_test import CharonTest


class TestQProtobufRepeatedIterator(CharonTest):
  """The functions of QProtobufRepeatedIterator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProtobufRepeatedIterator()
    self.other = QProtobufRepeatedIterator()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QProtobufRepeatedIterator::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_has_next(self) -> None:
    """What 'hasNext' answers."""
    one, other = self.one, self.other
    #  bool QProtobufRepeatedIterator::hasNext() const
    self.assertAnswer(one.hasNext(), False)
    self.assertAnswer(other.hasNext(), False)

  def test_made(self) -> None:
    """What a new QProtobufRepeatedIterator answers."""
    #  QProtobufRepeatedIterator::QProtobufRepeatedIterator()
    made = QProtobufRepeatedIterator()

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QProtobufRepeatedIterator::swap(QProtobufRepeatedIterator &other)
    one.swap(other)
    other.swap(one)
