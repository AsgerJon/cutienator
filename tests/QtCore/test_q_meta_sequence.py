"""
TestQMetaSequence asks each function of QMetaSequence what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaSequence, QMetaType

from tests.charon_test import CharonTest


class TestQMetaSequence(CharonTest):
  """The functions of QMetaSequence."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaSequence()
    self.other = QMetaSequence()

  def test_value_meta_type(self) -> None:
    """What 'valueMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaSequence::valueMetaType() const
    self.assertAnswer(one.valueMetaType(), QMetaType())
    self.assertAnswer(other.valueMetaType(), QMetaType())

  def test_is_sortable(self) -> None:
    """What 'isSortable' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::isSortable() const
    self.assertAnswer(one.isSortable(), False)
    self.assertAnswer(other.isSortable(), False)

  def test_can_add_value_at_begin(self) -> None:
    """What 'canAddValueAtBegin' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canAddValueAtBegin() const
    self.assertAnswer(one.canAddValueAtBegin(), False)
    self.assertAnswer(other.canAddValueAtBegin(), False)

  def test_can_add_value_at_end(self) -> None:
    """What 'canAddValueAtEnd' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canAddValueAtEnd() const
    self.assertAnswer(one.canAddValueAtEnd(), False)
    self.assertAnswer(other.canAddValueAtEnd(), False)

  def test_can_remove_value_at_begin(self) -> None:
    """What 'canRemoveValueAtBegin' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canRemoveValueAtBegin() const
    self.assertAnswer(one.canRemoveValueAtBegin(), False)
    self.assertAnswer(other.canRemoveValueAtBegin(), False)

  def test_can_remove_value_at_end(self) -> None:
    """What 'canRemoveValueAtEnd' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canRemoveValueAtEnd() const
    self.assertAnswer(one.canRemoveValueAtEnd(), False)
    self.assertAnswer(other.canRemoveValueAtEnd(), False)

  def test_can_get_value_at_index(self) -> None:
    """What 'canGetValueAtIndex' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canGetValueAtIndex() const
    self.assertAnswer(one.canGetValueAtIndex(), False)
    self.assertAnswer(other.canGetValueAtIndex(), False)

  def test_can_set_value_at_index(self) -> None:
    """What 'canSetValueAtIndex' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canSetValueAtIndex() const
    self.assertAnswer(one.canSetValueAtIndex(), False)
    self.assertAnswer(other.canSetValueAtIndex(), False)

  def test_can_add_value(self) -> None:
    """What 'canAddValue' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canAddValue() const
    self.assertAnswer(one.canAddValue(), False)
    self.assertAnswer(other.canAddValue(), False)

  def test_can_remove_value(self) -> None:
    """What 'canRemoveValue' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canRemoveValue() const
    self.assertAnswer(one.canRemoveValue(), False)
    self.assertAnswer(other.canRemoveValue(), False)

  def test_can_get_value_at_iterator(self) -> None:
    """What 'canGetValueAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canGetValueAtIterator() const
    self.assertAnswer(one.canGetValueAtIterator(), False)
    self.assertAnswer(other.canGetValueAtIterator(), False)

  def test_can_set_value_at_iterator(self) -> None:
    """What 'canSetValueAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canSetValueAtIterator() const
    self.assertAnswer(one.canSetValueAtIterator(), False)
    self.assertAnswer(other.canSetValueAtIterator(), False)

  def test_can_insert_value_at_iterator(self) -> None:
    """What 'canInsertValueAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canInsertValueAtIterator() const
    self.assertAnswer(one.canInsertValueAtIterator(), False)
    self.assertAnswer(other.canInsertValueAtIterator(), False)

  def test_can_erase_value_at_iterator(self) -> None:
    """What 'canEraseValueAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canEraseValueAtIterator() const
    self.assertAnswer(one.canEraseValueAtIterator(), False)
    self.assertAnswer(other.canEraseValueAtIterator(), False)

  def test_can_erase_range_at_iterator(self) -> None:
    """What 'canEraseRangeAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canEraseRangeAtIterator() const
    self.assertAnswer(one.canEraseRangeAtIterator(), False)
    self.assertAnswer(other.canEraseRangeAtIterator(), False)

  def test_can_get_value_at_const_iterator(self) -> None:
    """What 'canGetValueAtConstIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaSequence::canGetValueAtConstIterator() const
    self.assertAnswer(one.canGetValueAtConstIterator(), False)
    self.assertAnswer(other.canGetValueAtConstIterator(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMetaSequence &lhs, const QMetaSequence &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMetaSequence(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMetaSequence &lhs, const QMetaSequence &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMetaSequence(), False)

  def test_made(self) -> None:
    """What a new QMetaSequence answers."""
    one, other = self.one, self.other
    #  QMetaSequence::QMetaSequence()
    made = QMetaSequence()
    #  QMetaSequence::QMetaSequence(const QMetaSequence &other)
    made = QMetaSequence(other)
    made = QMetaSequence(one)
