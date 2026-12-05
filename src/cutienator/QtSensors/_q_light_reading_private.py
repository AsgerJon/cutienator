"""
QLightReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qlightsensor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QLightReadingPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSensorReadingPrivate


class QLightReadingPrivate(QSensorReadingPrivate):
  """
  The cute side of Qt's QLightReadingPrivate: a plain Python object standing
  in front of one C++ QLightReadingPrivate.

  It is built on the cute 'QSensorReadingPrivate', as Qt's
  QLightReadingPrivate is built on Qt's QSensorReadingPrivate, and has
  everything that class has.

  C++ hands a QLightReadingPrivate around as a copy, so every C++
  QLightReadingPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QLightReadingPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QLightReadingPrivate
  that Python can read are attributes, 1 in all: 'lux'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLightReadingPrivate::~QLightReadingPrivate()': the destructor:
    Python removes its C++ QLightReadingPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QLightReadingPrivate is created at the first use, not by
    'QLightReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLightReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QLightReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLightReadingPrivate'

  #  Qt's '~QLightReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QLightReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QLightReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLightReadingPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lux = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lux.GET
  def _getLux(self) -> float:
    """
    Reads Qt's data member 'qreal QLightReadingPrivate::lux'.
    """
    #  reads the data member qreal QLightReadingPrivate::lux
    return self.uglySide.call('ritual_get_20QLightReadingPrivate3lux')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lux.SET
  def _setLux(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLightReadingPrivate::lux'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lux', value, int, float)
    #  writes the data member qreal QLightReadingPrivate::lux
    self.uglySide.call('ritual_set_20QLightReadingPrivate3lux', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLightReadingPrivate:
    """
    Gives a new QLightReadingPrivate made by Qt's copy constructor: a C++
    QLightReadingPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QLightReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QLightReadingPrivate:
    """As '__copy__': C++ copies a QLightReadingPrivate whole."""
    return QLightReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLightReadingPrivate::QLightReadingPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlightreadingprivate.html#QLightReadingPrivate
    """
    #  QLightReadingPrivate::QLightReadingPrivate()
    self._noteCreation(QLightReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN20QLightReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLightReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QLightReadingPrivate::QLightReadingPrivate(const QLightReadingPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlightreadingprivate.html#QLightReadingPrivate

    Parameters
    ----------

    other : QLightReadingPrivate
      Passed on as a value: Qt reads the C++ QLightReadingPrivate, which
      stays Python's own.
    """
    #  QLightReadingPrivate::QLightReadingPrivate(const QLightReadingPrivate
    #      &other)
    self._noteCreation(QLightReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN20QLightReadingPrivateC1ERKS_',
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
