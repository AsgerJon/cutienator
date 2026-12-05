"""
QMorphingAnimationForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QMorphingAnimationForeign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMorphingAnimationForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMorphingAnimationForeign: a plain Python object
  standing in front of one C++ QMorphingAnimationForeign.

  C++ hands a QMorphingAnimationForeign around as a copy, so every C++
  QMorphingAnimationForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QMorphingAnimationForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QMorphingAnimationForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QMorphingAnimationForeign::qt_qmlMarker_extended()': one of
    Qt's own inner workings.
  - Qt's 'QMorphingAnimationForeign::~QMorphingAnimationForeign()': the
    destructor: Python removes its C++ QMorphingAnimationForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QMorphingAnimationForeign is created at the first use, not by
    'QMorphingAnimationForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMorphingAnimationForeign back gives a copy the
    ritual made for Python, in a new cute QMorphingAnimationForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMorphingAnimationForeign'

  #  Qt's '~QMorphingAnimationForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QMorphingAnimationForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QMorphingAnimationForeignD1Ev'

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

  def __copy__(self) -> QMorphingAnimationForeign:
    """
    Gives a new QMorphingAnimationForeign made by Qt's copy constructor: a
    C++ QMorphingAnimationForeign of its own, which Python owns, holding what
    this one holds.
    """
    return QMorphingAnimationForeign(self)

  def __deepcopy__(self, memo: dict) -> QMorphingAnimationForeign:
    """As '__copy__': C++ copies a QMorphingAnimationForeign whole."""
    return QMorphingAnimationForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMorphingAnimationForeign::QMorphingAnimationForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmorphinganimationforeign.html
    """
    #  QMorphingAnimationForeign::QMorphingAnimationForeign()
    self._noteCreation(QMorphingAnimationForeign, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation', 'ritual_ZN25QMorphingAnimationForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMorphingAnimationForeign) -> None:
    """
    Notes what was given, for Qt's
    'QMorphingAnimationForeign::QMorphingAnimationForeign(const
    QMorphingAnimationForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmorphinganimationforeign.html

    Parameters
    ----------

    other : QMorphingAnimationForeign
      Passed on as a value: Qt reads the C++ QMorphingAnimationForeign, which
      stays Python's own.
    """
    #  QMorphingAnimationForeign::QMorphingAnimationForeign(const
    #      QMorphingAnimationForeign &other)
    self._noteCreation(QMorphingAnimationForeign, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation', 'ritual_ZN25QMorphingAnimationForeignC1ERKS_',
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
