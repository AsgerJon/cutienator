"""
QTiltReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qtiltsensor_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTiltReadingPrivate to be private: it declares the class in a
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


class QTiltReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTiltReadingPrivate: a plain Python object standing
  in front of one C++ QTiltReadingPrivate.

  C++ hands a QTiltReadingPrivate around as a copy, so every C++
  QTiltReadingPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTiltReadingPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QTiltReadingPrivate that
  Python can read are attributes, 2 in all: 'yRotation', 'xRotation'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTiltReadingPrivate::~QTiltReadingPrivate()': the destructor:
    Python removes its C++ QTiltReadingPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QTiltReadingPrivate is created at the first use, not by
    'QTiltReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTiltReadingPrivate back gives a copy the ritual made
    for Python, in a new cute QTiltReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTiltReadingPrivate'

  #  Qt's '~QTiltReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QTiltReadingPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QTiltReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTiltReadingPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  yRotation = Field()
  xRotation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @yRotation.GET
  def _getYRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QTiltReadingPrivate::yRotation'.
    """
    #  reads the data member qreal QTiltReadingPrivate::yRotation
    return self.uglySide.call('ritual_get_19QTiltReadingPrivate9yRotation')

  @xRotation.GET
  def _getXRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QTiltReadingPrivate::xRotation'.
    """
    #  reads the data member qreal QTiltReadingPrivate::xRotation
    return self.uglySide.call('ritual_get_19QTiltReadingPrivate9xRotation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @yRotation.SET
  def _setYRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTiltReadingPrivate::yRotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yRotation', value, int, float)
    #  writes the data member qreal QTiltReadingPrivate::yRotation
    self.uglySide.call('ritual_set_19QTiltReadingPrivate9yRotation', value)

  @xRotation.SET
  def _setXRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTiltReadingPrivate::xRotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xRotation', value, int, float)
    #  writes the data member qreal QTiltReadingPrivate::xRotation
    self.uglySide.call('ritual_set_19QTiltReadingPrivate9xRotation', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTiltReadingPrivate:
    """
    Gives a new QTiltReadingPrivate made by Qt's copy constructor: a C++
    QTiltReadingPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QTiltReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QTiltReadingPrivate:
    """As '__copy__': C++ copies a QTiltReadingPrivate whole."""
    return QTiltReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTiltReadingPrivate::QTiltReadingPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtiltreadingprivate.html#QTiltReadingPrivate
    """
    #  QTiltReadingPrivate::QTiltReadingPrivate()
    self._noteCreation(QTiltReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN19QTiltReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTiltReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QTiltReadingPrivate::QTiltReadingPrivate(const QTiltReadingPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtiltreadingprivate.html#QTiltReadingPrivate

    Parameters
    ----------

    other : QTiltReadingPrivate
      Passed on as a value: Qt reads the C++ QTiltReadingPrivate, which stays
      Python's own.
    """
    #  QTiltReadingPrivate::QTiltReadingPrivate(const QTiltReadingPrivate
    #      &other)
    self._noteCreation(QTiltReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN19QTiltReadingPrivateC1ERKS_',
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
