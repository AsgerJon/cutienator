"""
QCuboidGeometryForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCuboidGeometryForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCuboidGeometryForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCuboidGeometryForeign: a plain Python object
  standing in front of one C++ QCuboidGeometryForeign.

  C++ hands a QCuboidGeometryForeign around as a copy, so every C++
  QCuboidGeometryForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCuboidGeometryForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QCuboidGeometryForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QCuboidGeometryForeign::~QCuboidGeometryForeign()': the destructor:
    Python removes its C++ QCuboidGeometryForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCuboidGeometryForeign is created at the first use, not by
    'QCuboidGeometryForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCuboidGeometryForeign back gives a copy the ritual
    made for Python, in a new cute QCuboidGeometryForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCuboidGeometryForeign'

  #  Qt's '~QCuboidGeometryForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QCuboidGeometryForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QCuboidGeometryForeignD1Ev'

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

  def __copy__(self) -> QCuboidGeometryForeign:
    """
    Gives a new QCuboidGeometryForeign made by Qt's copy constructor: a C++
    QCuboidGeometryForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QCuboidGeometryForeign(self)

  def __deepcopy__(self, memo: dict) -> QCuboidGeometryForeign:
    """As '__copy__': C++ copies a QCuboidGeometryForeign whole."""
    return QCuboidGeometryForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCuboidGeometryForeign::QCuboidGeometryForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcuboidgeometryforeign.html#QCuboidGeometryForeign
    """
    #  QCuboidGeometryForeign::QCuboidGeometryForeign()
    self._noteCreation(QCuboidGeometryForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN22QCuboidGeometryForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCuboidGeometryForeign) -> None:
    """
    Notes what was given, for Qt's
    'QCuboidGeometryForeign::QCuboidGeometryForeign(const
    QCuboidGeometryForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcuboidgeometryforeign.html#QCuboidGeometryForeign

    Parameters
    ----------

    other : QCuboidGeometryForeign
      Passed on as a value: Qt reads the C++ QCuboidGeometryForeign, which
      stays Python's own.
    """
    #  QCuboidGeometryForeign::QCuboidGeometryForeign(const
    #      QCuboidGeometryForeign &other)
    self._noteCreation(QCuboidGeometryForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN22QCuboidGeometryForeignC1ERKS_',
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
