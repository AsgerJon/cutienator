"""
QText2DEntityForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QText2DEntityForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QText2DEntityForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QText2DEntityForeign: a plain Python object standing
  in front of one C++ QText2DEntityForeign.

  C++ hands a QText2DEntityForeign around as a copy, so every C++
  QText2DEntityForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QText2DEntityForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QText2DEntityForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'QText2DEntityForeign::~QText2DEntityForeign()': the destructor:
    Python removes its C++ QText2DEntityForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QText2DEntityForeign is created at the first use, not by
    'QText2DEntityForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QText2DEntityForeign back gives a copy the ritual
    made for Python, in a new cute QText2DEntityForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QText2DEntityForeign'

  #  Qt's '~QText2DEntityForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QText2DEntityForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QText2DEntityForeignD1Ev'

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

  def __copy__(self) -> QText2DEntityForeign:
    """
    Gives a new QText2DEntityForeign made by Qt's copy constructor: a C++
    QText2DEntityForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QText2DEntityForeign(self)

  def __deepcopy__(self, memo: dict) -> QText2DEntityForeign:
    """As '__copy__': C++ copies a QText2DEntityForeign whole."""
    return QText2DEntityForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QText2DEntityForeign::QText2DEntityForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtext2dentityforeign.html#QText2DEntityForeign
    """
    #  QText2DEntityForeign::QText2DEntityForeign()
    self._noteCreation(QText2DEntityForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN20QText2DEntityForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QText2DEntityForeign) -> None:
    """
    Notes what was given, for Qt's
    'QText2DEntityForeign::QText2DEntityForeign(const QText2DEntityForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtext2dentityforeign.html#QText2DEntityForeign

    Parameters
    ----------

    other : QText2DEntityForeign
      Passed on as a value: Qt reads the C++ QText2DEntityForeign, which
      stays Python's own.
    """
    #  QText2DEntityForeign::QText2DEntityForeign(const QText2DEntityForeign
    #      &other)
    self._noteCreation(QText2DEntityForeign, lambda: Rituals.callFrom(
        'Qt3DQuickExtras', 'ritual_ZN20QText2DEntityForeignC1ERKS_',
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
