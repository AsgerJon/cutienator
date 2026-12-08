"""
QTexture2DArrayForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QTexture2DArrayForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTexture2DArrayForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTexture2DArrayForeign: a plain Python object
  standing in front of one C++ QTexture2DArrayForeign.

  C++ hands a QTexture2DArrayForeign around as a copy, so every C++
  QTexture2DArrayForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTexture2DArrayForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTexture2DArrayForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QTexture2DArrayForeign::qt_qmlMarker_extended()': one of Qt's
    own inner workings.
  - Qt's 'QTexture2DArrayForeign::~QTexture2DArrayForeign()': the destructor:
    Python removes its C++ QTexture2DArrayForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTexture2DArrayForeign is created at the first use, not by
    'QTexture2DArrayForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTexture2DArrayForeign back gives a copy the ritual
    made for Python, in a new cute QTexture2DArrayForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTexture2DArrayForeign'

  #  Qt's '~QTexture2DArrayForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QTexture2DArrayForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QTexture2DArrayForeignD1Ev'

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

  def __copy__(self) -> QTexture2DArrayForeign:
    """
    Gives a new QTexture2DArrayForeign made by Qt's copy constructor: a C++
    QTexture2DArrayForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QTexture2DArrayForeign(self)

  def __deepcopy__(self, memo: dict) -> QTexture2DArrayForeign:
    """As '__copy__': C++ copies a QTexture2DArrayForeign whole."""
    return QTexture2DArrayForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTexture2DArrayForeign::QTexture2DArrayForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexture2darrayforeign.html#QTexture2DArrayForeign
    """
    #  QTexture2DArrayForeign::QTexture2DArrayForeign()
    self._noteCreation(QTexture2DArrayForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN22QTexture2DArrayForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTexture2DArrayForeign) -> None:
    """
    Notes what was given, for Qt's
    'QTexture2DArrayForeign::QTexture2DArrayForeign(const
    QTexture2DArrayForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexture2darrayforeign.html#QTexture2DArrayForeign

    Parameters
    ----------

    other : QTexture2DArrayForeign
      Passed on as a value: Qt reads the C++ QTexture2DArrayForeign, which
      stays Python's own.
    """
    #  QTexture2DArrayForeign::QTexture2DArrayForeign(const
    #      QTexture2DArrayForeign &other)
    self._noteCreation(QTexture2DArrayForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN22QTexture2DArrayForeignC1ERKS_',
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
