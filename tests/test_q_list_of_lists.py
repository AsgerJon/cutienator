"""
TestQListOfLists tests the lists of lists of the cute QList, as
'QList[QList[QBarDataItem]]' for Qt's 'QList<QList<QBarDataItem>>', and
the specializations of a class whose name two parts of Qt have.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import types
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin, MetaCute
from cutienator.occult import Rituals, Ugly
#  QStringList is brought in before a test swaps the table of the
#  specializations out, which it collects itself into as it is made.
from cutienator.QtCore import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

#  Addresses no real object has, one for each object that needs one.
_FAKE = 0x7eaf0000
#  The roles of the rituals of a list.
_ROLES = ('make', 'add', 'size', 'at', 'drop')


def _rituals(stem: str) -> Dict[str, str]:
  """The rituals of a made-up list, by their role: 'inner_make'..."""
  return {role: '%s_%s' % (stem, role) for role in _ROLES}


class TestQListOfLists(BaseTest):
  """
  Tests lists of lists through made-up classes: 'self.Item', a value
  class, and the specializations 'QList[Item]' and 'QList[QList[Item]]'
  completed as a class file completes them, with made-up rituals.

  What to know before adding a test
  ---------------------------------

  - Each test has a fresh record of the waiting fields of 'MetaCute', a
    metaclass of its own based on it, 'self.Meta', which makes its
    made-up classes and through which a late class is waited for
    (worktoy keeps one late name for one class of a metaclass and those
    based on it, for the whole program), and a fresh table of the
    specializations of 'QList'. The made-up classes lie in the made-up
    part 'QtFake', so their lists run their rituals from it.
  - No ritual is run. 'Rituals.callFrom' runs the rituals of the lists
    on a list of Python per made-up address, in 'self.lists'; an
    element of either list is the address of its C++ object, and 'at'
    gives the address of a copy, as the rituals do.
  - A part of Qt named 'QtFake' is found as the package
    'cutienator.QtFake', a module put in 'sys.modules'. Bringing in
    'Later' completes 'QList[Later]' and 'QList[QList[Later]]', as the
    end of its class file would; 'Shared' says its part, as a class
    whose name another part has, and completes 'QList[Shared]'.
  """

  __count__ = 0

  def setUp(self) -> None:
    """A fresh record of the waiting fields and of the specializations, a
    metaclass of the test's own, a value class, its two lists, and the
    made-up part."""
    super().setUp()
    patcher = mock.patch.object(MetaCute, '__waiting_fields__', dict())
    patcher.start()
    self.addCleanup(patcher.stop)
    patcher = mock.patch.object(QList, '__list_specializations__', dict())
    patcher.start()
    self.addCleanup(patcher.stop)

    class Meta(MetaCute):
      """The metaclass of the classes of one test."""

    self.Meta = Meta

    class Item(CuteMixin, metaclass=Meta):
      __qt_class__ = 'Item'
      __delete_ritual__ = 'item_drop'

    #  A made-up class of Qt lies in the made-up part, as a cute class
    #  lies in the package of its part; worktoy keeps a body from binding
    #  '__module__'.
    type.__setattr__(Item, '__module__', 'cutienator.QtFake._item')
    self.Item = Item
    self.lists = dict()  # type: Dict[int, List[Any]]
    self.seen = []  # type: List[str]
    for patcher in (
        mock.patch.object(Rituals, 'callFrom', self._callFrom),
        mock.patch.object(Rituals, 'getComponents',
                          return_value=('QtFake',)),
        mock.patch.object(
            Ugly, '__by_address__', weakref.WeakValueDictionary()),
        mock.patch.dict(sys.modules, {
            'cutienator.QtFake': self._fakePart(),
        }),
    ):
      patcher.start()
      self.addCleanup(patcher.stop)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _address(cls) -> int:
    """A made-up address, another for each call."""
    cls.__count__ += 1
    return _FAKE + 64 * cls.__count__

  def _call(self, name: str, *args: Any) -> Any:
    """Runs a ritual of a made-up list on 'self.lists'; any other
    ritual gives None. 'at' of the outer list copies the inner list."""
    self.seen.append(name)
    stem, _, role = name.rpartition('_')
    if role not in _ROLES or stem == 'item':
      return None
    if role == 'make':
      address = self._address()
      self.lists[address] = []
      return address
    held = self.lists[args[0]]
    if role == 'add':
      held.append(args[1])
    elif role == 'size':
      return len(held)
    elif role == 'at' and stem.startswith('outer'):
      copy = self._address()
      self.lists[copy] = [*self.lists[held[args[1]]]]
      return copy
    elif role == 'at':
      return held[args[1]]
    return None

  def _callFrom(self, partName: str, name: str, *args: Any) -> Any:
    """Runs a ritual an object calls of its part, as '_call' does."""
    return self._call(name, *args)

  def _fakePart(self) -> types.ModuleType:
    """The made-up part 'QtFake': bringing in 'Later' completes its list
    and its list of lists, bringing in 'Shared' its list."""
    part = types.ModuleType('cutienator.QtFake')
    part.__class_files__ = dict(Later='_later', Shared='_shared')

    def bringIn(name: str) -> type:
      if name not in part.__class_files__:
        raise AttributeError(name)
      space = dict(__qt_class__=name)
      if name == 'Shared':
        space['__qt_part__'] = 'QtFake'
      brought = self.Meta(name, (CuteMixin,), space)
      type.__setattr__(brought, '__module__', 'cutienator.QtFake._brought')
      inner = QList.createSpecialization(
          brought, 'value', **_rituals('inner%s' % name))
      if name == 'Later':
        QList.createSpecialization(inner, 'list', **_rituals('outerLater'))
      setattr(part, name, brought)
      return brought

    part.__getattr__ = bringIn
    return part

  def _kinds(self) -> Any:
    """The specializations 'QList[Item]' and 'QList[QList[Item]]',
    completed, as the end of the file of 'Item' completes them."""
    inner = QList.createSpecialization(
        self.Item, 'value', **_rituals('inner'))
    outer = QList.createSpecialization(inner, 'list', **_rituals('outer'))
    return inner, outer

  def _made(self) -> Any:
    """An 'Item', its C++ object made at a made-up address."""
    cute = self.Item()
    address = self._address()
    cute._noteCreation(self.Item, lambda: address)
    return cute

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_list_of_lists_is_named_by_the_list_it_holds(self) -> None:
    """'QList[QList[Item]]' is the specialization completed for it, and
    is named as it is spelled."""
    inner, outer = self._kinds()
    self.assertIs(QList[self.Item], inner)
    self.assertIs(QList[QList[self.Item]], outer)
    self.assertEqual(outer.__name__, 'QList[QList[Item]]')
    self.assertEqual(outer.__qt_class__, 'QList<QList<Item>>')
    self.assertIs(outer.__element_class__, inner)

  def test_no_list_of_lists_qt_has_none_of(self) -> None:
    """A list of a list whose class completes no list of lists is
    refused."""
    inner = QList.createSpecialization(
        self.Item, 'value', **_rituals('inner'))
    with self.assertRaises(TypeError) as caught:
      QList[inner]
    self.assertIn("Qt has no list of 'QList<Item>'", str(caught.exception))

  def test_made_of_lists_of_python(self) -> None:
    """A list of lists is made of lists and tuples of Python, each made
    a list of the inner specialization, and reads back as lists."""
    inner, outer = self._kinds()
    one, two, three = self._made(), self._made(), self._made()
    made = outer([[one, two], (three,), []])
    self.assertEqual(len(made), 3)
    self.assertEqual([len(row) for row in made], [2, 1, 0])
    self.assertIsInstance(made[0], inner)
    self.assertEqual(
        self.lists[made[0].uglySide.getAddress()],
        [one.uglySide.getAddress(), two.uglySide.getAddress()])

  def test_made_of_lists_of_the_inner_specialization(self) -> None:
    """An element may be a list of the inner specialization; its C++
    list is what the outer one is handed."""
    inner, outer = self._kinds()
    row = inner([self._made()])
    made = outer([row])
    self.assertEqual(len(made), 1)
    address = made.uglySide.getAddress()
    self.assertEqual(self.lists[address], [row.uglySide.getAddress()])

  def test_append_a_list_of_python(self) -> None:
    """'append' takes a list of Python too, and refuses what is no
    list of the inner specialization."""
    inner, outer = self._kinds()
    made = outer()
    made.append([self._made()])
    made.append(inner())
    self.assertEqual([len(row) for row in made], [1, 0])
    with self.assertRaises(TypeError) as caught:
      made.append(self._made())
    self.assertIn("holds 'QList[Item]' and nothing else", str(
        caught.exception))

  def test_an_element_not_held_is_refused(self) -> None:
    """A list of Python holding what the inner list does not hold is
    refused on the line making the list of lists."""
    _, outer = self._kinds()
    with self.assertRaises(TypeError):
      outer([[1]])

  def test_a_signature_cast_takes_lists_of_python(self) -> None:
    """What worktoy asks a signature naming a list of lists takes a list
    of lists of Python."""
    inner, outer = self._kinds()
    made = outer.__cast_as__([[self._made()]])
    self.assertIsInstance(made, outer)
    self.assertIsInstance(made[0], inner)
    self.assertIs(outer.__cast_as__([[1]]), NotImplemented)

  def test_named_before_its_class_was_brought_in(self) -> None:
    """'QList[QList[WAIT[...]]]' named before the class is brought in is
    completed by bringing in the class, as the first use does."""
    outer = QList[QList[self.Meta.WAIT['Later']]]
    self.assertEqual(outer.__name__, 'QList[QList[Later]]')
    self.assertIsNone(outer.__element_class__)
    made = outer([[]])
    self.assertEqual(len(made), 1)
    later = sys.modules['cutienator.QtFake'].Later
    self.assertIs(QList[QList[later]], outer)
    self.assertIs(outer.__element_class__, QList[later])

  def test_a_class_whose_name_two_parts_have(self) -> None:
    """A list of a class saying its part is kept under the part and the
    name, as a 'WAIT' for it names it, and so completes the list such a
    'WAIT' named."""
    waiting = QList[self.Meta.WAIT['QtFake:Shared']]
    made = waiting([])
    self.assertEqual(len(made), 0)
    shared = sys.modules['cutienator.QtFake'].Shared
    self.assertIs(QList[shared], waiting)

  def test_where_a_list_of_lists_is_found(self) -> None:
    """A function Python took over is handed a list of lists found at
    'QList|QList|' and where the class the inner list holds is."""
    found = CuteMixin._findListSpecialization('QList|QList|QtFake:Later')
    later = sys.modules['cutienator.QtFake'].Later
    self.assertIs(found, QList[QList[later]])

  def test_rituals_run_from_the_part_of_what_is_held(self) -> None:
    """A list runs its rituals from the part of the class it holds, as
    does a list of lists; a list of text from QtCore."""
    inner, outer = self._kinds()
    self.assertEqual(inner._getPartName(), 'QtFake')
    self.assertEqual(outer._getPartName(), 'QtFake')
    #  The table is fresh: the lists of text are collected anew, as the
    #  file of QStringList collects and completes them.
    QList.collect(QStringList)
    texts = QList.createSpecialization(
        QStringList, 'list', **_rituals('texts'))
    self.assertEqual(QStringList._getPartName(), 'QtCore')
    self.assertEqual(texts._getPartName(), 'QtCore')
    self.assertEqual(QList[int]._getPartName(), 'QtCore')
