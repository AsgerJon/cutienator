"""
QSensorReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qsensor_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSensorReadingPrivate to be private: it declares the class in a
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


class QSensorReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSensorReadingPrivate: a plain Python object standing
  in front of one C++ QSensorReadingPrivate.

  C++ hands a QSensorReadingPrivate around as a copy, so every C++
  QSensorReadingPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSensorReadingPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSensorReadingPrivate
  that Python can read are attributes, 1 in all: 'timestamp'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSensorReadingPrivate::~QSensorReadingPrivate()': the destructor:
    Python removes its C++ QSensorReadingPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSensorReadingPrivate is created at the first use, not by
    'QSensorReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSensorReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QSensorReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSensorReadingPrivate'

  #  Qt's '~QSensorReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSensorReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSensorReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSensorReadingPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  timestamp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timestamp.GET
  def _getTimestamp(self) -> int:
    """
    Reads Qt's data member 'quint64 QSensorReadingPrivate::timestamp'.
    """
    #  reads the data member quint64 QSensorReadingPrivate::timestamp
    return self.uglySide.call('ritual_get_21QSensorReadingPrivate9timestamp')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timestamp.SET
  def _setTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QSensorReadingPrivate::timestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timestamp', value, int)
    #  writes the data member quint64 QSensorReadingPrivate::timestamp
    self.uglySide.call('ritual_set_21QSensorReadingPrivate9timestamp', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSensorReadingPrivate:
    """
    Gives a new QSensorReadingPrivate made by Qt's copy constructor: a C++
    QSensorReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSensorReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSensorReadingPrivate:
    """As '__copy__': C++ copies a QSensorReadingPrivate whole."""
    return QSensorReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSensorReadingPrivate::QSensorReadingPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsensorreadingprivate.html#QSensorReadingPrivate
    """
    #  QSensorReadingPrivate::QSensorReadingPrivate()
    self._noteCreation(QSensorReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN21QSensorReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSensorReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSensorReadingPrivate::QSensorReadingPrivate(const QSensorReadingPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsensorreadingprivate.html#QSensorReadingPrivate

    Parameters
    ----------

    other : QSensorReadingPrivate
      Passed on as a value: Qt reads the C++ QSensorReadingPrivate, which
      stays Python's own.
    """
    #  QSensorReadingPrivate::QSensorReadingPrivate(const
    #      QSensorReadingPrivate &other)
    self._noteCreation(QSensorReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN21QSensorReadingPrivateC1ERKS_',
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
