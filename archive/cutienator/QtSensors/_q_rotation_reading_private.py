"""
QRotationReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qrotationsensor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QRotationReadingPrivate to be private: it declares the class in a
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


class QRotationReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRotationReadingPrivate: a plain Python object
  standing in front of one C++ QRotationReadingPrivate.

  C++ hands a QRotationReadingPrivate around as a copy, so every C++
  QRotationReadingPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRotationReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRotationReadingPrivate that Python can read are attributes, 3 in all: 'x',
  'y', 'z'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRotationReadingPrivate::~QRotationReadingPrivate()': the
    destructor: Python removes its C++ QRotationReadingPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QRotationReadingPrivate is created at the first use, not by
    'QRotationReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRotationReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QRotationReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRotationReadingPrivate'

  #  Qt's '~QRotationReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QRotationReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QRotationReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRotationReadingPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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
    Reads Qt's data member 'qreal QRotationReadingPrivate::x'.
    """
    #  reads the data member qreal QRotationReadingPrivate::x
    return self.uglySide.call('ritual_get_23QRotationReadingPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QRotationReadingPrivate::y'.
    """
    #  reads the data member qreal QRotationReadingPrivate::y
    return self.uglySide.call('ritual_get_23QRotationReadingPrivate1y')

  @z.GET
  def _getZ(self) -> float:
    """
    Reads Qt's data member 'qreal QRotationReadingPrivate::z'.
    """
    #  reads the data member qreal QRotationReadingPrivate::z
    return self.uglySide.call('ritual_get_23QRotationReadingPrivate1z')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRotationReadingPrivate::x'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QRotationReadingPrivate::x
    self.uglySide.call('ritual_set_23QRotationReadingPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRotationReadingPrivate::y'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QRotationReadingPrivate::y
    self.uglySide.call('ritual_set_23QRotationReadingPrivate1y', value)

  @z.SET
  def _setZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRotationReadingPrivate::z'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('z', value, int, float)
    #  writes the data member qreal QRotationReadingPrivate::z
    self.uglySide.call('ritual_set_23QRotationReadingPrivate1z', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRotationReadingPrivate:
    """
    Gives a new QRotationReadingPrivate made by Qt's copy constructor: a C++
    QRotationReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QRotationReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QRotationReadingPrivate:
    """As '__copy__': C++ copies a QRotationReadingPrivate whole."""
    return QRotationReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRotationReadingPrivate::QRotationReadingPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrotationreadingprivate.html
    """
    #  QRotationReadingPrivate::QRotationReadingPrivate()
    self._noteCreation(QRotationReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN23QRotationReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRotationReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QRotationReadingPrivate::QRotationReadingPrivate(const
    QRotationReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrotationreadingprivate.html

    Parameters
    ----------

    other : QRotationReadingPrivate
      Passed on as a value: Qt reads the C++ QRotationReadingPrivate, which
      stays Python's own.
    """
    #  QRotationReadingPrivate::QRotationReadingPrivate(const
    #      QRotationReadingPrivate &other)
    self._noteCreation(QRotationReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN23QRotationReadingPrivateC1ERKS_',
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
