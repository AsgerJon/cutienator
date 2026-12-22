"""
QMutexLocker locks a mutex for as long as it is there.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22 (the ledger's P194), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ._q_mutex import QMutex
from ._q_recursive_mutex import QRecursiveMutex

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Never, Union

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QMutexLocker(BaseObject, metaclass=MetaCute):
  """
  Locks a mutex on the line it is made on, and unlocks it at the end of the
  block, whatever ends that:

    with QMutexLocker(self.mutex):
      self.count += 1

  Qt's 'QMutexLocker<Mutex>' is a pattern for one class for each class of
  mutex, all of it in the header, of a few lines calling 'lock' and 'unlock'
  of the mutex. So no C++ object stands behind this one: it calls the two on
  the cute mutex, a QMutex or a QRecursiveMutex. Made without 'with', it
  unlocks as it goes, as in C++.

  Qt's own words: https://doc.qt.io/qt-6/qmutexlocker.html
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _letGo(held: Dict[str, Any]) -> None:
    """Unlocks the mutex a locker holds, where it does."""
    if held['locked']:
      held['locked'] = False
      held['mutex'].unlock()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  The mutex under 'mutex' and whether this one locked it under 'locked',
  #  shared with '__letting_go__', which outlives this object.
  __mutex_held__ = None
  #  Unlocks the mutex as this object goes, or at the end of the block.
  __letting_go__ = None
  #  Whether its 'with' block ended.
  __block_ended__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getHeld(self) -> Dict[str, Any]:
    """
    Gives the mutex and whether it is locked.

    Raises
    ------

    RuntimeError
      The 'with' block of this object ended.
    """
    if self.__block_ended__:
      raise RuntimeError(
          "This QMutexLocker is of no more use: its 'with' block ended, and "
          'the mutex was unlocked. Make a new one.')
    return self.__mutex_held__

  def mutex(self) -> Union[QMutex, QRecursiveMutex, None]:
    """Gives the mutex it was made with."""
    return self._getHeld()['mutex']

  def isLocked(self) -> bool:
    """Says whether this object holds the mutex locked."""
    return self._getHeld()['locked']

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __enter__(self) -> QMutexLocker:
    """Begins a 'with' block: gives this object. It locked as it was
    made."""
    self._getHeld()
    return self

  def __exit__(self, *_: Any) -> None:
    """Ends the 'with' block: unlocks the mutex, unless it is unlocked. An
    exception of the block goes on."""
    self._getHeld()
    self.__block_ended__ = True
    self.__letting_go__()

  def __copy__(self) -> Never:
    """Refuses a copy, as C++ does: two would unlock what one locked."""
    raise TypeError("C++ copies no QMutexLocker: each unlocks what it "
                    "locked. Make a new one.")

  def __deepcopy__(self, memo: dict) -> Never:
    """As '__copy__'."""
    self.__copy__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMutex)
  @overload(QRecursiveMutex)
  @overload(NoneType)
  def __init__(self, mutex: Union[QMutex, QRecursiveMutex, None]) -> None:
    """
    Locks the mutex, waiting for as long as another thread holds it.

    Parameters
    ----------

    mutex : Union[QMutex, QRecursiveMutex, None]
      What to lock; None for nothing, as in C++.
    """
    held = dict(mutex=mutex, locked=False)
    self.__mutex_held__ = held
    self.__letting_go__ = weakref.finalize(self, self._letGo, held)
    self.__letting_go__.atexit = False
    if mutex is not None:
      mutex.lock()
      held['locked'] = True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def unlock(self) -> None:
    """
    Unlocks the mutex before the end of the block; 'relock' locks it again.

    Raises
    ------

    RuntimeError
      This object does not hold it locked. Qt unlocks without a look, what
      another thread may hold.
    """
    if not self.isLocked():
      raise RuntimeError(
          "'unlock' of a QMutexLocker that does not hold its mutex locked.")
    self._letGo(self._getHeld())

  def relock(self) -> None:
    """
    Locks the mutex again after 'unlock'.

    Raises
    ------

    RuntimeError
      This object holds it locked already, and would wait for itself for
      ever; or it was made with None.
    """
    held = self._getHeld()
    if held['locked'] or held['mutex'] is None:
      raise RuntimeError(
          "'relock' of a QMutexLocker that %s." % (
              'holds its mutex locked already' if held['locked']
              else 'was made with None in the place of a mutex'))
    held['mutex'].lock()
    held['locked'] = True

  def swap(self, other: QMutexLocker) -> None:
    """Exchanges the mutexes of two lockers, each as it is."""
    mine, theirs = self._getHeld(), other._getHeld()
    before = dict(mine)
    mine.update(theirs)
    theirs.update(before)
