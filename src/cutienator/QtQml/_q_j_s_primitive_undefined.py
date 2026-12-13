"""
QJSPrimitiveUndefined binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QJSPrimitiveUndefined(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSPrimitiveUndefined: a plain Python object standing
  in front of one C++ QJSPrimitiveUndefined.

  C++ hands a QJSPrimitiveUndefined around as a copy, so every C++
  QJSPrimitiveUndefined behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QJSPrimitiveUndefined yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJSPrimitiveUndefined::~QJSPrimitiveUndefined()': the destructor:
    Python removes its C++ QJSPrimitiveUndefined by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QJSPrimitiveUndefined is created by 'QJSPrimitiveUndefined(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSPrimitiveUndefined back gives a copy the ritual
    made for Python, in a new cute QJSPrimitiveUndefined.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSPrimitiveUndefined'

  #  Qt's '~QJSPrimitiveUndefined()'. Naming it makes this a value class:
  #  Python owns every C++ QJSPrimitiveUndefined behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QJSPrimitiveUndefinedD1Ev'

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

  def __copy__(self) -> QJSPrimitiveUndefined:
    """
    Gives a new QJSPrimitiveUndefined made by Qt's copy constructor: a C++
    QJSPrimitiveUndefined of its own, which Python owns, holding what this
    one holds.
    """
    return QJSPrimitiveUndefined(self)

  def __deepcopy__(self, memo: dict) -> QJSPrimitiveUndefined:
    """As '__copy__': C++ copies a QJSPrimitiveUndefined whole."""
    return QJSPrimitiveUndefined(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveUndefined::QJSPrimitiveUndefined()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitiveundefined.html#QJSPrimitiveUndefined
    """
    #  QJSPrimitiveUndefined::QJSPrimitiveUndefined()
    self._noteCreation(QJSPrimitiveUndefined, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QJSPrimitiveUndefinedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJSPrimitiveUndefined) -> None:
    """
    Calls Qt's 'QJSPrimitiveUndefined::QJSPrimitiveUndefined(const
    QJSPrimitiveUndefined &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitiveundefined.html#QJSPrimitiveUndefined

    Parameters
    ----------

    other : QJSPrimitiveUndefined
      Passed on as a value: Qt reads the C++ QJSPrimitiveUndefined, which
      stays Python's own.
    """
    #  QJSPrimitiveUndefined::QJSPrimitiveUndefined(const
    #      QJSPrimitiveUndefined &other)
    self._noteCreation(QJSPrimitiveUndefined, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QJSPrimitiveUndefinedC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
