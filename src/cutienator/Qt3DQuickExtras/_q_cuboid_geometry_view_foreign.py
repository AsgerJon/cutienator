"""
QCuboidGeometryViewForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCuboidGeometryViewForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCuboidGeometryViewForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCuboidGeometryViewForeign: a plain Python object
  standing in front of one C++ QCuboidGeometryViewForeign.

  C++ hands a QCuboidGeometryViewForeign around as a copy, so every C++
  QCuboidGeometryViewForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QCuboidGeometryViewForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QCuboidGeometryViewForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QCuboidGeometryViewForeign::~QCuboidGeometryViewForeign()': the
    destructor: Python removes its C++ QCuboidGeometryViewForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCuboidGeometryViewForeign is created at the first use, not by
    'QCuboidGeometryViewForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCuboidGeometryViewForeign back gives a copy the
    ritual made for Python, in a new cute QCuboidGeometryViewForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCuboidGeometryViewForeign'

  #  Qt's '~QCuboidGeometryViewForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QCuboidGeometryViewForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QCuboidGeometryViewForeignD1Ev'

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

  def __copy__(self) -> QCuboidGeometryViewForeign:
    """
    Gives a new QCuboidGeometryViewForeign made by Qt's copy constructor: a
    C++ QCuboidGeometryViewForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QCuboidGeometryViewForeign(self)

  def __deepcopy__(self, memo: dict) -> QCuboidGeometryViewForeign:
    """As '__copy__': C++ copies a QCuboidGeometryViewForeign whole."""
    return QCuboidGeometryViewForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCuboidGeometryViewForeign::QCuboidGeometryViewForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcuboidgeometryviewforeign.html
    """
    #  QCuboidGeometryViewForeign::QCuboidGeometryViewForeign()
    self._noteCreation(QCuboidGeometryViewForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN26QCuboidGeometryViewForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCuboidGeometryViewForeign) -> None:
    """
    Notes what was given, for Qt's
    'QCuboidGeometryViewForeign::QCuboidGeometryViewForeign(const
    QCuboidGeometryViewForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcuboidgeometryviewforeign.html

    Parameters
    ----------

    other : QCuboidGeometryViewForeign
      Passed on as a value: Qt reads the C++ QCuboidGeometryViewForeign,
      which stays Python's own.
    """
    #  QCuboidGeometryViewForeign::QCuboidGeometryViewForeign(const
    #      QCuboidGeometryViewForeign &other)
    self._noteCreation(QCuboidGeometryViewForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN26QCuboidGeometryViewForeignC1ERKS_',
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
