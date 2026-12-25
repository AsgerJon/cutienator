"""
TestQMetaContainer asks each function of QMetaContainer what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaContainer

from tests.charon_test import CharonTest


class TestQMetaContainer(CharonTest):
  """The functions of QMetaContainer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaContainer()
    self.other = QMetaContainer()

  def test_has_input_iterator(self) -> None:
    """What 'hasInputIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasInputIterator() const
    self.assertAnswer(one.hasInputIterator(), False)
    self.assertAnswer(other.hasInputIterator(), False)

  def test_has_forward_iterator(self) -> None:
    """What 'hasForwardIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasForwardIterator() const
    self.assertAnswer(one.hasForwardIterator(), False)
    self.assertAnswer(other.hasForwardIterator(), False)

  def test_has_bidirectional_iterator(self) -> None:
    """What 'hasBidirectionalIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasBidirectionalIterator() const
    self.assertAnswer(one.hasBidirectionalIterator(), False)
    self.assertAnswer(other.hasBidirectionalIterator(), False)

  def test_has_random_access_iterator(self) -> None:
    """What 'hasRandomAccessIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasRandomAccessIterator() const
    self.assertAnswer(one.hasRandomAccessIterator(), False)
    self.assertAnswer(other.hasRandomAccessIterator(), False)

  def test_has_size(self) -> None:
    """What 'hasSize' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasSize() const
    self.assertAnswer(one.hasSize(), False)
    self.assertAnswer(other.hasSize(), False)

  def test_can_clear(self) -> None:
    """What 'canClear' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::canClear() const
    self.assertAnswer(one.canClear(), False)
    self.assertAnswer(other.canClear(), False)

  def test_has_iterator(self) -> None:
    """What 'hasIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasIterator() const
    self.assertAnswer(one.hasIterator(), False)
    self.assertAnswer(other.hasIterator(), False)

  def test_has_const_iterator(self) -> None:
    """What 'hasConstIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaContainer::hasConstIterator() const
    self.assertAnswer(one.hasConstIterator(), False)
    self.assertAnswer(other.hasConstIterator(), False)

  def test_made(self) -> None:
    """What a new QMetaContainer answers."""
    one, other = self.one, self.other
    #  QMetaContainer::QMetaContainer()
    made = QMetaContainer()
    #  QMetaContainer::QMetaContainer(const QMetaContainer &other)
    made = QMetaContainer(other)
    made = QMetaContainer(one)
