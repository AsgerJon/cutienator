"""
TestSequence asks each function of Sequence what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QVariant
from cutienator.QtCore.QtMetaContainerPrivate import Sequence

from tests.charon_test import CharonTest


class TestSequence(CharonTest):
  """The functions of Sequence."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Sequence()
    self.other = Sequence()

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QVariant QtMetaContainerPrivate::Sequence::at(qsizetype idx) const
    self.assertAnswer(one.at(2), QVariant())
    self.assertAnswer(other.at(3), QVariant())

  def test_value_meta_type(self) -> None:
    """What 'valueMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QtMetaContainerPrivate::Sequence::valueMetaType() const
    self.assertAnswer(one.valueMetaType(), QMetaType())
    self.assertAnswer(other.valueMetaType(), QMetaType())

  def test_set_at(self) -> None:
    """What 'setAt' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::setAt(qsizetype idx, const
    #      QVariant &value)
    one.setAt(2, QVariant(5))
    other.setAt(3, QVariant('12'))

  def test_made(self) -> None:
    """What a new Sequence answers."""
    one, other = self.one, self.other
    #  QtMetaContainerPrivate::Sequence::Sequence()
    made = Sequence()
    #  QtMetaContainerPrivate::Sequence::Sequence(const
    #      QtMetaContainerPrivate::Sequence &other)
    made = Sequence(other)
    made = Sequence(one)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::append(const QVariant &value)
    one.append(QVariant(5))
    other.append(QVariant('12'))

  def test_prepend(self) -> None:
    """What 'prepend' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::prepend(const QVariant &value)
    one.prepend(QVariant(5))
    other.prepend(QVariant('12'))

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::removeLast()
    one.removeLast()
    other.removeLast()

  def test_remove_first(self) -> None:
    """What 'removeFirst' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::removeFirst()
    one.removeFirst()
    other.removeFirst()

  def test_add_value(self) -> None:
    """What 'addValue' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::addValue(const QVariant &value,
    #      Position position)
    one.addValue(QVariant(5), Sequence.Position.AtBegin)
    other.addValue(QVariant('12'), Sequence.Position.AtEnd)
    one.addValue(QVariant(5))

  def test_remove_value(self) -> None:
    """What 'removeValue' answers."""
    one, other = self.one, self.other
    #  void QtMetaContainerPrivate::Sequence::removeValue(Position position)
    one.removeValue(Sequence.Position.AtBegin)
    other.removeValue(Sequence.Position.AtEnd)
    one.removeValue()

  def test_mutable_begin(self) -> None:
    """What 'mutableBegin' answers."""
    one, other = self.one, self.other
    #  Iterator QtMetaContainerPrivate::Sequence::mutableBegin()
    one.mutableBegin()
    other.mutableBegin()

  def test_mutable_end(self) -> None:
    """What 'mutableEnd' answers."""
    one, other = self.one, self.other
    #  Iterator QtMetaContainerPrivate::Sequence::mutableEnd()
    one.mutableEnd()
    other.mutableEnd()
