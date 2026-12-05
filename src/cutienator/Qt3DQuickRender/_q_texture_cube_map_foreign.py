"""
QTextureCubeMapForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QTextureCubeMapForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTextureCubeMapForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextureCubeMapForeign: a plain Python object
  standing in front of one C++ QTextureCubeMapForeign.

  C++ hands a QTextureCubeMapForeign around as a copy, so every C++
  QTextureCubeMapForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTextureCubeMapForeign yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTextureCubeMapForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'void QTextureCubeMapForeign::qt_qmlMarker_extended()': one of Qt's
    own inner workings.
  - Qt's 'QTextureCubeMapForeign::~QTextureCubeMapForeign()': the destructor:
    Python removes its C++ QTextureCubeMapForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTextureCubeMapForeign is created at the first use, not by
    'QTextureCubeMapForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextureCubeMapForeign back gives a copy the ritual
    made for Python, in a new cute QTextureCubeMapForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextureCubeMapForeign'

  #  Qt's '~QTextureCubeMapForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QTextureCubeMapForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QTextureCubeMapForeignD1Ev'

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

  def __copy__(self) -> QTextureCubeMapForeign:
    """
    Gives a new QTextureCubeMapForeign made by Qt's copy constructor: a C++
    QTextureCubeMapForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QTextureCubeMapForeign(self)

  def __deepcopy__(self, memo: dict) -> QTextureCubeMapForeign:
    """As '__copy__': C++ copies a QTextureCubeMapForeign whole."""
    return QTextureCubeMapForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTextureCubeMapForeign::QTextureCubeMapForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturecubemapforeign.html#QTextureCubeMapForeign
    """
    #  QTextureCubeMapForeign::QTextureCubeMapForeign()
    self._noteCreation(QTextureCubeMapForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN22QTextureCubeMapForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextureCubeMapForeign) -> None:
    """
    Notes what was given, for Qt's
    'QTextureCubeMapForeign::QTextureCubeMapForeign(const
    QTextureCubeMapForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexturecubemapforeign.html#QTextureCubeMapForeign

    Parameters
    ----------

    other : QTextureCubeMapForeign
      Passed on as a value: Qt reads the C++ QTextureCubeMapForeign, which
      stays Python's own.
    """
    #  QTextureCubeMapForeign::QTextureCubeMapForeign(const
    #      QTextureCubeMapForeign &other)
    self._noteCreation(QTextureCubeMapForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN22QTextureCubeMapForeignC1ERKS_',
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
