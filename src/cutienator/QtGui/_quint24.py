"""
quint24 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means quint24 to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class quint24(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's quint24: a plain Python object standing in front of
  one C++ quint24.

  C++ hands a quint24 around as a copy, so every C++ quint24 behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's quint24 yet. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'uint quint24::operator unsigned int() const': an operator Python
    has no name for.
  - Qt's 'quint24::~quint24()': the destructor: Python removes its C++
    quint24 by it, and has no other use for it.

  What to expect
  --------------

  - The C++ quint24 is created at the first use, not by 'quint24(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a quint24 back gives a copy the ritual made for Python,
    in a new cute quint24.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'quint24'

  #  What C++ makes a quint24 of, unasked, where a quint24 is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a quint24 is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~quint24()'. Naming it makes this a value class: Python owns every
  #  C++ quint24 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7quint24D1Ev'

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

  def __copy__(self) -> quint24:
    """
    Gives a new quint24 made by Qt's copy constructor: a C++ quint24 of its
    own, which Python owns, holding what this one holds.
    """
    return quint24(self)

  def __deepcopy__(self, memo: dict) -> quint24:
    """As '__copy__': C++ copies a quint24 whole."""
    return quint24(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'quint24::quint24()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/quint24.html#quint24
    """
    #  quint24::quint24()
    self._noteCreation(quint24, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7quint24C1Ev',
    ))

  @overload(int)
  def __init__(self, value: int) -> None:
    """
    Notes what was given, for Qt's 'quint24::quint24(uint value)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/quint24.html#quint24

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  quint24::quint24(uint value)
    self._noteCreation(quint24, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7quint24C1Ej', value,
    ))

  @overload(THIS)
  def __init__(self, other: quint24) -> None:
    """
    Notes what was given, for Qt's 'quint24::quint24(const quint24 &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/quint24.html#quint24

    Parameters
    ----------

    other : quint24
      Passed on as a value: Qt reads the C++ quint24, which stays Python's
      own.
    """
    #  quint24::quint24(const quint24 &other)
    self._noteCreation(quint24, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7quint24C1ERKS_', self._valueOf(other),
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
