"""
QSSGLineParticle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLineParticle to be private: it declares the class in a header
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


class QSSGLineParticle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLineParticle: a plain Python object standing in
  front of one C++ QSSGLineParticle.

  C++ hands a QSSGLineParticle around as a copy, so every C++
  QSSGLineParticle behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGLineParticle yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGLineParticle that Python
  can read are attributes, 8 in all: 'position', 'size', 'color', 'binormal',
  'animationFrame', 'age', 'length', 'fill'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLineParticle::~QSSGLineParticle()': the destructor: Python
    removes its C++ QSSGLineParticle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGLineParticle is created at the first use, not by
    'QSSGLineParticle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGLineParticle back gives a copy the ritual made
    for Python, in a new cute QSSGLineParticle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLineParticle'

  #  Qt's '~QSSGLineParticle()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGLineParticle behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSSGLineParticleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLineParticle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  position = Field()
  size = Field()
  color = Field()
  binormal = Field()
  animationFrame = Field()
  age = Field()
  length = Field()
  fill = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGLineParticle::position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGLineParticle::position
    address = self.uglySide.call('ritual_get_16QSSGLineParticle8position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float QSSGLineParticle::size'.
    """
    #  reads the data member float QSSGLineParticle::size
    return self.uglySide.call('ritual_get_16QSSGLineParticle4size')

  @color.GET
  def _getColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGLineParticle::color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector4D QSSGLineParticle::color
    address = self.uglySide.call('ritual_get_16QSSGLineParticle5color')
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @binormal.GET
  def _getBinormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGLineParticle::binormal' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGLineParticle::binormal
    address = self.uglySide.call('ritual_get_16QSSGLineParticle8binormal')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @animationFrame.GET
  def _getAnimationFrame(self) -> float:
    """
    Reads Qt's data member 'float QSSGLineParticle::animationFrame'.
    """
    #  reads the data member float QSSGLineParticle::animationFrame
    return self.uglySide.call(
        'ritual_get_16QSSGLineParticle14animationFrame',
    )

  @age.GET
  def _getAge(self) -> float:
    """
    Reads Qt's data member 'float QSSGLineParticle::age'.
    """
    #  reads the data member float QSSGLineParticle::age
    return self.uglySide.call('ritual_get_16QSSGLineParticle3age')

  @length.GET
  def _getLength(self) -> float:
    """
    Reads Qt's data member 'float QSSGLineParticle::length'.
    """
    #  reads the data member float QSSGLineParticle::length
    return self.uglySide.call('ritual_get_16QSSGLineParticle6length')

  @fill.GET
  def _getFill(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGLineParticle::fill' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector2D QSSGLineParticle::fill
    address = self.uglySide.call('ritual_get_16QSSGLineParticle4fill')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGLineParticle::position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D QSSGLineParticle::position
    self.uglySide.call(
        'ritual_set_16QSSGLineParticle8position', self._valueOf(value),
    )

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLineParticle::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float QSSGLineParticle::size
    self.uglySide.call('ritual_set_16QSSGLineParticle4size', value)

  @color.SET
  def _setColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGLineParticle::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('color', value, QVector4D)
    #  writes the data member QVector4D QSSGLineParticle::color
    self.uglySide.call(
        'ritual_set_16QSSGLineParticle5color', self._valueOf(value),
    )

  @binormal.SET
  def _setBinormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGLineParticle::binormal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('binormal', value, QVector3D)
    #  writes the data member QVector3D QSSGLineParticle::binormal
    self.uglySide.call(
        'ritual_set_16QSSGLineParticle8binormal', self._valueOf(value),
    )

  @animationFrame.SET
  def _setAnimationFrame(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLineParticle::animationFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animationFrame', value, int, float)
    #  writes the data member float QSSGLineParticle::animationFrame
    self.uglySide.call(
        'ritual_set_16QSSGLineParticle14animationFrame', value,
    )

  @age.SET
  def _setAge(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLineParticle::age'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('age', value, int, float)
    #  writes the data member float QSSGLineParticle::age
    self.uglySide.call('ritual_set_16QSSGLineParticle3age', value)

  @length.SET
  def _setLength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLineParticle::length'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('length', value, int, float)
    #  writes the data member float QSSGLineParticle::length
    self.uglySide.call('ritual_set_16QSSGLineParticle6length', value)

  @fill.SET
  def _setFill(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGLineParticle::fill'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('fill', value, QVector2D)
    #  writes the data member QVector2D QSSGLineParticle::fill
    self.uglySide.call(
        'ritual_set_16QSSGLineParticle4fill', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLineParticle:
    """
    Gives a new QSSGLineParticle made by Qt's copy constructor: a C++
    QSSGLineParticle of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGLineParticle(self)

  def __deepcopy__(self, memo: dict) -> QSSGLineParticle:
    """As '__copy__': C++ copies a QSSGLineParticle whole."""
    return QSSGLineParticle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGLineParticle::QSSGLineParticle()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglineparticle.html#QSSGLineParticle
    """
    #  QSSGLineParticle::QSSGLineParticle()
    self._noteCreation(QSSGLineParticle, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGLineParticleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGLineParticle) -> None:
    """
    Notes what was given, for Qt's 'QSSGLineParticle::QSSGLineParticle(const
    QSSGLineParticle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglineparticle.html#QSSGLineParticle

    Parameters
    ----------

    other : QSSGLineParticle
      Passed on as a value: Qt reads the C++ QSSGLineParticle, which stays
      Python's own.
    """
    #  QSSGLineParticle::QSSGLineParticle(const QSSGLineParticle &other)
    self._noteCreation(QSSGLineParticle, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGLineParticleC1ERKS_',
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
