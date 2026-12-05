"""
DeformableVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means DeformableVertex to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class DeformableVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DeformableVertex: a plain Python object standing in
  front of one C++ DeformableVertex.

  C++ hands a DeformableVertex around as a copy, so every C++
  DeformableVertex behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's DeformableVertex yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's DeformableVertex that Python
  can read are attributes, 21 in all: 'x', 'y', 'rotation',
  'rotationVelocity', 't', 'lifeSpan', 'size', 'endSize', 'vx', 'vy', 'ax',
  'ay', 'color', 'xx', 'xy', 'yx', 'yy', 'tx', 'ty', 'autoRotate',
  '_padding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DeformableVertex::~DeformableVertex()': the destructor: Python
    removes its C++ DeformableVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ DeformableVertex is created at the first use, not by
    'DeformableVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DeformableVertex back gives a copy the ritual made
    for Python, in a new cute DeformableVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DeformableVertex'

  #  Qt's '~DeformableVertex()'. Naming it makes this a value class: Python
  #  owns every C++ DeformableVertex behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16DeformableVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DeformableVertex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::x'.
    """
    #  reads the data member float DeformableVertex::x
    return self.uglySide.call('ritual_get_16DeformableVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::y'.
    """
    #  reads the data member float DeformableVertex::y
    return self.uglySide.call('ritual_get_16DeformableVertex1y')

  @rotation.GET
  def _getRotation(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::rotation'.
    """
    #  reads the data member float DeformableVertex::rotation
    return self.uglySide.call('ritual_get_16DeformableVertex8rotation')

  @rotationVelocity.GET
  def _getRotationVelocity(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::rotationVelocity'.
    """
    #  reads the data member float DeformableVertex::rotationVelocity
    return self.uglySide.call(
        'ritual_get_16DeformableVertex16rotationVelocity',
    )

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::t'.
    """
    #  reads the data member float DeformableVertex::t
    return self.uglySide.call('ritual_get_16DeformableVertex1t')

  @lifeSpan.GET
  def _getLifeSpan(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::lifeSpan'.
    """
    #  reads the data member float DeformableVertex::lifeSpan
    return self.uglySide.call('ritual_get_16DeformableVertex8lifeSpan')

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::size'.
    """
    #  reads the data member float DeformableVertex::size
    return self.uglySide.call('ritual_get_16DeformableVertex4size')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::endSize'.
    """
    #  reads the data member float DeformableVertex::endSize
    return self.uglySide.call('ritual_get_16DeformableVertex7endSize')

  @vx.GET
  def _getVx(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::vx'.
    """
    #  reads the data member float DeformableVertex::vx
    return self.uglySide.call('ritual_get_16DeformableVertex2vx')

  @vy.GET
  def _getVy(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::vy'.
    """
    #  reads the data member float DeformableVertex::vy
    return self.uglySide.call('ritual_get_16DeformableVertex2vy')

  @ax.GET
  def _getAx(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::ax'.
    """
    #  reads the data member float DeformableVertex::ax
    return self.uglySide.call('ritual_get_16DeformableVertex2ax')

  @ay.GET
  def _getAy(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::ay'.
    """
    #  reads the data member float DeformableVertex::ay
    return self.uglySide.call('ritual_get_16DeformableVertex2ay')

  @color.GET
  def _getColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub DeformableVertex::color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this DeformableVertex. It keeps this object alive while it is
    held.
    """
    #  reads the data member Color4ub DeformableVertex::color
    address = self.uglySide.call('ritual_get_16DeformableVertex5color')
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  @xx.GET
  def _getXx(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::xx'.
    """
    #  reads the data member float DeformableVertex::xx
    return self.uglySide.call('ritual_get_16DeformableVertex2xx')

  @xy.GET
  def _getXy(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::xy'.
    """
    #  reads the data member float DeformableVertex::xy
    return self.uglySide.call('ritual_get_16DeformableVertex2xy')

  @yx.GET
  def _getYx(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::yx'.
    """
    #  reads the data member float DeformableVertex::yx
    return self.uglySide.call('ritual_get_16DeformableVertex2yx')

  @yy.GET
  def _getYy(self) -> float:
    """
    Reads Qt's data member 'float DeformableVertex::yy'.
    """
    #  reads the data member float DeformableVertex::yy
    return self.uglySide.call('ritual_get_16DeformableVertex2yy')

  @tx.GET
  def _getTx(self) -> int:
    """
    Reads Qt's data member 'uchar DeformableVertex::tx'.
    """
    #  reads the data member uchar DeformableVertex::tx
    return self.uglySide.call('ritual_get_16DeformableVertex2tx')

  @ty.GET
  def _getTy(self) -> int:
    """
    Reads Qt's data member 'uchar DeformableVertex::ty'.
    """
    #  reads the data member uchar DeformableVertex::ty
    return self.uglySide.call('ritual_get_16DeformableVertex2ty')

  @autoRotate.GET
  def _getAutoRotate(self) -> int:
    """
    Reads Qt's data member 'uchar DeformableVertex::autoRotate'.
    """
    #  reads the data member uchar DeformableVertex::autoRotate
    return self.uglySide.call('ritual_get_16DeformableVertex10autoRotate')

  @_padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'uchar DeformableVertex::_padding'.
    """
    #  reads the data member uchar DeformableVertex::_padding
    return self.uglySide.call('ritual_get_16DeformableVertex8_padding')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float DeformableVertex::x
    self.uglySide.call('ritual_set_16DeformableVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float DeformableVertex::y
    self.uglySide.call('ritual_set_16DeformableVertex1y', value)

  @rotation.SET
  def _setRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::rotation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotation', value, int, float)
    #  writes the data member float DeformableVertex::rotation
    self.uglySide.call('ritual_set_16DeformableVertex8rotation', value)

  @rotationVelocity.SET
  def _setRotationVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::rotationVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotationVelocity', value, int, float)
    #  writes the data member float DeformableVertex::rotationVelocity
    self.uglySide.call(
        'ritual_set_16DeformableVertex16rotationVelocity', value,
    )

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::t'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member float DeformableVertex::t
    self.uglySide.call('ritual_set_16DeformableVertex1t', value)

  @lifeSpan.SET
  def _setLifeSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::lifeSpan'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifeSpan', value, int, float)
    #  writes the data member float DeformableVertex::lifeSpan
    self.uglySide.call('ritual_set_16DeformableVertex8lifeSpan', value)

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float DeformableVertex::size
    self.uglySide.call('ritual_set_16DeformableVertex4size', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::endSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float DeformableVertex::endSize
    self.uglySide.call('ritual_set_16DeformableVertex7endSize', value)

  @vx.SET
  def _setVx(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::vx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vx', value, int, float)
    #  writes the data member float DeformableVertex::vx
    self.uglySide.call('ritual_set_16DeformableVertex2vx', value)

  @vy.SET
  def _setVy(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::vy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vy', value, int, float)
    #  writes the data member float DeformableVertex::vy
    self.uglySide.call('ritual_set_16DeformableVertex2vy', value)

  @ax.SET
  def _setAx(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::ax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ax', value, int, float)
    #  writes the data member float DeformableVertex::ax
    self.uglySide.call('ritual_set_16DeformableVertex2ax', value)

  @ay.SET
  def _setAy(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::ay'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ay', value, int, float)
    #  writes the data member float DeformableVertex::ay
    self.uglySide.call('ritual_set_16DeformableVertex2ay', value)

  @color.SET
  def _setColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub DeformableVertex::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('color', value, Color4ub)
    #  writes the data member Color4ub DeformableVertex::color
    self.uglySide.call(
        'ritual_set_16DeformableVertex5color', self._valueOf(value),
    )

  @xx.SET
  def _setXx(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::xx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xx', value, int, float)
    #  writes the data member float DeformableVertex::xx
    self.uglySide.call('ritual_set_16DeformableVertex2xx', value)

  @xy.SET
  def _setXy(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::xy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xy', value, int, float)
    #  writes the data member float DeformableVertex::xy
    self.uglySide.call('ritual_set_16DeformableVertex2xy', value)

  @yx.SET
  def _setYx(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::yx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yx', value, int, float)
    #  writes the data member float DeformableVertex::yx
    self.uglySide.call('ritual_set_16DeformableVertex2yx', value)

  @yy.SET
  def _setYy(self, value: float) -> None:
    """
    Writes Qt's data member 'float DeformableVertex::yy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yy', value, int, float)
    #  writes the data member float DeformableVertex::yy
    self.uglySide.call('ritual_set_16DeformableVertex2yy', value)

  @tx.SET
  def _setTx(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar DeformableVertex::tx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tx', value, int)
    #  writes the data member uchar DeformableVertex::tx
    self.uglySide.call('ritual_set_16DeformableVertex2tx', value)

  @ty.SET
  def _setTy(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar DeformableVertex::ty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ty', value, int)
    #  writes the data member uchar DeformableVertex::ty
    self.uglySide.call('ritual_set_16DeformableVertex2ty', value)

  @autoRotate.SET
  def _setAutoRotate(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar DeformableVertex::autoRotate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoRotate', value, int)
    #  writes the data member uchar DeformableVertex::autoRotate
    self.uglySide.call('ritual_set_16DeformableVertex10autoRotate', value)

  @_padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar DeformableVertex::_padding'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_padding', value, int)
    #  writes the data member uchar DeformableVertex::_padding
    self.uglySide.call('ritual_set_16DeformableVertex8_padding', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DeformableVertex:
    """
    Gives a new DeformableVertex made by Qt's copy constructor: a C++
    DeformableVertex of its own, which Python owns, holding what this one
    holds.
    """
    return DeformableVertex(self)

  def __deepcopy__(self, memo: dict) -> DeformableVertex:
    """As '__copy__': C++ copies a DeformableVertex whole."""
    return DeformableVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DeformableVertex::DeformableVertex()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/deformablevertex.html#DeformableVertex
    """
    #  DeformableVertex::DeformableVertex()
    self._noteCreation(DeformableVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN16DeformableVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DeformableVertex) -> None:
    """
    Notes what was given, for Qt's 'DeformableVertex::DeformableVertex(const
    DeformableVertex &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/deformablevertex.html#DeformableVertex

    Parameters
    ----------

    other : DeformableVertex
      Passed on as a value: Qt reads the C++ DeformableVertex, which stays
      Python's own.
    """
    #  DeformableVertex::DeformableVertex(const DeformableVertex &other)
    self._noteCreation(DeformableVertex, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN16DeformableVertexC1ERKS_',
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
