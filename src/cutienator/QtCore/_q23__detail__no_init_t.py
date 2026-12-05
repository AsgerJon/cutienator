"""
q23::detail::no_init_t binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qexpected_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means q23::detail::no_init_t to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class no_init_t(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's q23::detail::no_init_t: a plain Python object
  standing in front of one C++ q23::detail::no_init_t.

  C++ hands a q23::detail::no_init_t around as a copy, so every C++
  q23::detail::no_init_t behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's q23::detail::no_init_t yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'q23::detail::no_init_t::~no_init_t()': the destructor: Python
    removes its C++ q23::detail::no_init_t by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ q23::detail::no_init_t is created at the first use, not by
    'q23::detail::no_init_t(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a q23::detail::no_init_t back gives a copy the ritual
    made for Python, in a new cute q23::detail::no_init_t.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'q23::detail::no_init_t'

  #  Qt's '~q23::detail::no_init_t()'. Naming it makes this a value class:
  #  Python owns every C++ q23::detail::no_init_t behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3q236detail9no_init_tD1Ev'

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

  def __copy__(self) -> no_init_t:
    """
    Gives a new q23::detail::no_init_t made by Qt's copy constructor: a C++
    q23::detail::no_init_t of its own, which Python owns, holding what this
    one holds.
    """
    return no_init_t(self)

  def __deepcopy__(self, memo: dict) -> no_init_t:
    """As '__copy__': C++ copies a q23::detail::no_init_t whole."""
    return no_init_t(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'q23::detail::no_init_t::no_init_t()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q23-detail-no_init_t.html#no_init_t
    """
    #  q23::detail::no_init_t::no_init_t()
    self._noteCreation(no_init_t, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN3q236detail9no_init_tC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: no_init_t) -> None:
    """
    Notes what was given, for Qt's 'q23::detail::no_init_t::no_init_t(const
    q23::detail::no_init_t &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q23-detail-no_init_t.html#no_init_t

    Parameters
    ----------

    other : no_init_t
      Passed on as a value: Qt reads the C++ q23::detail::no_init_t, which
      stays Python's own.
    """
    #  q23::detail::no_init_t::no_init_t(const q23::detail::no_init_t &other)
    self._noteCreation(no_init_t, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN3q236detail9no_init_tC1ERKS1_',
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
