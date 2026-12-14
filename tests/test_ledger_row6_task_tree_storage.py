"""
TestLedgerRow6TaskTreeStorage tests the cute 'QtTaskTree.Storage',
written by hand on 2026-12-14 (the ledger's row 6, Function Templates),
and the two function templates of QTaskTree that take one,
'onStorageSetup' and 'onStorageDone', with the item that puts a storage
into a group, 'GroupItem(storage)', and the group of a list of items,
'Group([...])'. The first tests check the Python side alone, and run
anywhere. The others run trees against the real target file of
QtTaskTree, and are skipped, saying so, where QtTaskTree is not
installed or its target file has not the rituals of
'qt_task_tree__storage.cpp' yet: Summon makes them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import json
import os
import re
import sys
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  The words of 'Rituals._runIn' saying a ritual is not built here: its
#  part is not installed, its target file was not built, was built before
#  its ritual file last changed, or holds it between Qt's own '#if' lines
#  that do not hold here.
_NOT_BUILT = (
  "which is not installed here", "was not built here",
  "is not offered by", "between Qt's own '#if' lines",
)

_RITUALS = (
  'ritual_cute_storage_make', 'ritual_cute_storage_copy',
  'ritual_cute_storage_drop', 'ritual_cute_storage_active',
  'ritual_cute_storage_item', 'ritual_cute_on_storage_setup',
  'ritual_cute_on_storage_done',
)


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class Data:
  """What the storages of the tests have made for each run."""

  made = 0

  def __init__(self, start: int = 0, name: str = 'data') -> None:
    """Counts each object made."""
    Data.made += 1
    self.value = start
    self.name = name
    self.notes = []  # type: List[Any]


class Failing:
  """A class whose objects cannot be made."""

  def __init__(self) -> None:
    """Raises."""
    raise ValueError('no object of this class')


class TestLedgerRow6TaskTreeStorage(BaseTest):
  """'QtTaskTree.Storage' and what takes one, by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have, naming the ritual. Any
    other NotImplementedError fails the test."""
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      found = re.search(r"'(ritual_\w+)'", said)
      if found is None or not any(words in said for words in _NOT_BUILT):
        raise
      self.skipTest('needs the ritual %s: %s' % (
        found.group(1), said[:160]))

  def _spin(self, done: Callable, seconds: float = 3.0) -> bool:
    """Runs Qt's events until 'done' says so or the time is up, and
    gives what 'done' says then."""
    end = time.time() + seconds
    while not done() and time.time() < end:
      self.app.processEvents()
    return done()

  def _settle(self) -> None:
    """Has Qt remove what it was told to remove later, as a task tree
    that is done, and Python what nothing holds any more."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
      self.app.processEvents()
    gc.collect()

  def _run(self, tree: Any) -> Any:
    """Starts a tree, runs Qt's events until it is done, and gives what
    it is done with."""
    results = []
    tree.done.connect(lambda result: results.append(result))
    tree.start()
    self.assertTrue(self._spin(lambda: bool(results)))
    return results[0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The Python side alone  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_rituals_have_their_sigils(self) -> None:
    """The sigil file lists the seven rituals the ritual file writes."""
    import cutienator.occult as occult
    folder = os.path.join(
        os.path.dirname(occult.__file__), 'rituals', 'QtTaskTreeRituals')
    with open(os.path.join(folder, 'qt_task_tree__storage.json')) as file:
      sigils = json.load(file)['sigils']
    with open(os.path.join(folder, 'qt_task_tree__storage.cpp')) as file:
      written = file.read()
    self.assertEqual({*sigils}, {*_RITUALS})
    for ritual in _RITUALS:
      self.assertIn(' *%s(' % ritual if ritual not in (
          'ritual_cute_storage_drop', 'ritual_cute_on_storage_setup',
          'ritual_cute_on_storage_done') else 'void %s(' % ritual, written)

  def test_a_specialization_is_one_class(self) -> None:
    """'Storage[Data]' is one class, built on Storage and StorageBase,
    and knows its class of Python."""
    from cutienator.QtTaskTree import Storage, StorageBase
    kind = Storage[Data]
    self.assertIs(kind, Storage[Data])
    self.assertIsNot(kind, Storage[Failing])
    self.assertTrue(issubclass(kind, Storage))
    self.assertTrue(issubclass(kind, StorageBase))
    self.assertIs(kind._getStructClass(), Data)
    self.assertEqual(kind.__name__, 'Storage[Data]')
    self.assertEqual(kind.__qt_class__, 'QtTaskTree::Storage')

  def test_what_is_refused_in_python(self) -> None:
    """No class in the brackets, a specialization subscripted again, and
    'Storage' with no class."""
    from cutienator.QtTaskTree import Storage
    with self.assertRaises(TypeException):
      Storage[3]
    with self.assertRaises(TypeError):
      Storage[Data][Data]
    with self.assertRaises(TypeError):
      Storage()
    with self.assertRaises(TypeError):
      Storage._getStructClass()

  def test_objects_are_kept_by_their_keys(self) -> None:
    """The function Qt has called makes an object with what the storage
    was given and gives its key; the function of C lets go of it."""
    from cutienator.QtTaskTree import Storage
    before = len(Storage.__storage_objects__)
    make = Storage._makerOf(Data, (7,), dict(name='kept'))
    first, second = make(), make()
    self.assertNotEqual(first, second)
    self.assertGreater(first, 0)
    self.assertEqual(Storage._objectOf(first).value, 7)
    self.assertEqual(Storage._objectOf(first).name, 'kept')
    self.assertIsNot(Storage._objectOf(first), Storage._objectOf(second))
    self.assertEqual(len(Storage.__storage_objects__), before + 2)
    shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
    drop = shape(Storage._getStructDrop())
    self.assertEqual(Storage._getStructDrop(), Storage._getStructDrop())
    drop(first)
    drop(second)
    drop(None)
    self.assertEqual(len(Storage.__storage_objects__), before)
    with self.assertRaises(RuntimeError):
      Storage._objectOf(first)
    with self.assertRaises(RuntimeError):
      Storage._objectOf(None)

  def test_a_group_item_is_made_of_a_storage_unasked(self) -> None:
    """GroupItem names the storage as what C++ makes one of, unasked."""
    from cutienator.QtTaskTree import GroupItem, Storage
    from cutienator.cute import CuteSpace
    self.assertEqual(GroupItem.__implicit_from__, ('QtTaskTree::Storage',))
    storage = Storage[Data]()
    self.assertTrue(CuteSpace._isImplicitSource(
        storage, GroupItem.__implicit_from__))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Against the target file of QtTaskTree   # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _recipe(self, storage: Any, seen: List[Any]) -> Any:
    """Gives a group holding the storage and two tasks: the first adds 1
    to the value of the storage's object, the second notes it."""
    from cutienator.QtTaskTree import Group, GroupItem, QSyncTask

    def add() -> None:
      """Adds 1 to the value of the object of this run."""
      storage.activeStorage().value += 1

    def note() -> None:
      """Notes the object of this run and its value."""
      active = storage.activeStorage()
      seen.append((active, active.value))

    return self._orSkip(lambda: Group([
        GroupItem(storage), QSyncTask(add), QSyncTask(note)]))

  def test_a_tree_has_an_object_of_its_own(self) -> None:
    """Each run of a tree makes a new object of the class, which the
    tasks of the group read and change, and lets go of it as it is
    done."""
    from cutienator.QtTaskTree import DoneWith, QTaskTree, Storage
    storage = self._orSkip(lambda: Storage[Data](5, name='run'))
    seen = []
    recipe = self._recipe(storage, seen)
    kept = len(Storage.__storage_objects__)
    made = Data.made
    self.assertIs(self._run(QTaskTree(recipe)), DoneWith.Success)
    self.assertEqual(Data.made, made + 1)
    self.assertEqual(len(seen), 1)
    first, value = seen[0]
    self.assertIsInstance(first, Data)
    self.assertEqual((value, first.name), (6, 'run'))
    self.assertEqual(len(Storage.__storage_objects__), kept)
    self.assertIs(self._run(QTaskTree(recipe)), DoneWith.Success)
    self.assertEqual(Data.made, made + 2)
    self.assertIsNot(seen[1][0], first)
    self.assertEqual(seen[1][1], 6)
    self.assertEqual(len(Storage.__storage_objects__), kept)

  def test_the_handlers_of_a_tree(self) -> None:
    """'onStorageSetup' is called with the new object before the tasks,
    'onStorageDone' with the same object after them."""
    from cutienator.QtTaskTree import DoneWith, QTaskTree, Storage
    storage = self._orSkip(lambda: Storage[Data]())
    seen = []
    recipe = self._recipe(storage, seen)
    tree = QTaskTree(recipe)
    order = []

    def setup(data: Any) -> None:
      """Puts 40 in before the tasks run."""
      order.append(('setup', data, data.value))
      data.value = 40

    def done(data: Any) -> None:
      """Notes what the tasks left."""
      order.append(('done', data, data.value))

    self.assertIsNone(self._orSkip(
        lambda: tree.onStorageSetup(storage, setup)))
    self.assertIsNone(tree.onStorageDone(storage, done))
    self.assertEqual(order, [])
    self.assertIs(self._run(tree), DoneWith.Success)
    self.assertEqual([one[0] for one in order], ['setup', 'done'])
    self.assertEqual(order[0][2], 0)
    self.assertEqual(order[1][2], 41)
    self.assertIs(order[0][1], order[1][1])
    self.assertIs(seen[0][0], order[0][1])
    self.assertEqual(seen[0][1], 41)

  def test_no_object_outside_a_run(self) -> None:
    """'activeStorage' raises RuntimeError where no tree runs the
    group of the storage."""
    from cutienator.QtTaskTree import Storage
    storage = self._orSkip(lambda: Storage[Data]())
    try:
      with self.assertRaises(RuntimeError):
        storage.activeStorage()
    except NotImplementedError as missing:
      self._orSkip(lambda: (_ for _ in ()).throw(missing))

  def test_a_copy_is_the_same_storage(self) -> None:
    """'Storage[Data](other)' stands for the same storage: equal to it,
    and the tasks reach the same object through either."""
    from cutienator.QtTaskTree import DoneWith, Group, GroupItem
    from cutienator.QtTaskTree import QSyncTask, QTaskTree, Storage
    storage = self._orSkip(lambda: Storage[Data]())
    copy = Storage[Data](storage)
    other = Storage[Data]()
    self.assertTrue(self._orSkip(lambda: storage == copy))
    self.assertTrue(storage != other)
    with self.assertRaises(TypeException):
      Storage[Failing](storage)
    seen = []
    recipe = Group([
        GroupItem(storage),
        QSyncTask(lambda: seen.append(storage.activeStorage())),
        QSyncTask(lambda: seen.append(copy.activeStorage())),
    ])
    self.assertIs(self._run(QTaskTree(recipe)), DoneWith.Success)
    self.assertEqual(len(seen), 2)
    self.assertIs(seen[0], seen[1])

  def test_an_object_that_cannot_be_made(self) -> None:
    """What the class raises as Qt has an object made is raised where
    Python comes back from Qt, and the run has no object."""
    from cutienator.QtTaskTree import Group, GroupItem, QSyncTask
    from cutienator.QtTaskTree import QTaskTree, Storage
    storage = self._orSkip(lambda: Storage[Failing]())
    reached = []
    recipe = self._orSkip(lambda: Group([
        GroupItem(storage), QSyncTask(lambda: reached.append(1))]))
    tree = QTaskTree(recipe)
    with self.assertRaises(ValueError):
      tree.start()
      self._spin(lambda: False, 0.3)
    self._settle()

  def test_python_lets_go_with_the_tree(self) -> None:
    """A tree keeps its storage handlers, and Python lets go of them
    when Qt has removed the tree."""
    import weakref
    from cutienator.QtTaskTree import DoneWith, QTaskTree, Storage
    storage = self._orSkip(lambda: Storage[Data]())
    seen = []
    recipe = self._recipe(storage, seen)
    tree = QTaskTree(recipe)

    class Handler:
      """A handler the test can watch going."""

      def __call__(self, data: Any) -> None:
        """Notes nothing."""

    handler = Handler()
    watched = weakref.ref(handler)
    self._orSkip(lambda: tree.onStorageDone(storage, handler))
    del handler
    gc.collect()
    self.assertIsNotNone(watched())
    self.assertIs(self._run(tree), DoneWith.Success)
    tree.deleteLater()
    del tree
    self._settle()
    self.assertIsNone(watched())
