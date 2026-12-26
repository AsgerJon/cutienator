"""
TestContainersByType changes lists and maps that are known by their type
alone, through their QMetaSequence and QMetaAssociation: what stands at an
end, at an iterator, at a key. By hand: Charon has no memory to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from array import array
from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QList, QMap, QMetaAssociation, QMetaSequence
from cutienator.QtCore import QVariant


class TestContainersByType(BaseTest):
  """QMetaContainer, QMetaSequence and QMetaAssociation."""

  def setUp(self) -> None:
    """A list of numbers and a map of numbers, each with its address."""
    self.numbers = QList[int]([10, 20, 30, 40])
    self.row = QMetaSequence.fromContainer(QList[int])
    self.at = self.numbers.uglySide.getAddress()
    self.pairs = QMap[int, int]({1: 15, 3: 35, 5: 55})
    self.map = QMetaAssociation.fromContainer(QMap[int, int])
    self.place = self.pairs.uglySide.getAddress()

  @staticmethod
  def one(kind: str, value: Any = 0) -> array:
    """Gives memory for one number."""
    return array(kind, [value])

  def values(self) -> List[int]:
    """Gives what the list holds."""
    return [*self.numbers]

  def test_at_both_ends(self) -> None:
    """Added and taken away."""
    row, at = self.row, self.at
    row.addValueAtBegin(at, self.one('i', 5))
    row.addValueAtEnd(at, self.one('i', 50))
    self.assertEqual(self.values(), [5, 10, 20, 30, 40, 50])
    row.removeValueAtBegin(at)
    self.assertEqual(self.values(), [10, 20, 30, 40, 50])
    #  Where the end is not said, a list takes it at the last one.
    row.addValue(at, self.one('i', 60))
    self.assertEqual(self.values(), [10, 20, 30, 40, 50, 60])
    row.removeValue(at)
    self.assertEqual(self.values(), [10, 20, 30, 40, 50])
    with self.assertRaises(ValueError):
      row.addValueAtEnd(at, b'ab')
    with self.assertRaises(ValueError):
      row.addValueAtEnd(None, self.one('i', 1))

  def test_iterators(self) -> None:
    """Moved, copied, compared and measured, those that may change the list
    and those that may not."""
    row, at = self.row, self.at
    for first, last, copy, move, apart, same, drop in (
        (row.begin, row.end, row.copyIterator, row.advanceIterator,
         row.diffIterator, row.compareIterator, row.destroyIterator),
        (row.constBegin, row.constEnd, row.copyConstIterator,
         row.advanceConstIterator, row.diffConstIterator,
         row.compareConstIterator, row.destroyConstIterator)):
      with self.subTest(first=first):
        begin, end, other = first(at), last(at), first(at)
        self.assertEqual(apart(end, begin), 4)
        self.assertTrue(same(begin, other))
        move(other, 3)
        self.assertEqual(apart(other, begin), 3)
        self.assertFalse(same(begin, other))
        move(other, -1)
        copy(begin, other)
        self.assertTrue(same(begin, other))
        self.assertEqual(apart(end, begin), 2)
        for each in (begin, end, other):
          drop(each)

  def test_at_an_iterator(self) -> None:
    """Read, written, put before it and taken out."""
    row, at, out = self.row, self.at, self.one('i')
    one = row.begin(at)
    row.advanceIterator(one, 2)
    row.valueAtIterator(one, out)
    self.assertEqual(out[0], 30)
    row.setValueAtIterator(one, self.one('i', 31))
    self.assertEqual(self.values(), [10, 20, 31, 40])
    row.destroyIterator(one)
    one = row.begin(at)
    row.advanceIterator(one, 1)
    row.insertValueAtIterator(at, one, self.one('i', 15))
    self.assertEqual(self.values(), [10, 15, 20, 31, 40])
    row.destroyIterator(one)
    one = row.begin(at)
    row.eraseValueAtIterator(at, one)
    self.assertEqual(self.values(), [15, 20, 31, 40])
    row.destroyIterator(one)
    first, last = row.begin(at), row.begin(at)
    row.advanceIterator(first, 1)
    row.advanceIterator(last, 3)
    row.eraseRangeAtIterator(at, first, last)
    self.assertEqual(self.values(), [15, 40])
    row.destroyIterator(first)
    row.destroyIterator(last)
    fixed = row.constBegin(at)
    row.advanceConstIterator(fixed, 1)
    row.valueAtConstIterator(fixed, out)
    self.assertEqual(out[0], 40)
    row.destroyConstIterator(fixed)

  def test_by_a_key(self) -> None:
    """What a map has at a key, and what is put there."""
    one, at, out = self.map, self.place, self.one('i')
    one.insertKey(at, self.one('i', 7))
    self.assertEqual(self.pairs[7], 0)
    one.setMappedAtKey(at, self.one('i', 7), self.one('i', 75))
    self.assertEqual(self.pairs[7], 75)
    one.mappedAtKey(at, self.one('i', 3), out)
    self.assertEqual(out[0], 35)
    one.mappedAtKey(at, self.one('i', 4), out)
    self.assertEqual(out[0], 0)
    self.assertFalse(one.containsKey(at, self.one('i', 4)))
    self.assertTrue(one.containsKey(at, self.one('i', 7)))

  def test_keys_at_iterators(self) -> None:
    """The key and what belongs to it, from the first and from a key on."""
    one, at = self.map, self.place
    key, held = self.one('i'), self.one('i')
    walk = one.begin(at)
    one.keyAtIterator(walk, key)
    one.mappedAtIterator(walk, held)
    self.assertEqual((key[0], held[0]), (1, 15))
    one.destroyIterator(walk)
    for find, step, readKey, readHeld, drop in (
        (one.createIteratorAtKey, one.advanceIterator, one.keyAtIterator,
         one.mappedAtIterator, one.destroyIterator),
        (one.createConstIteratorAtKey, one.advanceConstIterator,
         one.keyAtConstIterator, one.mappedAtConstIterator,
         one.destroyConstIterator)):
      with self.subTest(find=find):
        walk = find(at, self.one('i', 3))
        readKey(walk, key)
        readHeld(walk, held)
        self.assertEqual((key[0], held[0]), (3, 35))
        step(walk, 1)
        readKey(walk, key)
        readHeld(walk, held)
        self.assertEqual((key[0], held[0]), (5, 55))
        drop(walk)

  def test_in_a_variant(self) -> None:
    """A list in a QVariant, walked through as Qt does for any type."""
    held = QVariant.fromValue(self.numbers)
    walk = QVariant.value(held)
    self.assertEqual([*walk], [10, 20, 30, 40])
