"""
QJSListIndexClamp binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtQml/qjslist.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QJSListIndexClamp(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSListIndexClamp: a plain Python object standing in
  front of one C++ QJSListIndexClamp.

  C++ hands a QJSListIndexClamp around as a copy, so every C++
  QJSListIndexClamp behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJSListIndexClamp that has a ritual and that Python
  can call so far, 1 name in all: 'clamp'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJSListIndexClamp::~QJSListIndexClamp()': the destructor: Python
    removes its C++ QJSListIndexClamp by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QJSListIndexClamp is created by 'QJSListIndexClamp(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSListIndexClamp back gives a copy the ritual made
    for Python, in a new cute QJSListIndexClamp.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int)
  @overload(int, int, int)
  def clamp(start: int, max: int, min: int = 0) -> int:
    """
    Calls Qt's 'qsizetype QJSListIndexClamp::clamp(qsizetype start, qsizetype
    max, qsizetype min)'.

    Qt's own words: https://doc.qt.io/qt-6/qjslistindexclamp.html#clamp

    Parameters
    ----------

    start : int
      Passed on as it is.

    max : int
      Passed on as it is.

    min : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qsizetype QJSListIndexClamp::clamp(qsizetype start, qsizetype max,
    #      qsizetype min)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSListIndexClamp5clampExxx', start, max, min,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSListIndexClamp'

  #  Qt's '~QJSListIndexClamp()'. Naming it makes this a value class: Python
  #  owns every C++ QJSListIndexClamp behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QJSListIndexClampD1Ev'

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

  def __copy__(self) -> QJSListIndexClamp:
    """
    Gives a new QJSListIndexClamp made by Qt's copy constructor: a C++
    QJSListIndexClamp of its own, which Python owns, holding what this one
    holds.
    """
    return QJSListIndexClamp(self)

  def __deepcopy__(self, memo: dict) -> QJSListIndexClamp:
    """As '__copy__': C++ copies a QJSListIndexClamp whole."""
    return QJSListIndexClamp(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QJSListIndexClamp::QJSListIndexClamp()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjslistindexclamp.html#QJSListIndexClamp
    """
    #  QJSListIndexClamp::QJSListIndexClamp()
    self._noteCreation(QJSListIndexClamp, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSListIndexClampC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJSListIndexClamp) -> None:
    """
    Calls Qt's 'QJSListIndexClamp::QJSListIndexClamp(const QJSListIndexClamp
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjslistindexclamp.html#QJSListIndexClamp

    Parameters
    ----------

    other : QJSListIndexClamp
      Passed on as a value: Qt reads the C++ QJSListIndexClamp, which stays
      Python's own.
    """
    #  QJSListIndexClamp::QJSListIndexClamp(const QJSListIndexClamp &other)
    self._noteCreation(QJSListIndexClamp, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSListIndexClampC1ERKS_', self._valueOf(other),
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
