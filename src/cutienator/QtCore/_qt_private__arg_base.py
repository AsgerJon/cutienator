"""
QtPrivate::ArgBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class ArgBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::ArgBase: a plain Python object standing in
  front of one C++ QtPrivate::ArgBase.

  C++ hands a QtPrivate::ArgBase around as a copy, so every C++
  QtPrivate::ArgBase behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::ArgBase yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::ArgBase::~ArgBase()': the destructor: Python removes its
    C++ QtPrivate::ArgBase by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::ArgBase is created at the first use, not by
    'QtPrivate::ArgBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::ArgBase back gives a copy the ritual made
    for Python, in a new cute QtPrivate::ArgBase.
  """

  #  The enums Qt writes inside QtPrivate::ArgBase, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Tag(CuteNum):
    """
    The enum 'QtPrivate::ArgBase::Tag' of Qt, with the 3 names Qt gives in
    it.
    """

    L1 = Kee[int](0)
    Any = Kee[int](1)
    U16 = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::ArgBase'

  #  Qt's '~QtPrivate::ArgBase()'. Naming it makes this a value class: Python
  #  owns every C++ QtPrivate::ArgBase behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate7ArgBaseD1Ev'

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

  def __copy__(self) -> ArgBase:
    """
    Gives a new QtPrivate::ArgBase made by Qt's copy constructor: a C++
    QtPrivate::ArgBase of its own, which Python owns, holding what this one
    holds.
    """
    return ArgBase(self)

  def __deepcopy__(self, memo: dict) -> ArgBase:
    """As '__copy__': C++ copies a QtPrivate::ArgBase whole."""
    return ArgBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ArgBase::ArgBase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-argbase.html#ArgBase
    """
    #  QtPrivate::ArgBase::ArgBase()
    self._noteCreation(ArgBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate7ArgBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ArgBase) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::ArgBase::ArgBase(const
    QtPrivate::ArgBase &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-argbase.html#ArgBase

    Parameters
    ----------

    other : ArgBase
      Passed on as a value: Qt reads the C++ QtPrivate::ArgBase, which stays
      Python's own.
    """
    #  QtPrivate::ArgBase::ArgBase(const QtPrivate::ArgBase &other)
    self._noteCreation(ArgBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate7ArgBaseC1ERKS0_',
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
