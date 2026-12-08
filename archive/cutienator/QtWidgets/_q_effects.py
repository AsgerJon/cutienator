"""
QEffects binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qeffects_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QEffects to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QEffects(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QEffects: a plain Python object standing in front of
  one C++ QEffects.

  C++ hands a QEffects around as a copy, so every C++ QEffects behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QEffects yet. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEffects::~QEffects()': the destructor: Python removes its C++
    QEffects by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QEffects is created at the first use, not by 'QEffects(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QEffects back gives a copy the ritual made for
    Python, in a new cute QEffects.
  """

  #  The enums Qt writes inside QEffects, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Direction(CuteNum):
    """
    The enum 'QEffects::Direction' of Qt, with the 4 names Qt gives in it.
    """

    LeftScroll = Kee[int](1)
    RightScroll = Kee[int](2)
    UpScroll = Kee[int](4)
    DownScroll = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEffects'

  #  Qt's '~QEffects()'. Naming it makes this a value class: Python owns
  #  every C++ QEffects behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QEffectsD1Ev'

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

  def __copy__(self) -> QEffects:
    """
    Gives a new QEffects made by Qt's copy constructor: a C++ QEffects of its
    own, which Python owns, holding what this one holds.
    """
    return QEffects(self)

  def __deepcopy__(self, memo: dict) -> QEffects:
    """As '__copy__': C++ copies a QEffects whole."""
    return QEffects(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QEffects::QEffects()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qeffects.html#QEffects
    """
    #  QEffects::QEffects()
    self._noteCreation(QEffects, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN8QEffectsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QEffects) -> None:
    """
    Notes what was given, for Qt's 'QEffects::QEffects(const QEffects
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qeffects.html#QEffects

    Parameters
    ----------

    other : QEffects
      Passed on as a value: Qt reads the C++ QEffects, which stays Python's
      own.
    """
    #  QEffects::QEffects(const QEffects &other)
    self._noteCreation(QEffects, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN8QEffectsC1ERKS_', self._valueOf(other),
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
