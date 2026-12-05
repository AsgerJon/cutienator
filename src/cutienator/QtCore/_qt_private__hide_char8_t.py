"""
QtPrivate::hide_char8_t binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qutf8stringview.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class hide_char8_t(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::hide_char8_t: a plain Python object
  standing in front of one C++ QtPrivate::hide_char8_t.

  C++ hands a QtPrivate::hide_char8_t around as a copy, so every C++
  QtPrivate::hide_char8_t behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::hide_char8_t yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::hide_char8_t::~hide_char8_t()': the destructor: Python
    removes its C++ QtPrivate::hide_char8_t by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtPrivate::hide_char8_t is created at the first use, not by
    'QtPrivate::hide_char8_t(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::hide_char8_t back gives a copy the ritual
    made for Python, in a new cute QtPrivate::hide_char8_t.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::hide_char8_t'

  #  Qt's '~QtPrivate::hide_char8_t()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::hide_char8_t behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate12hide_char8_tD1Ev'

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

  def __copy__(self) -> hide_char8_t:
    """
    Gives a new QtPrivate::hide_char8_t made by Qt's copy constructor: a C++
    QtPrivate::hide_char8_t of its own, which Python owns, holding what this
    one holds.
    """
    return hide_char8_t(self)

  def __deepcopy__(self, memo: dict) -> hide_char8_t:
    """As '__copy__': C++ copies a QtPrivate::hide_char8_t whole."""
    return hide_char8_t(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::hide_char8_t::hide_char8_t()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-hide_char8_t.html#hide_char8_t
    """
    #  QtPrivate::hide_char8_t::hide_char8_t()
    self._noteCreation(hide_char8_t, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate12hide_char8_tC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: hide_char8_t) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::hide_char8_t::hide_char8_t(const QtPrivate::hide_char8_t
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-hide_char8_t.html#hide_char8_t

    Parameters
    ----------

    other : hide_char8_t
      Passed on as a value: Qt reads the C++ QtPrivate::hide_char8_t, which
      stays Python's own.
    """
    #  QtPrivate::hide_char8_t::hide_char8_t(const QtPrivate::hide_char8_t
    #      &other)
    self._noteCreation(hide_char8_t, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate12hide_char8_tC1ERKS0_',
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
