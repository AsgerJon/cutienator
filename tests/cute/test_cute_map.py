"""
TestCuteMap tests what Qt's maps, 'QMap', 'QHash', 'QMultiMap' and
'QMultiHash', do in the rarer cases: a side that is none, a map Qt has no
QMetaAssociation of, one of objects held by their address, maps compared
that C++ has no '==' of. The everyday use is in 'test_cute_cute_map'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QHash, QMap, QMultiHash
from cutienator.QtCore import QMultiMap, QObject, QVariant
from cutienator.cute import CuteMap
from cutienator.occult import Rituals

from .own_program import runProgram

Bytes = QByteArray

#  A map completed while the class of its values is not brought in yet.
WAITING = """
import sys
from cutienator.QtCore import QMap
from cutienator.cute import MetaCute
name, wait = 'cutienator.QtCore._q_collator', MetaCute.WAIT['QCollator']
kind = QMap.createSpecialization(
    str, wait, 'value', make='none', drop='none')
print(name in sys.modules, kind.__name__)
held = kind._getMadeSpecialization().__value_class__
print(name in sys.modules, held.__name__)
from cutienator.QtCore import QCollator
print(held is QCollator)
"""


class TestCuteMap(BaseTest):
  """Tests of 'CuteMap' and 'CuteMultiMap'."""

  #@ WHAT IS A SIDE

  def test_what_is_no_side(self) -> None:
    """A class of Python with a name is told by it; a number of Python Qt
    has none of, and what is no type, is no side at all."""

    class Task:
      """A class of the program."""

    for pair in ((str, complex), (complex, str), (str, 5), (str, None)):
      with self.subTest(pair=pair):
        with self.assertRaises(TypeError) as caught:
          _ = QMap[pair]
        self.assertIn('that cutienator knows', str(caught.exception))
    named = QMap[str, Task]
    self.assertIn(Task.__qualname__, named.__name__)
    with self.assertRaises(TypeError) as caught:
      named()
    self.assertIn('that cutienator knows', str(caught.exception))
    with self.assertRaises(TypeError) as caught:
      QMap.createSpecialization(str, complex, 'value')
    self.assertIn('cannot be made', str(caught.exception))
    with self.assertRaises(TypeError) as caught:
      QMap.createSpecialization(QObject, str, 'text')
    self.assertIn("'value' or 'address'", str(caught.exception))

  def test_class_of_two_parts(self) -> None:
    """Of a class whose name another part of Qt has too, the part is said."""
    if 'QtGraphs' not in Rituals.getInstalledParts():
      raise SkipTest('QtGraphs is not installed here')
    from cutienator.QtGraphs import QBarSet
    kind = QMap[str, QBarSet]
    self.assertEqual(kind.__name__, 'QMap[str, QtGraphs:QBarSet]')
    with self.assertRaises(TypeError):
      kind()

  def test_class_of_a_namespace(self) -> None:
    """The class of a side is looked for in the namespace that has the name
    of its part too; where Qt has no such map, that is said."""
    if 'Qt3DCore' not in Rituals.getInstalledParts():
      raise SkipTest('Qt3DCore is not installed here')
    from cutienator.Qt3DCore import QNodeId
    for kind in (QMap[QNodeId, str], QMap[str, QNodeId]):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(TypeError) as caught:
          kind()
        self.assertIn(kind.__name__, str(caught.exception))
    for name in ('Qt3DCore.QNoSuch', 'NoSuch.QNoSuch'):
      kind = QMap._createNamedSpecialization('str', name)
      with self.subTest(name=name):
        with self.assertRaises(TypeError) as caught:
          kind()
        self.assertIn(name, str(caught.exception))

  def test_class_waited_for(self) -> None:
    """A map completed while the class of its values is waited for, as a
    class file does it, brings that in as it is first used."""
    self.assertEqual(runProgram(WAITING).split('\n'), [
        'False QMap[str, QCollator]', 'True QCollator', 'True', ''])

  def test_part_of_a_map(self) -> None:
    """The rituals of a map are those of the part of its values, or of its
    keys where the values are text or numbers; a root has QtCore's."""
    self.assertEqual(QMap._getPartName(), 'QtCore')
    self.assertEqual(QMap[int, QVariant]._getPartName(), 'QtCore')
    self.assertEqual(QHash[QObject, 'bool']._getPartName(), 'QtCore')
    with self.assertRaises(TypeError):
      CuteMap._getRoot()

  #@ A KEY ONCE

  def test_compared(self) -> None:
    """A map is itself, and a map of the same keys and values."""
    numbers = QMap[int, int]({1: 2, 3: 4})
    self.assertIs(numbers == numbers, True)
    self.assertIs(numbers == QMap[int, int]({3: 4, 1: 2}), True)
    self.assertIs(numbers == {1: 2, 3: 4}, True)
    self.assertIs(numbers == {1: 2, 3: 5}, False)
    self.assertIs(numbers == {1: 2}, False)
    self.assertIs(numbers == [(1, 2), (3, 4)], False)
    #  A key with no hash is in no dict.
    self.assertIs(
        QMap[QByteArray, QVariant]([(Bytes(b'a'), 1)]) == {'a': 1}, False)

  def test_values_by_a_function(self) -> None:
    """'removeIf', 'key' and 'count' of a map that has each key once."""
    numbers = QMap[int, int]({1: 10, 2: 20, 3: 30, 4: 20})
    self.assertEqual((numbers.count(), numbers.size()), (4, 4))
    self.assertEqual((numbers.count(2), numbers.count(7)), (1, 0))
    self.assertEqual((numbers.key(20), numbers.key(20, 9)), (2, 2))
    self.assertEqual((numbers.key(99, 9), numbers.key(99)), (9, 0))
    told = []

    def isMany(key: int, value: int) -> bool:
      """Notes what it is asked."""
      told.append((key, value))
      return value > 15

    self.assertEqual(numbers.removeIf(isMany), 3)
    self.assertEqual(told, [(1, 10), (2, 20), (3, 30), (4, 20)])
    self.assertEqual([*numbers.items()], [(1, 10)])

  def test_objects_by_their_address(self) -> None:
    """A map of objects gives the very object, and None for a key it does
    not have; a copy of the map holds the same objects."""
    one, two = QObject(), QObject()
    held = QHash[str, QObject]({'one': one, 'two': two})
    self.assertIs(held['one'], one)
    self.assertIs(held.take('two'), two)
    self.assertIsNone(held.take('two'))
    self.assertIsNone(held.value('two'))
    for made in (copy.copy(held), copy.deepcopy(held)):
      self.assertIsNot(made, held)
      self.assertEqual([*made.keys()], ['one'])
      self.assertIs(made['one'], one)
    keyed = QHash[QObject, 'bool']([(one, True)])
    self.assertIs(keyed[one], True)
    self.assertNotIn(two, keyed)
    self.assertIs(keyed.key(True), one)
    self.assertIsNone(keyed.key(False))

  def test_map_of_no_empty_value(self) -> None:
    """'QMap[int, QEventPoint]', which C++ has no QMetaAssociation of, is
    gone through by the place of each key."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QEventPoint
    state = QEventPoint.State.Pressed
    points = QMap[int, QEventPoint]({
        7: QEventPoint(7, state, QPointF(1.0, 2.0), QPointF(3.0, 4.0)),
        5: QEventPoint(5, state, QPointF(5.0, 6.0), QPointF(7.0, 8.0))})
    self.assertEqual([*points.keys()], [5, 7])
    self.assertEqual([each.id() for each in points.values()], [5, 7])
    self.assertEqual(points[7].scenePosition(), QPointF(1.0, 2.0))

  #@ A KEY MORE THAN ONCE

  def test_many_values_compared(self) -> None:
    """The values of a key stand in the same order in two equal
    QMultiMaps, and in any order in two equal QMultiHashes. Of these Qt
    looks whether each value on the right is on the left, and no more."""
    for root, inAnyOrder in ((QMultiMap, False), (QMultiHash, True)):
      kind = root[QByteArray, QByteArray]
      made = [kind([(Bytes(key), Bytes(value)) for key, value in pairs])
              for pairs in (
                  [(b'a', b'1'), (b'a', b'2'), (b'b', b'3')],
                  [(b'a', b'1'), (b'a', b'2'), (b'b', b'3')],
                  [(b'a', b'2'), (b'a', b'1'), (b'b', b'3')],
                  [(b'a', b'1'), (b'a', b'1'), (b'b', b'3')])]
      with self.subTest(root=root.__name__):
        self.assertIs(made[0] == made[1], True)
        self.assertIs(made[0] == made[2], inAnyOrder)
        self.assertIs(made[0] == made[3], inAnyOrder)
        self.assertIs(made[3] == made[0], False)

  def test_many_values_compared_with_another(self) -> None:
    """One that has a key once more is compared with a map of another sort
    by its pairs."""
    words = QMultiMap[int, str]([(1, 'a'), (2, 'b')])
    self.assertIs(words == {1: 'a', 2: 'b'}, True)
    self.assertIs(words == {2: 'b', 1: 'a'}, False)
    self.assertIs(words == {1: 'a', 2: 'c'}, False)
    pairs = [(Bytes(b'a'), Bytes(b'1')), (Bytes(b'b'), Bytes(b'2'))]
    many = QMultiHash[QByteArray, QByteArray](pairs)
    once = QMultiMap[QByteArray, QByteArray](pairs)
    self.assertIs(many == once, True)
    once.replace(Bytes(b'b'), Bytes(b'3'))
    self.assertIs(many == once, False)

  def test_many_values(self) -> None:
    """What a QMultiMap does with a key it has not, or has twice."""
    words = QMultiMap[int, str]([(1, 'a'), (1, 'b'), (2, 'c')])
    self.assertEqual(words.values(1), ['b', 'a'])
    self.assertEqual(words.values(9), [])
    self.assertEqual(words.uniqueKeys(), [1, 2])
    self.assertEqual(words.take(9), '')
    self.assertEqual(words.take(1), 'b')
    self.assertEqual(words.values(1), ['a'])
    words.replace(3, 'd')
    self.assertEqual(words.values(3), ['d'])
    words[3] = 'e'
    self.assertEqual(words.values(3), ['e'])
    self.assertEqual(words.remove(3, 'x'), 0)
    self.assertEqual(words.values(3), ['e'])
    self.assertEqual(words.remove(3, 'e'), 1)
    self.assertEqual(words.items(), [(1, 'a'), (2, 'c')])

  def test_taken_out_by_a_function(self) -> None:
    """'removeIf' of a QMultiMap asks for each value of a key."""
    words = QMultiMap[int, str](
        [(1, 'a'), (1, 'b'), (1, 'c'), (2, 'b'), (3, 'd')])
    self.assertEqual(
        words.removeIf(lambda key, value: value == 'b'), 2)
    self.assertEqual(words.values(1), ['c', 'a'])
    self.assertEqual(words.keys(), [1, 1, 3])

  def test_two_together(self) -> None:
    """'+' gives a new map with the values of both, '+=' puts them in, and
    what is no map is refused."""
    first = QMultiMap[int, str]([(1, 'a')])
    second = QMultiMap[int, str]([(1, 'b'), (2, 'c')])
    both = first + second
    self.assertIsNot(both, first)
    self.assertEqual(sorted(both.values(1)), ['a', 'b'])
    self.assertEqual(both.values(2), ['c'])
    self.assertEqual(first.items(), [(1, 'a')])
    first += second
    self.assertEqual(first, both)
    with self.assertRaises(TypeError):
      _ = first + 5
