"""
CppQBrush binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativeforeigntypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CppQBrush to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class CppQBrush(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CppQBrush: a plain Python object standing in front of
  one C++ CppQBrush.

  C++ hands a CppQBrush around as a copy, so every C++ CppQBrush behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CppQBrush yet. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void CppQBrush::qt_qmlMarker_foreign()': one of Qt's own inner
    workings.
  - Qt's 'void CppQBrush::qt_qmlMarker_extended()': one of Qt's own inner
    workings.
  - Qt's 'void CppQBrush::qt_qmlMarker_anonymous()': one of Qt's own inner
    workings.
  - Qt's 'CppQBrush::~CppQBrush()': the destructor: Python removes its C++
    CppQBrush by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ CppQBrush is created at the first use, not by 'CppQBrush(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CppQBrush back gives a copy the ritual made for
    Python, in a new cute CppQBrush.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CppQBrush'

  #  Qt's '~CppQBrush()'. Naming it makes this a value class: Python owns
  #  every C++ CppQBrush behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9CppQBrushD1Ev'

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

  def __copy__(self) -> CppQBrush:
    """
    Gives a new CppQBrush made by Qt's copy constructor: a C++ CppQBrush of
    its own, which Python owns, holding what this one holds.
    """
    return CppQBrush(self)

  def __deepcopy__(self, memo: dict) -> CppQBrush:
    """As '__copy__': C++ copies a CppQBrush whole."""
    return CppQBrush(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'CppQBrush::CppQBrush()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cppqbrush.html#CppQBrush
    """
    #  CppQBrush::CppQBrush()
    self._noteCreation(CppQBrush, lambda: Rituals.call(
        'ritual_ZN9CppQBrushC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CppQBrush) -> None:
    """
    Notes what was given, for Qt's 'CppQBrush::CppQBrush(const CppQBrush
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cppqbrush.html#CppQBrush

    Parameters
    ----------

    other : CppQBrush
      Passed on as a value: Qt reads the C++ CppQBrush, which stays Python's
      own.
    """
    #  CppQBrush::CppQBrush(const CppQBrush &other)
    self._noteCreation(CppQBrush, lambda: Rituals.call(
        'ritual_ZN9CppQBrushC1ERKS_', self._valueOf(other),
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
