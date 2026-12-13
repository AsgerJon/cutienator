"""
QtMocHelpers::NoType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtmochelpers.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals


class NoType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMocHelpers::NoType: a plain Python object standing
  in front of one C++ QtMocHelpers::NoType.

  C++ hands a QtMocHelpers::NoType around as a copy, so every C++
  QtMocHelpers::NoType behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMocHelpers::NoType yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMocHelpers::NoType::~NoType()': the destructor: Python removes
    its C++ QtMocHelpers::NoType by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtMocHelpers::NoType is created by 'QtMocHelpers::NoType(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMocHelpers::NoType back gives a copy the ritual
    made for Python, in a new cute QtMocHelpers::NoType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMocHelpers::NoType'

  #  Qt's '~QtMocHelpers::NoType()'. Naming it makes this a value class:
  #  Python owns every C++ QtMocHelpers::NoType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QtMocHelpers6NoTypeD1Ev'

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

  def __copy__(self) -> NoType:
    """
    Gives a new QtMocHelpers::NoType made by Qt's copy constructor: a C++
    QtMocHelpers::NoType of its own, which Python owns, holding what this one
    holds.
    """
    return NoType(self)

  def __deepcopy__(self, memo: dict) -> NoType:
    """As '__copy__': C++ copies a QtMocHelpers::NoType whole."""
    return NoType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtMocHelpers::NoType::NoType()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtmochelpers-notype.html#NoType
    """
    #  QtMocHelpers::NoType::NoType()
    self._noteCreation(NoType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QtMocHelpers6NoTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: NoType) -> None:
    """
    Calls Qt's 'QtMocHelpers::NoType::NoType(const QtMocHelpers::NoType
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtmochelpers-notype.html#NoType

    Parameters
    ----------

    other : NoType
      Passed on as a value: Qt reads the C++ QtMocHelpers::NoType, which
      stays Python's own.
    """
    #  QtMocHelpers::NoType::NoType(const QtMocHelpers::NoType &other)
    self._noteCreation(NoType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QtMocHelpers6NoTypeC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
