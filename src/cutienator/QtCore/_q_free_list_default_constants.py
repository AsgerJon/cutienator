"""
QFreeListDefaultConstants binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfreelist_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QFreeListDefaultConstants to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QFreeListDefaultConstants(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFreeListDefaultConstants: a plain Python object
  standing in front of one C++ QFreeListDefaultConstants.

  C++ hands a QFreeListDefaultConstants around as a copy, so every C++
  QFreeListDefaultConstants behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QFreeListDefaultConstants yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFreeListDefaultConstants::~QFreeListDefaultConstants()': the
    destructor: Python removes its C++ QFreeListDefaultConstants by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QFreeListDefaultConstants is created at the first use, not by
    'QFreeListDefaultConstants(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFreeListDefaultConstants back gives a copy the
    ritual made for Python, in a new cute QFreeListDefaultConstants.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFreeListDefaultConstants'

  #  Qt's '~QFreeListDefaultConstants()'. Naming it makes this a value class:
  #  Python owns every C++ QFreeListDefaultConstants behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QFreeListDefaultConstantsD1Ev'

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

  def __copy__(self) -> QFreeListDefaultConstants:
    """
    Gives a new QFreeListDefaultConstants made by Qt's copy constructor: a
    C++ QFreeListDefaultConstants of its own, which Python owns, holding what
    this one holds.
    """
    return QFreeListDefaultConstants(self)

  def __deepcopy__(self, memo: dict) -> QFreeListDefaultConstants:
    """As '__copy__': C++ copies a QFreeListDefaultConstants whole."""
    return QFreeListDefaultConstants(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFreeListDefaultConstants::QFreeListDefaultConstants()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreelistdefaultconstants.html
    """
    #  QFreeListDefaultConstants::QFreeListDefaultConstants()
    self._noteCreation(QFreeListDefaultConstants, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QFreeListDefaultConstantsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFreeListDefaultConstants) -> None:
    """
    Notes what was given, for Qt's
    'QFreeListDefaultConstants::QFreeListDefaultConstants(const
    QFreeListDefaultConstants &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfreelistdefaultconstants.html

    Parameters
    ----------

    other : QFreeListDefaultConstants
      Passed on as a value: Qt reads the C++ QFreeListDefaultConstants, which
      stays Python's own.
    """
    #  QFreeListDefaultConstants::QFreeListDefaultConstants(const
    #      QFreeListDefaultConstants &other)
    self._noteCreation(QFreeListDefaultConstants, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QFreeListDefaultConstantsC1ERKS_',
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
