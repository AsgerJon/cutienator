"""
Qt3DRender::Quick::QScene2dForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qscene2d_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Quick::QScene2dForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QScene2dForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Quick::QScene2dForeign: a plain Python
  object standing in front of one C++ Qt3DRender::Quick::QScene2dForeign.

  C++ hands a Qt3DRender::Quick::QScene2dForeign around as a copy, so every
  C++ Qt3DRender::Quick::QScene2dForeign behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Quick::QScene2dForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Qt3DRender::Quick::QScene2dForeign::qt_qmlMarker_foreign()':
    one of Qt's own inner workings.
  - Qt's 'void Qt3DRender::Quick::QScene2dForeign::qt_qmlMarker_extended()':
    one of Qt's own inner workings.
  - Qt's 'Qt3DRender::Quick::QScene2dForeign::~QScene2dForeign()': the
    destructor: Python removes its C++ Qt3DRender::Quick::QScene2dForeign by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::Quick::QScene2dForeign is created at the first use,
    not by 'Qt3DRender::Quick::QScene2dForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Quick::QScene2dForeign back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Quick::QScene2dForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Quick::QScene2dForeign'

  #  Qt's '~Qt3DRender::Quick::QScene2dForeign()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Quick::QScene2dForeign
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender5Quick15QScene2dForeignD1Ev'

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

  def __copy__(self) -> QScene2dForeign:
    """
    Gives a new Qt3DRender::Quick::QScene2dForeign made by Qt's copy
    constructor: a C++ Qt3DRender::Quick::QScene2dForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QScene2dForeign(self)

  def __deepcopy__(self, memo: dict) -> QScene2dForeign:
    """As '__copy__': C++ copies a Qt3DRender::Quick::QScene2dForeign whole."""
    return QScene2dForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Quick::QScene2dForeign::QScene2dForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-qscene2dforeign.html
    """
    #  Qt3DRender::Quick::QScene2dForeign::QScene2dForeign()
    self._noteCreation(QScene2dForeign, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D',
        'ritual_ZN10Qt3DRender5Quick15QScene2dForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScene2dForeign) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Quick::QScene2dForeign::QScene2dForeign(const
    Qt3DRender::Quick::QScene2dForeign &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-qscene2dforeign.html

    Parameters
    ----------

    other : QScene2dForeign
      Passed on as a value: Qt reads the C++
      Qt3DRender::Quick::QScene2dForeign, which stays Python's own.
    """
    #  Qt3DRender::Quick::QScene2dForeign::QScene2dForeign(const
    #      Qt3DRender::Quick::QScene2dForeign &other)
    self._noteCreation(QScene2dForeign, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D',
        'ritual_ZN10Qt3DRender5Quick15QScene2dForeignC1ERKS1_',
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
