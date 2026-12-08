"""
QQuickParticleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickParticleData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickParticleSystem, QQuickV4ParticleData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickParticleSystem = WAIT['QQuickParticleSystem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickParticleData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickParticleData: a plain Python object standing in
  front of one C++ QQuickParticleData.

  C++ hands a QQuickParticleData around as a copy, so every C++
  QQuickParticleData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickParticleData that has a ritual and that Python
  can call so far, 20 names in all: 'setInstantaneousAX',
  'setInstantaneousVX', 'setInstantaneousX', 'setInstantaneousAY',
  'setInstantaneousVY', 'setInstantaneousY', 'curX', 'curVX', 'curAX',
  'curY', 'curVY', 'curAY', 'debugDump', 'stillAlive', 'alive', 'lifeLeft',
  'curSize', 'v4Value', 'extendLife', 'EPSILON'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQuickParticleData that
  Python can read are attributes, 36 in all: 'index', 'systemIndex', 'x',
  'y', 't', 'lifeSpan', 'size', 'endSize', 'vx', 'vy', 'ax', 'ay', 'color',
  'xx', 'xy', 'yx', 'yy', 'rotation', 'rotationVelocity', 'autoRotate',
  'animIdx', 'frameDuration', 'frameAt', 'frameCount', 'animT', 'animX',
  'animY', 'animWidth', 'animHeight', 'groupId', 'colorOwner',
  'rotationOwner', 'deformationOwner', 'animationOwner', 'delegate',
  'update'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickParticleData::~QQuickParticleData()': the destructor: Python
    removes its C++ QQuickParticleData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickParticleData is created at the first use, not by
    'QQuickParticleData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickParticleData back gives a copy the ritual made
    for Python, in a new cute QQuickParticleData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def EPSILON() -> float:
    """
    Calls Qt's 'float QQuickParticleData::EPSILON()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#EPSILON
    """
    #  float QQuickParticleData::EPSILON()
    return Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18QQuickParticleData7EPSILONEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParticleData'

  #  Qt's '~QQuickParticleData()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickParticleData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickParticleDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickParticleData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  systemIndex = Field()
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
  xx = Field()
  xy = Field()
  yx = Field()
  yy = Field()
  rotation = Field()
  rotationVelocity = Field()
  autoRotate = Field()
  animIdx = Field()
  frameDuration = Field()
  frameAt = Field()
  frameCount = Field()
  animT = Field()
  animX = Field()
  animY = Field()
  animWidth = Field()
  animHeight = Field()
  groupId = Field()
  colorOwner = Field()
  rotationOwner = Field()
  deformationOwner = Field()
  animationOwner = Field()
  delegate = Field()
  update = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleData::index'.
    """
    #  reads the data member int QQuickParticleData::index
    return self.uglySide.call('ritual_get_18QQuickParticleData5index')

  @systemIndex.GET
  def _getSystemIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleData::systemIndex'.
    """
    #  reads the data member int QQuickParticleData::systemIndex
    return self.uglySide.call('ritual_get_18QQuickParticleData11systemIndex')

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::x'.
    """
    #  reads the data member float QQuickParticleData::x
    return self.uglySide.call('ritual_get_18QQuickParticleData1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::y'.
    """
    #  reads the data member float QQuickParticleData::y
    return self.uglySide.call('ritual_get_18QQuickParticleData1y')

  @t.GET
  def _getT(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::t'.
    """
    #  reads the data member float QQuickParticleData::t
    return self.uglySide.call('ritual_get_18QQuickParticleData1t')

  @lifeSpan.GET
  def _getLifeSpan(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::lifeSpan'.
    """
    #  reads the data member float QQuickParticleData::lifeSpan
    return self.uglySide.call('ritual_get_18QQuickParticleData8lifeSpan')

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::size'.
    """
    #  reads the data member float QQuickParticleData::size
    return self.uglySide.call('ritual_get_18QQuickParticleData4size')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::endSize'.
    """
    #  reads the data member float QQuickParticleData::endSize
    return self.uglySide.call('ritual_get_18QQuickParticleData7endSize')

  @vx.GET
  def _getVx(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::vx'.
    """
    #  reads the data member float QQuickParticleData::vx
    return self.uglySide.call('ritual_get_18QQuickParticleData2vx')

  @vy.GET
  def _getVy(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::vy'.
    """
    #  reads the data member float QQuickParticleData::vy
    return self.uglySide.call('ritual_get_18QQuickParticleData2vy')

  @ax.GET
  def _getAx(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::ax'.
    """
    #  reads the data member float QQuickParticleData::ax
    return self.uglySide.call('ritual_get_18QQuickParticleData2ax')

  @ay.GET
  def _getAy(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::ay'.
    """
    #  reads the data member float QQuickParticleData::ay
    return self.uglySide.call('ritual_get_18QQuickParticleData2ay')

  @color.GET
  def _getColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub QQuickParticleData::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickParticleData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Color4ub QQuickParticleData::color
    address = self.uglySide.call('ritual_get_18QQuickParticleData5color')
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  @xx.GET
  def _getXx(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::xx'.
    """
    #  reads the data member float QQuickParticleData::xx
    return self.uglySide.call('ritual_get_18QQuickParticleData2xx')

  @xy.GET
  def _getXy(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::xy'.
    """
    #  reads the data member float QQuickParticleData::xy
    return self.uglySide.call('ritual_get_18QQuickParticleData2xy')

  @yx.GET
  def _getYx(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::yx'.
    """
    #  reads the data member float QQuickParticleData::yx
    return self.uglySide.call('ritual_get_18QQuickParticleData2yx')

  @yy.GET
  def _getYy(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::yy'.
    """
    #  reads the data member float QQuickParticleData::yy
    return self.uglySide.call('ritual_get_18QQuickParticleData2yy')

  @rotation.GET
  def _getRotation(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::rotation'.
    """
    #  reads the data member float QQuickParticleData::rotation
    return self.uglySide.call('ritual_get_18QQuickParticleData8rotation')

  @rotationVelocity.GET
  def _getRotationVelocity(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::rotationVelocity'.
    """
    #  reads the data member float QQuickParticleData::rotationVelocity
    return self.uglySide.call(
        'ritual_get_18QQuickParticleData16rotationVelocity',
    )

  @autoRotate.GET
  def _getAutoRotate(self) -> int:
    """
    Reads Qt's data member 'uchar QQuickParticleData::autoRotate'.
    """
    #  reads the data member uchar QQuickParticleData::autoRotate
    return self.uglySide.call('ritual_get_18QQuickParticleData10autoRotate')

  @animIdx.GET
  def _getAnimIdx(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::animIdx'.
    """
    #  reads the data member float QQuickParticleData::animIdx
    return self.uglySide.call('ritual_get_18QQuickParticleData7animIdx')

  @frameDuration.GET
  def _getFrameDuration(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::frameDuration'.
    """
    #  reads the data member float QQuickParticleData::frameDuration
    return self.uglySide.call(
        'ritual_get_18QQuickParticleData13frameDuration',
    )

  @frameAt.GET
  def _getFrameAt(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::frameAt'.
    """
    #  reads the data member float QQuickParticleData::frameAt
    return self.uglySide.call('ritual_get_18QQuickParticleData7frameAt')

  @frameCount.GET
  def _getFrameCount(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::frameCount'.
    """
    #  reads the data member float QQuickParticleData::frameCount
    return self.uglySide.call('ritual_get_18QQuickParticleData10frameCount')

  @animT.GET
  def _getAnimT(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::animT'.
    """
    #  reads the data member float QQuickParticleData::animT
    return self.uglySide.call('ritual_get_18QQuickParticleData5animT')

  @animX.GET
  def _getAnimX(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::animX'.
    """
    #  reads the data member float QQuickParticleData::animX
    return self.uglySide.call('ritual_get_18QQuickParticleData5animX')

  @animY.GET
  def _getAnimY(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::animY'.
    """
    #  reads the data member float QQuickParticleData::animY
    return self.uglySide.call('ritual_get_18QQuickParticleData5animY')

  @animWidth.GET
  def _getAnimWidth(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::animWidth'.
    """
    #  reads the data member float QQuickParticleData::animWidth
    return self.uglySide.call('ritual_get_18QQuickParticleData9animWidth')

  @animHeight.GET
  def _getAnimHeight(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::animHeight'.
    """
    #  reads the data member float QQuickParticleData::animHeight
    return self.uglySide.call('ritual_get_18QQuickParticleData10animHeight')

  @groupId.GET
  def _getGroupId(self) -> int:
    """
    Reads Qt's data member 'QQuickParticleGroupData::ID
    QQuickParticleData::groupId'.
    """
    #  reads the data member QQuickParticleGroupData::ID
    #      QQuickParticleData::groupId
    return self.uglySide.call('ritual_get_18QQuickParticleData7groupId')

  @colorOwner.GET
  def _getColorOwner(self) -> Optional[QQuickImageParticle]:
    """
    Reads Qt's data member 'QQuickImageParticle *
    QQuickParticleData::colorOwner'.
    """
    #  reads the data member QQuickImageParticle *
    #      QQuickParticleData::colorOwner
    address = self.uglySide.call(
        'ritual_get_18QQuickParticleData10colorOwner',
    )
    from . import QQuickImageParticle
    return QQuickImageParticle._cuteAt(address)

  @rotationOwner.GET
  def _getRotationOwner(self) -> Optional[QQuickImageParticle]:
    """
    Reads Qt's data member 'QQuickImageParticle *
    QQuickParticleData::rotationOwner'.
    """
    #  reads the data member QQuickImageParticle *
    #      QQuickParticleData::rotationOwner
    address = self.uglySide.call(
        'ritual_get_18QQuickParticleData13rotationOwner',
    )
    from . import QQuickImageParticle
    return QQuickImageParticle._cuteAt(address)

  @deformationOwner.GET
  def _getDeformationOwner(self) -> Optional[QQuickImageParticle]:
    """
    Reads Qt's data member 'QQuickImageParticle *
    QQuickParticleData::deformationOwner'.
    """
    #  reads the data member QQuickImageParticle *
    #      QQuickParticleData::deformationOwner
    address = self.uglySide.call(
        'ritual_get_18QQuickParticleData16deformationOwner',
    )
    from . import QQuickImageParticle
    return QQuickImageParticle._cuteAt(address)

  @animationOwner.GET
  def _getAnimationOwner(self) -> Optional[QQuickImageParticle]:
    """
    Reads Qt's data member 'QQuickImageParticle *
    QQuickParticleData::animationOwner'.
    """
    #  reads the data member QQuickImageParticle *
    #      QQuickParticleData::animationOwner
    address = self.uglySide.call(
        'ritual_get_18QQuickParticleData14animationOwner',
    )
    from . import QQuickImageParticle
    return QQuickImageParticle._cuteAt(address)

  @delegate.GET
  def _getDelegate(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickParticleData::delegate'.
    """
    #  reads the data member QQuickItem * QQuickParticleData::delegate
    address = self.uglySide.call('ritual_get_18QQuickParticleData8delegate')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @update.GET
  def _getUpdate(self) -> float:
    """
    Reads Qt's data member 'float QQuickParticleData::update'.
    """
    #  reads the data member float QQuickParticleData::update
    return self.uglySide.call('ritual_get_18QQuickParticleData6update')

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curX(self, particleSystem: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curX(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curX

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curX(QQuickParticleSystem *particleSystem)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData4curXEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curVX(self, particleSystem: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curVX(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curVX

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curVX(QQuickParticleSystem *particleSystem)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData5curVXEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload()
  def curAX(self) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curAX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curAX
    """
    #  float QQuickParticleData::curAX() const
    return self.uglySide.call('ritual_ZNK18QQuickParticleData5curAXEv')

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curAX(self, a0: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curAX(QQuickParticleSystem *a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curAX

    Parameters
    ----------

    a0 : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curAX(QQuickParticleSystem *a0) const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData5curAXEP20QQuickParticleSystem',
        self._addressOf(a0),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curY(self, particleSystem: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curY(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curY

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curY(QQuickParticleSystem *particleSystem)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData4curYEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curVY(self, particleSystem: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curVY(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curVY

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curVY(QQuickParticleSystem *particleSystem)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData5curVYEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload()
  def curAY(self) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curAY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curAY
    """
    #  float QQuickParticleData::curAY() const
    return self.uglySide.call('ritual_ZNK18QQuickParticleData5curAYEv')

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curAY(self, a0: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curAY(QQuickParticleSystem *a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curAY

    Parameters
    ----------

    a0 : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curAY(QQuickParticleSystem *a0) const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData5curAYEP20QQuickParticleSystem',
        self._addressOf(a0),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def stillAlive(
      self,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickParticleData::stillAlive(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#stillAlive

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickParticleData::stillAlive(QQuickParticleSystem
    #      *particleSystem) const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData10stillAliveEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def alive(self, particleSystem: Optional[QQuickParticleSystem]) -> bool:
    """
    Calls Qt's 'bool QQuickParticleData::alive(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#alive

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickParticleData::alive(QQuickParticleSystem *particleSystem)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData5aliveEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def lifeLeft(
      self,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> float:
    """
    Calls Qt's 'float QQuickParticleData::lifeLeft(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#lifeLeft

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::lifeLeft(QQuickParticleSystem
    #      *particleSystem) const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData8lifeLeftEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def curSize(self, particleSystem: Optional[QQuickParticleSystem]) -> float:
    """
    Calls Qt's 'float QQuickParticleData::curSize(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#curSize

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  float QQuickParticleData::curSize(QQuickParticleSystem
    #      *particleSystem) const
    return self.uglySide.call(
        'ritual_ZNK18QQuickParticleData7curSizeEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleData::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QQuickParticleData::index
    self.uglySide.call('ritual_set_18QQuickParticleData5index', value)

  @systemIndex.SET
  def _setSystemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleData::systemIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('systemIndex', value, int)
    #  writes the data member int QQuickParticleData::systemIndex
    self.uglySide.call('ritual_set_18QQuickParticleData11systemIndex', value)

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float QQuickParticleData::x
    self.uglySide.call('ritual_set_18QQuickParticleData1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float QQuickParticleData::y
    self.uglySide.call('ritual_set_18QQuickParticleData1y', value)

  @t.SET
  def _setT(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::t'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('t', value, int, float)
    #  writes the data member float QQuickParticleData::t
    self.uglySide.call('ritual_set_18QQuickParticleData1t', value)

  @lifeSpan.SET
  def _setLifeSpan(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::lifeSpan'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifeSpan', value, int, float)
    #  writes the data member float QQuickParticleData::lifeSpan
    self.uglySide.call('ritual_set_18QQuickParticleData8lifeSpan', value)

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float QQuickParticleData::size
    self.uglySide.call('ritual_set_18QQuickParticleData4size', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::endSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float QQuickParticleData::endSize
    self.uglySide.call('ritual_set_18QQuickParticleData7endSize', value)

  @vx.SET
  def _setVx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::vx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vx', value, int, float)
    #  writes the data member float QQuickParticleData::vx
    self.uglySide.call('ritual_set_18QQuickParticleData2vx', value)

  @vy.SET
  def _setVy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::vy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vy', value, int, float)
    #  writes the data member float QQuickParticleData::vy
    self.uglySide.call('ritual_set_18QQuickParticleData2vy', value)

  @ax.SET
  def _setAx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::ax'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ax', value, int, float)
    #  writes the data member float QQuickParticleData::ax
    self.uglySide.call('ritual_set_18QQuickParticleData2ax', value)

  @ay.SET
  def _setAy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::ay'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ay', value, int, float)
    #  writes the data member float QQuickParticleData::ay
    self.uglySide.call('ritual_set_18QQuickParticleData2ay', value)

  @color.SET
  def _setColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub QQuickParticleData::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('color', value, Color4ub)
    #  writes the data member Color4ub QQuickParticleData::color
    self.uglySide.call(
        'ritual_set_18QQuickParticleData5color', self._valueOf(value),
    )

  @xx.SET
  def _setXx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::xx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xx', value, int, float)
    #  writes the data member float QQuickParticleData::xx
    self.uglySide.call('ritual_set_18QQuickParticleData2xx', value)

  @xy.SET
  def _setXy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::xy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xy', value, int, float)
    #  writes the data member float QQuickParticleData::xy
    self.uglySide.call('ritual_set_18QQuickParticleData2xy', value)

  @yx.SET
  def _setYx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::yx'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yx', value, int, float)
    #  writes the data member float QQuickParticleData::yx
    self.uglySide.call('ritual_set_18QQuickParticleData2yx', value)

  @yy.SET
  def _setYy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::yy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yy', value, int, float)
    #  writes the data member float QQuickParticleData::yy
    self.uglySide.call('ritual_set_18QQuickParticleData2yy', value)

  @rotation.SET
  def _setRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotation', value, int, float)
    #  writes the data member float QQuickParticleData::rotation
    self.uglySide.call('ritual_set_18QQuickParticleData8rotation', value)

  @rotationVelocity.SET
  def _setRotationVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::rotationVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotationVelocity', value, int, float)
    #  writes the data member float QQuickParticleData::rotationVelocity
    self.uglySide.call(
        'ritual_set_18QQuickParticleData16rotationVelocity', value,
    )

  @autoRotate.SET
  def _setAutoRotate(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QQuickParticleData::autoRotate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoRotate', value, int)
    #  writes the data member uchar QQuickParticleData::autoRotate
    self.uglySide.call('ritual_set_18QQuickParticleData10autoRotate', value)

  @animIdx.SET
  def _setAnimIdx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::animIdx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animIdx', value, int, float)
    #  writes the data member float QQuickParticleData::animIdx
    self.uglySide.call('ritual_set_18QQuickParticleData7animIdx', value)

  @frameDuration.SET
  def _setFrameDuration(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::frameDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('frameDuration', value, int, float)
    #  writes the data member float QQuickParticleData::frameDuration
    self.uglySide.call(
        'ritual_set_18QQuickParticleData13frameDuration', value,
    )

  @frameAt.SET
  def _setFrameAt(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::frameAt'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('frameAt', value, int, float)
    #  writes the data member float QQuickParticleData::frameAt
    self.uglySide.call('ritual_set_18QQuickParticleData7frameAt', value)

  @frameCount.SET
  def _setFrameCount(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::frameCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('frameCount', value, int, float)
    #  writes the data member float QQuickParticleData::frameCount
    self.uglySide.call('ritual_set_18QQuickParticleData10frameCount', value)

  @animT.SET
  def _setAnimT(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::animT'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animT', value, int, float)
    #  writes the data member float QQuickParticleData::animT
    self.uglySide.call('ritual_set_18QQuickParticleData5animT', value)

  @animX.SET
  def _setAnimX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::animX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animX', value, int, float)
    #  writes the data member float QQuickParticleData::animX
    self.uglySide.call('ritual_set_18QQuickParticleData5animX', value)

  @animY.SET
  def _setAnimY(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::animY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animY', value, int, float)
    #  writes the data member float QQuickParticleData::animY
    self.uglySide.call('ritual_set_18QQuickParticleData5animY', value)

  @animWidth.SET
  def _setAnimWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::animWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animWidth', value, int, float)
    #  writes the data member float QQuickParticleData::animWidth
    self.uglySide.call('ritual_set_18QQuickParticleData9animWidth', value)

  @animHeight.SET
  def _setAnimHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::animHeight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animHeight', value, int, float)
    #  writes the data member float QQuickParticleData::animHeight
    self.uglySide.call('ritual_set_18QQuickParticleData10animHeight', value)

  @groupId.SET
  def _setGroupId(self, value: int) -> None:
    """
    Writes Qt's data member 'QQuickParticleGroupData::ID
    QQuickParticleData::groupId'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('groupId', value, int)
    #  writes the data member QQuickParticleGroupData::ID
    #      QQuickParticleData::groupId
    self.uglySide.call('ritual_set_18QQuickParticleData7groupId', value)

  @colorOwner.SET
  def _setColorOwner(self, value: QQuickImageParticle) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle *
    QQuickParticleData::colorOwner'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickImageParticle
    if not isinstance(value, (QQuickImageParticle, NoneType)):
      raise TypeException('colorOwner', value, QQuickImageParticle, NoneType)
    #  writes the data member QQuickImageParticle *
    #      QQuickParticleData::colorOwner
    self.uglySide.call(
        'ritual_set_18QQuickParticleData10colorOwner',
        self._addressOf(value),
    )

  @rotationOwner.SET
  def _setRotationOwner(self, value: QQuickImageParticle) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle *
    QQuickParticleData::rotationOwner'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickImageParticle
    if not isinstance(value, (QQuickImageParticle, NoneType)):
      raise TypeException(
          'rotationOwner', value, QQuickImageParticle, NoneType)
    #  writes the data member QQuickImageParticle *
    #      QQuickParticleData::rotationOwner
    self.uglySide.call(
        'ritual_set_18QQuickParticleData13rotationOwner',
        self._addressOf(value),
    )

  @deformationOwner.SET
  def _setDeformationOwner(self, value: QQuickImageParticle) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle *
    QQuickParticleData::deformationOwner'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickImageParticle
    if not isinstance(value, (QQuickImageParticle, NoneType)):
      raise TypeException(
          'deformationOwner', value, QQuickImageParticle, NoneType)
    #  writes the data member QQuickImageParticle *
    #      QQuickParticleData::deformationOwner
    self.uglySide.call(
        'ritual_set_18QQuickParticleData16deformationOwner',
        self._addressOf(value),
    )

  @animationOwner.SET
  def _setAnimationOwner(self, value: QQuickImageParticle) -> None:
    """
    Writes Qt's data member 'QQuickImageParticle *
    QQuickParticleData::animationOwner'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickImageParticle
    if not isinstance(value, (QQuickImageParticle, NoneType)):
      raise TypeException(
          'animationOwner', value, QQuickImageParticle, NoneType)
    #  writes the data member QQuickImageParticle *
    #      QQuickParticleData::animationOwner
    self.uglySide.call(
        'ritual_set_18QQuickParticleData14animationOwner',
        self._addressOf(value),
    )

  @delegate.SET
  def _setDelegate(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickParticleData::delegate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('delegate', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickParticleData::delegate
    self.uglySide.call(
        'ritual_set_18QQuickParticleData8delegate', self._addressOf(value),
    )

  @update.SET
  def _setUpdate(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuickParticleData::update'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('update', value, int, float)
    #  writes the data member float QQuickParticleData::update
    self.uglySide.call('ritual_set_18QQuickParticleData6update', value)

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def setInstantaneousAX(
      self,
      ax: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::setInstantaneousAX(float ax,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#setInstantaneousAX

    Parameters
    ----------

    ax : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::setInstantaneousAX(float ax,
    #      QQuickParticleSystem *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData18setInstantaneousAXEfP20QQuickPartic'
        'leSystem',
        ax, self._addressOf(particleSystem),
    )

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def setInstantaneousVX(
      self,
      vx: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::setInstantaneousVX(float vx,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#setInstantaneousVX

    Parameters
    ----------

    vx : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::setInstantaneousVX(float vx,
    #      QQuickParticleSystem *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData18setInstantaneousVXEfP20QQuickPartic'
        'leSystem',
        vx, self._addressOf(particleSystem),
    )

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def setInstantaneousX(
      self,
      x: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::setInstantaneousX(float x,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#setInstantaneousX

    Parameters
    ----------

    x : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::setInstantaneousX(float x,
    #      QQuickParticleSystem *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData17setInstantaneousXEfP20QQuickParticl'
        'eSystem',
        x, self._addressOf(particleSystem),
    )

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def setInstantaneousAY(
      self,
      ay: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::setInstantaneousAY(float ay,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#setInstantaneousAY

    Parameters
    ----------

    ay : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::setInstantaneousAY(float ay,
    #      QQuickParticleSystem *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData18setInstantaneousAYEfP20QQuickPartic'
        'leSystem',
        ay, self._addressOf(particleSystem),
    )

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def setInstantaneousVY(
      self,
      vy: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::setInstantaneousVY(float vy,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#setInstantaneousVY

    Parameters
    ----------

    vy : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::setInstantaneousVY(float vy,
    #      QQuickParticleSystem *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData18setInstantaneousVYEfP20QQuickPartic'
        'leSystem',
        vy, self._addressOf(particleSystem),
    )

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def setInstantaneousY(
      self,
      y: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::setInstantaneousY(float y,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#setInstantaneousY

    Parameters
    ----------

    y : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::setInstantaneousY(float y,
    #      QQuickParticleSystem *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData17setInstantaneousYEfP20QQuickParticl'
        'eSystem',
        y, self._addressOf(particleSystem),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickParticleData:
    """
    Gives a new QQuickParticleData made by Qt's copy constructor: a C++
    QQuickParticleData of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickParticleData(self)

  def __deepcopy__(self, memo: dict) -> QQuickParticleData:
    """As '__copy__': C++ copies a QQuickParticleData whole."""
    return QQuickParticleData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleData::QQuickParticleData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#QQuickParticleData
    """
    #  QQuickParticleData::QQuickParticleData()
    self._noteCreation(QQuickParticleData, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18QQuickParticleDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickParticleData) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleData::QQuickParticleData(const QQuickParticleData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledata.html#QQuickParticleData

    Parameters
    ----------

    other : QQuickParticleData
      Passed on as a value: Qt reads the C++ QQuickParticleData, which stays
      Python's own.
    """
    #  QQuickParticleData::QQuickParticleData(const QQuickParticleData
    #      &other)
    self._noteCreation(QQuickParticleData, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN18QQuickParticleDataC1ERKS_',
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

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def debugDump(
      self,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::debugDump(QQuickParticleSystem
    *particleSystem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#debugDump

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::debugDump(QQuickParticleSystem
    #      *particleSystem) const
    self.uglySide.call(
        'ritual_ZNK18QQuickParticleData9debugDumpEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )

  @overload(QQuickParticleSystem)
  @overload(NoneType)
  def v4Value(
      self,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> QQuickV4ParticleData:
    """
    Calls Qt's 'QQuickV4ParticleData
    QQuickParticleData::v4Value(QQuickParticleSystem *particleSystem)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#v4Value

    Parameters
    ----------

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickV4ParticleData
      A new cute QQuickV4ParticleData around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickV4ParticleData QQuickParticleData::v4Value(QQuickParticleSystem
    #      *particleSystem)
    address = self.uglySide.call(
        'ritual_ZN18QQuickParticleData7v4ValueEP20QQuickParticleSystem',
        self._addressOf(particleSystem),
    )
    from . import QQuickV4ParticleData
    return QQuickV4ParticleData._cuteOwning(address)

  @overload(float, QQuickParticleSystem)
  @overload(float, NoneType)
  def extendLife(
      self,
      time: float,
      particleSystem: Optional[QQuickParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void QQuickParticleData::extendLife(float time,
    QQuickParticleSystem *particleSystem)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparticledata.html#extendLife

    Parameters
    ----------

    time : float
      Passed on as it is.

    particleSystem : Optional[QQuickParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParticleData::extendLife(float time, QQuickParticleSystem
    #      *particleSystem)
    self.uglySide.call(
        'ritual_ZN18QQuickParticleData10extendLifeEfP20QQuickParticleSystem',
        time, self._addressOf(particleSystem),
    )


#  Qt's 'QSet<QQuickParticleData *>': the set of QQuickParticleData, which
#  'QSet[QQuickParticleData]' gives. It is made here, so that there is one as
#  soon as there can be a QQuickParticleData.
QSet.createSpecialization(
    QQuickParticleData, 'address',
    make='ritual_qset_make_QQuickParticleData_ptr',
    add='ritual_qset_add_QQuickParticleData_ptr',
    size='ritual_qset_size_QQuickParticleData_ptr',
    at='ritual_qset_at_QQuickParticleData_ptr',
    drop='ritual_qset_drop_QQuickParticleData_ptr',
)


#  Qt's 'QList<QQuickParticleData *>': the list of QQuickParticleData, which
#  'QList[QQuickParticleData]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickParticleData.
QList.createSpecialization(
    QQuickParticleData, 'address',
    make='ritual_list_make_QQuickParticleData_ptr',
    add='ritual_list_add_QQuickParticleData_ptr',
    size='ritual_list_size_QQuickParticleData_ptr',
    at='ritual_list_at_QQuickParticleData_ptr',
    drop='ritual_list_drop_QQuickParticleData_ptr',
)
