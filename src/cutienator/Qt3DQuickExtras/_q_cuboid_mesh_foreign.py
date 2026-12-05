"""
QCuboidMeshForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCuboidMeshForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCuboidMeshForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCuboidMeshForeign: a plain Python object standing in
  front of one C++ QCuboidMeshForeign.

  C++ hands a QCuboidMeshForeign around as a copy, so every C++
  QCuboidMeshForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCuboidMeshForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QCuboidMeshForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QCuboidMeshForeign::~QCuboidMeshForeign()': the destructor: Python
    removes its C++ QCuboidMeshForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCuboidMeshForeign is created at the first use, not by
    'QCuboidMeshForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCuboidMeshForeign back gives a copy the ritual made
    for Python, in a new cute QCuboidMeshForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCuboidMeshForeign'

  #  Qt's '~QCuboidMeshForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QCuboidMeshForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QCuboidMeshForeignD1Ev'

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

  def __copy__(self) -> QCuboidMeshForeign:
    """
    Gives a new QCuboidMeshForeign made by Qt's copy constructor: a C++
    QCuboidMeshForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QCuboidMeshForeign(self)

  def __deepcopy__(self, memo: dict) -> QCuboidMeshForeign:
    """As '__copy__': C++ copies a QCuboidMeshForeign whole."""
    return QCuboidMeshForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCuboidMeshForeign::QCuboidMeshForeign()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcuboidmeshforeign.html#QCuboidMeshForeign
    """
    #  QCuboidMeshForeign::QCuboidMeshForeign()
    self._noteCreation(QCuboidMeshForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN18QCuboidMeshForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCuboidMeshForeign) -> None:
    """
    Notes what was given, for Qt's
    'QCuboidMeshForeign::QCuboidMeshForeign(const QCuboidMeshForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcuboidmeshforeign.html#QCuboidMeshForeign

    Parameters
    ----------

    other : QCuboidMeshForeign
      Passed on as a value: Qt reads the C++ QCuboidMeshForeign, which stays
      Python's own.
    """
    #  QCuboidMeshForeign::QCuboidMeshForeign(const QCuboidMeshForeign
    #      &other)
    self._noteCreation(QCuboidMeshForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN18QCuboidMeshForeignC1ERKS_',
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
