"""
QtCbor::Undefined binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qcborvalue_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtCbor::Undefined to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Undefined(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtCbor::Undefined: a plain Python object standing in
  front of one C++ QtCbor::Undefined.

  C++ hands a QtCbor::Undefined around as a copy, so every C++
  QtCbor::Undefined behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtCbor::Undefined yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtCbor::Undefined::~Undefined()': the destructor: Python removes
    its C++ QtCbor::Undefined by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtCbor::Undefined is created at the first use, not by
    'QtCbor::Undefined(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtCbor::Undefined back gives a copy the ritual made
    for Python, in a new cute QtCbor::Undefined.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtCbor::Undefined'

  #  Qt's '~QtCbor::Undefined()'. Naming it makes this a value class: Python
  #  owns every C++ QtCbor::Undefined behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN6QtCbor9UndefinedD1Ev'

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

  def __copy__(self) -> Undefined:
    """
    Gives a new QtCbor::Undefined made by Qt's copy constructor: a C++
    QtCbor::Undefined of its own, which Python owns, holding what this one
    holds.
    """
    return Undefined(self)

  def __deepcopy__(self, memo: dict) -> Undefined:
    """As '__copy__': C++ copies a QtCbor::Undefined whole."""
    return Undefined(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtCbor::Undefined::Undefined()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtcbor-undefined.html#Undefined
    """
    #  QtCbor::Undefined::Undefined()
    self._noteCreation(Undefined, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QtCbor9UndefinedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Undefined) -> None:
    """
    Notes what was given, for Qt's 'QtCbor::Undefined::Undefined(const
    QtCbor::Undefined &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtcbor-undefined.html#Undefined

    Parameters
    ----------

    other : Undefined
      Passed on as a value: Qt reads the C++ QtCbor::Undefined, which stays
      Python's own.
    """
    #  QtCbor::Undefined::Undefined(const QtCbor::Undefined &other)
    self._noteCreation(Undefined, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QtCbor9UndefinedC1ERKS0_', self._valueOf(other),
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
