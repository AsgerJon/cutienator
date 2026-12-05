"""
SelfDeletable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qanimationjobutil_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means SelfDeletable to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class SelfDeletable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SelfDeletable: a plain Python object standing in
  front of one C++ SelfDeletable.

  C++ hands a SelfDeletable around as a copy, so every C++ SelfDeletable
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's SelfDeletable yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SelfDeletable::~SelfDeletable()': the destructor: Python removes
    its C++ SelfDeletable by it, and has no other use for it.

  What to expect
  --------------

  - The C++ SelfDeletable is created at the first use, not by
    'SelfDeletable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SelfDeletable back gives a copy the ritual made for
    Python, in a new cute SelfDeletable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SelfDeletable'

  #  Qt's '~SelfDeletable()'. Naming it makes this a value class: Python owns
  #  every C++ SelfDeletable behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13SelfDeletableD1Ev'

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

  def __copy__(self) -> SelfDeletable:
    """
    Gives a new SelfDeletable made by Qt's copy constructor: a C++
    SelfDeletable of its own, which Python owns, holding what this one holds.
    """
    return SelfDeletable(self)

  def __deepcopy__(self, memo: dict) -> SelfDeletable:
    """As '__copy__': C++ copies a SelfDeletable whole."""
    return SelfDeletable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'SelfDeletable::SelfDeletable()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/selfdeletable.html#SelfDeletable
    """
    #  SelfDeletable::SelfDeletable()
    self._noteCreation(SelfDeletable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13SelfDeletableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SelfDeletable) -> None:
    """
    Notes what was given, for Qt's 'SelfDeletable::SelfDeletable(const
    SelfDeletable &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/selfdeletable.html#SelfDeletable

    Parameters
    ----------

    other : SelfDeletable
      Passed on as a value: Qt reads the C++ SelfDeletable, which stays
      Python's own.
    """
    #  SelfDeletable::SelfDeletable(const SelfDeletable &other)
    self._noteCreation(SelfDeletable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13SelfDeletableC1ERKS_', self._valueOf(other),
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
