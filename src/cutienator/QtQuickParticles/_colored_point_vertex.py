"""
ColoredPointVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ColoredPointVertex to be private: it declares the class in a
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


class ColoredPointVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ColoredPointVertex: a plain Python object standing in
  front of one C++ ColoredPointVertex.

  C++ hands a ColoredPointVertex around as a copy, so every C++
  ColoredPointVertex behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ColoredPointVertex yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's ColoredPointVertex that
  Python can read are attributes, 11 in all: 'x', 'y', 't', 'lifeSpan',
  'size', 'endSize', 'vx', 'vy', 'ax', 'ay', 'color'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ColoredPointVertex::~ColoredPointVertex()': the destructor: Python
    removes its C++ ColoredPointVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ColoredPointVertex is created at the first use, not by
    'ColoredPointVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ColoredPointVertex back gives a copy the ritual made
    for Python, in a new cute ColoredPointVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ColoredPointVertex'

  #  Qt's '~ColoredPointVertex()'. Naming it makes this a value class: Python
  #  owns every C++ ColoredPointVertex behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18ColoredPointVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ColoredPointVertex, each read and written by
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
  color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::x'.
    """
    #  reads the data member float ColoredPointVertex::x
    return self.uglySide.call('ritual_get_18ColoredPointVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::y'.
    """
    #  reads the data member float ColoredPointVertex::y
    return self.uglySide.call('ritual_get_18ColoredPointVertex1y')

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::t'.
    """
    #  reads the data member float ColoredPointVertex::t
    return self.uglySide.call('ritual_get_18ColoredPointVertex1t')

  @lifeSpan.GET
  def _getLifeSpan(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::lifeSpan'.
    """
    #  reads the data member float ColoredPointVertex::lifeSpan
    return self.uglySide.call('ritual_get_18ColoredPointVertex8lifeSpan')

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::size'.
    """
    #  reads the data member float ColoredPointVertex::size
    return self.uglySide.call('ritual_get_18ColoredPointVertex4size')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::endSize'.
    """
    #  reads the data member float ColoredPointVertex::endSize
    return self.uglySide.call('ritual_get_18ColoredPointVertex7endSize')

  @vx.GET
  def _getVx(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::vx'.
    """
    #  reads the data member float ColoredPointVertex::vx
    return self.uglySide.call('ritual_get_18ColoredPointVertex2vx')

  @vy.GET
  def _getVy(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::vy'.
    """
    #  reads the data member float ColoredPointVertex::vy
    return self.uglySide.call('ritual_get_18ColoredPointVertex2vy')

  @ax.GET
  def _getAx(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::ax'.
    """
    #  reads the data member float ColoredPointVertex::ax
    return self.uglySide.call('ritual_get_18ColoredPointVertex2ax')

  @ay.GET
  def _getAy(self) -> float:
    """
    Reads Qt's data member 'float ColoredPointVertex::ay'.
    """
    #  reads the data member float ColoredPointVertex::ay
    return self.uglySide.call('ritual_get_18ColoredPointVertex2ay')

  @color.GET
  def _getColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub ColoredPointVertex::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this ColoredPointVertex. It keeps this object alive while it is
    held.
    """
    #  reads the data member Color4ub ColoredPointVertex::color
    address = self.uglySide.call('ritual_get_18ColoredPointVertex5color')
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float ColoredPointVertex::x
    self.uglySide.call('ritual_set_18ColoredPointVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float ColoredPointVertex::y
    self.uglySide.call('ritual_set_18ColoredPointVertex1y', value)

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::t'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member float ColoredPointVertex::t
    self.uglySide.call('ritual_set_18ColoredPointVertex1t', value)

  @lifeSpan.SET
  def _setLifeSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::lifeSpan'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifeSpan', value, int, float)
    #  writes the data member float ColoredPointVertex::lifeSpan
    self.uglySide.call('ritual_set_18ColoredPointVertex8lifeSpan', value)

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float ColoredPointVertex::size
    self.uglySide.call('ritual_set_18ColoredPointVertex4size', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::endSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float ColoredPointVertex::endSize
    self.uglySide.call('ritual_set_18ColoredPointVertex7endSize', value)

  @vx.SET
  def _setVx(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::vx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vx', value, int, float)
    #  writes the data member float ColoredPointVertex::vx
    self.uglySide.call('ritual_set_18ColoredPointVertex2vx', value)

  @vy.SET
  def _setVy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::vy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vy', value, int, float)
    #  writes the data member float ColoredPointVertex::vy
    self.uglySide.call('ritual_set_18ColoredPointVertex2vy', value)

  @ax.SET
  def _setAx(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::ax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ax', value, int, float)
    #  writes the data member float ColoredPointVertex::ax
    self.uglySide.call('ritual_set_18ColoredPointVertex2ax', value)

  @ay.SET
  def _setAy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredPointVertex::ay'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ay', value, int, float)
    #  writes the data member float ColoredPointVertex::ay
    self.uglySide.call('ritual_set_18ColoredPointVertex2ay', value)

  @color.SET
  def _setColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub ColoredPointVertex::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('color', value, Color4ub)
    #  writes the data member Color4ub ColoredPointVertex::color
    self.uglySide.call(
        'ritual_set_18ColoredPointVertex5color', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ColoredPointVertex:
    """
    Gives a new ColoredPointVertex made by Qt's copy constructor: a C++
    ColoredPointVertex of its own, which Python owns, holding what this one
    holds.
    """
    return ColoredPointVertex(self)

  def __deepcopy__(self, memo: dict) -> ColoredPointVertex:
    """As '__copy__': C++ copies a ColoredPointVertex whole."""
    return ColoredPointVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ColoredPointVertex::ColoredPointVertex()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/coloredpointvertex.html#ColoredPointVertex
    """
    #  ColoredPointVertex::ColoredPointVertex()
    self._noteCreation(ColoredPointVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18ColoredPointVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ColoredPointVertex) -> None:
    """
    Notes what was given, for Qt's
    'ColoredPointVertex::ColoredPointVertex(const ColoredPointVertex
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/coloredpointvertex.html#ColoredPointVertex

    Parameters
    ----------

    other : ColoredPointVertex
      Passed on as a value: Qt reads the C++ ColoredPointVertex, which stays
      Python's own.
    """
    #  ColoredPointVertex::ColoredPointVertex(const ColoredPointVertex
    #      &other)
    self._noteCreation(ColoredPointVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18ColoredPointVertexC1ERKS_',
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
