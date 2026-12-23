"""
IndexUgly is the Ugly of a QModelIndex: it knows when the model of the index
is gone, or the row it stands for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from . import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Set


class IndexUgly(Ugly):
  """
  Stands for one C++ QModelIndex. It holds the bare address of its model,
  and one more that the model alone knows the meaning of, as that of the item
  in a QTreeWidget. Qt reads through both, for 'data' and 'parent' among
  others, whether or not anything is there still: a program that kept an
  index ended with its model, or with its row.

  C++ notes each index the program has for longer than a call, with what
  tells whether its model and its row are there; see the ritual file
  'cute_kept_indexes.cpp'. What reads through one that is gone raises
  'RuntimeError'. 'row', 'column', 'isValid' and '==' read the index alone
  and go on, and so do the indexes of a model that has nothing inside of
  them, as a QStringListModel: there an index is a row and a column, and says
  what is there now.

  What is known of an index that goes into a QVariant is remembered for when
  it comes out. Whose age nobody knows, as one QML hands back, is looked for
  in its model before Qt reads through it, and not sooner.

  Written by hand on 2026-12-23 (the ledger's P223 and P237).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _note(ritualName: str, address: int) -> None:
    """Runs one of the rituals that note an index, or a list of them. C++
    gives the address of a model it knows nothing of yet, once for each
    model: it is told of that first, and asked again."""
    model = Rituals.callFrom('QtCore', ritualName, address)
    while model is not None:
      IndexUgly._learnModel(model)
      model = Rituals.callFrom('QtCore', ritualName, address)

  @staticmethod
  def _learnModel(model: int) -> bool:
    """
    Tells C++ of a model that is there, by its address: whether the program
    makes its indexes itself, by an 'index' or a 'mapFromSource' of its own.
    Where it is one of items, the part of Qt they are of is joined to QtCore,
    once: the destructor of an item then tells the indexes it is inside of.

    Returns
    -------

    bool
      False where the model is gone, and another QObject is there since.
    """
    ugly = Ugly.__by_address__.get(model, None)
    isOwn = False
    if ugly is not None and not ugly.isGone():
      isOwn = any(ugly.hasTaken(key) for key in IndexUgly.__own_index_keys__)
    part = Rituals.callFrom(
        'QtCore', 'ritual_cute_index_learn', model, isOwn)
    if part < 0:
      return False
    if part:
      went = Rituals.callFrom('QtCore', 'ritual_cute_index_went_call')
      tell = Rituals.callFrom(
          IndexUgly.__item_parts__[part - 1], 'ritual_cute_join_indexes',
          went)
      Rituals.callFrom('QtCore', 'ritual_cute_index_join', part, tell)
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  __model_ritual__ = 'ritual_ZNK11QModelIndex5modelEv'
  #  The rituals that read through the index.
  __reading_rituals__ = frozenset((
      'ritual_ZNK11QModelIndex6parentEv',
      'ritual_ZNK11QModelIndex7siblingEii',
      'ritual_ZNK11QModelIndex15siblingAtColumnEi',
      'ritual_ZNK11QModelIndex12siblingAtRowEi',
      'ritual_ZNK11QModelIndex4dataEi',
      'ritual_ZNK11QModelIndex9multiDataE18QModelRoleDataSpan',
      'ritual_ZNK11QModelIndex5flagsEv',
  ))
  #  The parts of Qt with items that are inside of indexes, in the order of
  #  the numbers C++ has for them, from 1.
  __item_parts__ = ('QtGui', 'QtWidgets')
  #  The functions that make the indexes of a model, as C++ was told them.
  __own_index_keys__ = (
      b'_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex',
      b'_ZNK19QAbstractProxyModel13mapFromSourceERK11QModelIndex',
  )
  #  What 'ritual_cute_index_state' says.
  __model_gone__ = 1
  __row_gone__ = 2
  __model_unknown__ = 3

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDeleteRitual(self, ritualName: str) -> None:
    """Tells that Python owns the C++ QModelIndex, as 'Ugly.setDeleteRitual'
    does: one it has for as long as the program holds it."""
    Ugly.setDeleteRitual(self, ritualName)
    self._note('ritual_cute_index_keep', self.__cpp_address__)

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the C++ QModelIndex, as 'Ugly.call'.

    Raises
    ------

    RuntimeError
      The ritual reads through the index, and what it stands for is gone; see
      'needRow'.
    """
    if ritualName in IndexUgly.__reading_rituals__:
      self.needRow()
    elif ritualName == IndexUgly.__model_ritual__:
      self.needModel()
    return Ugly.call(self, ritualName, *args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def trust(address: int) -> None:
    """Notes an index the program made by 'createIndex', by its address: what
    is inside of it is the program's own, and never looked at."""
    IndexUgly._note('ritual_cute_index_trust', address)

  @staticmethod
  def doubt(address: int) -> None:
    """Notes an index whose age nobody knows, by its address, before a cute
    object is made for it; see 'IndexUgly'."""
    Rituals.callFrom('QtCore', 'ritual_cute_index_doubt', address)

  @staticmethod
  def keepAll(address: int) -> None:
    """Notes every index of a list Qt has given just now, by the address of
    the list: one read out of it later is known by that."""
    IndexUgly._note('ritual_cute_indexes_keep', address)

  @staticmethod
  def giveTo(address: int, index: int) -> None:
    """Has the list at an address know what is known of the index at another,
    which has been put into it."""
    Rituals.callFrom('QtCore', 'ritual_cute_indexes_give', address, index)

  @staticmethod
  def modelsOf(address: int) -> Set[int]:
    """Gives the addresses of the models a list of indexes has, whether they
    are there or not."""
    count, room = 8, None
    while room is None or count > len(room):
      room = (ctypes.c_void_p * count)()
      count = Rituals.callFrom(
          'QtCore', 'ritual_cute_index_models', address,
          ctypes.addressof(room), count)
    return {*room[:count]}

  @staticmethod
  def needAll(address: int) -> None:
    """
    Looks whether Qt may read through every index of a list, by the address
    of the list.

    Raises
    ------

    RuntimeError
      The model of one is gone, or its row.
    """
    ritual = 'ritual_cute_indexes_state'
    state = Rituals.callFrom('QtCore', ritual, address)
    if state == IndexUgly.__model_unknown__:
      for model in IndexUgly.modelsOf(address):
        if Ugly.isGoneAt(model) or not IndexUgly._learnModel(model):
          IndexUgly.refuseGone(IndexUgly.__model_gone__)
      state = Rituals.callFrom('QtCore', ritual, address)
    IndexUgly.refuseGone(state)

  def _findState(self) -> int:
    """Says what is known of the index now: 0 where all of it is there, or
    '__model_gone__' or '__row_gone__'."""
    ritual, address = 'ritual_cute_index_state', self.__cpp_address__
    state = Rituals.callFrom('QtCore', ritual, address)
    while state == IndexUgly.__model_unknown__:
      model = Rituals.callFrom('QtCore', self.__model_ritual__, address)
      if Ugly.isGoneAt(model) or not self._learnModel(model):
        return IndexUgly.__model_gone__
      state = Rituals.callFrom('QtCore', ritual, address)
    return state

  def isModelGone(self) -> bool:
    """Says whether Qt has removed the model of the index."""
    return self._findState() == IndexUgly.__model_gone__

  def needModel(self) -> None:
    """
    Looks whether the model of the index is still there, for what reads
    nothing but that.

    Raises
    ------

    RuntimeError
      It is gone.
    """
    if self.isModelGone():
      self.refuseGone(IndexUgly.__model_gone__)

  def needRow(self) -> None:
    """
    Looks whether what the index stands for is still there, its model and its
    row, for what reads through it.

    Raises
    ------

    RuntimeError
      It is gone.
    """
    self.refuseGone(self._findState())

  @staticmethod
  def refuseGone(state: int) -> None:
    """
    Says that an index stands for nothing any more, by what '_findState'
    gave; does nothing where it stands for something.

    Raises
    ------

    RuntimeError
      Its model is gone, or its row.
    """
    if state == IndexUgly.__model_gone__:
      infoSpec = """The model of this QModelIndex is gone, and Qt would read
      through nothing. An index is for the moment: ask the model there is for
      another, and keep a QPersistentModelIndex where one is to be kept."""
      raise RuntimeError(' '.join(infoSpec.split()))
    if state == IndexUgly.__row_gone__:
      infoSpec = """The row this QModelIndex stood for is gone from its
      model, and Qt would read through nothing. An index is for the moment:
      ask the model for another, and keep a QPersistentModelIndex where one
      is to be kept."""
      raise RuntimeError(' '.join(infoSpec.split()))
