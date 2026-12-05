"""
Qt3DAnimation::QVertexBlendAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qvertexblendanimation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QVertexBlendAnimationPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVertexBlendAnimationPrivate(Qt3DAnimation.QAbstractAnimationPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QVertexBlendAnimationPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QVertexBlendAnimationPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractAnimationPrivate', as Qt's
  Qt3DAnimation::QVertexBlendAnimationPrivate is built on Qt's
  Qt3DAnimation::QAbstractAnimationPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QVertexBlendAnimationPrivate that has
  a ritual and that Python can call so far, 3 names in all:
  'getAttributesInPosition', 'updateAnimation', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QVertexBlendAnimationPrivate that Python can read are
  attributes, 8 in all: 'm_targetPositions', 'm_morphTargets',
  'm_interpolator', 'm_target', 'm_targetName', 'm_currentBase',
  'm_currentTarget', 'm_positionConnection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVertexBlendAnimation
    *Qt3DAnimation::QVertexBlendAnimationPrivate::q_func() const': takes in
    Python what 'QVertexBlendAnimation
    *Qt3DAnimation::QVertexBlendAnimationPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QVertexBlendAnimationPrivate is created at the
    first use, not by 'Qt3DAnimation::QVertexBlendAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QVertexBlendAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QVertexBlendAnimationPrivate'

  #  A C++ Qt3DAnimation::QVertexBlendAnimationPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QVertexBlendAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QVertexBlendAnimationPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_targetPositions = Field()
  m_morphTargets = Field()
  m_interpolator = Field()
  m_target = Field()
  m_targetName = Field()
  m_currentBase = Field()
  m_currentTarget = Field()
  m_positionConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetPositions.GET
  def _getM_targetPositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetPositions' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QVertexBlendAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<float>
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetPositions
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate17m_target'
        'Positions',
    )
    return QList['float']._cuteInside(address, self)

  @m_morphTargets.GET
  def _getM_morphTargets(self) -> QList[Qt3DAnimation.QMorphTarget]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::QMorphTarget *>
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_morphTargets' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QVertexBlendAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<Qt3DAnimation::QMorphTarget *>
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_morphTargets
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_morphT'
        'argets',
    )
    return QList[Qt3DAnimation.QMorphTarget]._cuteInside(address, self)

  @m_interpolator.GET
  def _getM_interpolator(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_interpolator'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_interpolator
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_interp'
        'olator',
    )

  @m_target.GET
  def _getM_target(self) -> Optional[Qt3DRender.QGeometryRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::QGeometryRenderer *
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_target'.
    """
    #  reads the data member Qt3DRender::QGeometryRenderer *
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_target
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate8m_target',
    )
    return Qt3DRender.QGeometryRenderer._cuteAt(address)

  @m_targetName.GET
  def _getM_targetName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate12m_target'
        'Name',
    )

  @m_currentBase.GET
  def _getM_currentBase(self) -> Optional[Qt3DAnimation.QMorphTarget]:
    """
    Reads Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentBase'.
    """
    #  reads the data member QMorphTarget *
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentBase
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate13m_curren'
        'tBase',
    )
    return Qt3DAnimation.QMorphTarget._cuteAt(address)

  @m_currentTarget.GET
  def _getM_currentTarget(self) -> Optional[Qt3DAnimation.QMorphTarget]:
    """
    Reads Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentTarget'.
    """
    #  reads the data member QMorphTarget *
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentTarget
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate15m_curren'
        'tTarget',
    )
    return Qt3DAnimation.QMorphTarget._cuteAt(address)

  @m_positionConnection.GET
  def _getM_positionConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_positionConnection' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DAnimation::QVertexBlendAnimationPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_positionConnection
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QVertexBlendAnimationPrivate20m_positi'
        'onConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetPositions.SET
  def _setM_targetPositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetPositions'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_targetPositions', value, QList['float'])
    #  writes the data member QList<float>
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetPositions
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate17m_target'
        'Positions',
        self._valueOf(value),
    )

  @m_morphTargets.SET
  def _setM_morphTargets(
      self,
      value: QList[Qt3DAnimation.QMorphTarget],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::QMorphTarget *>
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_morphTargets'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.QMorphTarget](value)
    if not isinstance(value, QList[Qt3DAnimation.QMorphTarget]):
      raise TypeException(
          'm_morphTargets', value, QList[Qt3DAnimation.QMorphTarget])
    #  writes the data member QList<Qt3DAnimation::QMorphTarget *>
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_morphTargets
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_morphT'
        'argets',
        self._valueOf(value),
    )

  @m_interpolator.SET
  def _setM_interpolator(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_interpolator'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_interpolator', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_interpolator
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate14m_interp'
        'olator',
        value,
    )

  @m_target.SET
  def _setM_target(self, value: Qt3DRender.QGeometryRenderer) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGeometryRenderer *
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_target'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QGeometryRenderer, NoneType)):
      raise TypeException(
          'm_target', value, Qt3DRender.QGeometryRenderer, NoneType)
    #  writes the data member Qt3DRender::QGeometryRenderer *
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_target
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate8m_target',
        self._addressOf(value),
    )

  @m_targetName.SET
  def _setM_targetName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_targetName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_targetName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate12m_target'
        'Name',
        value,
    )

  @m_currentBase.SET
  def _setM_currentBase(self, value: Qt3DAnimation.QMorphTarget) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentBase'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QMorphTarget, NoneType)):
      raise TypeException(
          'm_currentBase', value, Qt3DAnimation.QMorphTarget, NoneType)
    #  writes the data member QMorphTarget *
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentBase
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate13m_curren'
        'tBase',
        self._addressOf(value),
    )

  @m_currentTarget.SET
  def _setM_currentTarget(self, value: Qt3DAnimation.QMorphTarget) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentTarget'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QMorphTarget, NoneType)):
      raise TypeException(
          'm_currentTarget', value, Qt3DAnimation.QMorphTarget, NoneType)
    #  writes the data member QMorphTarget *
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_currentTarget
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate15m_curren'
        'tTarget',
        self._addressOf(value),
    )

  @m_positionConnection.SET
  def _setM_positionConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    Qt3DAnimation::QVertexBlendAnimationPrivate::m_positionConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_positionConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::m_positionConnection
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QVertexBlendAnimationPrivate20m_positi'
        'onConnection',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QVertexBlendAnimationPrivate::
    QVertexBlendAnimationPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qvertexblendanimationprivate.html
    """
    #  Qt3DAnimation::QVertexBlendAnimationPrivate::
    #      QVertexBlendAnimationPrivate()
    self._noteCreation(
        QVertexBlendAnimationPrivate, lambda: Rituals.callFrom(
            'Qt3DAnimation',
            'ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivateC1Ev',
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

  @overload(float)
  def getAttributesInPosition(
      self,
      position: float,
  ) -> Tuple[int, int, float]:
    """
    Calls Qt's 'void
    Qt3DAnimation::QVertexBlendAnimationPrivate::getAttributesInPosition(
    float position, int *target0, int *target1, float *interpolator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qvertexblendanimationprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.

    Returns
    -------

    Tuple[int, int, float]
      What Qt left in 'target0', 'target1' and 'interpolator', in that order.
    """
    #  void Qt3DAnimation::QVertexBlendAnimationPrivate::
    #      getAttributesInPosition(float position, int *target0, int
    #      *target1, float *interpolator)
    target0 = ctypes.c_int()
    target1 = ctypes.c_int()
    interpolator = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivate23getAttribu'
        'tesInPositionEfPiS1_Pf',
        position, ctypes.addressof(target0), ctypes.addressof(target1),
        ctypes.addressof(interpolator),
    )
    return target0.value, target1.value, interpolator.value

  @overload(float)
  def updateAnimation(self, position: float) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QVertexBlendAnimationPrivate::updateAnimation(float
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qvertexblendanimationprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  void
    #      Qt3DAnimation::QVertexBlendAnimationPrivate::updateAnimation(float
    #      position)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivate15updateAnim'
        'ationEf',
        position,
    )

  def q_func(self) -> Optional[Qt3DAnimation.QVertexBlendAnimation]:
    """
    Calls Qt's 'QVertexBlendAnimation
    *Qt3DAnimation::QVertexBlendAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qvertexblendanimationprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QVertexBlendAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVertexBlendAnimation
    #      *Qt3DAnimation::QVertexBlendAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation28QVertexBlendAnimationPrivate6q_funcEv',
    )
    return Qt3DAnimation.QVertexBlendAnimation._cuteAt(address)
