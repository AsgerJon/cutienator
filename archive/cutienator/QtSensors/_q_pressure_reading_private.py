"""
QPressureReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qpressuresensor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPressureReadingPrivate to be private: it declares the class in a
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


class QPressureReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPressureReadingPrivate: a plain Python object
  standing in front of one C++ QPressureReadingPrivate.

  C++ hands a QPressureReadingPrivate around as a copy, so every C++
  QPressureReadingPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPressureReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPressureReadingPrivate that Python can read are attributes, 2 in all:
  'pressure', 'temperature'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPressureReadingPrivate::~QPressureReadingPrivate()': the
    destructor: Python removes its C++ QPressureReadingPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QPressureReadingPrivate is created at the first use, not by
    'QPressureReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPressureReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QPressureReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPressureReadingPrivate'

  #  Qt's '~QPressureReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPressureReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QPressureReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPressureReadingPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pressure = Field()
  temperature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pressure.GET
  def _getPressure(self) -> float:
    """
    Reads Qt's data member 'qreal QPressureReadingPrivate::pressure'.
    """
    #  reads the data member qreal QPressureReadingPrivate::pressure
    return self.uglySide.call(
        'ritual_get_23QPressureReadingPrivate8pressure',
    )

  @temperature.GET
  def _getTemperature(self) -> float:
    """
    Reads Qt's data member 'qreal QPressureReadingPrivate::temperature'.
    """
    #  reads the data member qreal QPressureReadingPrivate::temperature
    return self.uglySide.call(
        'ritual_get_23QPressureReadingPrivate11temperature',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pressure.SET
  def _setPressure(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPressureReadingPrivate::pressure'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pressure', value, int, float)
    #  writes the data member qreal QPressureReadingPrivate::pressure
    self.uglySide.call(
        'ritual_set_23QPressureReadingPrivate8pressure', value,
    )

  @temperature.SET
  def _setTemperature(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPressureReadingPrivate::temperature'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('temperature', value, int, float)
    #  writes the data member qreal QPressureReadingPrivate::temperature
    self.uglySide.call(
        'ritual_set_23QPressureReadingPrivate11temperature', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPressureReadingPrivate:
    """
    Gives a new QPressureReadingPrivate made by Qt's copy constructor: a C++
    QPressureReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPressureReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPressureReadingPrivate:
    """As '__copy__': C++ copies a QPressureReadingPrivate whole."""
    return QPressureReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPressureReadingPrivate::QPressureReadingPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpressurereadingprivate.html
    """
    #  QPressureReadingPrivate::QPressureReadingPrivate()
    self._noteCreation(QPressureReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN23QPressureReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPressureReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPressureReadingPrivate::QPressureReadingPrivate(const
    QPressureReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpressurereadingprivate.html

    Parameters
    ----------

    other : QPressureReadingPrivate
      Passed on as a value: Qt reads the C++ QPressureReadingPrivate, which
      stays Python's own.
    """
    #  QPressureReadingPrivate::QPressureReadingPrivate(const
    #      QPressureReadingPrivate &other)
    self._noteCreation(QPressureReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN23QPressureReadingPrivateC1ERKS_',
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
