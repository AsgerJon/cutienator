"""
TestAssociation asks each function of Association what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtCore.QtMetaContainerPrivate import Association

from tests.charon_test import CharonTest


class TestAssociation(CharonTest):
  """The functions of Association."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Association()
    self.other = Association()

  def test_contains_key(self) -> None:
    """What 'containsKey' answers."""
    one, other = self.one, self.other
    #  bool QtMetaContainerPrivate::Association::containsKey(const QVariant
    #      &key) const
    self.assertAnswer(one.containsKey(QVariant(5)), False)
    self.assertAnswer(other.containsKey(QVariant('12')), False)
    self.assertAnswer(one.containsKey(QVariant(2.5)), False)
    self.assertAnswer(other.containsKey(QVariant(5)), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QtMetaContainerPrivate::Association::value(const QVariant
    #      &key) const
    self.assertAnswer(one.value(QVariant(5)), QVariant())
    self.assertAnswer(other.value(QVariant('12')), QVariant())

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Association::setValue(const QVariant
    #      &key, const QVariant &mapped)
    one.setValue(QVariant(5), QVariant('12'))
    other.setValue(QVariant('12'), QVariant(2.5))

  def test_made(self) -> None:
    """What a new Association answers."""
    one, other = self.one, self.other
    #  QtMetaContainerPrivate::Association::Association()
    made = Association()
    #  QtMetaContainerPrivate::Association::Association(const
    #      QtMetaContainerPrivate::Association &other)
    made = Association(other)
    made = Association(one)

  def test_insert_key(self) -> None:
    """What 'insertKey' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Association::insertKey(const QVariant
    #      &key)
    one.insertKey(QVariant(5))
    other.insertKey(QVariant('12'))

  def test_remove_key(self) -> None:
    """What 'removeKey' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Association::removeKey(const QVariant
    #      &key)
    one.removeKey(QVariant(5))
    other.removeKey(QVariant('12'))

  def test_mutable_begin(self) -> None:
    """What 'mutableBegin' answers."""
    one, other = self.one, self.other
    #  Iterator QtMetaContainerPrivate::Association::mutableBegin()
    one.mutableBegin()
    other.mutableBegin()

  def test_mutable_end(self) -> None:
    """What 'mutableEnd' answers."""
    one, other = self.one, self.other
    #  Iterator QtMetaContainerPrivate::Association::mutableEnd()
    one.mutableEnd()
    other.mutableEnd()

  def test_mutable_find(self) -> None:
    """What 'mutableFind' answers."""
    one, other = self.one, self.other
    #  Iterator QtMetaContainerPrivate::Association::mutableFind(const
    #      QVariant &key)
    one.mutableFind(QVariant(5))
    other.mutableFind(QVariant('12'))
