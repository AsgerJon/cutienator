"""
QGeoPolygonForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QGeoPolygonForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoPolygonForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoPolygonForeign: a plain Python object standing in
  front of one C++ QGeoPolygonForeign.

  C++ hands a QGeoPolygonForeign around as a copy, so every C++
  QGeoPolygonForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGeoPolygonForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QGeoPolygonForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QGeoPolygonForeign::~QGeoPolygonForeign()': the destructor: Python
    removes its C++ QGeoPolygonForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QGeoPolygonForeign is created at the first use, not by
    'QGeoPolygonForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoPolygonForeign back gives a copy the ritual made
    for Python, in a new cute QGeoPolygonForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPolygonForeign'

  #  Qt's '~QGeoPolygonForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QGeoPolygonForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGeoPolygonForeignD1Ev'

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

  def __copy__(self) -> QGeoPolygonForeign:
    """
    Gives a new QGeoPolygonForeign made by Qt's copy constructor: a C++
    QGeoPolygonForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoPolygonForeign(self)

  def __deepcopy__(self, memo: dict) -> QGeoPolygonForeign:
    """As '__copy__': C++ copies a QGeoPolygonForeign whole."""
    return QGeoPolygonForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPolygonForeign::QGeoPolygonForeign()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonforeign.html#QGeoPolygonForeign
    """
    #  QGeoPolygonForeign::QGeoPolygonForeign()
    self._noteCreation(QGeoPolygonForeign, lambda: Rituals.callFrom(
        'QtPositioningQuick', 'ritual_ZN18QGeoPolygonForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoPolygonForeign) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPolygonForeign::QGeoPolygonForeign(const QGeoPolygonForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonforeign.html#QGeoPolygonForeign

    Parameters
    ----------

    other : QGeoPolygonForeign
      Passed on as a value: Qt reads the C++ QGeoPolygonForeign, which stays
      Python's own.
    """
    #  QGeoPolygonForeign::QGeoPolygonForeign(const QGeoPolygonForeign
    #      &other)
    self._noteCreation(QGeoPolygonForeign, lambda: Rituals.callFrom(
        'QtPositioningQuick', 'ritual_ZN18QGeoPolygonForeignC1ERKS_',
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
