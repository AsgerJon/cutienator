"""
QAmbientTemperatureReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qambienttemperaturesensor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAmbientTemperatureReadingPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAmbientTemperatureReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAmbientTemperatureReadingPrivate: a plain Python
  object standing in front of one C++ QAmbientTemperatureReadingPrivate.

  C++ hands a QAmbientTemperatureReadingPrivate around as a copy, so every
  C++ QAmbientTemperatureReadingPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QAmbientTemperatureReadingPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAmbientTemperatureReadingPrivate that Python can read are attributes, 1 in
  all: 'temperature'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAmbientTemperatureReadingPrivate::~QAmbientTemperatureReadingPrivate(
    )': the destructor: Python removes its C++
    QAmbientTemperatureReadingPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAmbientTemperatureReadingPrivate is created at the first use,
    not by 'QAmbientTemperatureReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAmbientTemperatureReadingPrivate back gives a copy
    the ritual made for Python, in a new cute
    QAmbientTemperatureReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAmbientTemperatureReadingPrivate'

  #  Qt's '~QAmbientTemperatureReadingPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QAmbientTemperatureReadingPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QAmbientTemperatureReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAmbientTemperatureReadingPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  temperature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @temperature.GET
  def _getTemperature(self) -> float:
    """
    Reads Qt's data member 'qreal
    QAmbientTemperatureReadingPrivate::temperature'.
    """
    #  reads the data member qreal
    #      QAmbientTemperatureReadingPrivate::temperature
    return self.uglySide.call(
        'ritual_get_33QAmbientTemperatureReadingPrivate11temperature',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @temperature.SET
  def _setTemperature(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QAmbientTemperatureReadingPrivate::temperature'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('temperature', value, int, float)
    #  writes the data member qreal
    #      QAmbientTemperatureReadingPrivate::temperature
    self.uglySide.call(
        'ritual_set_33QAmbientTemperatureReadingPrivate11temperature', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAmbientTemperatureReadingPrivate:
    """
    Gives a new QAmbientTemperatureReadingPrivate made by Qt's copy
    constructor: a C++ QAmbientTemperatureReadingPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QAmbientTemperatureReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QAmbientTemperatureReadingPrivate:
    """As '__copy__': C++ copies a QAmbientTemperatureReadingPrivate whole."""
    return QAmbientTemperatureReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAmbientTemperatureReadingPrivate::QAmbientTemperatureReadingPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qambienttemperaturereadingprivate.html
    """
    #  QAmbientTemperatureReadingPrivate::QAmbientTemperatureReadingPrivate()
    self._noteCreation(
        QAmbientTemperatureReadingPrivate, lambda: Rituals.callFrom(
            'QtSensors', 'ritual_ZN33QAmbientTemperatureReadingPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAmbientTemperatureReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAmbientTemperatureReadingPrivate::QAmbientTemperatureReadingPrivate(
    const QAmbientTemperatureReadingPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qambienttemperaturereadingprivate.html

    Parameters
    ----------

    other : QAmbientTemperatureReadingPrivate
      Passed on as a value: Qt reads the C++
      QAmbientTemperatureReadingPrivate, which stays Python's own.
    """
    #  QAmbientTemperatureReadingPrivate::
    #      QAmbientTemperatureReadingPrivate(const
    #      QAmbientTemperatureReadingPrivate &other)
    self._noteCreation(
        QAmbientTemperatureReadingPrivate, lambda: Rituals.callFrom(
            'QtSensors',
            'ritual_ZN33QAmbientTemperatureReadingPrivateC1ERKS_',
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
