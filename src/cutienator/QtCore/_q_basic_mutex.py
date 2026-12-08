"""
QBasicMutex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qmutex.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QBasicMutex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBasicMutex: a plain Python object standing in front
  of one C++ QBasicMutex.

  What exists
  -----------

  Every function of Qt's QBasicMutex that has a ritual and that Python can
  call so far, 4 names in all: 'lock', 'unlock', 'tryLock', 'try_lock'. It
  can be made from Python, in 1 way; see '__init__'.

  What has no ritual
  ------------------

  13 of the 18 functions Qt declares: 9 not a gap; 4 forbidden.

  What to expect
  --------------

  - The C++ QBasicMutex is created at the first use, not by
    'QBasicMutex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBasicMutex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBasicMutex'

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBasicMutex::QBasicMutex()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbasicmutex.html#QBasicMutex
    """
    #  QBasicMutex::QBasicMutex()
    self._noteCreation(QBasicMutex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QBasicMutexC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def lock(self) -> None:
    """
    Calls Qt's 'void QBasicMutex::lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicmutex.html#lock
    """
    #  void QBasicMutex::lock()
    self.uglySide.call('ritual_ZN11QBasicMutex4lockEv')

  def unlock(self) -> None:
    """
    Calls Qt's 'void QBasicMutex::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicmutex.html#unlock
    """
    #  void QBasicMutex::unlock()
    self.uglySide.call('ritual_ZN11QBasicMutex6unlockEv')

  def tryLock(self) -> bool:
    """
    Calls Qt's 'bool QBasicMutex::tryLock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicmutex.html#tryLock
    """
    #  bool QBasicMutex::tryLock()
    return self.uglySide.call('ritual_ZN11QBasicMutex7tryLockEv')

  def try_lock(self) -> bool:
    """
    Calls Qt's 'bool QBasicMutex::try_lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qbasicmutex.html#try_lock
    """
    #  bool QBasicMutex::try_lock()
    return self.uglySide.call('ritual_ZN11QBasicMutex8try_lockEv')
