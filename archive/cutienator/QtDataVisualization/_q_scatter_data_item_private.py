"""
QScatterDataItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qscatterdataitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QScatterDataItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QScatterDataItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScatterDataItemPrivate: a plain Python object
  standing in front of one C++ QScatterDataItemPrivate.

  C++ hands a QScatterDataItemPrivate around as a copy, so every C++
  QScatterDataItemPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QScatterDataItemPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScatterDataItemPrivate::~QScatterDataItemPrivate()': the
    destructor: Python removes its C++ QScatterDataItemPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QScatterDataItemPrivate is created at the first use, not by
    'QScatterDataItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScatterDataItemPrivate back gives a copy the ritual
    made for Python, in a new cute QScatterDataItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScatterDataItemPrivate'

  #  Qt's '~QScatterDataItemPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QScatterDataItemPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScatterDataItemPrivateD1Ev'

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

  def __copy__(self) -> QScatterDataItemPrivate:
    """
    Gives a new QScatterDataItemPrivate made by Qt's copy constructor: a C++
    QScatterDataItemPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QScatterDataItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QScatterDataItemPrivate:
    """As '__copy__': C++ copies a QScatterDataItemPrivate whole."""
    return QScatterDataItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScatterDataItemPrivate::QScatterDataItemPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitemprivate.html
    """
    #  QScatterDataItemPrivate::QScatterDataItemPrivate()
    self._noteCreation(QScatterDataItemPrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN23QScatterDataItemPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScatterDataItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QScatterDataItemPrivate::QScatterDataItemPrivate(const
    QScatterDataItemPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscatterdataitemprivate.html

    Parameters
    ----------

    other : QScatterDataItemPrivate
      Passed on as a value: Qt reads the C++ QScatterDataItemPrivate, which
      stays Python's own.
    """
    #  QScatterDataItemPrivate::QScatterDataItemPrivate(const
    #      QScatterDataItemPrivate &other)
    self._noteCreation(QScatterDataItemPrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN23QScatterDataItemPrivateC1ERKS_',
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
