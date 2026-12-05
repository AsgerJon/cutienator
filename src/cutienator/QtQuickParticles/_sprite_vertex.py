"""
SpriteVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SpriteVertex to be private: it declares the class in a header it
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


class SpriteVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SpriteVertex: a plain Python object standing in front
  of one C++ SpriteVertex.

  C++ hands a SpriteVertex around as a copy, so every C++ SpriteVertex behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's SpriteVertex yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's SpriteVertex that Python can
  read are attributes, 27 in all: 'x', 'y', 'rotation', 'rotationVelocity',
  't', 'lifeSpan', 'size', 'endSize', 'vx', 'vy', 'ax', 'ay', 'color', 'xx',
  'xy', 'yx', 'yy', 'tx', 'ty', 'autoRotate', '_padding', 'animW', 'animH',
  'animProgress', 'animX1', 'animY1', 'animX2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SpriteVertex::~SpriteVertex()': the destructor: Python removes its
    C++ SpriteVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ SpriteVertex is created at the first use, not by
    'SpriteVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SpriteVertex back gives a copy the ritual made for
    Python, in a new cute SpriteVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SpriteVertex'

  #  Qt's '~SpriteVertex()'. Naming it makes this a value class: Python owns
  #  every C++ SpriteVertex behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12SpriteVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SpriteVertex, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()
  rotation = Field()
  rotationVelocity = Field()
  t = Field()
  lifeSpan = Field()
  size = Field()
  endSize = Field()
  vx = Field()
  vy = Field()
  ax = Field()
  ay = Field()
  color = Field()
  xx = Field()
  xy = Field()
  yx = Field()
  yy = Field()
  tx = Field()
  ty = Field()
  autoRotate = Field()
  _padding = Field()
  animW = Field()
  animH = Field()
  animProgress = Field()
  animX1 = Field()
  animY1 = Field()
  animX2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::x'.
    """
    #  reads the data member float SpriteVertex::x
    return self.uglySide.call('ritual_get_12SpriteVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::y'.
    """
    #  reads the data member float SpriteVertex::y
    return self.uglySide.call('ritual_get_12SpriteVertex1y')

  @rotation.GET
  def _getRotation(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::rotation'.
    """
    #  reads the data member float SpriteVertex::rotation
    return self.uglySide.call('ritual_get_12SpriteVertex8rotation')

  @rotationVelocity.GET
  def _getRotationVelocity(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::rotationVelocity'.
    """
    #  reads the data member float SpriteVertex::rotationVelocity
    return self.uglySide.call('ritual_get_12SpriteVertex16rotationVelocity')

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::t'.
    """
    #  reads the data member float SpriteVertex::t
    return self.uglySide.call('ritual_get_12SpriteVertex1t')

  @lifeSpan.GET
  def _getLifeSpan(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::lifeSpan'.
    """
    #  reads the data member float SpriteVertex::lifeSpan
    return self.uglySide.call('ritual_get_12SpriteVertex8lifeSpan')

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::size'.
    """
    #  reads the data member float SpriteVertex::size
    return self.uglySide.call('ritual_get_12SpriteVertex4size')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::endSize'.
    """
    #  reads the data member float SpriteVertex::endSize
    return self.uglySide.call('ritual_get_12SpriteVertex7endSize')

  @vx.GET
  def _getVx(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::vx'.
    """
    #  reads the data member float SpriteVertex::vx
    return self.uglySide.call('ritual_get_12SpriteVertex2vx')

  @vy.GET
  def _getVy(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::vy'.
    """
    #  reads the data member float SpriteVertex::vy
    return self.uglySide.call('ritual_get_12SpriteVertex2vy')

  @ax.GET
  def _getAx(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::ax'.
    """
    #  reads the data member float SpriteVertex::ax
    return self.uglySide.call('ritual_get_12SpriteVertex2ax')

  @ay.GET
  def _getAy(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::ay'.
    """
    #  reads the data member float SpriteVertex::ay
    return self.uglySide.call('ritual_get_12SpriteVertex2ay')

  @color.GET
  def _getColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub SpriteVertex::color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this SpriteVertex. It keeps this object alive while it is held.
    """
    #  reads the data member Color4ub SpriteVertex::color
    address = self.uglySide.call('ritual_get_12SpriteVertex5color')
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  @xx.GET
  def _getXx(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::xx'.
    """
    #  reads the data member float SpriteVertex::xx
    return self.uglySide.call('ritual_get_12SpriteVertex2xx')

  @xy.GET
  def _getXy(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::xy'.
    """
    #  reads the data member float SpriteVertex::xy
    return self.uglySide.call('ritual_get_12SpriteVertex2xy')

  @yx.GET
  def _getYx(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::yx'.
    """
    #  reads the data member float SpriteVertex::yx
    return self.uglySide.call('ritual_get_12SpriteVertex2yx')

  @yy.GET
  def _getYy(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::yy'.
    """
    #  reads the data member float SpriteVertex::yy
    return self.uglySide.call('ritual_get_12SpriteVertex2yy')

  @tx.GET
  def _getTx(self) -> int:
    """
    Reads Qt's data member 'uchar SpriteVertex::tx'.
    """
    #  reads the data member uchar SpriteVertex::tx
    return self.uglySide.call('ritual_get_12SpriteVertex2tx')

  @ty.GET
  def _getTy(self) -> int:
    """
    Reads Qt's data member 'uchar SpriteVertex::ty'.
    """
    #  reads the data member uchar SpriteVertex::ty
    return self.uglySide.call('ritual_get_12SpriteVertex2ty')

  @autoRotate.GET
  def _getAutoRotate(self) -> int:
    """
    Reads Qt's data member 'uchar SpriteVertex::autoRotate'.
    """
    #  reads the data member uchar SpriteVertex::autoRotate
    return self.uglySide.call('ritual_get_12SpriteVertex10autoRotate')

  @_padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'uchar SpriteVertex::_padding'.
    """
    #  reads the data member uchar SpriteVertex::_padding
    return self.uglySide.call('ritual_get_12SpriteVertex8_padding')

  @animW.GET
  def _getAnimW(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::animW'.
    """
    #  reads the data member float SpriteVertex::animW
    return self.uglySide.call('ritual_get_12SpriteVertex5animW')

  @animH.GET
  def _getAnimH(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::animH'.
    """
    #  reads the data member float SpriteVertex::animH
    return self.uglySide.call('ritual_get_12SpriteVertex5animH')

  @animProgress.GET
  def _getAnimProgress(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::animProgress'.
    """
    #  reads the data member float SpriteVertex::animProgress
    return self.uglySide.call('ritual_get_12SpriteVertex12animProgress')

  @animX1.GET
  def _getAnimX1(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::animX1'.
    """
    #  reads the data member float SpriteVertex::animX1
    return self.uglySide.call('ritual_get_12SpriteVertex6animX1')

  @animY1.GET
  def _getAnimY1(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::animY1'.
    """
    #  reads the data member float SpriteVertex::animY1
    return self.uglySide.call('ritual_get_12SpriteVertex6animY1')

  @animX2.GET
  def _getAnimX2(self) -> float:
    """
    Reads Qt's data member 'float SpriteVertex::animX2'.
    """
    #  reads the data member float SpriteVertex::animX2
    return self.uglySide.call('ritual_get_12SpriteVertex6animX2')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float SpriteVertex::x
    self.uglySide.call('ritual_set_12SpriteVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float SpriteVertex::y
    self.uglySide.call('ritual_set_12SpriteVertex1y', value)

  @rotation.SET
  def _setRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::rotation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotation', value, int, float)
    #  writes the data member float SpriteVertex::rotation
    self.uglySide.call('ritual_set_12SpriteVertex8rotation', value)

  @rotationVelocity.SET
  def _setRotationVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::rotationVelocity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotationVelocity', value, int, float)
    #  writes the data member float SpriteVertex::rotationVelocity
    self.uglySide.call('ritual_set_12SpriteVertex16rotationVelocity', value)

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::t'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member float SpriteVertex::t
    self.uglySide.call('ritual_set_12SpriteVertex1t', value)

  @lifeSpan.SET
  def _setLifeSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::lifeSpan'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifeSpan', value, int, float)
    #  writes the data member float SpriteVertex::lifeSpan
    self.uglySide.call('ritual_set_12SpriteVertex8lifeSpan', value)

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float SpriteVertex::size
    self.uglySide.call('ritual_set_12SpriteVertex4size', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::endSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float SpriteVertex::endSize
    self.uglySide.call('ritual_set_12SpriteVertex7endSize', value)

  @vx.SET
  def _setVx(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::vx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vx', value, int, float)
    #  writes the data member float SpriteVertex::vx
    self.uglySide.call('ritual_set_12SpriteVertex2vx', value)

  @vy.SET
  def _setVy(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::vy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vy', value, int, float)
    #  writes the data member float SpriteVertex::vy
    self.uglySide.call('ritual_set_12SpriteVertex2vy', value)

  @ax.SET
  def _setAx(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::ax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ax', value, int, float)
    #  writes the data member float SpriteVertex::ax
    self.uglySide.call('ritual_set_12SpriteVertex2ax', value)

  @ay.SET
  def _setAy(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::ay'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ay', value, int, float)
    #  writes the data member float SpriteVertex::ay
    self.uglySide.call('ritual_set_12SpriteVertex2ay', value)

  @color.SET
  def _setColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub SpriteVertex::color'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('color', value, Color4ub)
    #  writes the data member Color4ub SpriteVertex::color
    self.uglySide.call(
        'ritual_set_12SpriteVertex5color', self._valueOf(value),
    )

  @xx.SET
  def _setXx(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::xx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xx', value, int, float)
    #  writes the data member float SpriteVertex::xx
    self.uglySide.call('ritual_set_12SpriteVertex2xx', value)

  @xy.SET
  def _setXy(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::xy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xy', value, int, float)
    #  writes the data member float SpriteVertex::xy
    self.uglySide.call('ritual_set_12SpriteVertex2xy', value)

  @yx.SET
  def _setYx(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::yx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yx', value, int, float)
    #  writes the data member float SpriteVertex::yx
    self.uglySide.call('ritual_set_12SpriteVertex2yx', value)

  @yy.SET
  def _setYy(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::yy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yy', value, int, float)
    #  writes the data member float SpriteVertex::yy
    self.uglySide.call('ritual_set_12SpriteVertex2yy', value)

  @tx.SET
  def _setTx(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar SpriteVertex::tx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tx', value, int)
    #  writes the data member uchar SpriteVertex::tx
    self.uglySide.call('ritual_set_12SpriteVertex2tx', value)

  @ty.SET
  def _setTy(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar SpriteVertex::ty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ty', value, int)
    #  writes the data member uchar SpriteVertex::ty
    self.uglySide.call('ritual_set_12SpriteVertex2ty', value)

  @autoRotate.SET
  def _setAutoRotate(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar SpriteVertex::autoRotate'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoRotate', value, int)
    #  writes the data member uchar SpriteVertex::autoRotate
    self.uglySide.call('ritual_set_12SpriteVertex10autoRotate', value)

  @_padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar SpriteVertex::_padding'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_padding', value, int)
    #  writes the data member uchar SpriteVertex::_padding
    self.uglySide.call('ritual_set_12SpriteVertex8_padding', value)

  @animW.SET
  def _setAnimW(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::animW'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animW', value, int, float)
    #  writes the data member float SpriteVertex::animW
    self.uglySide.call('ritual_set_12SpriteVertex5animW', value)

  @animH.SET
  def _setAnimH(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::animH'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animH', value, int, float)
    #  writes the data member float SpriteVertex::animH
    self.uglySide.call('ritual_set_12SpriteVertex5animH', value)

  @animProgress.SET
  def _setAnimProgress(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::animProgress'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animProgress', value, int, float)
    #  writes the data member float SpriteVertex::animProgress
    self.uglySide.call('ritual_set_12SpriteVertex12animProgress', value)

  @animX1.SET
  def _setAnimX1(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::animX1'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animX1', value, int, float)
    #  writes the data member float SpriteVertex::animX1
    self.uglySide.call('ritual_set_12SpriteVertex6animX1', value)

  @animY1.SET
  def _setAnimY1(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::animY1'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animY1', value, int, float)
    #  writes the data member float SpriteVertex::animY1
    self.uglySide.call('ritual_set_12SpriteVertex6animY1', value)

  @animX2.SET
  def _setAnimX2(self, value: float) -> None:
    """
    Writes Qt's data member 'float SpriteVertex::animX2'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animX2', value, int, float)
    #  writes the data member float SpriteVertex::animX2
    self.uglySide.call('ritual_set_12SpriteVertex6animX2', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SpriteVertex:
    """
    Gives a new SpriteVertex made by Qt's copy constructor: a C++
    SpriteVertex of its own, which Python owns, holding what this one holds.
    """
    return SpriteVertex(self)

  def __deepcopy__(self, memo: dict) -> SpriteVertex:
    """As '__copy__': C++ copies a SpriteVertex whole."""
    return SpriteVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'SpriteVertex::SpriteVertex()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/spritevertex.html#SpriteVertex
    """
    #  SpriteVertex::SpriteVertex()
    self._noteCreation(SpriteVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN12SpriteVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SpriteVertex) -> None:
    """
    Notes what was given, for Qt's 'SpriteVertex::SpriteVertex(const
    SpriteVertex &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/spritevertex.html#SpriteVertex

    Parameters
    ----------

    other : SpriteVertex
      Passed on as a value: Qt reads the C++ SpriteVertex, which stays
      Python's own.
    """
    #  SpriteVertex::SpriteVertex(const SpriteVertex &other)
    self._noteCreation(SpriteVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN12SpriteVertexC1ERKS_',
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
