"""
TestLedgerP68Lists tests what changes a list, a set and a map of Qt: the
ledger's P68, P152 and P153.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import glob
import os
import random
import re
import unittest
from typing import TYPE_CHECKING

from cutienator.QtCore import QByteArray, QCoreApplication, QHash, QList
from cutienator.QtCore import QMap, QMetaAssociation, QMetaSequence
from cutienator.QtCore import QMetaType, QMultiMap, QPoint, QPointF, QRectF
from cutienator.QtCore import QRegularExpression, QSet, QStringList, Qt, QUrl
from cutienator.QtCore import QVariant, QVariantMap
from cutienator.QtGui import QAction, QShaderKey
from cutienator.QtWidgets import QApplication, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsItem, QGraphicsScene
from cutienator.QtWidgets import QGraphicsTextItem
from cutienator.cute import CuteContainer
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestLedgerP68Lists(unittest.TestCase):
  """Lists, sets and maps of Qt are changed as Qt changes them, each beside a
  list, a set or a dict of Python that is changed the same."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETUP  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application the actions and the items need."""
    cls.app = QCoreApplication.instance() or QApplication([])

  @staticmethod
  def _elements() -> List[Any]:
    """Gives each kind of list tried here with five different elements."""
    return [
        (QList[int], [1, -2, 3, 2 ** 31 - 1, 5]),
        (QList['quint8'], [0, 255, 7, 8, 9]),
        (QList[float], [0.5, 1.5, -2.5, 1e300, 3.0]),
        (QStringList, ['a', '', 'abc', chr(0x1f600), 'd']),
        (QList[QPoint], [QPoint(i, -i) for i in range(5)]),
        (QList[QUrl], [QUrl('x:%d' % i) for i in range(5)]),
        (QList[QByteArray], [QByteArray(b'x' * i) for i in range(5)]),
        (QList[QVariant], [QVariant(i) for i in range(5)]),
        (QList[QStringList], [QStringList(['y'] * i) for i in range(5)]),
        (QList[QAction], [QAction(str(i)) for i in range(5)]),
    ]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  LISTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_changes_beside_a_list_of_python(self) -> None:
    """Four hundred changes in a row, taken by chance, leave a list of each
    kind as they leave a list of Python."""
    chance = random.Random(68)
    for kind, some in self._elements():
      held, mine = kind(some[:2]), some[:2]
      for _ in range(400):
        one, size = chance.choice(some), len(mine)
        at = chance.randrange(size + 1)
        low, high = sorted((at, chance.randrange(size + 1)))
        what = chance.randrange(12 if size else 3)
        if what == 0:
          held.insert(at, one), mine.insert(at, one)
        elif what == 1:
          held.prepend(one), mine.insert(0, one)
        elif what == 2:
          held[low:high] = [one, some[0]]
          mine[low:high] = [one, some[0]]
        elif what == 3:
          del held[low:high], mine[low:high]
        elif what == 4:
          held[at % size] = mine[at % size] = one
        elif what == 5:
          self.assertEqual(held.takeAt(at % size), mine.pop(at % size))
        elif what == 6:
          held.remove(low, high - low)
          del mine[low:high]
        elif what == 7:
          held.move(at % size, low % size)
          mine.insert(low % size, mine.pop(at % size))
        elif what == 8:
          first, second = at % size, low % size
          held.swapItemsAt(first, second)
          mine[first], mine[second] = mine[second], mine[first]
        elif what == 9:
          del held[::2], mine[::2]
        elif what == 10:
          self.assertEqual(held.removeAll(one), mine.count(one))
          mine = [each for each in mine if not each == one]
        else:
          held += [one]
          mine += [one]
        self.assertEqual([*held], mine, (kind.__name__, what))

  def test_questions_beside_a_list_of_python(self) -> None:
    """Where an element stands, how often, and pieces."""
    for kind, (a, b, c, d, _) in self._elements():
      held, mine = kind([a, b, a, c]), [a, b, a, c]
      self.assertEqual((held.indexOf(a), held.indexOf(a, 1),
                        held.indexOf(a, -2), held.indexOf(d)), (0, 2, 2, -1))
      self.assertEqual((held.lastIndexOf(a), held.lastIndexOf(a, 1),
                        held.lastIndexOf(d)), (2, 0, -1))
      self.assertEqual((held.count(a), held.count(), held.length()),
                       (2, 4, 4))
      self.assertTrue(held.contains(c) and c in held and d not in held)
      self.assertTrue(held.startsWith(a) and held.endsWith(c))
      self.assertFalse(kind([]).startsWith(a) or kind([]).endsWith(a))
      for piece in (slice(1, 3), slice(None, None, -1), slice(-2, None),
                    slice(9, 12), slice(None, None, 2)):
        self.assertEqual([*held[piece]], mine[piece])
        self.assertIs(type(held[piece]), kind)
      self.assertEqual([*held.first(2)], mine[:2])
      self.assertEqual([*held.last(3)], mine[-3:])
      self.assertEqual([*held.sliced(1)], mine[1:])
      self.assertEqual([*held.chopped(1)], mine[:-1])
      self.assertEqual([*held.mid(-1, 2)], mine[:1])
      self.assertEqual([*(held + [d])], [*mine, d])
      self.assertEqual([*([d] + held)], [d, *mine])
      self.assertEqual([*copy.copy(held)], mine)

  def test_places_not_there(self) -> None:
    """Each of them raises IndexError, and the list stays as it was: C++
    reads or writes past its end."""
    held = QList[int]([1, 2, 3])
    for call in (
        lambda: held.insert(4, 0), lambda: held.insert(-1, 0),
        lambda: held.replace(3, 0), lambda: held.remove(2, 2),
        lambda: held.remove(0, -1), lambda: held.removeAt(3),
        lambda: held.takeAt(-1), lambda: held.move(0, 3),
        lambda: held.swapItemsAt(3, 0), lambda: held.first(4),
        lambda: held.last(4), lambda: held.sliced(4),
        lambda: held.sliced(2, 2), lambda: held.chopped(4),
        lambda: held.__setitem__(3, 0), lambda: held.__delitem__(-4),
        lambda: QList[int]().removeFirst(), lambda: QList[int]().takeLast(),
        lambda: QList[int]().first(), lambda: QList[int]().last()):
      with self.assertRaises(IndexError):
        call()
    self.assertEqual([*held], [1, 2, 3])
    self.assertEqual((held.value(1), held.value(9), held.value(9, 7)),
                     (2, 0, 7))
    self.assertIsNone(QList[QAction]().value(0))

  def test_an_element_it_does_not_hold(self) -> None:
    """It raises TypeError, or OverflowError for a number too large, before
    the list is changed, also where others of its kind fit."""
    held = QStringList(['a'])
    for call in (
        lambda: held.insert(0, 5), lambda: held.append(['b', 5]),
        lambda: held.__setitem__(slice(0, 1), ['b', 5]),
        lambda: held.replace(0, None), lambda: held.contains(5),
        lambda: held.removeAll(5), lambda: held.resize(3, 5)):
      with self.assertRaises(TypeError):
        call()
    self.assertEqual([*held], ['a'])
    self.assertNotIn(5, held)
    small = QList['quint8']([1])
    with self.assertRaises(OverflowError):
      small.insert(0, 256)
    with self.assertRaises(ValueError):
      small[::2] = [1, 2]
    self.assertEqual([*small], [1])

  def test_what_a_list_is_made_of(self) -> None:
    """Anything Python goes through, also another list, which is copied."""
    other = QList[int](range(3))
    held = QList[int](other)
    held.clear()
    self.assertEqual(([*other], [*held], held.isEmpty()),
                     ([0, 1, 2], [], True))
    self.assertEqual([*QList[int](i * i for i in other)], [0, 1, 4])
    self.assertEqual([*QStringList('abc')], ['abc'])
    for wrong in (5, None, object()):
      with self.assertRaises(TypeError):
        QList[int](wrong)

  def test_fill_and_resize(self) -> None:
    """A list made longer has elements made from nothing at its end."""
    held = QList[QPoint]([QPoint(1, 1)])
    held.resize(2)
    self.assertEqual([*held], [QPoint(1, 1), QPoint()])
    held.resize(3, QPoint(2, 2))
    self.assertEqual(held[-1], QPoint(2, 2))
    self.assertEqual([*held.fill(QPoint(3, 3), 2)], [QPoint(3, 3)] * 2)
    held.resize(0)
    self.assertFalse(held)
    with self.assertRaises(ValueError):
      held.resize(-1)

  def test_a_loop_that_takes_out(self) -> None:
    """It ends, as one over a list of Python does."""
    held = QList[int]([1, 2, 3, 4])
    seen = []
    for one in held:
      seen.append(one)
      held.removeFirst()
    self.assertEqual((seen, [*held]), ([1, 3], [3, 4]))
    self.assertEqual(held.removeIf(lambda one: one > 3), 1)

  def test_texts(self) -> None:
    """What a list of text has of its own."""
    held = QStringList(['b', 'A', 'ab', 'b'])
    self.assertEqual(held.join('-'), 'b-A-ab-b')
    no = Qt.CaseSensitivity.CaseInsensitive
    self.assertEqual([*held.filter('a')], ['ab'])
    self.assertEqual([*held.filter('a', no)], ['A', 'ab'])
    self.assertEqual([*held.filter(QRegularExpression('^.$'))],
                     ['b', 'A', 'b'])
    self.assertTrue(held.contains('a', no))
    self.assertFalse(held.contains('a'))
    pattern = QRegularExpression('b')
    self.assertEqual((held.indexOf(pattern), held.indexOf(pattern, 1),
                      held.lastIndexOf(pattern, 2), held.indexOf('ab')),
                     (0, 3, 0, 2))
    self.assertEqual(held.removeDuplicates(), 1)
    held.sort()
    self.assertEqual([*held], ['A', 'ab', 'b'])
    held.sort(no)
    self.assertEqual([*held.replaceInStrings('a', 'c')], ['A', 'cb', 'b'])
    self.assertEqual([*held.replaceInStrings(pattern, 'd')],
                     ['A', 'cd', 'd'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OBJECTS HELD BY THEIR ADDRESS  # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_objects(self) -> None:
    """What is only looked for stays Python's; what is put in stands there
    itself."""
    one, other = QAction('1'), QAction('2')
    held = QList[QAction]([one])
    self.assertFalse(held.contains(other))
    self.assertFalse(held.removeOne(other))
    self.assertFalse(other.uglySide.isKept())
    held.insert(0, other)
    self.assertIs(held[0], other)
    self.assertIs(held.takeFirst(), other)
    self.assertEqual((len(held), other.text()), (1, '2'))

  def test_an_object_built_on_two_classes(self) -> None:
    """A QGraphicsTextItem is a QObject first and a QGraphicsItem second: a
    list of items has the address of the second part. With the address of the
    first 'createItemGroup' ended the program (P153)."""
    scene = QGraphicsScene()
    text, rect = QGraphicsTextItem('abc'), QGraphicsRectItem(
        QRectF(0, 0, 5, 5))
    scene.addItem(text), scene.addItem(rect)
    held = QList[QGraphicsItem]([rect, text])
    at = held.uglySide.call(type(held).__list_rituals__['at'], 1)
    self.assertEqual(at, text._addressAs('QGraphicsItem'))
    self.assertNotEqual(at, text.uglySide.getAddress())
    self.assertEqual((held.indexOf(text), held[1] is text), (1, True))
    held.insert(0, text)
    self.assertIs(held.takeFirst(), text)
    group = scene.createItemGroup([rect, text])
    self.assertEqual(len(group.childItems()), 2)
    scene.destroyItemGroup(group)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_sets(self) -> None:
    """Four hundred changes of a set, beside a set of Python."""
    chance = random.Random(152)
    for kind, some in ((QSet[int], range(9)), (QSet[str], 'abcdefghi')):
      held, mine = kind(), set()
      for _ in range(400):
        one = chance.choice(some)
        other = {chance.choice(some) for _ in range(5)}
        what = chance.randrange(7)
        if what < 2:
          held.insert(one), mine.add(one)
        elif what == 2:
          self.assertIs(held.remove(one), one in mine)
          mine.discard(one)
        elif what == 3:
          held |= other
          mine |= other
        elif what == 4:
          held -= kind(other)
          mine -= other
        elif what == 5 and len(mine) > 5:
          held &= other
          mine &= other
        else:
          self.assertEqual(held.contains(one), one in mine)
        self.assertEqual(held, mine)
        self.assertEqual(held.intersects(other), bool(mine & other))
      self.assertEqual({*(held | other)}, mine | other)
      self.assertEqual({*(held & other)}, mine & other)
      self.assertEqual({*(held - other)}, mine - other)
      self.assertEqual({*(other - held)}, other - mine)
    with self.assertRaises(TypeError):
      QSet[int]({1}).contains('a')
    self.assertNotIn('a', QSet[int]({1}))
    self.assertIn(1.0, QSet[int]({1}))
    self.assertEqual({*QSet[int](range(3))}, {0, 1, 2})

  def test_a_set_is_asked_by_its_hash(self) -> None:
    """Looking for an element reads none of the others, and reading a set
    steps from each to the next: neither calls the ritual counting from the
    start."""
    held = QSet[int](range(2000))
    at = type(held).__set_rituals__['at']
    type(held).__set_rituals__['at'] = 'no ritual of this name'
    try:
      self.assertTrue(1999 in held and -1 not in held)
      self.assertEqual(sum(held), sum(range(2000)))
    finally:
      type(held).__set_rituals__['at'] = at

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MAPS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_maps(self) -> None:
    """Four hundred changes of a map, beside a dict of Python."""
    chance = random.Random(68)
    for kind, values in (
        (QMap[int, int], range(5)), (QHash[int, str], 'abcde'),
        (QMap[int, QVariant], [QVariant(i) for i in range(5)])):
      held, mine = kind(), dict()
      for _ in range(400):
        key, value = chance.randrange(9), chance.choice(values)
        what = chance.randrange(6)
        if what < 2:
          held[key] = mine[key] = value
        elif what == 2:
          self.assertEqual(held.remove(key), key in mine)
          mine.pop(key, None)
        elif what == 3 and key in mine:
          self.assertEqual(held.take(key), mine.pop(key))
        elif what == 4 and key in mine:
          del held[key], mine[key]
        else:
          held.insert({key: value})
          mine.update({key: value})
        self.assertEqual(held, mine)
        self.assertEqual({*held.keys(value)}, {
            k for k, v in mine.items() if v == value})
    held = QVariantMap({'a': QVariant(1)})
    with self.assertRaises(KeyError):
      del held['b']
    self.assertEqual(held.value('b', 7), 7)
    self.assertEqual((held.key(QVariant(1)), held.key(QVariant(2)),
                      held.key(QVariant(2), 'z')), ('a', '', 'z'))
    self.assertEqual(QVariantMap(held), held)
    held.clear()
    self.assertTrue(held.isEmpty())
    order = QMap[str, str]({'z': 'c', 'k': 'a'})
    self.assertEqual((order.firstKey(), order.lastKey(), order.first(),
                      order.last()), ('k', 'z', 'a', 'c'))
    with self.assertRaises(KeyError):
      QMap[str, str]().firstKey()

  def test_maps_with_more_at_a_key(self) -> None:
    """The value put in last comes first, also in a copy."""
    held = QMultiMap[int, str]([(1, 'a'), (1, 'b'), (2, 'c')])
    self.assertEqual((held.values(1), held[1], held.count(1)),
                     (['b', 'a'], 'b', 2))
    for other in (copy.copy(held), QMultiMap[int, str](held)):
      self.assertEqual(other, held)
      self.assertEqual(other.items(), held.items())
    held[1] = 'z'
    self.assertEqual(held.values(1), ['z', 'a'])
    self.assertEqual((held.take(1), held.values(1)), ('z', ['a']))
    held.insert(1, 'a'), held.insert(1, 'q')
    self.assertEqual((held.remove(1, 'a'), held.values(1)), (2, ['q']))
    self.assertTrue(held.contains(1, 'q') and not held.contains(1, 'a'))
    self.assertEqual(held.removeIf(lambda key, value: value == 'q'), 1)
    self.assertEqual(held.uniqueKeys(), [2])
    held += QMultiMap[int, str]({2: 'd'})
    self.assertEqual((held.remove(2), len(held)), (2, 0))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT QT'S META-TYPE SYSTEM KNOWS # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_sets_and_hand_made_lists(self) -> None:
    """A set is a sequence and an association for Qt, and a list a hand named
    in its own way is one as well: QMetaType gave nonsense for it (P154)."""
    self.assertEqual(QMetaType.fromType(QSet[int]).name(), 'QSet<int>')
    self.assertTrue(QMetaSequence.fromContainer(QSet[str]).canAddValue())
    meta = QMetaAssociation.fromContainer(QSet[str])
    self.assertTrue(meta.canRemoveKey())
    self.assertFalse(meta.canGetMappedAtKey())
    self.assertEqual(QMetaType.fromType(QList[QShaderKey]).name(),
                     'QList<QShaderKey>')

  def test_every_container_has_its_ritual(self) -> None:
    """Every list, set and map a class file completes has the rituals giving
    its QMetaType and what it is changed by, but one map: a QEventPoint is
    not made of nothing, and C++ has neither for it."""
    listed = set()
    for part in Rituals.getComponents():
      if os.path.isdir(Rituals.getPartFolder(part)):
        listed.update(Rituals.getSigils(part))
    root = re.compile(r"^ +make='(ritual_\w+)',$", re.M)
    missing, seen = [], 0
    folder = os.path.dirname(os.path.dirname(Rituals.getRitualFolder()))
    for path in glob.glob('%s/Qt*/**/_*.py' % folder, recursive=True):
      with open(path, encoding='utf-8') as file:
        for make in root.findall(file.read()):
          seen += 1
          if re.search('(Q(Multi)?(Map|Hash)_|_map_make|_hash_make|names)',
                       make) and 'ritual_list' not in make:
            role = 'meta_association'
          elif make.startswith('ritual_qset'):
            role = 'meta_association'
          else:
            role = 'meta_sequence'
          for each in (role, 'meta_type'):
            if CuteContainer.getMetaRitual(make, each) not in listed:
              missing.append((make, each))
    self.assertGreater(seen, 300)
    event = 'ritual_map_make_QMap_int_QEventPoint'
    self.assertEqual(missing, [
        (event, 'meta_association'), (event, 'meta_type')])


if __name__ == '__main__':
  unittest.main()
