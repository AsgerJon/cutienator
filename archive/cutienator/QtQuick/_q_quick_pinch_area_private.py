"""
QQuickPinchAreaPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpincharea_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPinchAreaPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickPinchArea

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPinchAreaPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickPinchAreaPrivate: a plain Python object
  standing in front of one C++ QQuickPinchAreaPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's QQuickPinchAreaPrivate
  is built on Qt's QQuickItemPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPinchAreaPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'init'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPinchAreaPrivate that Python can read are attributes, 23 in all:
  'enabled', 'inPinch', 'pinchRejected', 'pinchActivated', 'initPinch',
  'id1', 'pinch', 'sceneStartPoint1', 'sceneStartPoint2', 'lastPoint1',
  'lastPoint2', 'pinchStartDist', 'pinchStartScale', 'pinchLastScale',
  'pinchStartRotation', 'pinchStartAngle', 'pinchLastAngle', 'pinchRotation',
  'sceneStartCenter', 'pinchStartCenter', 'sceneLastCenter', 'pinchStartPos',
  'touchPoints'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPinchArea *QQuickPinchAreaPrivate::q_func() const':
    takes in Python what 'QQuickPinchArea *QQuickPinchAreaPrivate::q_func()'
    takes.
  - Qt's 'QQuickPinchAreaPrivate::~QQuickPinchAreaPrivate()': the destructor:
    Python never removes a C++ QQuickPinchAreaPrivate.

  What to expect
  --------------

  - The C++ QQuickPinchAreaPrivate is created at the first use, not by
    'QQuickPinchAreaPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPinchAreaPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPinchAreaPrivate'

  #  A C++ QQuickPinchAreaPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPinchAreaPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPinchAreaPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  enabled = Field()
  inPinch = Field()
  pinchRejected = Field()
  pinchActivated = Field()
  initPinch = Field()
  id1 = Field()
  pinch = Field()
  sceneStartPoint1 = Field()
  sceneStartPoint2 = Field()
  lastPoint1 = Field()
  lastPoint2 = Field()
  pinchStartDist = Field()
  pinchStartScale = Field()
  pinchLastScale = Field()
  pinchStartRotation = Field()
  pinchStartAngle = Field()
  pinchLastAngle = Field()
  pinchRotation = Field()
  sceneStartCenter = Field()
  pinchStartCenter = Field()
  sceneLastCenter = Field()
  pinchStartPos = Field()
  touchPoints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPinchAreaPrivate::enabled'.
    """
    #  reads the data member bool QQuickPinchAreaPrivate::enabled
    return self.uglySide.call('ritual_get_22QQuickPinchAreaPrivate7enabled')

  @inPinch.GET
  def _getInPinch(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPinchAreaPrivate::inPinch'.
    """
    #  reads the data member bool QQuickPinchAreaPrivate::inPinch
    return self.uglySide.call('ritual_get_22QQuickPinchAreaPrivate7inPinch')

  @pinchRejected.GET
  def _getPinchRejected(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPinchAreaPrivate::pinchRejected'.
    """
    #  reads the data member bool QQuickPinchAreaPrivate::pinchRejected
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate13pinchRejected',
    )

  @pinchActivated.GET
  def _getPinchActivated(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPinchAreaPrivate::pinchActivated'.
    """
    #  reads the data member bool QQuickPinchAreaPrivate::pinchActivated
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate14pinchActivated',
    )

  @initPinch.GET
  def _getInitPinch(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPinchAreaPrivate::initPinch'.
    """
    #  reads the data member bool QQuickPinchAreaPrivate::initPinch
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate9initPinch',
    )

  @id1.GET
  def _getId1(self) -> int:
    """
    Reads Qt's data member 'int QQuickPinchAreaPrivate::id1'.
    """
    #  reads the data member int QQuickPinchAreaPrivate::id1
    return self.uglySide.call('ritual_get_22QQuickPinchAreaPrivate3id1')

  @pinch.GET
  def _getPinch(self) -> Optional[QQuickPinch]:
    """
    Reads Qt's data member 'QQuickPinch * QQuickPinchAreaPrivate::pinch'.
    """
    #  reads the data member QQuickPinch * QQuickPinchAreaPrivate::pinch
    address = self.uglySide.call('ritual_get_22QQuickPinchAreaPrivate5pinch')
    from . import QQuickPinch
    return QQuickPinch._cuteAt(address)

  @sceneStartPoint1.GET
  def _getSceneStartPoint1(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::sceneStartPoint1'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::sceneStartPoint1
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate16sceneStartPoint1',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @sceneStartPoint2.GET
  def _getSceneStartPoint2(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::sceneStartPoint2'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::sceneStartPoint2
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate16sceneStartPoint2',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastPoint1.GET
  def _getLastPoint1(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::lastPoint1' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::lastPoint1
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate10lastPoint1',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastPoint2.GET
  def _getLastPoint2(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::lastPoint2' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::lastPoint2
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate10lastPoint2',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pinchStartDist.GET
  def _getPinchStartDist(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinchAreaPrivate::pinchStartDist'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchStartDist
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate14pinchStartDist',
    )

  @pinchStartScale.GET
  def _getPinchStartScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinchAreaPrivate::pinchStartScale'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchStartScale
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate15pinchStartScale',
    )

  @pinchLastScale.GET
  def _getPinchLastScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinchAreaPrivate::pinchLastScale'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchLastScale
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate14pinchLastScale',
    )

  @pinchStartRotation.GET
  def _getPinchStartRotation(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickPinchAreaPrivate::pinchStartRotation'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchStartRotation
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate18pinchStartRotation',
    )

  @pinchStartAngle.GET
  def _getPinchStartAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinchAreaPrivate::pinchStartAngle'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchStartAngle
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate15pinchStartAngle',
    )

  @pinchLastAngle.GET
  def _getPinchLastAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinchAreaPrivate::pinchLastAngle'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchLastAngle
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate14pinchLastAngle',
    )

  @pinchRotation.GET
  def _getPinchRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPinchAreaPrivate::pinchRotation'.
    """
    #  reads the data member qreal QQuickPinchAreaPrivate::pinchRotation
    return self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate13pinchRotation',
    )

  @sceneStartCenter.GET
  def _getSceneStartCenter(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::sceneStartCenter'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::sceneStartCenter
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate16sceneStartCenter',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pinchStartCenter.GET
  def _getPinchStartCenter(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::pinchStartCenter'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::pinchStartCenter
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate16pinchStartCenter',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @sceneLastCenter.GET
  def _getSceneLastCenter(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::sceneLastCenter'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::sceneLastCenter
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate15sceneLastCenter',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pinchStartPos.GET
  def _getPinchStartPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPinchAreaPrivate::pinchStartPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPinchAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPinchAreaPrivate::pinchStartPos
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate13pinchStartPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @touchPoints.GET
  def _getTouchPoints(self) -> QList[QEventPoint]:
    """
    Reads Qt's data member 'QList<QEventPoint>
    QQuickPinchAreaPrivate::touchPoints' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickPinchAreaPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QEventPoint>
    #      QQuickPinchAreaPrivate::touchPoints
    address = self.uglySide.call(
        'ritual_get_22QQuickPinchAreaPrivate11touchPoints',
    )
    from ..QtGui import QEventPoint
    return QList[QEventPoint]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPinchAreaPrivate::enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QQuickPinchAreaPrivate::enabled
    self.uglySide.call('ritual_set_22QQuickPinchAreaPrivate7enabled', value)

  @inPinch.SET
  def _setInPinch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPinchAreaPrivate::inPinch'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inPinch', value, bool)
    #  writes the data member bool QQuickPinchAreaPrivate::inPinch
    self.uglySide.call('ritual_set_22QQuickPinchAreaPrivate7inPinch', value)

  @pinchRejected.SET
  def _setPinchRejected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPinchAreaPrivate::pinchRejected'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pinchRejected', value, bool)
    #  writes the data member bool QQuickPinchAreaPrivate::pinchRejected
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate13pinchRejected', value,
    )

  @pinchActivated.SET
  def _setPinchActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPinchAreaPrivate::pinchActivated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pinchActivated', value, bool)
    #  writes the data member bool QQuickPinchAreaPrivate::pinchActivated
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate14pinchActivated', value,
    )

  @initPinch.SET
  def _setInitPinch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPinchAreaPrivate::initPinch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initPinch', value, bool)
    #  writes the data member bool QQuickPinchAreaPrivate::initPinch
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate9initPinch', value,
    )

  @id1.SET
  def _setId1(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPinchAreaPrivate::id1'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id1', value, int)
    #  writes the data member int QQuickPinchAreaPrivate::id1
    self.uglySide.call('ritual_set_22QQuickPinchAreaPrivate3id1', value)

  @pinch.SET
  def _setPinch(self, value: QQuickPinch) -> None:
    """
    Writes Qt's data member 'QQuickPinch * QQuickPinchAreaPrivate::pinch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickPinch
    if not isinstance(value, (QQuickPinch, NoneType)):
      raise TypeException('pinch', value, QQuickPinch, NoneType)
    #  writes the data member QQuickPinch * QQuickPinchAreaPrivate::pinch
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate5pinch', self._addressOf(value),
    )

  @sceneStartPoint1.SET
  def _setSceneStartPoint1(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPinchAreaPrivate::sceneStartPoint1'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('sceneStartPoint1', value, QPointF)
    #  writes the data member QPointF
    #      QQuickPinchAreaPrivate::sceneStartPoint1
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate16sceneStartPoint1',
        self._valueOf(value, 'QPointF'),
    )

  @sceneStartPoint2.SET
  def _setSceneStartPoint2(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPinchAreaPrivate::sceneStartPoint2'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('sceneStartPoint2', value, QPointF)
    #  writes the data member QPointF
    #      QQuickPinchAreaPrivate::sceneStartPoint2
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate16sceneStartPoint2',
        self._valueOf(value, 'QPointF'),
    )

  @lastPoint1.SET
  def _setLastPoint1(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPinchAreaPrivate::lastPoint1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastPoint1', value, QPointF)
    #  writes the data member QPointF QQuickPinchAreaPrivate::lastPoint1
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate10lastPoint1',
        self._valueOf(value, 'QPointF'),
    )

  @lastPoint2.SET
  def _setLastPoint2(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPinchAreaPrivate::lastPoint2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastPoint2', value, QPointF)
    #  writes the data member QPointF QQuickPinchAreaPrivate::lastPoint2
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate10lastPoint2',
        self._valueOf(value, 'QPointF'),
    )

  @pinchStartDist.SET
  def _setPinchStartDist(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinchAreaPrivate::pinchStartDist'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchStartDist', value, int, float)
    #  writes the data member qreal QQuickPinchAreaPrivate::pinchStartDist
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate14pinchStartDist', value,
    )

  @pinchStartScale.SET
  def _setPinchStartScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinchAreaPrivate::pinchStartScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchStartScale', value, int, float)
    #  writes the data member qreal QQuickPinchAreaPrivate::pinchStartScale
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate15pinchStartScale', value,
    )

  @pinchLastScale.SET
  def _setPinchLastScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinchAreaPrivate::pinchLastScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchLastScale', value, int, float)
    #  writes the data member qreal QQuickPinchAreaPrivate::pinchLastScale
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate14pinchLastScale', value,
    )

  @pinchStartRotation.SET
  def _setPinchStartRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickPinchAreaPrivate::pinchStartRotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchStartRotation', value, int, float)
    #  writes the data member qreal
    #      QQuickPinchAreaPrivate::pinchStartRotation
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate18pinchStartRotation', value,
    )

  @pinchStartAngle.SET
  def _setPinchStartAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinchAreaPrivate::pinchStartAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchStartAngle', value, int, float)
    #  writes the data member qreal QQuickPinchAreaPrivate::pinchStartAngle
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate15pinchStartAngle', value,
    )

  @pinchLastAngle.SET
  def _setPinchLastAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinchAreaPrivate::pinchLastAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchLastAngle', value, int, float)
    #  writes the data member qreal QQuickPinchAreaPrivate::pinchLastAngle
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate14pinchLastAngle', value,
    )

  @pinchRotation.SET
  def _setPinchRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPinchAreaPrivate::pinchRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pinchRotation', value, int, float)
    #  writes the data member qreal QQuickPinchAreaPrivate::pinchRotation
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate13pinchRotation', value,
    )

  @sceneStartCenter.SET
  def _setSceneStartCenter(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPinchAreaPrivate::sceneStartCenter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('sceneStartCenter', value, QPointF)
    #  writes the data member QPointF
    #      QQuickPinchAreaPrivate::sceneStartCenter
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate16sceneStartCenter',
        self._valueOf(value, 'QPointF'),
    )

  @pinchStartCenter.SET
  def _setPinchStartCenter(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPinchAreaPrivate::pinchStartCenter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pinchStartCenter', value, QPointF)
    #  writes the data member QPointF
    #      QQuickPinchAreaPrivate::pinchStartCenter
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate16pinchStartCenter',
        self._valueOf(value, 'QPointF'),
    )

  @sceneLastCenter.SET
  def _setSceneLastCenter(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPinchAreaPrivate::sceneLastCenter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('sceneLastCenter', value, QPointF)
    #  writes the data member QPointF QQuickPinchAreaPrivate::sceneLastCenter
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate15sceneLastCenter',
        self._valueOf(value, 'QPointF'),
    )

  @pinchStartPos.SET
  def _setPinchStartPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPinchAreaPrivate::pinchStartPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pinchStartPos', value, QPointF)
    #  writes the data member QPointF QQuickPinchAreaPrivate::pinchStartPos
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate13pinchStartPos',
        self._valueOf(value, 'QPointF'),
    )

  @touchPoints.SET
  def _setTouchPoints(self, value: QList[QEventPoint]) -> None:
    """
    Writes Qt's data member 'QList<QEventPoint>
    QQuickPinchAreaPrivate::touchPoints'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QEventPoint
    if isinstance(value, (list, tuple)):
      value = QList[QEventPoint](value)
    if not isinstance(value, QList[QEventPoint]):
      raise TypeException('touchPoints', value, QList[QEventPoint])
    #  writes the data member QList<QEventPoint>
    #      QQuickPinchAreaPrivate::touchPoints
    self.uglySide.call(
        'ritual_set_22QQuickPinchAreaPrivate11touchPoints',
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
    'QQuickPinchAreaPrivate::QQuickPinchAreaPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpinchareaprivate.html#QQuickPinchAreaPrivate
    """
    #  QQuickPinchAreaPrivate::QQuickPinchAreaPrivate()
    self._noteCreation(QQuickPinchAreaPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickPinchAreaPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPinchArea]:
    """
    Calls Qt's 'QQuickPinchArea *QQuickPinchAreaPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinchareaprivate.html#q_func

    Returns
    -------

    Optional[QQuickPinchArea]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPinchArea *QQuickPinchAreaPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickPinchAreaPrivate6q_funcEv',
    )
    from . import QQuickPinchArea
    return QQuickPinchArea._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickPinchAreaPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpinchareaprivate.html#init
    """
    #  void QQuickPinchAreaPrivate::init()
    self.uglySide.call('ritual_ZN22QQuickPinchAreaPrivate4initEv')
