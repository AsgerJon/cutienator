"""
TestLedgerP325Operators asks the operators C++ has for a class through a
number or a class template: those of QAtomicInt, QHashSeed and
QIncompatibleFlag, the sums of two texts, and whether two iterators of a
container that is known by its types alone stand at the same place.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import threading
import unittest

from cutienator.QtCore import QAssociativeIterable, QAtomicInt, QHashSeed
from cutienator.QtCore import QIncompatibleFlag, QLatin1String, QMap
from cutienator.QtCore import QMetaAssociation, QMetaSequence, QMetaType
from cutienator.QtCore import QSequentialIterable, QStringList, QVariant
from cutienator.QtCore import QtMetaContainerPrivate
from cutienator.occult import Rituals

from worktoy.work_test import BaseTest

ORDERS = ('Relaxed', 'Acquire', 'Release', 'Ordered')


class TestLedgerP325Operators(BaseTest):
  """The ledger's P325."""

  def setUp(self) -> None:
    """A map and a list, by their types."""
    self.map = QMap[int, int]({1: 10, 2: 20})
    self.list = QStringList(['a', 'b'])
    self.about = (QMetaAssociation.fromContainer(QMap[int, int]),
                  QMetaType.fromType(QMap[int, int]),
                  self.map.uglySide.getAddress())
    self.about_list = (QMetaSequence.fromContainer(QStringList),
                       QMetaType.fromType(QStringList),
                       self.list.uglySide.getAddress())

  def test_atomic_number(self) -> None:
    """Every function, in each of its orders."""
    one = QAtomicInt(5)
    self.assertEqual((one.loadRelaxed(), one.loadAcquire()), (5, 5))
    for order in ORDERS:
      with self.subTest(order=order):
        one.storeRelaxed(12)
        self.assertFalse(getattr(one, 'testAndSet' + order)(5, 6))
        self.assertTrue(getattr(one, 'testAndSet' + order)(12, 6))
        for name, value, after in (
            ('Store', 12, 12), ('Add', 3, 15), ('Sub', 1, 14),
            ('And', 6, 6), ('Or', 9, 15), ('Xor', 5, 10)):
          before = int(one)
          self.assertEqual(
              getattr(one, 'fetchAnd' + name + order)(value), before)
          self.assertEqual(int(one), after)
    one.storeRelease(1)
    self.assertTrue(one.ref())
    self.assertTrue(one.deref())
    self.assertFalse(one.deref())
    self.assertFalse(one)
    one += 7
    one -= 1
    one |= 8
    one &= 12
    one ^= 5
    self.assertEqual(one, 9)
    for name in ('ReferenceCounting', 'TestAndSet', 'FetchAndStore',
                 'FetchAndAdd'):
      self.assertTrue(getattr(QAtomicInt, 'is%sNative' % name)())
      self.assertIsInstance(
          getattr(QAtomicInt, 'is%sWaitFree' % name)(), bool)

  def test_counted_by_many(self) -> None:
    """Eight threads count together, and none of it is lost."""
    one = QAtomicInt()

    def count() -> None:
      """Two thousand times."""
      for _ in range(2000):
        one.ref()

    threads = [threading.Thread(target=count) for _ in range(8)]
    for each in threads:
      each.start()
    for each in threads:
      each.join(60)
    self.assertEqual(one, 16000)

  def test_compared_as_numbers(self) -> None:
    """What C++ turns into a number unasked."""
    for make in (QAtomicInt, QHashSeed, QIncompatibleFlag):
      with self.subTest(make=make.__name__):
        self.assertTrue(make(3) == make(3))
        self.assertTrue(make(3) == 3)
        self.assertTrue(3 == make(3))
        self.assertTrue(make(3) != make(4))
        self.assertFalse(make(3) == 4)
        self.assertFalse(make(3) != 3)
        self.assertFalse(make(3) == 'a')
        self.assertTrue(make(3) != 'a')

  def test_sum_of_texts(self) -> None:
    """Two views of a text make a text."""
    one = QLatin1String('ab')
    self.assertEqual(one + QLatin1String('cd'), 'abcd')
    self.assertEqual(one + 'cd', 'abcd')
    self.assertEqual('cd' + one, 'cdab')
    with self.assertRaises(TypeError):
      one + 5
    if 'QtCore5Compat' in Rituals.getInstalledParts():
      from cutienator.QtCore import QString
      from cutienator.QtCore5Compat import QStringRef
      ref = QStringRef(QString('hello'))
      self.assertEqual(ref + ref, 'hellohello')
      self.assertEqual(ref + '!', 'hello!')
      self.assertEqual('!' + ref, '!hello')

  def test_found_or_not(self) -> None:
    """'find' gives the end where there is no such key."""
    for make in (QAssociativeIterable, QtMetaContainerPrivate.Association):
      with self.subTest(make=make.__name__):
        one = make(*self.about)
        self.assertTrue(one.find(QVariant(5)) == one.end())
        self.assertFalse(one.find(QVariant(2)) == one.end())
        self.assertTrue(one.find(QVariant(2)) != one.end())
        self.assertTrue(one.constFind(QVariant(1)) == one.constBegin())
        self.assertTrue(one.mutableFind(QVariant(1)) == one.mutableBegin())
        self.assertTrue(one.mutableBegin() != one.mutableEnd())
        self.assertFalse(one.end() == 5)
        self.assertTrue(one.mutableEnd() != 5)

  def test_places_in_a_list(self) -> None:
    """The same of a list; two of different ones are never equal."""
    for make in (QSequentialIterable, QtMetaContainerPrivate.Sequence):
      with self.subTest(make=make.__name__):
        one, other = make(*self.about_list), make(*self.about_list)
        self.assertTrue(one.begin() == one.constBegin())
        self.assertTrue(one.begin() != one.end())
        self.assertTrue(one.mutableBegin() == one.mutableBegin())
        self.assertTrue(one.mutableBegin() != one.mutableEnd())
        self.assertFalse(one.begin() == other.begin())
        self.assertFalse(one.mutableEnd() == other.mutableEnd())
        self.assertFalse(one.begin() == 5)
        self.assertTrue(one.mutableBegin() != 5)


if __name__ == '__main__':
  unittest.main()
