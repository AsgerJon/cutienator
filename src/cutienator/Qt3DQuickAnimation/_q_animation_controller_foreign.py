"""
QAnimationControllerForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAnimationControllerForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAnimationControllerForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAnimationControllerForeign: a plain Python object
  standing in front of one C++ QAnimationControllerForeign.

  C++ hands a QAnimationControllerForeign around as a copy, so every C++
  QAnimationControllerForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QAnimationControllerForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QAnimationControllerForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QAnimationControllerForeign::qt_qmlMarker_extended()': one of
    Qt's own inner workings.
  - Qt's 'QAnimationControllerForeign::~QAnimationControllerForeign()': the
    destructor: Python removes its C++ QAnimationControllerForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QAnimationControllerForeign is created at the first use, not by
    'QAnimationControllerForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAnimationControllerForeign back gives a copy the
    ritual made for Python, in a new cute QAnimationControllerForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAnimationControllerForeign'

  #  Qt's '~QAnimationControllerForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QAnimationControllerForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QAnimationControllerForeignD1Ev'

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

  def __copy__(self) -> QAnimationControllerForeign:
    """
    Gives a new QAnimationControllerForeign made by Qt's copy constructor: a
    C++ QAnimationControllerForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QAnimationControllerForeign(self)

  def __deepcopy__(self, memo: dict) -> QAnimationControllerForeign:
    """As '__copy__': C++ copies a QAnimationControllerForeign whole."""
    return QAnimationControllerForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAnimationControllerForeign::QAnimationControllerForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationcontrollerforeign.html
    """
    #  QAnimationControllerForeign::QAnimationControllerForeign()
    self._noteCreation(QAnimationControllerForeign, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation', 'ritual_ZN27QAnimationControllerForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAnimationControllerForeign) -> None:
    """
    Notes what was given, for Qt's
    'QAnimationControllerForeign::QAnimationControllerForeign(const
    QAnimationControllerForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationcontrollerforeign.html

    Parameters
    ----------

    other : QAnimationControllerForeign
      Passed on as a value: Qt reads the C++ QAnimationControllerForeign,
      which stays Python's own.
    """
    #  QAnimationControllerForeign::QAnimationControllerForeign(const
    #      QAnimationControllerForeign &other)
    self._noteCreation(QAnimationControllerForeign, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation',
        'ritual_ZN27QAnimationControllerForeignC1ERKS_',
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
