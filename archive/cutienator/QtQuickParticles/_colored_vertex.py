"""
ColoredVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ColoredVertex to be private: it declares the class in a header it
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


class ColoredVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ColoredVertex: a plain Python object standing in
  front of one C++ ColoredVertex.

  C++ hands a ColoredVertex around as a copy, so every C++ ColoredVertex
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ColoredVertex yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's ColoredVertex that Python
  can read are attributes, 13 in all: 'x', 'y', 't', 'lifeSpan', 'size',
  'endSize', 'vx', 'vy', 'ax', 'ay', 'color', 'tx', 'ty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ColoredVertex::~ColoredVertex()': the destructor: Python removes
    its C++ ColoredVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ColoredVertex is created at the first use, not by
    'ColoredVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ColoredVertex back gives a copy the ritual made for
    Python, in a new cute ColoredVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ColoredVertex'

  #  Qt's '~ColoredVertex()'. Naming it makes this a value class: Python owns
  #  every C++ ColoredVertex behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13ColoredVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ColoredVertex, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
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
  tx = Field()
  ty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::x'.
    """
    #  reads the data member float ColoredVertex::x
    return self.uglySide.call('ritual_get_13ColoredVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::y'.
    """
    #  reads the data member float ColoredVertex::y
    return self.uglySide.call('ritual_get_13ColoredVertex1y')

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::t'.
    """
    #  reads the data member float ColoredVertex::t
    return self.uglySide.call('ritual_get_13ColoredVertex1t')

  @lifeSpan.GET
  def _getLifeSpan(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::lifeSpan'.
    """
    #  reads the data member float ColoredVertex::lifeSpan
    return self.uglySide.call('ritual_get_13ColoredVertex8lifeSpan')

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::size'.
    """
    #  reads the data member float ColoredVertex::size
    return self.uglySide.call('ritual_get_13ColoredVertex4size')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::endSize'.
    """
    #  reads the data member float ColoredVertex::endSize
    return self.uglySide.call('ritual_get_13ColoredVertex7endSize')

  @vx.GET
  def _getVx(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::vx'.
    """
    #  reads the data member float ColoredVertex::vx
    return self.uglySide.call('ritual_get_13ColoredVertex2vx')

  @vy.GET
  def _getVy(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::vy'.
    """
    #  reads the data member float ColoredVertex::vy
    return self.uglySide.call('ritual_get_13ColoredVertex2vy')

  @ax.GET
  def _getAx(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::ax'.
    """
    #  reads the data member float ColoredVertex::ax
    return self.uglySide.call('ritual_get_13ColoredVertex2ax')

  @ay.GET
  def _getAy(self) -> float:
    """
    Reads Qt's data member 'float ColoredVertex::ay'.
    """
    #  reads the data member float ColoredVertex::ay
    return self.uglySide.call('ritual_get_13ColoredVertex2ay')

  @color.GET
  def _getColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub ColoredVertex::color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ColoredVertex. It keeps this object alive while it is held.
    """
    #  reads the data member Color4ub ColoredVertex::color
    address = self.uglySide.call('ritual_get_13ColoredVertex5color')
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  @tx.GET
  def _getTx(self) -> int:
    """
    Reads Qt's data member 'uchar ColoredVertex::tx'.
    """
    #  reads the data member uchar ColoredVertex::tx
    return self.uglySide.call('ritual_get_13ColoredVertex2tx')

  @ty.GET
  def _getTy(self) -> int:
    """
    Reads Qt's data member 'uchar ColoredVertex::ty'.
    """
    #  reads the data member uchar ColoredVertex::ty
    return self.uglySide.call('ritual_get_13ColoredVertex2ty')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float ColoredVertex::x
    self.uglySide.call('ritual_set_13ColoredVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float ColoredVertex::y
    self.uglySide.call('ritual_set_13ColoredVertex1y', value)

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::t'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member float ColoredVertex::t
    self.uglySide.call('ritual_set_13ColoredVertex1t', value)

  @lifeSpan.SET
  def _setLifeSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::lifeSpan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifeSpan', value, int, float)
    #  writes the data member float ColoredVertex::lifeSpan
    self.uglySide.call('ritual_set_13ColoredVertex8lifeSpan', value)

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float ColoredVertex::size
    self.uglySide.call('ritual_set_13ColoredVertex4size', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::endSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float ColoredVertex::endSize
    self.uglySide.call('ritual_set_13ColoredVertex7endSize', value)

  @vx.SET
  def _setVx(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::vx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vx', value, int, float)
    #  writes the data member float ColoredVertex::vx
    self.uglySide.call('ritual_set_13ColoredVertex2vx', value)

  @vy.SET
  def _setVy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::vy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vy', value, int, float)
    #  writes the data member float ColoredVertex::vy
    self.uglySide.call('ritual_set_13ColoredVertex2vy', value)

  @ax.SET
  def _setAx(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::ax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ax', value, int, float)
    #  writes the data member float ColoredVertex::ax
    self.uglySide.call('ritual_set_13ColoredVertex2ax', value)

  @ay.SET
  def _setAy(self, value: float) -> None:
    """
    Writes Qt's data member 'float ColoredVertex::ay'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ay', value, int, float)
    #  writes the data member float ColoredVertex::ay
    self.uglySide.call('ritual_set_13ColoredVertex2ay', value)

  @color.SET
  def _setColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub ColoredVertex::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('color', value, Color4ub)
    #  writes the data member Color4ub ColoredVertex::color
    self.uglySide.call(
        'ritual_set_13ColoredVertex5color', self._valueOf(value),
    )

  @tx.SET
  def _setTx(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar ColoredVertex::tx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tx', value, int)
    #  writes the data member uchar ColoredVertex::tx
    self.uglySide.call('ritual_set_13ColoredVertex2tx', value)

  @ty.SET
  def _setTy(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar ColoredVertex::ty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ty', value, int)
    #  writes the data member uchar ColoredVertex::ty
    self.uglySide.call('ritual_set_13ColoredVertex2ty', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ColoredVertex:
    """
    Gives a new ColoredVertex made by Qt's copy constructor: a C++
    ColoredVertex of its own, which Python owns, holding what this one holds.
    """
    return ColoredVertex(self)

  def __deepcopy__(self, memo: dict) -> ColoredVertex:
    """As '__copy__': C++ copies a ColoredVertex whole."""
    return ColoredVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'ColoredVertex::ColoredVertex()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/coloredvertex.html#ColoredVertex
    """
    #  ColoredVertex::ColoredVertex()
    self._noteCreation(ColoredVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN13ColoredVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ColoredVertex) -> None:
    """
    Notes what was given, for Qt's 'ColoredVertex::ColoredVertex(const
    ColoredVertex &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/coloredvertex.html#ColoredVertex

    Parameters
    ----------

    other : ColoredVertex
      Passed on as a value: Qt reads the C++ ColoredVertex, which stays
      Python's own.
    """
    #  ColoredVertex::ColoredVertex(const ColoredVertex &other)
    self._noteCreation(ColoredVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN13ColoredVertexC1ERKS_',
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
