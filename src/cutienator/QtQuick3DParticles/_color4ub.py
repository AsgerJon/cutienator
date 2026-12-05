"""
Color4ub binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Color4ub to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Color4ub(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Color4ub: a plain Python object standing in front of
  one C++ Color4ub.

  C++ hands a Color4ub around as a copy, so every C++ Color4ub behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Color4ub yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's Color4ub that Python can read are
  attributes, 4 in all: 'r', 'g', 'b', 'a'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Color4ub::~Color4ub()': the destructor: Python removes its C++
    Color4ub by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Color4ub is created at the first use, not by 'Color4ub(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Color4ub back gives a copy the ritual made for
    Python, in a new cute Color4ub.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Color4ub'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtQuick3DParticles'

  #  Qt's '~Color4ub()'. Naming it makes this a value class: Python owns
  #  every C++ Color4ub behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Color4ubD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Color4ub, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  r = Field()
  g = Field()
  b = Field()
  a = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @r.GET
  def _getR(self) -> int:
    """
    Reads Qt's data member 'uchar Color4ub::r'.
    """
    #  reads the data member uchar Color4ub::r
    return self.uglySide.call('ritual_get_8Color4ub1r')

  @g.GET
  def _getG(self) -> int:
    """
    Reads Qt's data member 'uchar Color4ub::g'.
    """
    #  reads the data member uchar Color4ub::g
    return self.uglySide.call('ritual_get_8Color4ub1g')

  @b.GET
  def _getB(self) -> int:
    """
    Reads Qt's data member 'uchar Color4ub::b'.
    """
    #  reads the data member uchar Color4ub::b
    return self.uglySide.call('ritual_get_8Color4ub1b')

  @a.GET
  def _getA(self) -> int:
    """
    Reads Qt's data member 'uchar Color4ub::a'.
    """
    #  reads the data member uchar Color4ub::a
    return self.uglySide.call('ritual_get_8Color4ub1a')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @r.SET
  def _setR(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar Color4ub::r'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('r', value, int)
    #  writes the data member uchar Color4ub::r
    self.uglySide.call('ritual_set_8Color4ub1r', value)

  @g.SET
  def _setG(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar Color4ub::g'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('g', value, int)
    #  writes the data member uchar Color4ub::g
    self.uglySide.call('ritual_set_8Color4ub1g', value)

  @b.SET
  def _setB(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar Color4ub::b'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('b', value, int)
    #  writes the data member uchar Color4ub::b
    self.uglySide.call('ritual_set_8Color4ub1b', value)

  @a.SET
  def _setA(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar Color4ub::a'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('a', value, int)
    #  writes the data member uchar Color4ub::a
    self.uglySide.call('ritual_set_8Color4ub1a', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Color4ub:
    """
    Gives a new Color4ub made by Qt's copy constructor: a C++ Color4ub of its
    own, which Python owns, holding what this one holds.
    """
    return Color4ub(self)

  def __deepcopy__(self, memo: dict) -> Color4ub:
    """As '__copy__': C++ copies a Color4ub whole."""
    return Color4ub(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Color4ub::Color4ub()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/color4ub.html#Color4ub
    """
    #  Color4ub::Color4ub()
    self._noteCreation(Color4ub, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN8Color4ubC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Color4ub) -> None:
    """
    Notes what was given, for Qt's 'Color4ub::Color4ub(const Color4ub
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/color4ub.html#Color4ub

    Parameters
    ----------

    other : Color4ub
      Passed on as a value: Qt reads the C++ Color4ub, which stays Python's
      own.
    """
    #  Color4ub::Color4ub(const Color4ub &other)
    self._noteCreation(Color4ub, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN8Color4ubC1ERKS_',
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
