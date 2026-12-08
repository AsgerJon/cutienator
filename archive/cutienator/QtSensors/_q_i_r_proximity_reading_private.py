"""
QIRProximityReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qirproximitysensor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QIRProximityReadingPrivate to be private: it declares the class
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


class QIRProximityReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIRProximityReadingPrivate: a plain Python object
  standing in front of one C++ QIRProximityReadingPrivate.

  C++ hands a QIRProximityReadingPrivate around as a copy, so every C++
  QIRProximityReadingPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QIRProximityReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QIRProximityReadingPrivate that Python can read are attributes, 1 in all:
  'reflectance'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIRProximityReadingPrivate::~QIRProximityReadingPrivate()': the
    destructor: Python removes its C++ QIRProximityReadingPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QIRProximityReadingPrivate is created at the first use, not by
    'QIRProximityReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIRProximityReadingPrivate back gives a copy the
    ritual made for Python, in a new cute QIRProximityReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIRProximityReadingPrivate'

  #  Qt's '~QIRProximityReadingPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QIRProximityReadingPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QIRProximityReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIRProximityReadingPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  reflectance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectance.GET
  def _getReflectance(self) -> float:
    """
    Reads Qt's data member 'qreal QIRProximityReadingPrivate::reflectance'.
    """
    #  reads the data member qreal QIRProximityReadingPrivate::reflectance
    return self.uglySide.call(
        'ritual_get_26QIRProximityReadingPrivate11reflectance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectance.SET
  def _setReflectance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QIRProximityReadingPrivate::reflectance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('reflectance', value, int, float)
    #  writes the data member qreal QIRProximityReadingPrivate::reflectance
    self.uglySide.call(
        'ritual_set_26QIRProximityReadingPrivate11reflectance', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIRProximityReadingPrivate:
    """
    Gives a new QIRProximityReadingPrivate made by Qt's copy constructor: a
    C++ QIRProximityReadingPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QIRProximityReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QIRProximityReadingPrivate:
    """As '__copy__': C++ copies a QIRProximityReadingPrivate whole."""
    return QIRProximityReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QIRProximityReadingPrivate::QIRProximityReadingPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qirproximityreadingprivate.html
    """
    #  QIRProximityReadingPrivate::QIRProximityReadingPrivate()
    self._noteCreation(QIRProximityReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN26QIRProximityReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIRProximityReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QIRProximityReadingPrivate::QIRProximityReadingPrivate(const
    QIRProximityReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qirproximityreadingprivate.html

    Parameters
    ----------

    other : QIRProximityReadingPrivate
      Passed on as a value: Qt reads the C++ QIRProximityReadingPrivate,
      which stays Python's own.
    """
    #  QIRProximityReadingPrivate::QIRProximityReadingPrivate(const
    #      QIRProximityReadingPrivate &other)
    self._noteCreation(QIRProximityReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN26QIRProximityReadingPrivateC1ERKS_',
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
