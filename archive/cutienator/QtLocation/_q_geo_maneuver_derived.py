"""
QGeoManeuverDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeomaneuverderived_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoManeuverDerived to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QGeoManeuver


class QGeoManeuverDerived(QGeoManeuver):
  """
  The cute side of Qt's QGeoManeuverDerived: a plain Python object standing
  in front of one C++ QGeoManeuverDerived.

  It is built on the cute 'QGeoManeuver', as Qt's QGeoManeuverDerived is
  built on Qt's QGeoManeuver, and has everything that class has.

  C++ hands a QGeoManeuverDerived around as a copy, so every C++
  QGeoManeuverDerived behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGeoManeuverDerived yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoManeuverDerived::~QGeoManeuverDerived()': the destructor:
    Python removes its C++ QGeoManeuverDerived by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QGeoManeuverDerived is created at the first use, not by
    'QGeoManeuverDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoManeuverDerived back gives a copy the ritual made
    for Python, in a new cute QGeoManeuverDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoManeuverDerived'

  #  Qt's '~QGeoManeuverDerived()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoManeuverDerived behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QGeoManeuverDerivedD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoManeuverDerived:
    """
    Gives a new QGeoManeuverDerived made by Qt's copy constructor: a C++
    QGeoManeuverDerived of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoManeuverDerived(self)

  def __deepcopy__(self, memo: dict) -> QGeoManeuverDerived:
    """As '__copy__': C++ copies a QGeoManeuverDerived whole."""
    return QGeoManeuverDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoManeuverDerived::QGeoManeuverDerived()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverderived.html#QGeoManeuverDerived
    """
    #  QGeoManeuverDerived::QGeoManeuverDerived()
    self._noteCreation(QGeoManeuverDerived, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QGeoManeuverDerivedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoManeuverDerived) -> None:
    """
    Notes what was given, for Qt's
    'QGeoManeuverDerived::QGeoManeuverDerived(const QGeoManeuverDerived
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomaneuverderived.html#QGeoManeuverDerived

    Parameters
    ----------

    other : QGeoManeuverDerived
      Passed on as a value: Qt reads the C++ QGeoManeuverDerived, which stays
      Python's own.
    """
    #  QGeoManeuverDerived::QGeoManeuverDerived(const QGeoManeuverDerived
    #      &other)
    self._noteCreation(QGeoManeuverDerived, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QGeoManeuverDerivedC1ERKS_',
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
