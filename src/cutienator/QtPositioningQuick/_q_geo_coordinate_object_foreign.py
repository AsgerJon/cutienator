"""
QGeoCoordinateObjectForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QGeoCoordinateObjectForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoCoordinateObjectForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCoordinateObjectForeign: a plain Python object
  standing in front of one C++ QGeoCoordinateObjectForeign.

  C++ hands a QGeoCoordinateObjectForeign around as a copy, so every C++
  QGeoCoordinateObjectForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QGeoCoordinateObjectForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QGeoCoordinateObjectForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QGeoCoordinateObjectForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'QGeoCoordinateObjectForeign::~QGeoCoordinateObjectForeign()': the
    destructor: Python removes its C++ QGeoCoordinateObjectForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QGeoCoordinateObjectForeign is created at the first use, not by
    'QGeoCoordinateObjectForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoCoordinateObjectForeign back gives a copy the
    ritual made for Python, in a new cute QGeoCoordinateObjectForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoCoordinateObjectForeign'

  #  Qt's '~QGeoCoordinateObjectForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QGeoCoordinateObjectForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QGeoCoordinateObjectForeignD1Ev'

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

  def __copy__(self) -> QGeoCoordinateObjectForeign:
    """
    Gives a new QGeoCoordinateObjectForeign made by Qt's copy constructor: a
    C++ QGeoCoordinateObjectForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QGeoCoordinateObjectForeign(self)

  def __deepcopy__(self, memo: dict) -> QGeoCoordinateObjectForeign:
    """As '__copy__': C++ copies a QGeoCoordinateObjectForeign whole."""
    return QGeoCoordinateObjectForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCoordinateObjectForeign::QGeoCoordinateObjectForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocoordinateobjectforeign.html
    """
    #  QGeoCoordinateObjectForeign::QGeoCoordinateObjectForeign()
    self._noteCreation(QGeoCoordinateObjectForeign, lambda: Rituals.call(
        'ritual_ZN27QGeoCoordinateObjectForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoCoordinateObjectForeign) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCoordinateObjectForeign::QGeoCoordinateObjectForeign(const
    QGeoCoordinateObjectForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocoordinateobjectforeign.html

    Parameters
    ----------

    other : QGeoCoordinateObjectForeign
      Passed on as a value: Qt reads the C++ QGeoCoordinateObjectForeign,
      which stays Python's own.
    """
    #  QGeoCoordinateObjectForeign::QGeoCoordinateObjectForeign(const
    #      QGeoCoordinateObjectForeign &other)
    self._noteCreation(QGeoCoordinateObjectForeign, lambda: Rituals.call(
        'ritual_ZN27QGeoCoordinateObjectForeignC1ERKS_',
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
