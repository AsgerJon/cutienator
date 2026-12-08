"""
QHumidityReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qhumiditysensor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QHumidityReadingPrivate to be private: it declares the class in a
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


class QHumidityReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHumidityReadingPrivate: a plain Python object
  standing in front of one C++ QHumidityReadingPrivate.

  C++ hands a QHumidityReadingPrivate around as a copy, so every C++
  QHumidityReadingPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHumidityReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QHumidityReadingPrivate that Python can read are attributes, 2 in all:
  'relativeHumidity', 'absoluteHumidity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHumidityReadingPrivate::~QHumidityReadingPrivate()': the
    destructor: Python removes its C++ QHumidityReadingPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QHumidityReadingPrivate is created at the first use, not by
    'QHumidityReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHumidityReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QHumidityReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHumidityReadingPrivate'

  #  Qt's '~QHumidityReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QHumidityReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QHumidityReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHumidityReadingPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  relativeHumidity = Field()
  absoluteHumidity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @relativeHumidity.GET
  def _getRelativeHumidity(self) -> float:
    """
    Reads Qt's data member 'qreal QHumidityReadingPrivate::relativeHumidity'.
    """
    #  reads the data member qreal QHumidityReadingPrivate::relativeHumidity
    return self.uglySide.call(
        'ritual_get_23QHumidityReadingPrivate16relativeHumidity',
    )

  @absoluteHumidity.GET
  def _getAbsoluteHumidity(self) -> float:
    """
    Reads Qt's data member 'qreal QHumidityReadingPrivate::absoluteHumidity'.
    """
    #  reads the data member qreal QHumidityReadingPrivate::absoluteHumidity
    return self.uglySide.call(
        'ritual_get_23QHumidityReadingPrivate16absoluteHumidity',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @relativeHumidity.SET
  def _setRelativeHumidity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QHumidityReadingPrivate::relativeHumidity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('relativeHumidity', value, int, float)
    #  writes the data member qreal QHumidityReadingPrivate::relativeHumidity
    self.uglySide.call(
        'ritual_set_23QHumidityReadingPrivate16relativeHumidity', value,
    )

  @absoluteHumidity.SET
  def _setAbsoluteHumidity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QHumidityReadingPrivate::absoluteHumidity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('absoluteHumidity', value, int, float)
    #  writes the data member qreal QHumidityReadingPrivate::absoluteHumidity
    self.uglySide.call(
        'ritual_set_23QHumidityReadingPrivate16absoluteHumidity', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHumidityReadingPrivate:
    """
    Gives a new QHumidityReadingPrivate made by Qt's copy constructor: a C++
    QHumidityReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QHumidityReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHumidityReadingPrivate:
    """As '__copy__': C++ copies a QHumidityReadingPrivate whole."""
    return QHumidityReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHumidityReadingPrivate::QHumidityReadingPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreadingprivate.html
    """
    #  QHumidityReadingPrivate::QHumidityReadingPrivate()
    self._noteCreation(QHumidityReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN23QHumidityReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHumidityReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHumidityReadingPrivate::QHumidityReadingPrivate(const
    QHumidityReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreadingprivate.html

    Parameters
    ----------

    other : QHumidityReadingPrivate
      Passed on as a value: Qt reads the C++ QHumidityReadingPrivate, which
      stays Python's own.
    """
    #  QHumidityReadingPrivate::QHumidityReadingPrivate(const
    #      QHumidityReadingPrivate &other)
    self._noteCreation(QHumidityReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN23QHumidityReadingPrivateC1ERKS_',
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
