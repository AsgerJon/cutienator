"""
TestCuteQSet tests the cute QSet, the sets of Qt, on made-up rituals.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin, MetaCute
from cutienator.occult import Rituals, Ugly
from cutienator.QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

#  Addresses no real object has, one for each object that needs one.
_FAKE = 0x7eb00000


class TestCuteQSet(BaseTest):
  """
  Tests 'QSet' on made-up rituals: 'Rituals.callFrom' runs every ritual
  'ritual_qset_ROLE_TAG' on a list of Python per made-up address, in
  'self.sets', keeping one of equal elements as Qt does.
  'self.Item' is a made-up value class whose set kind 'self._items'
  completes, made by a metaclass of the test's own, 'self.Meta', through
  which a late class is waited for: worktoy keeps one late name for one
  class of a metaclass and those based on it, for the whole program. The
  table of kinds is fresh for each test.
  """

  __count__ = 0

  def setUp(self) -> None:
    """A fresh table of kinds, a metaclass of the test's own, a made-up
    value class, and the rituals of the sets on 'self.sets'."""
    super().setUp()
    patcher = mock.patch.object(MetaCute, '__waiting_fields__', dict())
    patcher.start()
    self.addCleanup(patcher.stop)

    class Meta(MetaCute):
      """The metaclass of the classes of one test."""

    self.Meta = Meta

    class Item(CuteMixin, metaclass=Meta):
      __qt_class__ = 'Item'
      __delete_ritual__ = 'item_drop'

    #  A made-up class of Qt lies in the made-up part 'QtFake', so its
    #  sets run their rituals from it; worktoy keeps a body from binding
    #  '__module__'.
    type.__setattr__(Item, '__module__', 'cutienator.QtFake._item')
    self.Item = Item
    self.sets = dict()  # type: Dict[int, List[Any]]
    self.walks = dict()  # type: Dict[int, Any]
    for patcher in (
        mock.patch.object(QSet, '__set_specializations__', None),
        mock.patch.object(
            Rituals, 'callFrom',
            lambda partName, name, *args: self._call(name, *args)),
        mock.patch.object(
            Ugly, '__by_address__', weakref.WeakValueDictionary()),
    ):
      patcher.start()
      self.addCleanup(patcher.stop)

  @classmethod
  def _address(cls) -> int:
    """A made-up address, another for each call."""
    cls.__count__ += 1
    return _FAKE + 64 * cls.__count__

  def _call(self, name: str, *args: Any) -> Any:
    """Runs a made-up ritual of a set on 'self.sets', and those of its
    QMetaAssociation by which a set is asked, read and has an element taken
    out; any other ritual gives None."""
    if name.endswith('constBeginEPKv'):
      address = self._address()
      self.walks[address] = iter(self.sets[args[1]])
      return address
    if name == 'ritual_cute_association_next':
      ctypes.c_void_p.from_address(args[3]).value = next(self.walks[args[1]])
      return None
    if name.endswith(('containsKeyEPKvS1_', 'removeKeyEPvPKv')):
      held = self.sets[args[1]]
      wanted = ctypes.c_void_p.from_address(args[2]).value
      if 'containsKey' in name:
        return wanted in held
      held[:] = [one for one in held if one != wanted]
    if not name.startswith('ritual_qset_'):
      return None
    role = name.split('_')[2]
    if role == 'meta':
      return _FAKE
    if role == 'make':
      address = self._address()
      self.sets[address] = []
      return address
    held = self.sets[args[0]]
    if role == 'add':
      if args[1] not in held:
        held.append(args[1])
    elif role == 'size':
      return len(held)
    elif role == 'at':
      return held[args[1]]
    return None

  def _items(self) -> type:
    """The kind of sets of 'Item', completed."""
    return QSet.createSpecialization(
        self.Item, 'address',
        **{role: 'ritual_qset_%s_Item' % role
           for role in ('make', 'add', 'size', 'at', 'drop')})

  def test_kinds_of_numbers_and_text(self) -> None:
    """Numbers by Python's class or Qt's name, text by 'str'; each kind
    made once."""
    self.assertIs(QSet[int], QSet['int'])
    self.assertIs(QSet[int], QSet['qint32'])
    self.assertIs(QSet['glyph_t'], QSet['quint32'])
    self.assertIs(QSet[float], QSet['qreal'])
    self.assertEqual(QSet[str].__name__, 'QSet[str]')
    self.assertEqual(
        QSet[str].__set_rituals__['at'], 'ritual_qset_at_QString')
    self.assertEqual(QSet['quint32'].__qt_class__, 'QSet<quint32>')

  def test_refusals(self) -> None:
    """What Qt has no set of, a kind subscripted, and 'QSet' alone."""
    with self.assertRaises(TypeError):
      QSet[dict]
    with self.assertRaises(TypeError):
      QSet['long']
    with self.assertRaises(TypeError):
      QSet[int][int]
    with self.assertRaises(TypeError):
      QSet()
    with self.assertRaises(TypeError):
      QSet[None]

  def test_made_and_read(self) -> None:
    """A set of numbers made of a set of Python, read by 'len', 'for'
    and 'in'; one of equal elements kept; 'insert'."""
    numbers = QSet[int]({1, 2, 3})
    self.assertEqual(len(numbers), 3)
    self.assertEqual(sorted(numbers), [1, 2, 3])
    self.assertIn(2, numbers)
    self.assertNotIn(4, numbers)
    numbers.insert(4)
    numbers.insert(4)
    self.assertEqual(len(numbers), 4)
    self.assertEqual(len(QSet[int]([1, 1, 2])), 2)
    self.assertEqual(len(QSet[str](('a', 'b'))), 2)
    self.assertEqual(len(QSet[str]()), 0)
    self.assertTrue(str(QSet[int]([5])).startswith('QSet[int]({5'))

  def test_element_refused(self) -> None:
    """An element of another class is refused on the line making the
    set, and by 'insert'; a float is no element of a set of int."""
    with self.assertRaises(TypeError):
      QSet[int](['a'])
    with self.assertRaises(TypeError):
      QSet[int]([1.5])
    numbers = QSet[int]()
    with self.assertRaises(TypeError):
      numbers.insert('a')
    self.assertEqual(len(QSet[float]([1, 2.5])), 2)

  def test_cast(self) -> None:
    """A set, frozenset, list or tuple of Python stands for a set of
    the kind where every element fits."""
    kind = QSet[int]
    for given in ({1}, frozenset({1}), [1], (1,)):
      self.assertIsInstance(kind.__cast_as__(given), kind)
    self.assertIs(kind.__cast_as__({'a'}), NotImplemented)
    self.assertIs(kind.__cast_as__(1), NotImplemented)
    self.assertIs(QSet.__cast_as__({1}), NotImplemented)

  def test_kind_of_a_class(self) -> None:
    """A kind completed by 'createSpecialization'; named first by the
    placeholder of a 'WAIT', then completed; another class of the same
    name refused."""
    late = QSet[self.Meta.WAIT['Early']]
    self.assertEqual(late.__name__, 'QSet[Early]')

    class Early(CuteMixin, metaclass=self.Meta):
      __qt_class__ = 'Early'

    roles = ('make', 'add', 'size', 'at', 'drop')
    early = QSet.createSpecialization(
        Early, 'value',
        **{role: 'ritual_qset_%s_Early' % role for role in roles})
    self.assertIs(early, late)
    self.assertIs(QSet[Early], late)
    kind = self._items()
    self.assertIs(QSet[self.Item], kind)
    self.assertEqual(kind.__set_rituals__['add'], 'ritual_qset_add_Item')

    class Item(CuteMixin, metaclass=MetaCute):
      __qt_class__ = 'Item'

    with self.assertRaises(TypeError):
      QSet[Item]

  def test_named_kind(self) -> None:
    """A kind Qt gives a name of its own is named so."""
    kind = QSet.createSpecialization(
        self.Item, 'address', name='ItemSet',
        **{role: 'ritual_qset_%s_Item' % role
           for role in ('make', 'add', 'size', 'at', 'drop')})
    self.assertEqual(kind.__name__, 'ItemSet')

  def test_kind_never_completed(self) -> None:
    """A kind named by a 'WAIT' whose class no part brings in is
    refused when a set of it is made."""
    with mock.patch.object(Rituals, 'getComponents', return_value=()):
      late = QSet[self.Meta.WAIT['Nowhere']]
      with self.assertRaises(TypeError):
        late()
