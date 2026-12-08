"""
QGyroscopeReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qgyroscope_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGyroscopeReadingPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGyroscopeReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGyroscopeReadingPrivate: a plain Python object
  standing in front of one C++ QGyroscopeReadingPrivate.

  C++ hands a QGyroscopeReadingPrivate around as a copy, so every C++
  QGyroscopeReadingPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGyroscopeReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGyroscopeReadingPrivate that Python can read are attributes, 3 in all:
  'x', 'y', 'z'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGyroscopeReadingPrivate::~QGyroscopeReadingPrivate()': the
    destructor: Python removes its C++ QGyroscopeReadingPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGyroscopeReadingPrivate is created at the first use, not by
    'QGyroscopeReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGyroscopeReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QGyroscopeReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGyroscopeReadingPrivate'

  #  Qt's '~QGyroscopeReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGyroscopeReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGyroscopeReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGyroscopeReadingPrivate, each read and written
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
    Reads Qt's data member 'qreal QGyroscopeReadingPrivate::x'.
    """
    #  reads the data member qreal QGyroscopeReadingPrivate::x
    return self.uglySide.call('ritual_get_24QGyroscopeReadingPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QGyroscopeReadingPrivate::y'.
    """
    #  reads the data member qreal QGyroscopeReadingPrivate::y
    return self.uglySide.call('ritual_get_24QGyroscopeReadingPrivate1y')

  @z.GET
  def _getZ(self) -> float:
    """
    Reads Qt's data member 'qreal QGyroscopeReadingPrivate::z'.
    """
    #  reads the data member qreal QGyroscopeReadingPrivate::z
    return self.uglySide.call('ritual_get_24QGyroscopeReadingPrivate1z')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGyroscopeReadingPrivate::x'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QGyroscopeReadingPrivate::x
    self.uglySide.call('ritual_set_24QGyroscopeReadingPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGyroscopeReadingPrivate::y'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QGyroscopeReadingPrivate::y
    self.uglySide.call('ritual_set_24QGyroscopeReadingPrivate1y', value)

  @z.SET
  def _setZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGyroscopeReadingPrivate::z'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('z', value, int, float)
    #  writes the data member qreal QGyroscopeReadingPrivate::z
    self.uglySide.call('ritual_set_24QGyroscopeReadingPrivate1z', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGyroscopeReadingPrivate:
    """
    Gives a new QGyroscopeReadingPrivate made by Qt's copy constructor: a C++
    QGyroscopeReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGyroscopeReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGyroscopeReadingPrivate:
    """As '__copy__': C++ copies a QGyroscopeReadingPrivate whole."""
    return QGyroscopeReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGyroscopeReadingPrivate::QGyroscopeReadingPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgyroscopereadingprivate.html
    """
    #  QGyroscopeReadingPrivate::QGyroscopeReadingPrivate()
    self._noteCreation(QGyroscopeReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN24QGyroscopeReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGyroscopeReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGyroscopeReadingPrivate::QGyroscopeReadingPrivate(const
    QGyroscopeReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgyroscopereadingprivate.html

    Parameters
    ----------

    other : QGyroscopeReadingPrivate
      Passed on as a value: Qt reads the C++ QGyroscopeReadingPrivate, which
      stays Python's own.
    """
    #  QGyroscopeReadingPrivate::QGyroscopeReadingPrivate(const
    #      QGyroscopeReadingPrivate &other)
    self._noteCreation(QGyroscopeReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN24QGyroscopeReadingPrivateC1ERKS_',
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
