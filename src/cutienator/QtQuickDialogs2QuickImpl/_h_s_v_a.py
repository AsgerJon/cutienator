"""
HSVA binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means HSVA to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class HSVA(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HSVA: a plain Python object standing in front of one
  C++ HSVA.

  C++ hands a HSVA around as a copy, so every C++ HSVA behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's HSVA yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's HSVA that Python can read are
  attributes, 3 in all: 'h', 's', 'a'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HSVA::~HSVA()': the destructor: Python removes its C++ HSVA by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ HSVA is created at the first use, not by 'HSVA(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a HSVA back gives a copy the ritual made for Python, in
    a new cute HSVA.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HSVA'

  #  Qt's '~HSVA()'. Naming it makes this a value class: Python owns every
  #  C++ HSVA behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4HSVAD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HSVA, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  h = Field()
  s = Field()
  a = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @h.GET
  def _getH(self) -> float:
    """
    Reads Qt's data member 'qreal HSVA::h'.
    """
    #  reads the data member qreal HSVA::h
    return self.uglySide.call('ritual_get_4HSVA1h')

  @s.GET
  def _getS(self) -> float:
    """
    Reads Qt's data member 'qreal HSVA::s'.
    """
    #  reads the data member qreal HSVA::s
    return self.uglySide.call('ritual_get_4HSVA1s')

  @a.GET
  def _getA(self) -> float:
    """
    Reads Qt's data member 'qreal HSVA::a'.
    """
    #  reads the data member qreal HSVA::a
    return self.uglySide.call('ritual_get_4HSVA1a')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @h.SET
  def _setH(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal HSVA::h'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('h', value, int, float)
    #  writes the data member qreal HSVA::h
    self.uglySide.call('ritual_set_4HSVA1h', value)

  @s.SET
  def _setS(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal HSVA::s'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('s', value, int, float)
    #  writes the data member qreal HSVA::s
    self.uglySide.call('ritual_set_4HSVA1s', value)

  @a.SET
  def _setA(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal HSVA::a'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('a', value, int, float)
    #  writes the data member qreal HSVA::a
    self.uglySide.call('ritual_set_4HSVA1a', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> HSVA:
    """
    Gives a new HSVA made by Qt's copy constructor: a C++ HSVA of its own,
    which Python owns, holding what this one holds.
    """
    return HSVA(self)

  def __deepcopy__(self, memo: dict) -> HSVA:
    """As '__copy__': C++ copies a HSVA whole."""
    return HSVA(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'HSVA::HSVA()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/hsva.html#HSVA
    """
    #  HSVA::HSVA()
    self._noteCreation(HSVA, lambda: Rituals.callFrom(
        'QtQuickDialogs2QuickImpl', 'ritual_ZN4HSVAC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: HSVA) -> None:
    """
    Notes what was given, for Qt's 'HSVA::HSVA(const HSVA &other)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hsva.html#HSVA

    Parameters
    ----------

    other : HSVA
      Passed on as a value: Qt reads the C++ HSVA, which stays Python's own.
    """
    #  HSVA::HSVA(const HSVA &other)
    self._noteCreation(HSVA, lambda: Rituals.callFrom(
        'QtQuickDialogs2QuickImpl', 'ritual_ZN4HSVAC1ERKS_',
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
