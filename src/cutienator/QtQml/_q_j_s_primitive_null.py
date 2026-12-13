"""
QJSPrimitiveNull binding of the Qt C++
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


class QJSPrimitiveNull(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSPrimitiveNull: a plain Python object standing in
  front of one C++ QJSPrimitiveNull.

  C++ hands a QJSPrimitiveNull around as a copy, so every C++
  QJSPrimitiveNull behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QJSPrimitiveNull yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJSPrimitiveNull::~QJSPrimitiveNull()': the destructor: Python
    removes its C++ QJSPrimitiveNull by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QJSPrimitiveNull is created by 'QJSPrimitiveNull(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSPrimitiveNull back gives a copy the ritual made
    for Python, in a new cute QJSPrimitiveNull.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSPrimitiveNull'

  #  Qt's '~QJSPrimitiveNull()'. Naming it makes this a value class: Python
  #  owns every C++ QJSPrimitiveNull behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QJSPrimitiveNullD1Ev'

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

  def __copy__(self) -> QJSPrimitiveNull:
    """
    Gives a new QJSPrimitiveNull made by Qt's copy constructor: a C++
    QJSPrimitiveNull of its own, which Python owns, holding what this one
    holds.
    """
    return QJSPrimitiveNull(self)

  def __deepcopy__(self, memo: dict) -> QJSPrimitiveNull:
    """As '__copy__': C++ copies a QJSPrimitiveNull whole."""
    return QJSPrimitiveNull(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QJSPrimitiveNull::QJSPrimitiveNull()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivenull.html#QJSPrimitiveNull
    """
    #  QJSPrimitiveNull::QJSPrimitiveNull()
    self._noteCreation(QJSPrimitiveNull, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QJSPrimitiveNullC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJSPrimitiveNull) -> None:
    """
    Calls Qt's 'QJSPrimitiveNull::QJSPrimitiveNull(const QJSPrimitiveNull
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivenull.html#QJSPrimitiveNull

    Parameters
    ----------

    other : QJSPrimitiveNull
      Passed on as a value: Qt reads the C++ QJSPrimitiveNull, which stays
      Python's own.
    """
    #  QJSPrimitiveNull::QJSPrimitiveNull(const QJSPrimitiveNull &other)
    self._noteCreation(QJSPrimitiveNull, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QJSPrimitiveNullC1ERKS_', self._valueOf(other),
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
