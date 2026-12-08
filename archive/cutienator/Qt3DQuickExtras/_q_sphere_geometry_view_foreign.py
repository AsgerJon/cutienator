"""
QSphereGeometryViewForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSphereGeometryViewForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSphereGeometryViewForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSphereGeometryViewForeign: a plain Python object
  standing in front of one C++ QSphereGeometryViewForeign.

  C++ hands a QSphereGeometryViewForeign around as a copy, so every C++
  QSphereGeometryViewForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSphereGeometryViewForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSphereGeometryViewForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QSphereGeometryViewForeign::~QSphereGeometryViewForeign()': the
    destructor: Python removes its C++ QSphereGeometryViewForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QSphereGeometryViewForeign is created at the first use, not by
    'QSphereGeometryViewForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSphereGeometryViewForeign back gives a copy the
    ritual made for Python, in a new cute QSphereGeometryViewForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSphereGeometryViewForeign'

  #  Qt's '~QSphereGeometryViewForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QSphereGeometryViewForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSphereGeometryViewForeignD1Ev'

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

  def __copy__(self) -> QSphereGeometryViewForeign:
    """
    Gives a new QSphereGeometryViewForeign made by Qt's copy constructor: a
    C++ QSphereGeometryViewForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QSphereGeometryViewForeign(self)

  def __deepcopy__(self, memo: dict) -> QSphereGeometryViewForeign:
    """As '__copy__': C++ copies a QSphereGeometryViewForeign whole."""
    return QSphereGeometryViewForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSphereGeometryViewForeign::QSphereGeometryViewForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspheregeometryviewforeign.html
    """
    #  QSphereGeometryViewForeign::QSphereGeometryViewForeign()
    self._noteCreation(QSphereGeometryViewForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN26QSphereGeometryViewForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSphereGeometryViewForeign) -> None:
    """
    Notes what was given, for Qt's
    'QSphereGeometryViewForeign::QSphereGeometryViewForeign(const
    QSphereGeometryViewForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspheregeometryviewforeign.html

    Parameters
    ----------

    other : QSphereGeometryViewForeign
      Passed on as a value: Qt reads the C++ QSphereGeometryViewForeign,
      which stays Python's own.
    """
    #  QSphereGeometryViewForeign::QSphereGeometryViewForeign(const
    #      QSphereGeometryViewForeign &other)
    self._noteCreation(QSphereGeometryViewForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN26QSphereGeometryViewForeignC1ERKS_',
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
