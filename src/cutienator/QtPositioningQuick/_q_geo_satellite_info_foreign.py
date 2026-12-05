"""
QGeoSatelliteInfoForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QGeoSatelliteInfoForeign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoSatelliteInfoForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoSatelliteInfoForeign: a plain Python object
  standing in front of one C++ QGeoSatelliteInfoForeign.

  C++ hands a QGeoSatelliteInfoForeign around as a copy, so every C++
  QGeoSatelliteInfoForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGeoSatelliteInfoForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QGeoSatelliteInfoForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QGeoSatelliteInfoForeign::~QGeoSatelliteInfoForeign()': the
    destructor: Python removes its C++ QGeoSatelliteInfoForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QGeoSatelliteInfoForeign is created at the first use, not by
    'QGeoSatelliteInfoForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoSatelliteInfoForeign back gives a copy the ritual
    made for Python, in a new cute QGeoSatelliteInfoForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoSatelliteInfoForeign'

  #  Qt's '~QGeoSatelliteInfoForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoSatelliteInfoForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGeoSatelliteInfoForeignD1Ev'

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

  def __copy__(self) -> QGeoSatelliteInfoForeign:
    """
    Gives a new QGeoSatelliteInfoForeign made by Qt's copy constructor: a C++
    QGeoSatelliteInfoForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoSatelliteInfoForeign(self)

  def __deepcopy__(self, memo: dict) -> QGeoSatelliteInfoForeign:
    """As '__copy__': C++ copies a QGeoSatelliteInfoForeign whole."""
    return QGeoSatelliteInfoForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoSatelliteInfoForeign::QGeoSatelliteInfoForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeosatelliteinfoforeign.html
    """
    #  QGeoSatelliteInfoForeign::QGeoSatelliteInfoForeign()
    self._noteCreation(QGeoSatelliteInfoForeign, lambda: Rituals.callFrom(
        'QtPositioningQuick', 'ritual_ZN24QGeoSatelliteInfoForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoSatelliteInfoForeign) -> None:
    """
    Notes what was given, for Qt's
    'QGeoSatelliteInfoForeign::QGeoSatelliteInfoForeign(const
    QGeoSatelliteInfoForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeosatelliteinfoforeign.html

    Parameters
    ----------

    other : QGeoSatelliteInfoForeign
      Passed on as a value: Qt reads the C++ QGeoSatelliteInfoForeign, which
      stays Python's own.
    """
    #  QGeoSatelliteInfoForeign::QGeoSatelliteInfoForeign(const
    #      QGeoSatelliteInfoForeign &other)
    self._noteCreation(QGeoSatelliteInfoForeign, lambda: Rituals.callFrom(
        'QtPositioningQuick', 'ritual_ZN24QGeoSatelliteInfoForeignC1ERKS_',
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
