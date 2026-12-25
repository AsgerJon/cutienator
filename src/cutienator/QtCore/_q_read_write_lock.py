"""
QReadWriteLock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qreadwritelock.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', '_dropLock', written by hand on 2026-12-25 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import functools
import warnings
from typing import TYPE_CHECKING, Callable

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from ..occult import Rituals
from . import QBasicReadWriteLock


class QReadWriteLock(QBasicReadWriteLock):
  """
  The cute side of Qt's QReadWriteLock: a plain Python object standing in
  front of one C++ QReadWriteLock.

  It is built on the cute 'QBasicReadWriteLock', as Qt's QReadWriteLock is
  built on Qt's QBasicReadWriteLock, and has everything that class has.

  Nothing of Qt takes a QReadWriteLock over once a program made it, so the
  C++ QReadWriteLock behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QReadWriteLock that has a ritual and that Python can
  call so far, 2 names in all: 'tryLockForRead', 'tryLockForWrite'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QReadWriteLock::~QReadWriteLock()': the destructor: Python removes
    its C++ QReadWriteLock by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QReadWriteLock is created at the first use, not by
    'QReadWriteLock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QReadWriteLock a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  """

  #  The enums Qt writes inside QReadWriteLock, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class RecursionMode(CuteNum):
    """
    The enum 'QReadWriteLock::RecursionMode' of Qt, with the 2 names Qt gives
    in it.
    """

    NonRecursive = Kee[int](0)
    Recursive = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QReadWriteLock'

  #  Qt's '~QReadWriteLock()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QReadWriteLock behind a cute one
  #  a program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN14QReadWriteLockD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(RecursionMode)
  def __init__(
      self,
      recursionMode: RecursionMode = RecursionMode.NonRecursive,
  ) -> None:
    """
    Calls Qt's 'QReadWriteLock::QReadWriteLock(RecursionMode
    recursionMode)'. One let go of while it is locked is left where it is;
    see '_dropLock'.

    Qt's own words: https://doc.qt.io/qt-6/qreadwritelock.html#QReadWriteLock

    Parameters
    ----------

    recursionMode : RecursionMode
      Passed on as its number. May be left out, as in Qt: it is then
      RecursionMode.NonRecursive.
    """
    #  QReadWriteLock::QReadWriteLock(RecursionMode recursionMode)
    self._noteCreation(QReadWriteLock, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QReadWriteLockC1ENS_13RecursionModeE',
        recursionMode.value,
    ))
    ugly = self._getUglySide()
    ugly.__removal__['remove'] = functools.partial(
        QReadWriteLock._dropLock, ugly.__removal__['remove'],
        int(ugly.getAddress()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _dropLock(remove: Callable, address: int) -> None:
    """
    Removes the C++ lock as its cute object goes, unless it is locked: Qt's
    destructor ends the program then, where another had waited for the lock.
    It is left where it is, some bytes for good, and a ResourceWarning says
    so. Written by hand on 2026-12-25 (the ledger's P314).

    Parameters
    ----------

    remove : Callable
      What runs the destructor.

    address : int
      The address of the C++ lock.
    """
    name = 'ritual_ZN14QReadWriteLock15tryLockForWriteEi'
    if Rituals.callFrom('QtCore', name, address, 0):
      Rituals.callFrom(
          'QtCore', 'ritual_ZN19QBasicReadWriteLock6unlockEv', address)
      remove()
      return
    infoSpec = """A QReadWriteLock was let go of while it is locked: call
    'unlock' first."""
    warnings.warn(' '.join(infoSpec.split()), ResourceWarning, 2)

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

  @overload(int)
  def tryLockForRead(self, timeout: int) -> bool:
    """
    Calls Qt's 'bool QReadWriteLock::tryLockForRead(int timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qreadwritelock.html#tryLockForRead

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  bool QReadWriteLock::tryLockForRead(int timeout)
    return self.uglySide.call(
        'ritual_ZN14QReadWriteLock14tryLockForReadEi', timeout,
    )

  @overload(int)
  def tryLockForWrite(self, timeout: int) -> bool:
    """
    Calls Qt's 'bool QReadWriteLock::tryLockForWrite(int timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelock.html#tryLockForWrite

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  bool QReadWriteLock::tryLockForWrite(int timeout)
    return self.uglySide.call(
        'ritual_ZN14QReadWriteLock15tryLockForWriteEi', timeout,
    )
