"""
SimplePointVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SimplePointVertex to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class SimplePointVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SimplePointVertex: a plain Python object standing in
  front of one C++ SimplePointVertex.

  C++ hands a SimplePointVertex around as a copy, so every C++
  SimplePointVertex behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's SimplePointVertex yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's SimplePointVertex that
  Python can read are attributes, 10 in all: 'x', 'y', 't', 'lifeSpan',
  'size', 'endSize', 'vx', 'vy', 'ax', 'ay'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SimplePointVertex::~SimplePointVertex()': the destructor: Python
    removes its C++ SimplePointVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ SimplePointVertex is created at the first use, not by
    'SimplePointVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SimplePointVertex back gives a copy the ritual made
    for Python, in a new cute SimplePointVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SimplePointVertex'

  #  Qt's '~SimplePointVertex()'. Naming it makes this a value class: Python
  #  owns every C++ SimplePointVertex behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17SimplePointVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SimplePointVertex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  x = Field()
  y = Field()
  t = Field()
  lifeSpan = Field()
  size = Field()
  endSize = Field()
  vx = Field()
  vy = Field()
  ax = Field()
  ay = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::x'.
    """
    #  reads the data member float SimplePointVertex::x
    return self.uglySide.call('ritual_get_17SimplePointVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::y'.
    """
    #  reads the data member float SimplePointVertex::y
    return self.uglySide.call('ritual_get_17SimplePointVertex1y')

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::t'.
    """
    #  reads the data member float SimplePointVertex::t
    return self.uglySide.call('ritual_get_17SimplePointVertex1t')

  @lifeSpan.GET
  def _getLifeSpan(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::lifeSpan'.
    """
    #  reads the data member float SimplePointVertex::lifeSpan
    return self.uglySide.call('ritual_get_17SimplePointVertex8lifeSpan')

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::size'.
    """
    #  reads the data member float SimplePointVertex::size
    return self.uglySide.call('ritual_get_17SimplePointVertex4size')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::endSize'.
    """
    #  reads the data member float SimplePointVertex::endSize
    return self.uglySide.call('ritual_get_17SimplePointVertex7endSize')

  @vx.GET
  def _getVx(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::vx'.
    """
    #  reads the data member float SimplePointVertex::vx
    return self.uglySide.call('ritual_get_17SimplePointVertex2vx')

  @vy.GET
  def _getVy(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::vy'.
    """
    #  reads the data member float SimplePointVertex::vy
    return self.uglySide.call('ritual_get_17SimplePointVertex2vy')

  @ax.GET
  def _getAx(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::ax'.
    """
    #  reads the data member float SimplePointVertex::ax
    return self.uglySide.call('ritual_get_17SimplePointVertex2ax')

  @ay.GET
  def _getAy(self) -> float:
    """
    Reads Qt's data member 'float SimplePointVertex::ay'.
    """
    #  reads the data member float SimplePointVertex::ay
    return self.uglySide.call('ritual_get_17SimplePointVertex2ay')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float SimplePointVertex::x
    self.uglySide.call('ritual_set_17SimplePointVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float SimplePointVertex::y
    self.uglySide.call('ritual_set_17SimplePointVertex1y', value)

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::t'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member float SimplePointVertex::t
    self.uglySide.call('ritual_set_17SimplePointVertex1t', value)

  @lifeSpan.SET
  def _setLifeSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::lifeSpan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifeSpan', value, int, float)
    #  writes the data member float SimplePointVertex::lifeSpan
    self.uglySide.call('ritual_set_17SimplePointVertex8lifeSpan', value)

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float SimplePointVertex::size
    self.uglySide.call('ritual_set_17SimplePointVertex4size', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::endSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float SimplePointVertex::endSize
    self.uglySide.call('ritual_set_17SimplePointVertex7endSize', value)

  @vx.SET
  def _setVx(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::vx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vx', value, int, float)
    #  writes the data member float SimplePointVertex::vx
    self.uglySide.call('ritual_set_17SimplePointVertex2vx', value)

  @vy.SET
  def _setVy(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::vy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vy', value, int, float)
    #  writes the data member float SimplePointVertex::vy
    self.uglySide.call('ritual_set_17SimplePointVertex2vy', value)

  @ax.SET
  def _setAx(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::ax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ax', value, int, float)
    #  writes the data member float SimplePointVertex::ax
    self.uglySide.call('ritual_set_17SimplePointVertex2ax', value)

  @ay.SET
  def _setAy(self, value: float) -> None:
    """
    Writes Qt's data member 'float SimplePointVertex::ay'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ay', value, int, float)
    #  writes the data member float SimplePointVertex::ay
    self.uglySide.call('ritual_set_17SimplePointVertex2ay', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SimplePointVertex:
    """
    Gives a new SimplePointVertex made by Qt's copy constructor: a C++
    SimplePointVertex of its own, which Python owns, holding what this one
    holds.
    """
    return SimplePointVertex(self)

  def __deepcopy__(self, memo: dict) -> SimplePointVertex:
    """As '__copy__': C++ copies a SimplePointVertex whole."""
    return SimplePointVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'SimplePointVertex::SimplePointVertex()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/simplepointvertex.html#SimplePointVertex
    """
    #  SimplePointVertex::SimplePointVertex()
    self._noteCreation(SimplePointVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN17SimplePointVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SimplePointVertex) -> None:
    """
    Notes what was given, for Qt's
    'SimplePointVertex::SimplePointVertex(const SimplePointVertex &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/simplepointvertex.html#SimplePointVertex

    Parameters
    ----------

    other : SimplePointVertex
      Passed on as a value: Qt reads the C++ SimplePointVertex, which stays
      Python's own.
    """
    #  SimplePointVertex::SimplePointVertex(const SimplePointVertex &other)
    self._noteCreation(SimplePointVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN17SimplePointVertexC1ERKS_',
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
