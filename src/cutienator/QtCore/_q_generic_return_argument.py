"""
QGenericReturnArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QGenericArgument


class QGenericReturnArgument(QGenericArgument):
  """
  The cute side of Qt's QGenericReturnArgument: a plain Python object
  standing in front of one C++ QGenericReturnArgument.

  It is built on the cute 'QGenericArgument', as Qt's QGenericReturnArgument
  is built on Qt's QGenericArgument, and has everything that class has.

  C++ hands a QGenericReturnArgument around as a copy, so every C++
  QGenericReturnArgument behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGenericReturnArgument yet. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGenericReturnArgument::QGenericReturnArgument(const char *aName,
    void *aData)': names 'void', which has no cute class yet.
  - Qt's 'QGenericReturnArgument::~QGenericReturnArgument()': the destructor:
    Python removes its C++ QGenericReturnArgument by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGenericReturnArgument is created at the first use, not by
    'QGenericReturnArgument(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGenericReturnArgument back gives a copy the ritual
    made for Python, in a new cute QGenericReturnArgument.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGenericReturnArgument'

  #  Qt's '~QGenericReturnArgument()'. Naming it makes this a value class:
  #  Python owns every C++ QGenericReturnArgument behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QGenericReturnArgumentD1Ev'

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

  def __copy__(self) -> QGenericReturnArgument:
    """
    Gives a new QGenericReturnArgument made by Qt's copy constructor: a C++
    QGenericReturnArgument of its own, which Python owns, holding what this
    one holds.
    """
    return QGenericReturnArgument(self)

  def __deepcopy__(self, memo: dict) -> QGenericReturnArgument:
    """As '__copy__': C++ copies a QGenericReturnArgument whole."""
    return QGenericReturnArgument(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QGenericReturnArgument) -> None:
    """
    Notes what was given, for Qt's
    'QGenericReturnArgument::QGenericReturnArgument(const
    QGenericReturnArgument &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericreturnargument.html#QGenericReturnArgument

    Parameters
    ----------

    other : QGenericReturnArgument
      Passed on as a value: Qt reads the C++ QGenericReturnArgument, which
      stays Python's own.
    """
    #  QGenericReturnArgument::QGenericReturnArgument(const
    #      QGenericReturnArgument &other)
    self._noteCreation(QGenericReturnArgument, lambda: Rituals.call(
        'ritual_ZN22QGenericReturnArgumentC1ERKS_', self._valueOf(other),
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
