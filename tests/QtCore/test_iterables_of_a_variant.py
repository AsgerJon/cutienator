"""
TestIterablesOfAVariant goes over the list and the map a QVariant holds, and
past them: Qt looks at no place, and ends the program where one that only
reads is to change something. By hand: Charon makes both classes of nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from cutienator.QtCore import QAssociativeIterable, QList, QMetaSequence
from cutienator.QtCore import QSequentialIterable, QVariant

from worktoy.work_test import BaseTest

NOTHING = QVariant(1)


class TestIterablesOfAVariant(BaseTest):
  """The ledger's P386 and P392."""

  def test_list_that_is_read(self) -> None:
    """Every place there is, and none before or behind."""
    held = QVariant([5, 6])
    one = held.value(QSequentialIterable)
    self.assertEqual(one.size(), 2)
    self.assertEqual([one.at(place).value() for place in range(2)], [5, 6])
    self.assertEqual([each.value() for each in one.begin()], [5, 6])
    for place in (-1, 2, 99):
      with self.subTest(place=place), self.assertRaises(IndexError):
        one.at(place)
    for name, args in (('set', (0, NOTHING)), ('addValue', (NOTHING,)),
                       ('removeValue', ()), ('mutableBegin', ()),
                       ('mutableEnd', ())):
      with self.subTest(name=name), self.assertRaises(RuntimeError):
        getattr(one, name)(*args)
    self.assertEqual(held.value(), [5, 6])

  def test_map_that_is_read(self) -> None:
    """Its keys and values, and no way to change them."""
    one = QVariant({'a': 1, 'b': 2}).value(QAssociativeIterable)
    key = QVariant('b')
    self.assertEqual((one.size(), one.value(key).value()), (2, 2))
    self.assertTrue(one.containsKey(key))
    self.assertFalse(one.containsKey(QVariant('c')))
    for name, args in (('setValue', (key, NOTHING)), ('insertKey', (key,)),
                       ('removeKey', (key,)), ('mutableFind', (key,)),
                       ('mutableBegin', ()), ('mutableEnd', ())):
      with self.subTest(name=name), self.assertRaises(RuntimeError):
        getattr(one, name)(*args)

  def test_what_it_came_from_goes(self) -> None:
    """It goes on over what there was, whatever becomes of the QVariant."""
    held, box = QVariant([5, 6]), QVariant({'a': 1})
    one, other = (held.value(QSequentialIterable),
                  box.value(QAssociativeIterable))
    held.clear()
    box.swap(QVariant(3))
    self.assertEqual([one.at(0).value(), one.at(1).value()], [5, 6])
    self.assertEqual(other.value(QVariant('a')).value(), 1)

  def test_list_that_is_changed(self) -> None:
    """One the program makes over a list of Qt changes that."""
    box = QVariant.fromValue(QList[int]([5, 6]))
    one = QSequentialIterable(
        QMetaSequence.fromContainer(QList[int]), box.metaType(), box.data())
    one.set(1, QVariant(7))
    one.addValue(QVariant(8))
    self.assertEqual([*box.value()], [5, 7, 8])
    for _ in range(3):
      one.removeValue()
    self.assertEqual((one.size(), [*box.value()]), (0, []))
    with self.assertRaises(IndexError):
      one.removeValue()
    with self.assertRaises(IndexError):
      one.set(0, NOTHING)
