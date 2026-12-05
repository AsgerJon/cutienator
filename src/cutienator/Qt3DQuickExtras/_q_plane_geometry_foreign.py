"""
QPlaneGeometryForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QPlaneGeometryForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QPlaneGeometryForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlaneGeometryForeign: a plain Python object standing
  in front of one C++ QPlaneGeometryForeign.

  C++ hands a QPlaneGeometryForeign around as a copy, so every C++
  QPlaneGeometryForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPlaneGeometryForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QPlaneGeometryForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QPlaneGeometryForeign::~QPlaneGeometryForeign()': the destructor:
    Python removes its C++ QPlaneGeometryForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QPlaneGeometryForeign is created at the first use, not by
    'QPlaneGeometryForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaneGeometryForeign back gives a copy the ritual
    made for Python, in a new cute QPlaneGeometryForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaneGeometryForeign'

  #  Qt's '~QPlaneGeometryForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QPlaneGeometryForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPlaneGeometryForeignD1Ev'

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

  def __copy__(self) -> QPlaneGeometryForeign:
    """
    Gives a new QPlaneGeometryForeign made by Qt's copy constructor: a C++
    QPlaneGeometryForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QPlaneGeometryForeign(self)

  def __deepcopy__(self, memo: dict) -> QPlaneGeometryForeign:
    """As '__copy__': C++ copies a QPlaneGeometryForeign whole."""
    return QPlaneGeometryForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaneGeometryForeign::QPlaneGeometryForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplanegeometryforeign.html#QPlaneGeometryForeign
    """
    #  QPlaneGeometryForeign::QPlaneGeometryForeign()
    self._noteCreation(QPlaneGeometryForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN21QPlaneGeometryForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaneGeometryForeign) -> None:
    """
    Notes what was given, for Qt's
    'QPlaneGeometryForeign::QPlaneGeometryForeign(const QPlaneGeometryForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplanegeometryforeign.html#QPlaneGeometryForeign

    Parameters
    ----------

    other : QPlaneGeometryForeign
      Passed on as a value: Qt reads the C++ QPlaneGeometryForeign, which
      stays Python's own.
    """
    #  QPlaneGeometryForeign::QPlaneGeometryForeign(const
    #      QPlaneGeometryForeign &other)
    self._noteCreation(QPlaneGeometryForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN21QPlaneGeometryForeignC1ERKS_',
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
