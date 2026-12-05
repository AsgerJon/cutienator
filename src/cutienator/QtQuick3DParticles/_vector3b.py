"""
Vector3b binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Vector3b to be private: it declares the class in a header it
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


class Vector3b(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Vector3b: a plain Python object standing in front of
  one C++ Vector3b.

  C++ hands a Vector3b around as a copy, so every C++ Vector3b behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Vector3b yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's Vector3b that Python can read are
  attributes, 3 in all: 'x', 'y', 'z'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Vector3b::~Vector3b()': the destructor: Python removes its C++
    Vector3b by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Vector3b is created at the first use, not by 'Vector3b(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Vector3b back gives a copy the ritual made for
    Python, in a new cute Vector3b.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Vector3b'

  #  Qt's '~Vector3b()'. Naming it makes this a value class: Python owns
  #  every C++ Vector3b behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Vector3bD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Vector3b, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()
  z = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> int:
    """
    Reads Qt's data member 'qint8 Vector3b::x'.
    """
    #  reads the data member qint8 Vector3b::x
    return self.uglySide.call('ritual_get_8Vector3b1x')

  @y.GET
  def _getY(self) -> int:
    """
    Reads Qt's data member 'qint8 Vector3b::y'.
    """
    #  reads the data member qint8 Vector3b::y
    return self.uglySide.call('ritual_get_8Vector3b1y')

  @z.GET
  def _getZ(self) -> int:
    """
    Reads Qt's data member 'qint8 Vector3b::z'.
    """
    #  reads the data member qint8 Vector3b::z
    return self.uglySide.call('ritual_get_8Vector3b1z')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 Vector3b::x'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('x', value, int)
    #  writes the data member qint8 Vector3b::x
    self.uglySide.call('ritual_set_8Vector3b1x', value)

  @y.SET
  def _setY(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 Vector3b::y'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('y', value, int)
    #  writes the data member qint8 Vector3b::y
    self.uglySide.call('ritual_set_8Vector3b1y', value)

  @z.SET
  def _setZ(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 Vector3b::z'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('z', value, int)
    #  writes the data member qint8 Vector3b::z
    self.uglySide.call('ritual_set_8Vector3b1z', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Vector3b:
    """
    Gives a new Vector3b made by Qt's copy constructor: a C++ Vector3b of its
    own, which Python owns, holding what this one holds.
    """
    return Vector3b(self)

  def __deepcopy__(self, memo: dict) -> Vector3b:
    """As '__copy__': C++ copies a Vector3b whole."""
    return Vector3b(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Vector3b::Vector3b()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/vector3b.html#Vector3b
    """
    #  Vector3b::Vector3b()
    self._noteCreation(Vector3b, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN8Vector3bC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Vector3b) -> None:
    """
    Notes what was given, for Qt's 'Vector3b::Vector3b(const Vector3b
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/vector3b.html#Vector3b

    Parameters
    ----------

    other : Vector3b
      Passed on as a value: Qt reads the C++ Vector3b, which stays Python's
      own.
    """
    #  Vector3b::Vector3b(const Vector3b &other)
    self._noteCreation(Vector3b, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN8Vector3bC1ERKS_',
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
