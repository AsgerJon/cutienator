"""
IndexUgly is the Ugly of a QModelIndex: it knows when the model of the index
is gone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from . import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional


class IndexUgly(Ugly):
  """
  Stands for one C++ QModelIndex. It holds the bare address of its model, and
  Qt reads the model through it, for 'data' and 'parent' among others,
  whether or not the model is still there: a program that kept an index ended
  with its model.

  Each index the program has for longer than a call holds the Ugly of its
  model, which knows when Qt has removed it. What reads the model raises
  'RuntimeError' from then on; 'row', 'column', 'isValid' and '==' read the
  index alone and go on. Of a model no cute object ever stood for, as the one
  inside a QListWidget, nobody can say whether it is still there, and nothing
  is looked at: C++ would have to read it for that.

  Written by hand on 2026-12-23 (the ledger's P223).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  __model_ritual__ = 'ritual_ZNK11QModelIndex5modelEv'
  #  The rituals that read the model.
  __reading_rituals__ = frozenset((
      'ritual_ZNK11QModelIndex5modelEv',
      'ritual_ZNK11QModelIndex6parentEv',
      'ritual_ZNK11QModelIndex7siblingEii',
      'ritual_ZNK11QModelIndex15siblingAtColumnEi',
      'ritual_ZNK11QModelIndex12siblingAtRowEi',
      'ritual_ZNK11QModelIndex4dataEi',
      'ritual_ZNK11QModelIndex9multiDataE18QModelRoleDataSpan',
      'ritual_ZNK11QModelIndex5flagsEv',
  ))

  #  Private Variables
  #  The Ugly of the model, where one stands for it.
  __model_ugly__ = None  # type: Optional[Ugly]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDeleteRitual(self, ritualName: str) -> None:
    """Tells that Python owns the C++ QModelIndex, as 'Ugly.setDeleteRitual'
    does: one it has for as long as the program holds it."""
    Ugly.setDeleteRitual(self, ritualName)
    model = Rituals.callFrom(
        'QtCore', self.__model_ritual__, self.__cpp_address__)
    #  The address alone is looked up: the model may be gone already, for a
    #  copy of an index that was kept.
    ugly = None if model is None else Ugly.__by_address__.get(model, None)
    if ugly is not None and ugly.isWatched():
      self.__model_ugly__ = ugly

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the C++ QModelIndex, as 'Ugly.call'.

    Raises
    ------

    RuntimeError
      The ritual reads the model, and that is gone; see 'needModel'.
    """
    if ritualName in IndexUgly.__reading_rituals__:
      self.needModel()
    return Ugly.call(self, ritualName, *args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isModelGone(self) -> bool:
    """Says whether Qt has removed the model of the index, as far as anyone
    knows."""
    ugly = self.__model_ugly__
    return False if ugly is None else ugly.isGone()

  def needModel(self) -> None:
    """
    Looks whether the model of the index is still there, for what reads it.

    Raises
    ------

    RuntimeError
      It is gone.
    """
    ugly = self.__model_ugly__
    if ugly is None or not ugly.isGone():
      return
    infoSpec = """The model of this QModelIndex is gone, and Qt would read
    through nothing. An index is for the moment: ask the model there is for
    another, and keep a QPersistentModelIndex where one is to be kept."""
    raise RuntimeError(' '.join(infoSpec.split()))
