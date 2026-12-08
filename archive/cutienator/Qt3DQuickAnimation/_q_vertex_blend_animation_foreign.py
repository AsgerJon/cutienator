"""
QVertexBlendAnimationForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QVertexBlendAnimationForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QVertexBlendAnimationForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVertexBlendAnimationForeign: a plain Python object
  standing in front of one C++ QVertexBlendAnimationForeign.

  C++ hands a QVertexBlendAnimationForeign around as a copy, so every C++
  QVertexBlendAnimationForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QVertexBlendAnimationForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QVertexBlendAnimationForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QVertexBlendAnimationForeign::qt_qmlMarker_extended()': one of
    Qt's own inner workings.
  - Qt's 'QVertexBlendAnimationForeign::~QVertexBlendAnimationForeign()': the
    destructor: Python removes its C++ QVertexBlendAnimationForeign by it,
    and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QVertexBlendAnimationForeign is created at the first use, not by
    'QVertexBlendAnimationForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVertexBlendAnimationForeign back gives a copy the
    ritual made for Python, in a new cute QVertexBlendAnimationForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVertexBlendAnimationForeign'

  #  Qt's '~QVertexBlendAnimationForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QVertexBlendAnimationForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QVertexBlendAnimationForeignD1Ev'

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

  def __copy__(self) -> QVertexBlendAnimationForeign:
    """
    Gives a new QVertexBlendAnimationForeign made by Qt's copy constructor: a
    C++ QVertexBlendAnimationForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QVertexBlendAnimationForeign(self)

  def __deepcopy__(self, memo: dict) -> QVertexBlendAnimationForeign:
    """As '__copy__': C++ copies a QVertexBlendAnimationForeign whole."""
    return QVertexBlendAnimationForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVertexBlendAnimationForeign::QVertexBlendAnimationForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvertexblendanimationforeign.html
    """
    #  QVertexBlendAnimationForeign::QVertexBlendAnimationForeign()
    self._noteCreation(
        QVertexBlendAnimationForeign, lambda: Rituals.callFrom(
            'Qt3DQuickAnimation',
            'ritual_ZN28QVertexBlendAnimationForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QVertexBlendAnimationForeign) -> None:
    """
    Notes what was given, for Qt's
    'QVertexBlendAnimationForeign::QVertexBlendAnimationForeign(const
    QVertexBlendAnimationForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvertexblendanimationforeign.html

    Parameters
    ----------

    other : QVertexBlendAnimationForeign
      Passed on as a value: Qt reads the C++ QVertexBlendAnimationForeign,
      which stays Python's own.
    """
    #  QVertexBlendAnimationForeign::QVertexBlendAnimationForeign(const
    #      QVertexBlendAnimationForeign &other)
    self._noteCreation(
        QVertexBlendAnimationForeign, lambda: Rituals.callFrom(
            'Qt3DQuickAnimation',
            'ritual_ZN28QVertexBlendAnimationForeignC1ERKS_',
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
