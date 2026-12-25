"""
TestQSequentialIterable asks each function of QSequentialIterable what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QSequentialIterable, QVariant

from tests.charon_test import CharonTest


class TestQSequentialIterable(CharonTest):
  """The functions of QSequentialIterable."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSequentialIterable()
    self.other = QSequentialIterable()

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QVariant QSequentialIterable::at(qsizetype idx) const
    self.assertAnswer(one.at(2), QVariant())
    self.assertAnswer(other.at(3), QVariant())

  def test_value_meta_type(self) -> None:
    """What 'valueMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QSequentialIterable::valueMetaType() const
    self.assertAnswer(one.valueMetaType(), QMetaType())
    self.assertAnswer(other.valueMetaType(), QMetaType())

  def test_can_random_access_iterate(self) -> None:
    """What 'canRandomAccessIterate' answers."""
    one, other = self.one, self.other
    #  bool QSequentialIterable::canRandomAccessIterate() const
    self.assertAnswer(one.canRandomAccessIterate(), False)
    self.assertAnswer(other.canRandomAccessIterate(), False)

  def test_made(self) -> None:
    """What a new QSequentialIterable answers."""
    #  QSequentialIterable::QSequentialIterable()
    made = QSequentialIterable()

  def test_set(self) -> None:
    """What 'set' answers."""
    one, other = self.one, self.other
    #  void QSequentialIterable::set(qsizetype idx, const QVariant &value)
    one.set(2, QVariant(5))
    other.set(3, QVariant('12'))

  def test_add_value(self) -> None:
    """What 'addValue' answers."""
    one, other = self.one, self.other
    #  void QSequentialIterable::addValue(const QVariant &value, Position
    #      position)
    one.addValue(QVariant(5), QSequentialIterable.Position.AtBegin)
    other.addValue(QVariant('12'), QSequentialIterable.Position.AtEnd)
    one.addValue(QVariant(5))

  def test_remove_value(self) -> None:
    """What 'removeValue' answers."""
    one, other = self.one, self.other
    #  void QSequentialIterable::removeValue(Position position)
    one.removeValue(QSequentialIterable.Position.AtBegin)
    other.removeValue(QSequentialIterable.Position.AtEnd)
    one.removeValue()

  def test_mutable_begin(self) -> None:
    """What 'mutableBegin' answers."""
    one, other = self.one, self.other
    #  iterator QSequentialIterable::mutableBegin()
    one.mutableBegin()
    other.mutableBegin()

  def test_mutable_end(self) -> None:
    """What 'mutableEnd' answers."""
    one, other = self.one, self.other
    #  iterator QSequentialIterable::mutableEnd()
    one.mutableEnd()
    other.mutableEnd()
