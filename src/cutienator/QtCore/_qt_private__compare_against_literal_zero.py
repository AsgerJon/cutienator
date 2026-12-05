"""
QtPrivate::CompareAgainstLiteralZero binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcompare_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class CompareAgainstLiteralZero(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::CompareAgainstLiteralZero: a plain Python
  object standing in front of one C++ QtPrivate::CompareAgainstLiteralZero.

  C++ hands a QtPrivate::CompareAgainstLiteralZero around as a copy, so every
  C++ QtPrivate::CompareAgainstLiteralZero behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::CompareAgainstLiteralZero yet. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtPrivate::CompareAgainstLiteralZero::~CompareAgainstLiteralZero()': the
    destructor: Python removes its C++ QtPrivate::CompareAgainstLiteralZero
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet; 1 a template.

  What to expect
  --------------

  - The C++ QtPrivate::CompareAgainstLiteralZero is created at the first use,
    not by 'QtPrivate::CompareAgainstLiteralZero(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::CompareAgainstLiteralZero back gives a
    copy the ritual made for Python, in a new cute
    QtPrivate::CompareAgainstLiteralZero.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::CompareAgainstLiteralZero'

  #  Qt's '~QtPrivate::CompareAgainstLiteralZero()'. Naming it makes this a
  #  value class: Python owns every C++ QtPrivate::CompareAgainstLiteralZero
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate25CompareAgainstLiteralZeroD1Ev'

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

  def __copy__(self) -> CompareAgainstLiteralZero:
    """
    Gives a new QtPrivate::CompareAgainstLiteralZero made by Qt's copy
    constructor: a C++ QtPrivate::CompareAgainstLiteralZero of its own, which
    Python owns, holding what this one holds.
    """
    return CompareAgainstLiteralZero(self)

  def __deepcopy__(self, memo: dict) -> CompareAgainstLiteralZero:
    """As '__copy__': C++ copies a QtPrivate::CompareAgainstLiteralZero whole."""
    return CompareAgainstLiteralZero(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: CompareAgainstLiteralZero) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::CompareAgainstLiteralZero::CompareAgainstLiteralZero(const
    QtPrivate::CompareAgainstLiteralZero &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-compareagainstliteralzero.html

    Parameters
    ----------

    other : CompareAgainstLiteralZero
      Passed on as a value: Qt reads the C++
      QtPrivate::CompareAgainstLiteralZero, which stays Python's own.
    """
    #  QtPrivate::CompareAgainstLiteralZero::CompareAgainstLiteralZero(const
    #      QtPrivate::CompareAgainstLiteralZero &other)
    self._noteCreation(CompareAgainstLiteralZero, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate25CompareAgainstLiteralZeroC1ERKS0_',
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
