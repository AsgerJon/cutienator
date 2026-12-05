"""
Qt3DCore::Quick::QEntityForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickforeign_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::Quick::QEntityForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QEntityForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::Quick::QEntityForeign: a plain Python
  object standing in front of one C++ Qt3DCore::Quick::QEntityForeign.

  C++ hands a Qt3DCore::Quick::QEntityForeign around as a copy, so every C++
  Qt3DCore::Quick::QEntityForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::Quick::QEntityForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Qt3DCore::Quick::QEntityForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'void Qt3DCore::Quick::QEntityForeign::qt_qmlMarker_extended()': one
    of Qt's own inner workings.
  - Qt's 'Qt3DCore::Quick::QEntityForeign::~QEntityForeign()': the
    destructor: Python removes its C++ Qt3DCore::Quick::QEntityForeign by it,
    and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::Quick::QEntityForeign is created at the first use, not
    by 'Qt3DCore::Quick::QEntityForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::Quick::QEntityForeign back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::Quick::QEntityForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Quick::QEntityForeign'

  #  Qt's '~Qt3DCore::Quick::QEntityForeign()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DCore::Quick::QEntityForeign behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore5Quick14QEntityForeignD1Ev'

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

  def __copy__(self) -> QEntityForeign:
    """
    Gives a new Qt3DCore::Quick::QEntityForeign made by Qt's copy
    constructor: a C++ Qt3DCore::Quick::QEntityForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QEntityForeign(self)

  def __deepcopy__(self, memo: dict) -> QEntityForeign:
    """As '__copy__': C++ copies a Qt3DCore::Quick::QEntityForeign whole."""
    return QEntityForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QEntityForeign::QEntityForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qentityforeign.html#QEntityForeign
    """
    #  Qt3DCore::Quick::QEntityForeign::QEntityForeign()
    self._noteCreation(QEntityForeign, lambda: Rituals.callFrom(
        'Qt3DQuick', 'ritual_ZN8Qt3DCore5Quick14QEntityForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QEntityForeign) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QEntityForeign::QEntityForeign(const
    Qt3DCore::Quick::QEntityForeign &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qentityforeign.html#QEntityForeign

    Parameters
    ----------

    other : QEntityForeign
      Passed on as a value: Qt reads the C++ Qt3DCore::Quick::QEntityForeign,
      which stays Python's own.
    """
    #  Qt3DCore::Quick::QEntityForeign::QEntityForeign(const
    #      Qt3DCore::Quick::QEntityForeign &other)
    self._noteCreation(QEntityForeign, lambda: Rituals.callFrom(
        'Qt3DQuick', 'ritual_ZN8Qt3DCore5Quick14QEntityForeignC1ERKS1_',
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
