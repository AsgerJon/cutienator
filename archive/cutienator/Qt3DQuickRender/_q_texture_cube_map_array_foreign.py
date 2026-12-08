"""
QTextureCubeMapArrayForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QTextureCubeMapArrayForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTextureCubeMapArrayForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextureCubeMapArrayForeign: a plain Python object
  standing in front of one C++ QTextureCubeMapArrayForeign.

  C++ hands a QTextureCubeMapArrayForeign around as a copy, so every C++
  QTextureCubeMapArrayForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QTextureCubeMapArrayForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTextureCubeMapArrayForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QTextureCubeMapArrayForeign::qt_qmlMarker_extended()': one of
    Qt's own inner workings.
  - Qt's 'QTextureCubeMapArrayForeign::~QTextureCubeMapArrayForeign()': the
    destructor: Python removes its C++ QTextureCubeMapArrayForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTextureCubeMapArrayForeign is created at the first use, not by
    'QTextureCubeMapArrayForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextureCubeMapArrayForeign back gives a copy the
    ritual made for Python, in a new cute QTextureCubeMapArrayForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextureCubeMapArrayForeign'

  #  Qt's '~QTextureCubeMapArrayForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QTextureCubeMapArrayForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QTextureCubeMapArrayForeignD1Ev'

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

  def __copy__(self) -> QTextureCubeMapArrayForeign:
    """
    Gives a new QTextureCubeMapArrayForeign made by Qt's copy constructor: a
    C++ QTextureCubeMapArrayForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QTextureCubeMapArrayForeign(self)

  def __deepcopy__(self, memo: dict) -> QTextureCubeMapArrayForeign:
    """As '__copy__': C++ copies a QTextureCubeMapArrayForeign whole."""
    return QTextureCubeMapArrayForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTextureCubeMapArrayForeign::QTextureCubeMapArrayForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturecubemaparrayforeign.html
    """
    #  QTextureCubeMapArrayForeign::QTextureCubeMapArrayForeign()
    self._noteCreation(QTextureCubeMapArrayForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN27QTextureCubeMapArrayForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextureCubeMapArrayForeign) -> None:
    """
    Notes what was given, for Qt's
    'QTextureCubeMapArrayForeign::QTextureCubeMapArrayForeign(const
    QTextureCubeMapArrayForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturecubemaparrayforeign.html

    Parameters
    ----------

    other : QTextureCubeMapArrayForeign
      Passed on as a value: Qt reads the C++ QTextureCubeMapArrayForeign,
      which stays Python's own.
    """
    #  QTextureCubeMapArrayForeign::QTextureCubeMapArrayForeign(const
    #      QTextureCubeMapArrayForeign &other)
    self._noteCreation(QTextureCubeMapArrayForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN27QTextureCubeMapArrayForeignC1ERKS_',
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
