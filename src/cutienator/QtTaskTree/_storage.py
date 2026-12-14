"""
QtTaskTree::Storage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt's QtTaskTree::Storage is a class
#  template, a pattern for classes, which ClassGenerator does not read.
from __future__ import annotations

import ctypes
import itertools
from typing import TYPE_CHECKING

from worktoy.core.sentinels import ARGS, THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional


class Storage(QtTaskTree.StorageBase):
  """
  The storages of Qt's task trees. Qt's 'template <typename StorageStruct>
  class Storage' is a class template: C++ writes 'Storage<Data>' for the
  storage of a struct 'Data', and so does cutienator, 'Storage[Data]', for
  any class of Python.

    class Data:
      def __init__(self) -> None:
        self.found = []

    storage = Storage[Data]()
    recipe = Group([
        GroupItem(storage),
        QSyncTask(lambda: storage.activeStorage().found.append(1)),
    ])
    tree = QTaskTree(recipe)
    tree.onStorageDone(storage, lambda data: print(data.found))
    tree.start()

  A storage is no place where data lies: it names a place. Each time a
  tree starts running the group the storage is an item of, Qt has a new
  object of the class made, as 'Data()', and removes it as that group is
  done. The handlers of the tasks of that group read and write it through
  'activeStorage()', and a tree hands it to the functions given to its
  'onStorageSetup' and 'onStorageDone'. Two trees running one recipe at
  the same time have an object each.

  It is built on the cute 'QtTaskTree.StorageBase', as Qt's Storage is
  built on Qt's StorageBase, and has everything that class has. This file
  is written by hand.

  Terms
  -----

  - A specialization is one class of storage: 'Storage[Data]' is the
    class of the storages of 'Data'. C++ compiles one specialization for
    each struct; cutienator has one of C++ for all of Python,
    'Storage<CuteStorageStruct>', whose struct holds the object of Python
    (see 'qt_task_tree__storage.cpp'), and the specializations of Python
    differ in the class they have made.

  What exists
  -----------

  - 'Storage[Data]()', and 'Storage[Data](...)' with what each object is
    made with, as C++'s 'Storage<Data>(...)': 'Data(...)' is called anew
    for each run.
  - 'Storage[Data](other)': a second cute object for the same storage, as
    the copy C++ makes is.
  - 'activeStorage()', which C++ also writes '*storage' and 'storage->'.
  - 'GroupItem(storage)' makes the item that puts a storage into a group,
    and a function taking a GroupItem takes a storage in its place, as in
    C++. In a list of Python the item is written out:
    '[GroupItem(storage), task]'.
  - 'swap', '==' and '!=' of StorageBase: two cute objects are equal where
    they stand for the same storage.

  What to expect
  --------------

  - The C++ storage is made at the first use, not by 'Storage[Data]()'.
    Python owns it and removes it when the cute object goes; the recipes
    and trees that took it keep their own copy.
  - 'activeStorage()' outside the handlers of a running tree raises
    'RuntimeError': there is no object then.
  - What 'Data(...)' raises as Qt has it called is raised where Python
    next comes back from Qt, and that run has no object:
    'activeStorage()' raises 'RuntimeError' in it.
  - 'Storage' alone, with no class in brackets, is no storage:
    'Storage()' raises 'TypeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for: every specialization of Python
  #  stands for the one of C++, 'QtTaskTree::Storage<CuteStorageStruct>'.
  __qt_class__ = 'QtTaskTree::Storage'

  #  The ritual written by hand that removes a storage Python made. Naming
  #  it makes this a value class: Python owns every C++ storage behind a
  #  cute one.
  __delete_ritual__ = 'ritual_cute_storage_drop'

  #  In a specialization: the class of Python Qt has made anew for each
  #  run. None in 'Storage' itself.
  __struct_class__: Optional[type] = None

  #  On 'Storage' itself: the class of each specialization made so far,
  #  under the class of Python it has made.
  __storage_specializations__: Dict[type, type] = dict()

  #  The objects made for the runs that have not ended yet, each under
  #  its key, counted from 1: C++ holds the key alone, and reads 0 as no
  #  object.
  __storage_objects__: Dict[int, Any] = dict()
  __storage_keys__ = itertools.count(1)

  #  The function of C by which C++ lets go of an object as its run ends,
  #  made at the first use and kept here, as C++ holds only its address.
  __storage_drop__: Optional[Any] = None

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getStructClass(cls) -> type:
    """
    Gives the class of Python a class of storages has made for each run.

    Raises
    ------

    TypeError
      The class is 'Storage' itself, which is of no specialization.
    """
    kind = cls.__struct_class__
    if kind is None:
      infoSpec = """A storage is of one class of Python, as
      Storage[Data](). 'Storage' alone says nothing of what each run of a
      tree gets."""
      raise TypeError(' '.join(infoSpec.split()))
    return kind

  @staticmethod
  def _getStructDrop() -> int:
    """Gives the address of the function of C by which C++ lets go of the
    object of a run that has ended, making the function at the first
    use."""
    if Storage.__storage_drop__ is None:

      def drop(key: Optional[int]) -> None:
        """Lets go of the object kept under a key, for Qt."""
        Storage.__storage_objects__.pop(key, None)

      held = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop)
      type.__setattr__(Storage, '__storage_drop__', held)
    return ctypes.cast(Storage.__storage_drop__, ctypes.c_void_p).value

  @staticmethod
  def _objectOf(key: Optional[int]) -> Any:
    """
    Gives the object of Python C++ holds under a key: the one made for a
    run that has not ended.

    Raises
    ------

    RuntimeError
      There is no such object: no tree is running a group the storage is
      an item of, or the making of the object raised.
    """
    try:
      return Storage.__storage_objects__[key]
    except KeyError:
      infoSpec = """The storage has no object here: Qt makes one as a
      tree starts running the group the storage is an item of, and
      removes it as that group is done, and only the handlers of that
      group, and the functions given to 'onStorageSetup' and
      'onStorageDone', reach it."""
      raise RuntimeError(' '.join(infoSpec.split())) from None

  @overload()
  def activeStorage(self) -> Any:
    """
    Calls Qt's 'StorageStruct *QtTaskTree::Storage::activeStorage()
    const', which C++ also writes '*storage' and 'storage->'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-storage.html#activeStorage

    Returns
    -------

    Any
      The object of the class of the storage that the tree now running
      the handler has for it: the very object, to read and to change.

    Raises
    ------

    RuntimeError
      Called outside the handlers of a running tree whose group holds the
      storage: there is no object then.
    """
    #  StorageStruct *QtTaskTree::Storage<StorageStruct>::activeStorage()
    #      const
    return self._objectOf(self.uglySide.call('ritual_cute_storage_active'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def __class_getitem__(cls, structClass: type) -> type:
    """
    Gives the class of the storages of one class of Python:
    'Storage[Data]', as C++ writes 'Storage<Data>'.

    Parameters
    ----------

    structClass : type
      The class Qt has an object made of for each run: any class of
      Python.

    Raises
    ------

    TypeError
      The class subscripted is a specialization already.

    TypeException
      What stands in the brackets is no class.
    """
    if cls is not Storage:
      infoSpec = """'%s' is one specialization of a storage already."""
      raise TypeError(infoSpec % cls.__name__)
    if not isinstance(structClass, type):
      raise TypeException('structClass', structClass, type)
    kinds = Storage.__storage_specializations__
    if structClass not in kinds:
      space = dict(__struct_class__=structClass)
      name = 'Storage[%s]' % structClass.__name__
      kinds[structClass] = type(cls)(name, (cls,), space)
    return kinds[structClass]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: Storage) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Storage::Storage(const
    Storage &other)', which the compiler writes and which is called at the
    first use: a second cute object for the same storage.

    Parameters
    ----------

    other : Storage
      Passed on as a value: Qt reads the C++ storage, which stays Python's
      own.

    Raises
    ------

    TypeException
      The other storage is of another class of Python.
    """
    kind = self._getStructClass()
    if type(other)._getStructClass() is not kind:
      raise TypeException('other', other, type(self))
    #  QtTaskTree::Storage<StorageStruct>::Storage(const Storage &other)
    self._noteCreation(Storage, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_cute_storage_copy', self._valueOf(other),
    ))

  @overload(ARGS[object])
  def __init__(self, *args: Any, **kwargs: Any) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Storage::Storage()' and
    'template <typename FirstArg, typename ...Args> explicit
    QtTaskTree::Storage::Storage(const FirstArg &firstArg, const Args
    &...args)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-storage.html#Storage

    Parameters
    ----------

    *args : Any
      What each object of the class of the storage is made with, with
      the keywords: Qt has 'Data(*args, **kwargs)' called anew for each
      run. Python keeps them as long as a recipe or a tree holds the
      storage.

    Raises
    ------

    TypeError
      The class is 'Storage' itself, which is of no specialization.
    """
    make = self._makerOf(self._getStructClass(), args, kwargs)
    drop = self._getStructDrop()
    #  QtTaskTree::Storage<StorageStruct>::Storage(const FirstArg
    #      &firstArg, const Args &...args)
    self._noteCreation(Storage, lambda: (
        QtTaskTree.ExecutableItem._keepForQt(
            'ritual_cute_storage_make', make, None, (ctypes.c_void_p,),
            drop)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _makerOf(kind: type, args: tuple, kwargs: dict) -> Callable:
    """Gives the function Qt has called for each run: it makes an object
    of the class with what the storage was given, keeps it, and gives the
    key C++ holds it by."""

    def make() -> int:
      """Makes the object of one run and gives its key."""
      made = kind(*args, **kwargs)
      key = next(Storage.__storage_keys__)
      Storage.__storage_objects__[key] = made
      return key

    return make

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
