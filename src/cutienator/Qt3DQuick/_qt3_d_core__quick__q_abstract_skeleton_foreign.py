"""
Qt3DCore::Quick::QAbstractSkeletonForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickforeign_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::Quick::QAbstractSkeletonForeign to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QAbstractSkeletonForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::Quick::QAbstractSkeletonForeign: a plain
  Python object standing in front of one C++
  Qt3DCore::Quick::QAbstractSkeletonForeign.

  C++ hands a Qt3DCore::Quick::QAbstractSkeletonForeign around as a copy, so
  every C++ Qt3DCore::Quick::QAbstractSkeletonForeign behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::Quick::QAbstractSkeletonForeign yet. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DCore::Quick::QAbstractSkeletonForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'void
    Qt3DCore::Quick::QAbstractSkeletonForeign::qt_qmlMarker_uncreatable()':
    one of Qt's own inner workings.
  - Qt's
    'Qt3DCore::Quick::QAbstractSkeletonForeign::~QAbstractSkeletonForeign()':
    the destructor: Python removes its C++
    Qt3DCore::Quick::QAbstractSkeletonForeign by it, and has no other use for
    it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::Quick::QAbstractSkeletonForeign is created at the first
    use, not by 'Qt3DCore::Quick::QAbstractSkeletonForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::Quick::QAbstractSkeletonForeign back gives
    a copy the ritual made for Python, in a new cute
    Qt3DCore::Quick::QAbstractSkeletonForeign.
  """

  #  The enums Qt writes inside Qt3DCore::Quick::QAbstractSkeletonForeign,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'Qt3DCore::Quick::QAbstractSkeletonForeign::QmlIsUncreatable' of
    Qt, with the 1 names Qt gives in it. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Quick::QAbstractSkeletonForeign'

  #  Qt's '~Qt3DCore::Quick::QAbstractSkeletonForeign()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DCore::Quick::QAbstractSkeletonForeign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN8Qt3DCore5Quick24QAbstractSkeletonForeignD1Ev')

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

  def __copy__(self) -> QAbstractSkeletonForeign:
    """
    Gives a new Qt3DCore::Quick::QAbstractSkeletonForeign made by Qt's copy
    constructor: a C++ Qt3DCore::Quick::QAbstractSkeletonForeign of its own,
    which Python owns, holding what this one holds.
    """
    return QAbstractSkeletonForeign(self)

  def __deepcopy__(self, memo: dict) -> QAbstractSkeletonForeign:
    """As '__copy__': C++ copies a Qt3DCore::Quick::QAbstractSkeletonForeign whole."""
    return QAbstractSkeletonForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QAbstractSkeletonForeign::QAbstractSkeletonForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qabstractskeletonforeign.html
    """
    #  Qt3DCore::Quick::QAbstractSkeletonForeign::QAbstractSkeletonForeign()
    self._noteCreation(QAbstractSkeletonForeign, lambda: Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick24QAbstractSkeletonForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractSkeletonForeign) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::Quick::QAbstractSkeletonForeign::QAbstractSkeletonForeign(
    const Qt3DCore::Quick::QAbstractSkeletonForeign &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-qabstractskeletonforeign.html

    Parameters
    ----------

    other : QAbstractSkeletonForeign
      Passed on as a value: Qt reads the C++
      Qt3DCore::Quick::QAbstractSkeletonForeign, which stays Python's own.
    """
    #  Qt3DCore::Quick::QAbstractSkeletonForeign::
    #      QAbstractSkeletonForeign(const
    #      Qt3DCore::Quick::QAbstractSkeletonForeign &other)
    self._noteCreation(QAbstractSkeletonForeign, lambda: Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick24QAbstractSkeletonForeignC1ERKS1_',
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
