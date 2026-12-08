"""
QAccelerometerReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qaccelerometer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAccelerometerReadingPrivate to be private: it declares the class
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


class QAccelerometerReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccelerometerReadingPrivate: a plain Python object
  standing in front of one C++ QAccelerometerReadingPrivate.

  C++ hands a QAccelerometerReadingPrivate around as a copy, so every C++
  QAccelerometerReadingPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QAccelerometerReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QAccelerometerReadingPrivate that Python can read are attributes, 3 in all:
  'x', 'y', 'z'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccelerometerReadingPrivate::~QAccelerometerReadingPrivate()': the
    destructor: Python removes its C++ QAccelerometerReadingPrivate by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QAccelerometerReadingPrivate is created at the first use, not by
    'QAccelerometerReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAccelerometerReadingPrivate back gives a copy the
    ritual made for Python, in a new cute QAccelerometerReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccelerometerReadingPrivate'

  #  Qt's '~QAccelerometerReadingPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QAccelerometerReadingPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QAccelerometerReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAccelerometerReadingPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  x = Field()
  y = Field()
  z = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QAccelerometerReadingPrivate::x'.
    """
    #  reads the data member qreal QAccelerometerReadingPrivate::x
    return self.uglySide.call('ritual_get_28QAccelerometerReadingPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QAccelerometerReadingPrivate::y'.
    """
    #  reads the data member qreal QAccelerometerReadingPrivate::y
    return self.uglySide.call('ritual_get_28QAccelerometerReadingPrivate1y')

  @z.GET
  def _getZ(self) -> float:
    """
    Reads Qt's data member 'qreal QAccelerometerReadingPrivate::z'.
    """
    #  reads the data member qreal QAccelerometerReadingPrivate::z
    return self.uglySide.call('ritual_get_28QAccelerometerReadingPrivate1z')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QAccelerometerReadingPrivate::x'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QAccelerometerReadingPrivate::x
    self.uglySide.call('ritual_set_28QAccelerometerReadingPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QAccelerometerReadingPrivate::y'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QAccelerometerReadingPrivate::y
    self.uglySide.call('ritual_set_28QAccelerometerReadingPrivate1y', value)

  @z.SET
  def _setZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QAccelerometerReadingPrivate::z'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('z', value, int, float)
    #  writes the data member qreal QAccelerometerReadingPrivate::z
    self.uglySide.call('ritual_set_28QAccelerometerReadingPrivate1z', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAccelerometerReadingPrivate:
    """
    Gives a new QAccelerometerReadingPrivate made by Qt's copy constructor: a
    C++ QAccelerometerReadingPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QAccelerometerReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QAccelerometerReadingPrivate:
    """As '__copy__': C++ copies a QAccelerometerReadingPrivate whole."""
    return QAccelerometerReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAccelerometerReadingPrivate::QAccelerometerReadingPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccelerometerreadingprivate.html
    """
    #  QAccelerometerReadingPrivate::QAccelerometerReadingPrivate()
    self._noteCreation(
        QAccelerometerReadingPrivate, lambda: Rituals.callFrom(
            'QtSensors', 'ritual_ZN28QAccelerometerReadingPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAccelerometerReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAccelerometerReadingPrivate::QAccelerometerReadingPrivate(const
    QAccelerometerReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccelerometerreadingprivate.html

    Parameters
    ----------

    other : QAccelerometerReadingPrivate
      Passed on as a value: Qt reads the C++ QAccelerometerReadingPrivate,
      which stays Python's own.
    """
    #  QAccelerometerReadingPrivate::QAccelerometerReadingPrivate(const
    #      QAccelerometerReadingPrivate &other)
    self._noteCreation(
        QAccelerometerReadingPrivate, lambda: Rituals.callFrom(
            'QtSensors', 'ritual_ZN28QAccelerometerReadingPrivateC1ERKS_',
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
