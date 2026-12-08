"""
QCompassReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qcompass_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCompassReadingPrivate to be private: it declares the class in a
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


class QCompassReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCompassReadingPrivate: a plain Python object
  standing in front of one C++ QCompassReadingPrivate.

  C++ hands a QCompassReadingPrivate around as a copy, so every C++
  QCompassReadingPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCompassReadingPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCompassReadingPrivate
  that Python can read are attributes, 2 in all: 'azimuth',
  'calibrationLevel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCompassReadingPrivate::~QCompassReadingPrivate()': the destructor:
    Python removes its C++ QCompassReadingPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCompassReadingPrivate is created at the first use, not by
    'QCompassReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCompassReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QCompassReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCompassReadingPrivate'

  #  Qt's '~QCompassReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCompassReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QCompassReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCompassReadingPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  azimuth = Field()
  calibrationLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @azimuth.GET
  def _getAzimuth(self) -> float:
    """
    Reads Qt's data member 'qreal QCompassReadingPrivate::azimuth'.
    """
    #  reads the data member qreal QCompassReadingPrivate::azimuth
    return self.uglySide.call('ritual_get_22QCompassReadingPrivate7azimuth')

  @calibrationLevel.GET
  def _getCalibrationLevel(self) -> float:
    """
    Reads Qt's data member 'qreal QCompassReadingPrivate::calibrationLevel'.
    """
    #  reads the data member qreal QCompassReadingPrivate::calibrationLevel
    return self.uglySide.call(
        'ritual_get_22QCompassReadingPrivate16calibrationLevel',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @azimuth.SET
  def _setAzimuth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCompassReadingPrivate::azimuth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('azimuth', value, int, float)
    #  writes the data member qreal QCompassReadingPrivate::azimuth
    self.uglySide.call('ritual_set_22QCompassReadingPrivate7azimuth', value)

  @calibrationLevel.SET
  def _setCalibrationLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QCompassReadingPrivate::calibrationLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('calibrationLevel', value, int, float)
    #  writes the data member qreal QCompassReadingPrivate::calibrationLevel
    self.uglySide.call(
        'ritual_set_22QCompassReadingPrivate16calibrationLevel', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCompassReadingPrivate:
    """
    Gives a new QCompassReadingPrivate made by Qt's copy constructor: a C++
    QCompassReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QCompassReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCompassReadingPrivate:
    """As '__copy__': C++ copies a QCompassReadingPrivate whole."""
    return QCompassReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCompassReadingPrivate::QCompassReadingPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcompassreadingprivate.html#QCompassReadingPrivate
    """
    #  QCompassReadingPrivate::QCompassReadingPrivate()
    self._noteCreation(QCompassReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN22QCompassReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCompassReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCompassReadingPrivate::QCompassReadingPrivate(const
    QCompassReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcompassreadingprivate.html#QCompassReadingPrivate

    Parameters
    ----------

    other : QCompassReadingPrivate
      Passed on as a value: Qt reads the C++ QCompassReadingPrivate, which
      stays Python's own.
    """
    #  QCompassReadingPrivate::QCompassReadingPrivate(const
    #      QCompassReadingPrivate &other)
    self._noteCreation(QCompassReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN22QCompassReadingPrivateC1ERKS_',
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
