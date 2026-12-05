"""
QHashPrivate::SpanConstants binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qhash.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class SpanConstants(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHashPrivate::SpanConstants: a plain Python object
  standing in front of one C++ QHashPrivate::SpanConstants.

  C++ hands a QHashPrivate::SpanConstants around as a copy, so every C++
  QHashPrivate::SpanConstants behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QHashPrivate::SpanConstants yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHashPrivate::SpanConstants::~SpanConstants()': the destructor:
    Python removes its C++ QHashPrivate::SpanConstants by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QHashPrivate::SpanConstants is created at the first use, not by
    'QHashPrivate::SpanConstants(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHashPrivate::SpanConstants back gives a copy the
    ritual made for Python, in a new cute QHashPrivate::SpanConstants.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHashPrivate::SpanConstants'

  #  Qt's '~QHashPrivate::SpanConstants()'. Naming it makes this a value
  #  class: Python owns every C++ QHashPrivate::SpanConstants behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QHashPrivate13SpanConstantsD1Ev'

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

  def __copy__(self) -> SpanConstants:
    """
    Gives a new QHashPrivate::SpanConstants made by Qt's copy constructor: a
    C++ QHashPrivate::SpanConstants of its own, which Python owns, holding
    what this one holds.
    """
    return SpanConstants(self)

  def __deepcopy__(self, memo: dict) -> SpanConstants:
    """As '__copy__': C++ copies a QHashPrivate::SpanConstants whole."""
    return SpanConstants(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHashPrivate::SpanConstants::SpanConstants()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhashprivate-spanconstants.html#SpanConstants
    """
    #  QHashPrivate::SpanConstants::SpanConstants()
    self._noteCreation(SpanConstants, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QHashPrivate13SpanConstantsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SpanConstants) -> None:
    """
    Notes what was given, for Qt's
    'QHashPrivate::SpanConstants::SpanConstants(const
    QHashPrivate::SpanConstants &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhashprivate-spanconstants.html#SpanConstants

    Parameters
    ----------

    other : SpanConstants
      Passed on as a value: Qt reads the C++ QHashPrivate::SpanConstants,
      which stays Python's own.
    """
    #  QHashPrivate::SpanConstants::SpanConstants(const
    #      QHashPrivate::SpanConstants &other)
    self._noteCreation(SpanConstants, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QHashPrivate13SpanConstantsC1ERKS0_',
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
