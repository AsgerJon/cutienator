"""
Qt::Disambiguated_t binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qnamespace.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals


class Disambiguated_t(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt::Disambiguated_t: a plain Python object standing
  in front of one C++ Qt::Disambiguated_t.

  C++ hands a Qt::Disambiguated_t around as a copy, so every C++
  Qt::Disambiguated_t behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt::Disambiguated_t yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt::Disambiguated_t::~Disambiguated_t()': the destructor: Python
    removes its C++ Qt::Disambiguated_t by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt::Disambiguated_t is created by 'Qt::Disambiguated_t(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt::Disambiguated_t back gives a copy the ritual made
    for Python, in a new cute Qt::Disambiguated_t.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt::Disambiguated_t'

  #  Qt's '~Qt::Disambiguated_t()'. Naming it makes this a value class:
  #  Python owns every C++ Qt::Disambiguated_t behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN2Qt15Disambiguated_tD1Ev'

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

  def __copy__(self) -> Disambiguated_t:
    """
    Gives a new Qt::Disambiguated_t made by Qt's copy constructor: a C++
    Qt::Disambiguated_t of its own, which Python owns, holding what this one
    holds.
    """
    return Disambiguated_t(self)

  def __deepcopy__(self, memo: dict) -> Disambiguated_t:
    """As '__copy__': C++ copies a Qt::Disambiguated_t whole."""
    return Disambiguated_t(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt::Disambiguated_t::Disambiguated_t()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-disambiguated_t.html#Disambiguated_t
    """
    #  Qt::Disambiguated_t::Disambiguated_t()
    self._noteCreation(Disambiguated_t, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN2Qt15Disambiguated_tC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Disambiguated_t) -> None:
    """
    Calls Qt's 'Qt::Disambiguated_t::Disambiguated_t(const
    Qt::Disambiguated_t &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qt-disambiguated_t.html#Disambiguated_t

    Parameters
    ----------

    other : Disambiguated_t
      Passed on as a value: Qt reads the C++ Qt::Disambiguated_t, which stays
      Python's own.
    """
    #  Qt::Disambiguated_t::Disambiguated_t(const Qt::Disambiguated_t &other)
    self._noteCreation(Disambiguated_t, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN2Qt15Disambiguated_tC1ERKS0_',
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
