"""
Qt3DAnimation::QMorphingAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qmorphinganimation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QMorphingAnimationPrivate to be private: it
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
from ..QtCore import QList, QMetaObject, QStringList
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMorphingAnimationPrivate(Qt3DAnimation.QAbstractAnimationPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QMorphingAnimationPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QMorphingAnimationPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractAnimationPrivate', as Qt's
  Qt3DAnimation::QMorphingAnimationPrivate is built on Qt's
  Qt3DAnimation::QAbstractAnimationPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QMorphingAnimationPrivate that has a
  ritual and that Python can call so far, 3 names in all: 'updateAnimation',
  'setTargetInterpolated', 'q_func'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  Qt3DAnimation::QMorphingAnimationPrivate that Python can read are
  attributes, 14 in all: 'm_minposition', 'm_maxposition',
  'm_targetPositions', 'm_morphKey', 'm_attributeNames', 'm_morphTargets',
  'm_flattened', 'm_method', 'm_easing', 'm_interpolator', 'm_target',
  'm_targetName', 'm_currentTarget', 'm_positionConnection'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::QMorphingAnimationPrivate::~QMorphingAnimationPrivate()':
    the destructor: Python never removes a C++
    Qt3DAnimation::QMorphingAnimationPrivate.
  - Qt's 'const QMorphingAnimation
    *Qt3DAnimation::QMorphingAnimationPrivate::q_func() const': takes in
    Python what 'QMorphingAnimation
    *Qt3DAnimation::QMorphingAnimationPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QMorphingAnimationPrivate is created at the first
    use, not by 'Qt3DAnimation::QMorphingAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QMorphingAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QMorphingAnimationPrivate'

  #  A C++ Qt3DAnimation::QMorphingAnimationPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QMorphingAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QMorphingAnimationPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_minposition = Field()
  m_maxposition = Field()
  m_targetPositions = Field()
  m_morphKey = Field()
  m_attributeNames = Field()
  m_morphTargets = Field()
  m_flattened = Field()
  m_method = Field()
  m_easing = Field()
  m_interpolator = Field()
  m_target = Field()
  m_targetName = Field()
  m_currentTarget = Field()
  m_positionConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_minposition.GET
  def _getM_minposition(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QMorphingAnimationPrivate::m_minposition'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_minposition
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate13m_minpositi'
        'on',
    )

  @m_maxposition.GET
  def _getM_maxposition(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QMorphingAnimationPrivate::m_maxposition'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_maxposition
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate13m_maxpositi'
        'on',
    )

  @m_targetPositions.GET
  def _getM_targetPositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QVector<float>
    Qt3DAnimation::QMorphingAnimationPrivate::m_targetPositions' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QMorphingAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector<float>
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_targetPositions
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate17m_targetPos'
        'itions',
    )
    return QList['float']._cuteInside(address, self)

  @m_morphKey.GET
  def _getM_morphKey(self) -> QList['float']:
    """
    Reads Qt's data member 'QVector<float>
    Qt3DAnimation::QMorphingAnimationPrivate::m_morphKey' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QMorphingAnimationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<float>
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_morphKey
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate10m_morphKey',
    )
    return QList['float']._cuteInside(address, self)

  @m_attributeNames.GET
  def _getM_attributeNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    Qt3DAnimation::QMorphingAnimationPrivate::m_attributeNames' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QMorphingAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QStringList
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_attributeNames
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate16m_attribute'
        'Names',
    )
    return QStringList._cuteInside(address, self)

  @m_morphTargets.GET
  def _getM_morphTargets(self) -> QList[Qt3DAnimation.QMorphTarget]:
    """
    Reads Qt's data member 'QVector<Qt3DAnimation::QMorphTarget *>
    Qt3DAnimation::QMorphingAnimationPrivate::m_morphTargets' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QMorphingAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector<Qt3DAnimation::QMorphTarget *>
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_morphTargets
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate14m_morphTarg'
        'ets',
    )
    return QList[Qt3DAnimation.QMorphTarget]._cuteInside(address, self)

  @m_flattened.GET
  def _getM_flattened(self) -> Optional[Qt3DAnimation.QMorphTarget]:
    """
    Reads Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QMorphingAnimationPrivate::m_flattened'.
    """
    #  reads the data member QMorphTarget *
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_flattened
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate11m_flattened',
    )
    return Qt3DAnimation.QMorphTarget._cuteAt(address)

  @m_method.GET
  def _getM_method(self) -> Qt3DAnimation.QMorphingAnimation.Method:
    """
    Reads Qt's data member 'Qt3DAnimation::QMorphingAnimation::Method
    Qt3DAnimation::QMorphingAnimationPrivate::m_method'.
    """
    #  reads the data member QMorphingAnimation::Method
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_method
    return Qt3DAnimation.QMorphingAnimation.Method(self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate8m_method',
    ))

  @m_easing.GET
  def _getM_easing(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    Qt3DAnimation::QMorphingAnimationPrivate::m_easing' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QMorphingAnimationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QEasingCurve
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_easing
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate8m_easing',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @m_interpolator.GET
  def _getM_interpolator(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QMorphingAnimationPrivate::m_interpolator'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_interpolator
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate14m_interpola'
        'tor',
    )

  @m_target.GET
  def _getM_target(self) -> Optional[Qt3DRender.QGeometryRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::QGeometryRenderer *
    Qt3DAnimation::QMorphingAnimationPrivate::m_target'.
    """
    #  reads the data member Qt3DRender::QGeometryRenderer *
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_target
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate8m_target',
    )
    return Qt3DRender.QGeometryRenderer._cuteAt(address)

  @m_targetName.GET
  def _getM_targetName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QMorphingAnimationPrivate::m_targetName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_targetName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate12m_targetNam'
        'e',
    )

  @m_currentTarget.GET
  def _getM_currentTarget(self) -> Optional[Qt3DAnimation.QMorphTarget]:
    """
    Reads Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QMorphingAnimationPrivate::m_currentTarget'.
    """
    #  reads the data member QMorphTarget *
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_currentTarget
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate15m_currentTa'
        'rget',
    )
    return Qt3DAnimation.QMorphTarget._cuteAt(address)

  @m_positionConnection.GET
  def _getM_positionConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    Qt3DAnimation::QMorphingAnimationPrivate::m_positionConnection' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QMorphingAnimationPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_positionConnection
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QMorphingAnimationPrivate20m_positionC'
        'onnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_minposition.SET
  def _setM_minposition(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QMorphingAnimationPrivate::m_minposition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minposition', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_minposition
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate13m_minpositi'
        'on',
        value,
    )

  @m_maxposition.SET
  def _setM_maxposition(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QMorphingAnimationPrivate::m_maxposition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxposition', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_maxposition
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate13m_maxpositi'
        'on',
        value,
    )

  @m_targetPositions.SET
  def _setM_targetPositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QVector<float>
    Qt3DAnimation::QMorphingAnimationPrivate::m_targetPositions'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_targetPositions', value, QList['float'])
    #  writes the data member QVector<float>
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_targetPositions
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate17m_targetPos'
        'itions',
        self._valueOf(value),
    )

  @m_morphKey.SET
  def _setM_morphKey(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QVector<float>
    Qt3DAnimation::QMorphingAnimationPrivate::m_morphKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_morphKey', value, QList['float'])
    #  writes the data member QVector<float>
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_morphKey
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate10m_morphKey',
        self._valueOf(value),
    )

  @m_attributeNames.SET
  def _setM_attributeNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    Qt3DAnimation::QMorphingAnimationPrivate::m_attributeNames'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_attributeNames', value, QStringList)
    #  writes the data member QStringList
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_attributeNames
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate16m_attribute'
        'Names',
        self._valueOf(value),
    )

  @m_morphTargets.SET
  def _setM_morphTargets(
      self,
      value: QList[Qt3DAnimation.QMorphTarget],
  ) -> None:
    """
    Writes Qt's data member 'QVector<Qt3DAnimation::QMorphTarget *>
    Qt3DAnimation::QMorphingAnimationPrivate::m_morphTargets'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.QMorphTarget](value)
    if not isinstance(value, QList[Qt3DAnimation.QMorphTarget]):
      raise TypeException(
          'm_morphTargets', value, QList[Qt3DAnimation.QMorphTarget])
    #  writes the data member QVector<Qt3DAnimation::QMorphTarget *>
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_morphTargets
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate14m_morphTarg'
        'ets',
        self._valueOf(value),
    )

  @m_flattened.SET
  def _setM_flattened(self, value: Qt3DAnimation.QMorphTarget) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QMorphingAnimationPrivate::m_flattened'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QMorphTarget, NoneType)):
      raise TypeException(
          'm_flattened', value, Qt3DAnimation.QMorphTarget, NoneType)
    #  writes the data member QMorphTarget *
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_flattened
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate11m_flattened',
        self._addressOf(value),
    )

  @m_method.SET
  def _setM_method(
      self,
      value: Qt3DAnimation.QMorphingAnimation.Method,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QMorphingAnimation::Method
    Qt3DAnimation::QMorphingAnimationPrivate::m_method'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QMorphingAnimation.Method):
      raise TypeException(
          'm_method', value, Qt3DAnimation.QMorphingAnimation.Method)
    #  writes the data member QMorphingAnimation::Method
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_method
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate8m_method',
        value.value,
    )

  @m_easing.SET
  def _setM_easing(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    Qt3DAnimation::QMorphingAnimationPrivate::m_easing'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('m_easing', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_easing
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate8m_easing',
        self._valueOf(value),
    )

  @m_interpolator.SET
  def _setM_interpolator(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QMorphingAnimationPrivate::m_interpolator'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_interpolator', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_interpolator
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate14m_interpola'
        'tor',
        value,
    )

  @m_target.SET
  def _setM_target(self, value: Qt3DRender.QGeometryRenderer) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGeometryRenderer *
    Qt3DAnimation::QMorphingAnimationPrivate::m_target'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QGeometryRenderer, NoneType)):
      raise TypeException(
          'm_target', value, Qt3DRender.QGeometryRenderer, NoneType)
    #  writes the data member Qt3DRender::QGeometryRenderer *
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_target
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate8m_target',
        self._addressOf(value),
    )

  @m_targetName.SET
  def _setM_targetName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QMorphingAnimationPrivate::m_targetName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_targetName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_targetName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate12m_targetNam'
        'e',
        value,
    )

  @m_currentTarget.SET
  def _setM_currentTarget(self, value: Qt3DAnimation.QMorphTarget) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QMorphTarget *
    Qt3DAnimation::QMorphingAnimationPrivate::m_currentTarget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QMorphTarget, NoneType)):
      raise TypeException(
          'm_currentTarget', value, Qt3DAnimation.QMorphTarget, NoneType)
    #  writes the data member QMorphTarget *
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_currentTarget
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate15m_currentTa'
        'rget',
        self._addressOf(value),
    )

  @m_positionConnection.SET
  def _setM_positionConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    Qt3DAnimation::QMorphingAnimationPrivate::m_positionConnection'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_positionConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      Qt3DAnimation::QMorphingAnimationPrivate::m_positionConnection
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QMorphingAnimationPrivate20m_positionC'
        'onnection',
        self._valueOf(value),
    )

  @overload(int)
  def setTargetInterpolated(self, morphTarget: int) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QMorphingAnimationPrivate::setTargetInterpolated(int
    morphTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qmorphinganimationprivate.html

    Parameters
    ----------

    morphTarget : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::QMorphingAnimationPrivate::setTargetInterpolated(
    #      int morphTarget)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivate21setTargetInte'
        'rpolatedEi',
        morphTarget,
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
    'Qt3DAnimation::QMorphingAnimationPrivate::QMorphingAnimationPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qmorphinganimationprivate.html
    """
    #  Qt3DAnimation::QMorphingAnimationPrivate::QMorphingAnimationPrivate()
    self._noteCreation(QMorphingAnimationPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivateC1Ev',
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
  def updateAnimation(self, position: float) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QMorphingAnimationPrivate::updateAnimation(float
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qmorphinganimationprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::QMorphingAnimationPrivate::updateAnimation(float
    #      position)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivate15updateAnimati'
        'onEf',
        position,
    )

  def q_func(self) -> Optional[Qt3DAnimation.QMorphingAnimation]:
    """
    Calls Qt's 'QMorphingAnimation
    *Qt3DAnimation::QMorphingAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qmorphinganimationprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QMorphingAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMorphingAnimation *Qt3DAnimation::QMorphingAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QMorphingAnimationPrivate6q_funcEv',
    )
    return Qt3DAnimation.QMorphingAnimation._cuteAt(address)
