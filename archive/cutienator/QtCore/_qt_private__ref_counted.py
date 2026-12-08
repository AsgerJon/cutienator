"""
QtPrivate::RefCounted binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class RefCounted(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::RefCounted: a plain Python object standing
  in front of one C++ QtPrivate::RefCounted.

  C++ hands a QtPrivate::RefCounted around as a copy, so every C++
  QtPrivate::RefCounted behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::RefCounted that has a ritual and that
  Python can call so far, 3 names in all: 'refCount', 'addRef', 'deref'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtPrivate::RefCounted that Python can read are attributes, 1 in all:
  'ref'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::RefCounted::~RefCounted()': the destructor: Python
    removes its C++ QtPrivate::RefCounted by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::RefCounted is created at the first use, not by
    'QtPrivate::RefCounted(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::RefCounted back gives a copy the ritual
    made for Python, in a new cute QtPrivate::RefCounted.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::RefCounted'

  #  Qt's '~QtPrivate::RefCounted()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::RefCounted behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate10RefCountedD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::RefCounted, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> int:
    """
    Reads Qt's data member 'int QtPrivate::RefCounted::ref'.
    """
    #  reads the data member int QtPrivate::RefCounted::ref
    return self.uglySide.call('ritual_get_9QtPrivate10RefCounted3ref')

  def refCount(self) -> int:
    """
    Calls Qt's 'int QtPrivate::RefCounted::refCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-refcounted.html#refCount
    """
    #  int QtPrivate::RefCounted::refCount() const
    return self.uglySide.call('ritual_ZNK9QtPrivate10RefCounted8refCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtPrivate::RefCounted::ref'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ref', value, int)
    #  writes the data member int QtPrivate::RefCounted::ref
    self.uglySide.call('ritual_set_9QtPrivate10RefCounted3ref', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RefCounted:
    """
    Gives a new QtPrivate::RefCounted made by Qt's copy constructor: a C++
    QtPrivate::RefCounted of its own, which Python owns, holding what this
    one holds.
    """
    return RefCounted(self)

  def __deepcopy__(self, memo: dict) -> RefCounted:
    """As '__copy__': C++ copies a QtPrivate::RefCounted whole."""
    return RefCounted(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::RefCounted::RefCounted()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-refcounted.html#RefCounted
    """
    #  QtPrivate::RefCounted::RefCounted()
    self._noteCreation(RefCounted, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate10RefCountedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RefCounted) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::RefCounted::RefCounted(const
    QtPrivate::RefCounted &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-refcounted.html#RefCounted

    Parameters
    ----------

    other : RefCounted
      Passed on as a value: Qt reads the C++ QtPrivate::RefCounted, which
      stays Python's own.
    """
    #  QtPrivate::RefCounted::RefCounted(const QtPrivate::RefCounted &other)
    self._noteCreation(RefCounted, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate10RefCountedC1ERKS0_',
        self._valueOf(other),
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

  def addRef(self) -> None:
    """
    Calls Qt's 'void QtPrivate::RefCounted::addRef()'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-refcounted.html#addRef
    """
    #  void QtPrivate::RefCounted::addRef()
    self.uglySide.call('ritual_ZN9QtPrivate10RefCounted6addRefEv')

  def deref(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::RefCounted::deref()'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-refcounted.html#deref
    """
    #  bool QtPrivate::RefCounted::deref()
    return self.uglySide.call('ritual_ZN9QtPrivate10RefCounted5derefEv')
