"""
TestQMetaAssociation asks each function of QMetaAssociation what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaAssociation, QMetaType

from tests.charon_test import CharonTest


class TestQMetaAssociation(CharonTest):
  """The functions of QMetaAssociation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaAssociation()
    self.other = QMetaAssociation()

  def test_key_meta_type(self) -> None:
    """What 'keyMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaAssociation::keyMetaType() const
    self.assertAnswer(one.keyMetaType(), QMetaType())
    self.assertAnswer(other.keyMetaType(), QMetaType())

  def test_mapped_meta_type(self) -> None:
    """What 'mappedMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaAssociation::mappedMetaType() const
    self.assertAnswer(one.mappedMetaType(), QMetaType())
    self.assertAnswer(other.mappedMetaType(), QMetaType())

  def test_can_insert_key(self) -> None:
    """What 'canInsertKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canInsertKey() const
    self.assertAnswer(one.canInsertKey(), False)
    self.assertAnswer(other.canInsertKey(), False)

  def test_can_remove_key(self) -> None:
    """What 'canRemoveKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canRemoveKey() const
    self.assertAnswer(one.canRemoveKey(), False)
    self.assertAnswer(other.canRemoveKey(), False)

  def test_can_contains_key(self) -> None:
    """What 'canContainsKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canContainsKey() const
    self.assertAnswer(one.canContainsKey(), False)
    self.assertAnswer(other.canContainsKey(), False)

  def test_can_get_mapped_at_key(self) -> None:
    """What 'canGetMappedAtKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canGetMappedAtKey() const
    self.assertAnswer(one.canGetMappedAtKey(), False)
    self.assertAnswer(other.canGetMappedAtKey(), False)

  def test_can_set_mapped_at_key(self) -> None:
    """What 'canSetMappedAtKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canSetMappedAtKey() const
    self.assertAnswer(one.canSetMappedAtKey(), False)
    self.assertAnswer(other.canSetMappedAtKey(), False)

  def test_can_get_key_at_iterator(self) -> None:
    """What 'canGetKeyAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canGetKeyAtIterator() const
    self.assertAnswer(one.canGetKeyAtIterator(), False)
    self.assertAnswer(other.canGetKeyAtIterator(), False)

  def test_can_get_key_at_const_iterator(self) -> None:
    """What 'canGetKeyAtConstIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canGetKeyAtConstIterator() const
    self.assertAnswer(one.canGetKeyAtConstIterator(), False)
    self.assertAnswer(other.canGetKeyAtConstIterator(), False)

  def test_can_get_mapped_at_iterator(self) -> None:
    """What 'canGetMappedAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canGetMappedAtIterator() const
    self.assertAnswer(one.canGetMappedAtIterator(), False)
    self.assertAnswer(other.canGetMappedAtIterator(), False)

  def test_can_get_mapped_at_const_iterator(self) -> None:
    """What 'canGetMappedAtConstIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canGetMappedAtConstIterator() const
    self.assertAnswer(one.canGetMappedAtConstIterator(), False)
    self.assertAnswer(other.canGetMappedAtConstIterator(), False)

  def test_can_set_mapped_at_iterator(self) -> None:
    """What 'canSetMappedAtIterator' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canSetMappedAtIterator() const
    self.assertAnswer(one.canSetMappedAtIterator(), False)
    self.assertAnswer(other.canSetMappedAtIterator(), False)

  def test_can_create_iterator_at_key(self) -> None:
    """What 'canCreateIteratorAtKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canCreateIteratorAtKey() const
    self.assertAnswer(one.canCreateIteratorAtKey(), False)
    self.assertAnswer(other.canCreateIteratorAtKey(), False)

  def test_can_create_const_iterator_at_key(self) -> None:
    """What 'canCreateConstIteratorAtKey' answers."""
    one, other = self.one, self.other
    #  bool QMetaAssociation::canCreateConstIteratorAtKey() const
    self.assertAnswer(one.canCreateConstIteratorAtKey(), False)
    self.assertAnswer(other.canCreateConstIteratorAtKey(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMetaAssociation &lhs, const QMetaAssociation
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMetaAssociation(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMetaAssociation &lhs, const QMetaAssociation
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMetaAssociation(), False)

  def test_made(self) -> None:
    """What a new QMetaAssociation answers."""
    one, other = self.one, self.other
    #  QMetaAssociation::QMetaAssociation()
    made = QMetaAssociation()
    #  QMetaAssociation::QMetaAssociation(const QMetaAssociation &other)
    made = QMetaAssociation(other)
    made = QMetaAssociation(one)
