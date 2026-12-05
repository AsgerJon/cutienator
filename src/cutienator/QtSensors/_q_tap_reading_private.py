"""
QTapReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qtapsensor_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTapReadingPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTapReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTapReadingPrivate: a plain Python object standing in
  front of one C++ QTapReadingPrivate.

  C++ hands a QTapReadingPrivate around as a copy, so every C++
  QTapReadingPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTapReadingPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QTapReadingPrivate that
  Python can read are attributes, 2 in all: 'tapDirection', 'doubleTap'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTapReadingPrivate::~QTapReadingPrivate()': the destructor: Python
    removes its C++ QTapReadingPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTapReadingPrivate is created at the first use, not by
    'QTapReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTapReadingPrivate back gives a copy the ritual made
    for Python, in a new cute QTapReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTapReadingPrivate'

  #  Qt's '~QTapReadingPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QTapReadingPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QTapReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTapReadingPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tapDirection = Field()
  doubleTap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tapDirection.GET
  def _getTapDirection(self) -> int:
    """
    Reads Qt's data member 'int QTapReadingPrivate::tapDirection'.
    """
    #  reads the data member int QTapReadingPrivate::tapDirection
    return self.uglySide.call(
        'ritual_get_18QTapReadingPrivate12tapDirection',
    )

  @doubleTap.GET
  def _getDoubleTap(self) -> bool:
    """
    Reads Qt's data member 'bool QTapReadingPrivate::doubleTap'.
    """
    #  reads the data member bool QTapReadingPrivate::doubleTap
    return self.uglySide.call('ritual_get_18QTapReadingPrivate9doubleTap')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tapDirection.SET
  def _setTapDirection(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTapReadingPrivate::tapDirection'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tapDirection', value, int)
    #  writes the data member int QTapReadingPrivate::tapDirection
    self.uglySide.call(
        'ritual_set_18QTapReadingPrivate12tapDirection', value,
    )

  @doubleTap.SET
  def _setDoubleTap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTapReadingPrivate::doubleTap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doubleTap', value, bool)
    #  writes the data member bool QTapReadingPrivate::doubleTap
    self.uglySide.call('ritual_set_18QTapReadingPrivate9doubleTap', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTapReadingPrivate:
    """
    Gives a new QTapReadingPrivate made by Qt's copy constructor: a C++
    QTapReadingPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QTapReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QTapReadingPrivate:
    """As '__copy__': C++ copies a QTapReadingPrivate whole."""
    return QTapReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTapReadingPrivate::QTapReadingPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtapreadingprivate.html#QTapReadingPrivate
    """
    #  QTapReadingPrivate::QTapReadingPrivate()
    self._noteCreation(QTapReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN18QTapReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTapReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QTapReadingPrivate::QTapReadingPrivate(const QTapReadingPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtapreadingprivate.html#QTapReadingPrivate

    Parameters
    ----------

    other : QTapReadingPrivate
      Passed on as a value: Qt reads the C++ QTapReadingPrivate, which stays
      Python's own.
    """
    #  QTapReadingPrivate::QTapReadingPrivate(const QTapReadingPrivate
    #      &other)
    self._noteCreation(QTapReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN18QTapReadingPrivateC1ERKS_',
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
