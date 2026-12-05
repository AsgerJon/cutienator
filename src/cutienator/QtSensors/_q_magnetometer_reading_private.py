"""
QMagnetometerReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qmagnetometer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QMagnetometerReadingPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMagnetometerReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMagnetometerReadingPrivate: a plain Python object
  standing in front of one C++ QMagnetometerReadingPrivate.

  C++ hands a QMagnetometerReadingPrivate around as a copy, so every C++
  QMagnetometerReadingPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QMagnetometerReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMagnetometerReadingPrivate that Python can read are attributes, 4 in all:
  'x', 'y', 'z', 'calibrationLevel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMagnetometerReadingPrivate::~QMagnetometerReadingPrivate()': the
    destructor: Python removes its C++ QMagnetometerReadingPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QMagnetometerReadingPrivate is created at the first use, not by
    'QMagnetometerReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMagnetometerReadingPrivate back gives a copy the
    ritual made for Python, in a new cute QMagnetometerReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMagnetometerReadingPrivate'

  #  Qt's '~QMagnetometerReadingPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QMagnetometerReadingPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QMagnetometerReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMagnetometerReadingPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  x = Field()
  y = Field()
  z = Field()
  calibrationLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QMagnetometerReadingPrivate::x'.
    """
    #  reads the data member qreal QMagnetometerReadingPrivate::x
    return self.uglySide.call('ritual_get_27QMagnetometerReadingPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QMagnetometerReadingPrivate::y'.
    """
    #  reads the data member qreal QMagnetometerReadingPrivate::y
    return self.uglySide.call('ritual_get_27QMagnetometerReadingPrivate1y')

  @z.GET
  def _getZ(self) -> float:
    """
    Reads Qt's data member 'qreal QMagnetometerReadingPrivate::z'.
    """
    #  reads the data member qreal QMagnetometerReadingPrivate::z
    return self.uglySide.call('ritual_get_27QMagnetometerReadingPrivate1z')

  @calibrationLevel.GET
  def _getCalibrationLevel(self) -> float:
    """
    Reads Qt's data member 'qreal
    QMagnetometerReadingPrivate::calibrationLevel'.
    """
    #  reads the data member qreal
    #      QMagnetometerReadingPrivate::calibrationLevel
    return self.uglySide.call(
        'ritual_get_27QMagnetometerReadingPrivate16calibrationLevel',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QMagnetometerReadingPrivate::x'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QMagnetometerReadingPrivate::x
    self.uglySide.call('ritual_set_27QMagnetometerReadingPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QMagnetometerReadingPrivate::y'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QMagnetometerReadingPrivate::y
    self.uglySide.call('ritual_set_27QMagnetometerReadingPrivate1y', value)

  @z.SET
  def _setZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QMagnetometerReadingPrivate::z'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('z', value, int, float)
    #  writes the data member qreal QMagnetometerReadingPrivate::z
    self.uglySide.call('ritual_set_27QMagnetometerReadingPrivate1z', value)

  @calibrationLevel.SET
  def _setCalibrationLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QMagnetometerReadingPrivate::calibrationLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('calibrationLevel', value, int, float)
    #  writes the data member qreal
    #      QMagnetometerReadingPrivate::calibrationLevel
    self.uglySide.call(
        'ritual_set_27QMagnetometerReadingPrivate16calibrationLevel', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMagnetometerReadingPrivate:
    """
    Gives a new QMagnetometerReadingPrivate made by Qt's copy constructor: a
    C++ QMagnetometerReadingPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QMagnetometerReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QMagnetometerReadingPrivate:
    """As '__copy__': C++ copies a QMagnetometerReadingPrivate whole."""
    return QMagnetometerReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMagnetometerReadingPrivate::QMagnetometerReadingPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmagnetometerreadingprivate.html
    """
    #  QMagnetometerReadingPrivate::QMagnetometerReadingPrivate()
    self._noteCreation(QMagnetometerReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN27QMagnetometerReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMagnetometerReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QMagnetometerReadingPrivate::QMagnetometerReadingPrivate(const
    QMagnetometerReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmagnetometerreadingprivate.html

    Parameters
    ----------

    other : QMagnetometerReadingPrivate
      Passed on as a value: Qt reads the C++ QMagnetometerReadingPrivate,
      which stays Python's own.
    """
    #  QMagnetometerReadingPrivate::QMagnetometerReadingPrivate(const
    #      QMagnetometerReadingPrivate &other)
    self._noteCreation(QMagnetometerReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN27QMagnetometerReadingPrivateC1ERKS_',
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
