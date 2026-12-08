"""
Quick3DRayCasterHitsForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Quick3DRayCasterHitsForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class Quick3DRayCasterHitsForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Quick3DRayCasterHitsForeign: a plain Python object
  standing in front of one C++ Quick3DRayCasterHitsForeign.

  C++ hands a Quick3DRayCasterHitsForeign around as a copy, so every C++
  Quick3DRayCasterHitsForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Quick3DRayCasterHitsForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Quick3DRayCasterHitsForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'void Quick3DRayCasterHitsForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void Quick3DRayCasterHitsForeign::qt_qmlMarker_sequence()': one of
    Qt's own inner workings.
  - Qt's 'Quick3DRayCasterHitsForeign::~Quick3DRayCasterHitsForeign()': the
    destructor: Python removes its C++ Quick3DRayCasterHitsForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Quick3DRayCasterHitsForeign is created at the first use, not by
    'Quick3DRayCasterHitsForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Quick3DRayCasterHitsForeign back gives a copy the
    ritual made for Python, in a new cute Quick3DRayCasterHitsForeign.
  """

  #  The enums Qt writes inside Quick3DRayCasterHitsForeign, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'Quick3DRayCasterHitsForeign::QmlIsAnonymous' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  class QmlIsSequence(CuteNum, scoped=True):
    """
    The enum 'Quick3DRayCasterHitsForeign::QmlIsSequence' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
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
  __qt_class__ = 'Quick3DRayCasterHitsForeign'

  #  Qt's '~Quick3DRayCasterHitsForeign()'. Naming it makes this a value
  #  class: Python owns every C++ Quick3DRayCasterHitsForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27Quick3DRayCasterHitsForeignD1Ev'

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

  def __copy__(self) -> Quick3DRayCasterHitsForeign:
    """
    Gives a new Quick3DRayCasterHitsForeign made by Qt's copy constructor: a
    C++ Quick3DRayCasterHitsForeign of its own, which Python owns, holding
    what this one holds.
    """
    return Quick3DRayCasterHitsForeign(self)

  def __deepcopy__(self, memo: dict) -> Quick3DRayCasterHitsForeign:
    """As '__copy__': C++ copies a Quick3DRayCasterHitsForeign whole."""
    return Quick3DRayCasterHitsForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Quick3DRayCasterHitsForeign::Quick3DRayCasterHitsForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quick3draycasterhitsforeign.html
    """
    #  Quick3DRayCasterHitsForeign::Quick3DRayCasterHitsForeign()
    self._noteCreation(Quick3DRayCasterHitsForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN27Quick3DRayCasterHitsForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Quick3DRayCasterHitsForeign) -> None:
    """
    Notes what was given, for Qt's
    'Quick3DRayCasterHitsForeign::Quick3DRayCasterHitsForeign(const
    Quick3DRayCasterHitsForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quick3draycasterhitsforeign.html

    Parameters
    ----------

    other : Quick3DRayCasterHitsForeign
      Passed on as a value: Qt reads the C++ Quick3DRayCasterHitsForeign,
      which stays Python's own.
    """
    #  Quick3DRayCasterHitsForeign::Quick3DRayCasterHitsForeign(const
    #      Quick3DRayCasterHitsForeign &other)
    self._noteCreation(Quick3DRayCasterHitsForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN27Quick3DRayCasterHitsForeignC1ERKS_',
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
