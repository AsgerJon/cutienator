"""
Qt3DAnimation::QKeyframeAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qkeyframeanimation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QKeyframeAnimationPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QKeyframeAnimationPrivate(Qt3DAnimation.QAbstractAnimationPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QKeyframeAnimationPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QKeyframeAnimationPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractAnimationPrivate', as Qt's
  Qt3DAnimation::QKeyframeAnimationPrivate is built on Qt's
  Qt3DAnimation::QAbstractAnimationPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QKeyframeAnimationPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'calculateFrame',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DAnimation::QKeyframeAnimationPrivate that Python can
  read are attributes, 14 in all: 'm_framePositions', 'm_keyframes',
  'm_target', 'm_easing', 'm_animationName', 'm_targetName', 'm_minposition',
  'm_maxposition', 'm_startMode', 'm_endMode', 'm_baseScale',
  'm_baseTranslation', 'm_baseRotation', 'm_positionConnection'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QKeyframeAnimation
    *Qt3DAnimation::QKeyframeAnimationPrivate::q_func() const': takes in
    Python what 'QKeyframeAnimation
    *Qt3DAnimation::QKeyframeAnimationPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QKeyframeAnimationPrivate is created at the first
    use, not by 'Qt3DAnimation::QKeyframeAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QKeyframeAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QKeyframeAnimationPrivate'

  #  A C++ Qt3DAnimation::QKeyframeAnimationPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QKeyframeAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QKeyframeAnimationPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_framePositions = Field()
  m_keyframes = Field()
  m_target = Field()
  m_easing = Field()
  m_animationName = Field()
  m_targetName = Field()
  m_minposition = Field()
  m_maxposition = Field()
  m_startMode = Field()
  m_endMode = Field()
  m_baseScale = Field()
  m_baseTranslation = Field()
  m_baseRotation = Field()
  m_positionConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_framePositions.GET
  def _getM_framePositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    Qt3DAnimation::QKeyframeAnimationPrivate::m_framePositions' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<float>
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_framePositions
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate16m_framePosi'
        'tions',
    )
    return QList['float']._cuteInside(address, self)

  @m_keyframes.GET
  def _getM_keyframes(self) -> QList[Qt3DCore.QTransform]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QTransform *>
    Qt3DAnimation::QKeyframeAnimationPrivate::m_keyframes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<Qt3DCore::QTransform *>
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_keyframes
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate11m_keyframes',
    )
    return QList[Qt3DCore.QTransform]._cuteInside(address, self)

  @m_target.GET
  def _getM_target(self) -> Optional[Qt3DCore.QTransform]:
    """
    Reads Qt's data member 'Qt3DCore::QTransform *
    Qt3DAnimation::QKeyframeAnimationPrivate::m_target'.
    """
    #  reads the data member Qt3DCore::QTransform *
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_target
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate8m_target',
    )
    return Qt3DCore.QTransform._cuteAt(address)

  @m_easing.GET
  def _getM_easing(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    Qt3DAnimation::QKeyframeAnimationPrivate::m_easing' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QEasingCurve
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_easing
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate8m_easing',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @m_animationName.GET
  def _getM_animationName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QKeyframeAnimationPrivate::m_animationName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_animationName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate15m_animation'
        'Name',
    )

  @m_targetName.GET
  def _getM_targetName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QKeyframeAnimationPrivate::m_targetName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_targetName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate12m_targetNam'
        'e',
    )

  @m_minposition.GET
  def _getM_minposition(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QKeyframeAnimationPrivate::m_minposition'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_minposition
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate13m_minpositi'
        'on',
    )

  @m_maxposition.GET
  def _getM_maxposition(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QKeyframeAnimationPrivate::m_maxposition'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_maxposition
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate13m_maxpositi'
        'on',
    )

  @m_startMode.GET
  def _getM_startMode(self) -> Qt3DAnimation.QKeyframeAnimation.RepeatMode:
    """
    Reads Qt's data member 'Qt3DAnimation::QKeyframeAnimation::RepeatMode
    Qt3DAnimation::QKeyframeAnimationPrivate::m_startMode'.
    """
    #  reads the data member QKeyframeAnimation::RepeatMode
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_startMode
    return Qt3DAnimation.QKeyframeAnimation.RepeatMode(self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate11m_startMode',
    ))

  @m_endMode.GET
  def _getM_endMode(self) -> Qt3DAnimation.QKeyframeAnimation.RepeatMode:
    """
    Reads Qt's data member 'Qt3DAnimation::QKeyframeAnimation::RepeatMode
    Qt3DAnimation::QKeyframeAnimationPrivate::m_endMode'.
    """
    #  reads the data member QKeyframeAnimation::RepeatMode
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_endMode
    return Qt3DAnimation.QKeyframeAnimation.RepeatMode(self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate9m_endMode',
    ))

  @m_baseScale.GET
  def _getM_baseScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DAnimation::QKeyframeAnimationPrivate::m_baseScale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseScale
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate11m_baseScale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_baseTranslation.GET
  def _getM_baseTranslation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DAnimation::QKeyframeAnimationPrivate::m_baseTranslation' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseTranslation
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate17m_baseTrans'
        'lation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_baseRotation.GET
  def _getM_baseRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Qt3DAnimation::QKeyframeAnimationPrivate::m_baseRotation' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseRotation
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate14m_baseRotat'
        'ion',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_positionConnection.GET
  def _getM_positionConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    Qt3DAnimation::QKeyframeAnimationPrivate::m_positionConnection' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QKeyframeAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_positionConnection
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QKeyframeAnimationPrivate20m_positionC'
        'onnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_framePositions.SET
  def _setM_framePositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    Qt3DAnimation::QKeyframeAnimationPrivate::m_framePositions'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_framePositions', value, QList['float'])
    #  writes the data member QList<float>
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_framePositions
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate16m_framePosi'
        'tions',
        self._valueOf(value),
    )

  @m_keyframes.SET
  def _setM_keyframes(self, value: QList[Qt3DCore.QTransform]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QTransform *>
    Qt3DAnimation::QKeyframeAnimationPrivate::m_keyframes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QTransform](value)
    if not isinstance(value, QList[Qt3DCore.QTransform]):
      raise TypeException('m_keyframes', value, QList[Qt3DCore.QTransform])
    #  writes the data member QList<Qt3DCore::QTransform *>
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_keyframes
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate11m_keyframes',
        self._valueOf(value),
    )

  @m_target.SET
  def _setM_target(self, value: Qt3DCore.QTransform) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QTransform *
    Qt3DAnimation::QKeyframeAnimationPrivate::m_target'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QTransform, NoneType)):
      raise TypeException('m_target', value, Qt3DCore.QTransform, NoneType)
    #  writes the data member Qt3DCore::QTransform *
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_target
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate8m_target',
        self._addressOf(value),
    )

  @m_easing.SET
  def _setM_easing(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    Qt3DAnimation::QKeyframeAnimationPrivate::m_easing'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('m_easing', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_easing
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate8m_easing',
        self._valueOf(value),
    )

  @m_animationName.SET
  def _setM_animationName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QKeyframeAnimationPrivate::m_animationName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_animationName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_animationName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate15m_animation'
        'Name',
        value,
    )

  @m_targetName.SET
  def _setM_targetName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QKeyframeAnimationPrivate::m_targetName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_targetName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_targetName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate12m_targetNam'
        'e',
        value,
    )

  @m_minposition.SET
  def _setM_minposition(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QKeyframeAnimationPrivate::m_minposition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minposition', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_minposition
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate13m_minpositi'
        'on',
        value,
    )

  @m_maxposition.SET
  def _setM_maxposition(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QKeyframeAnimationPrivate::m_maxposition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxposition', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_maxposition
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate13m_maxpositi'
        'on',
        value,
    )

  @m_startMode.SET
  def _setM_startMode(
      self,
      value: Qt3DAnimation.QKeyframeAnimation.RepeatMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QKeyframeAnimation::RepeatMode
    Qt3DAnimation::QKeyframeAnimationPrivate::m_startMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QKeyframeAnimation.RepeatMode):
      raise TypeException(
          'm_startMode', value, Qt3DAnimation.QKeyframeAnimation.RepeatMode)
    #  writes the data member QKeyframeAnimation::RepeatMode
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_startMode
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate11m_startMode',
        value.value,
    )

  @m_endMode.SET
  def _setM_endMode(
      self,
      value: Qt3DAnimation.QKeyframeAnimation.RepeatMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QKeyframeAnimation::RepeatMode
    Qt3DAnimation::QKeyframeAnimationPrivate::m_endMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QKeyframeAnimation.RepeatMode):
      raise TypeException(
          'm_endMode', value, Qt3DAnimation.QKeyframeAnimation.RepeatMode)
    #  writes the data member QKeyframeAnimation::RepeatMode
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_endMode
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate9m_endMode',
        value.value,
    )

  @m_baseScale.SET
  def _setM_baseScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DAnimation::QKeyframeAnimationPrivate::m_baseScale'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_baseScale', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseScale
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate11m_baseScale',
        self._valueOf(value),
    )

  @m_baseTranslation.SET
  def _setM_baseTranslation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DAnimation::QKeyframeAnimationPrivate::m_baseTranslation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_baseTranslation', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseTranslation
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate17m_baseTrans'
        'lation',
        self._valueOf(value),
    )

  @m_baseRotation.SET
  def _setM_baseRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Qt3DAnimation::QKeyframeAnimationPrivate::m_baseRotation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_baseRotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_baseRotation
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate14m_baseRotat'
        'ion',
        self._valueOf(value),
    )

  @m_positionConnection.SET
  def _setM_positionConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    Qt3DAnimation::QKeyframeAnimationPrivate::m_positionConnection'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_positionConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      Qt3DAnimation::QKeyframeAnimationPrivate::m_positionConnection
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QKeyframeAnimationPrivate20m_positionC'
        'onnection',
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
    'Qt3DAnimation::QKeyframeAnimationPrivate::QKeyframeAnimationPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qkeyframeanimationprivate.html
    """
    #  Qt3DAnimation::QKeyframeAnimationPrivate::QKeyframeAnimationPrivate()
    self._noteCreation(QKeyframeAnimationPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation25QKeyframeAnimationPrivateC1Ev',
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
  def calculateFrame(self, position: float) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QKeyframeAnimationPrivate::calculateFrame(float
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qkeyframeanimationprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::QKeyframeAnimationPrivate::calculateFrame(float
    #      position)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QKeyframeAnimationPrivate14calculateFram'
        'eEf',
        position,
    )

  def q_func(self) -> Optional[Qt3DAnimation.QKeyframeAnimation]:
    """
    Calls Qt's 'QKeyframeAnimation
    *Qt3DAnimation::QKeyframeAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qkeyframeanimationprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QKeyframeAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QKeyframeAnimation *Qt3DAnimation::QKeyframeAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QKeyframeAnimationPrivate6q_funcEv',
    )
    return Qt3DAnimation.QKeyframeAnimation._cuteAt(address)
