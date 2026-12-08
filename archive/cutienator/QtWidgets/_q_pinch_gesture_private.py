"""
QPinchGesturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QPinchGesturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QGesturePrivate, QPinchGesture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPinchGesturePrivate(QGesturePrivate):
  """
  The cute side of Qt's QPinchGesturePrivate: a plain Python object standing
  in front of one C++ QPinchGesturePrivate.

  It is built on the cute 'QGesturePrivate', as Qt's QPinchGesturePrivate is
  built on Qt's QGesturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPinchGesturePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QPinchGesturePrivate that Python can read are attributes, 12 in all:
  'totalChangeFlags', 'changeFlags', 'startCenterPoint', 'lastCenterPoint',
  'centerPoint', 'totalScaleFactor', 'lastScaleFactor', 'scaleFactor',
  'totalRotationAngle', 'lastRotationAngle', 'rotationAngle',
  'isNewSequence'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPinchGesture *QPinchGesturePrivate::q_func() const': takes
    in Python what 'QPinchGesture *QPinchGesturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QPinchGesturePrivate is created at the first use, not by
    'QPinchGesturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPinchGesturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPinchGesturePrivate'

  #  A C++ QPinchGesturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPinchGesturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPinchGesturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  totalChangeFlags = Field()
  changeFlags = Field()
  startCenterPoint = Field()
  lastCenterPoint = Field()
  centerPoint = Field()
  totalScaleFactor = Field()
  lastScaleFactor = Field()
  scaleFactor = Field()
  totalRotationAngle = Field()
  lastRotationAngle = Field()
  rotationAngle = Field()
  isNewSequence = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalChangeFlags.GET
  def _getTotalChangeFlags(self) -> QPinchGesture.ChangeFlags:
    """
    Reads Qt's data member 'QPinchGesture::ChangeFlags
    QPinchGesturePrivate::totalChangeFlags'.
    """
    #  reads the data member QPinchGesture::ChangeFlags
    #      QPinchGesturePrivate::totalChangeFlags
    return QPinchGesture.ChangeFlags(self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate16totalChangeFlags',
    ))

  @changeFlags.GET
  def _getChangeFlags(self) -> QPinchGesture.ChangeFlags:
    """
    Reads Qt's data member 'QPinchGesture::ChangeFlags
    QPinchGesturePrivate::changeFlags'.
    """
    #  reads the data member QPinchGesture::ChangeFlags
    #      QPinchGesturePrivate::changeFlags
    return QPinchGesture.ChangeFlags(self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate11changeFlags',
    ))

  @startCenterPoint.GET
  def _getStartCenterPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPinchGesturePrivate::startCenterPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPinchGesturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QPinchGesturePrivate::startCenterPoint
    address = self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate16startCenterPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastCenterPoint.GET
  def _getLastCenterPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPinchGesturePrivate::lastCenterPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPinchGesturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QPinchGesturePrivate::lastCenterPoint
    address = self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate15lastCenterPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @centerPoint.GET
  def _getCenterPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPinchGesturePrivate::centerPoint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPinchGesturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QPinchGesturePrivate::centerPoint
    address = self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate11centerPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @totalScaleFactor.GET
  def _getTotalScaleFactor(self) -> float:
    """
    Reads Qt's data member 'qreal QPinchGesturePrivate::totalScaleFactor'.
    """
    #  reads the data member qreal QPinchGesturePrivate::totalScaleFactor
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate16totalScaleFactor',
    )

  @lastScaleFactor.GET
  def _getLastScaleFactor(self) -> float:
    """
    Reads Qt's data member 'qreal QPinchGesturePrivate::lastScaleFactor'.
    """
    #  reads the data member qreal QPinchGesturePrivate::lastScaleFactor
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate15lastScaleFactor',
    )

  @scaleFactor.GET
  def _getScaleFactor(self) -> float:
    """
    Reads Qt's data member 'qreal QPinchGesturePrivate::scaleFactor'.
    """
    #  reads the data member qreal QPinchGesturePrivate::scaleFactor
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate11scaleFactor',
    )

  @totalRotationAngle.GET
  def _getTotalRotationAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QPinchGesturePrivate::totalRotationAngle'.
    """
    #  reads the data member qreal QPinchGesturePrivate::totalRotationAngle
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate18totalRotationAngle',
    )

  @lastRotationAngle.GET
  def _getLastRotationAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QPinchGesturePrivate::lastRotationAngle'.
    """
    #  reads the data member qreal QPinchGesturePrivate::lastRotationAngle
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate17lastRotationAngle',
    )

  @rotationAngle.GET
  def _getRotationAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QPinchGesturePrivate::rotationAngle'.
    """
    #  reads the data member qreal QPinchGesturePrivate::rotationAngle
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate13rotationAngle',
    )

  @isNewSequence.GET
  def _getIsNewSequence(self) -> bool:
    """
    Reads Qt's data member 'bool QPinchGesturePrivate::isNewSequence'.
    """
    #  reads the data member bool QPinchGesturePrivate::isNewSequence
    return self.uglySide.call(
        'ritual_get_20QPinchGesturePrivate13isNewSequence',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalChangeFlags.SET
  def _setTotalChangeFlags(self, value: QPinchGesture.ChangeFlags) -> None:
    """
    Writes Qt's data member 'QPinchGesture::ChangeFlags
    QPinchGesturePrivate::totalChangeFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPinchGesture.ChangeFlags):
      raise TypeException(
          'totalChangeFlags', value, QPinchGesture.ChangeFlags)
    #  writes the data member QPinchGesture::ChangeFlags
    #      QPinchGesturePrivate::totalChangeFlags
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate16totalChangeFlags', value.value,
    )

  @changeFlags.SET
  def _setChangeFlags(self, value: QPinchGesture.ChangeFlags) -> None:
    """
    Writes Qt's data member 'QPinchGesture::ChangeFlags
    QPinchGesturePrivate::changeFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPinchGesture.ChangeFlags):
      raise TypeException('changeFlags', value, QPinchGesture.ChangeFlags)
    #  writes the data member QPinchGesture::ChangeFlags
    #      QPinchGesturePrivate::changeFlags
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate11changeFlags', value.value,
    )

  @startCenterPoint.SET
  def _setStartCenterPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPinchGesturePrivate::startCenterPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('startCenterPoint', value, QPointF)
    #  writes the data member QPointF QPinchGesturePrivate::startCenterPoint
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate16startCenterPoint',
        self._valueOf(value, 'QPointF'),
    )

  @lastCenterPoint.SET
  def _setLastCenterPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPinchGesturePrivate::lastCenterPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastCenterPoint', value, QPointF)
    #  writes the data member QPointF QPinchGesturePrivate::lastCenterPoint
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate15lastCenterPoint',
        self._valueOf(value, 'QPointF'),
    )

  @centerPoint.SET
  def _setCenterPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPinchGesturePrivate::centerPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('centerPoint', value, QPointF)
    #  writes the data member QPointF QPinchGesturePrivate::centerPoint
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate11centerPoint',
        self._valueOf(value, 'QPointF'),
    )

  @totalScaleFactor.SET
  def _setTotalScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPinchGesturePrivate::totalScaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('totalScaleFactor', value, int, float)
    #  writes the data member qreal QPinchGesturePrivate::totalScaleFactor
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate16totalScaleFactor', value,
    )

  @lastScaleFactor.SET
  def _setLastScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPinchGesturePrivate::lastScaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lastScaleFactor', value, int, float)
    #  writes the data member qreal QPinchGesturePrivate::lastScaleFactor
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate15lastScaleFactor', value,
    )

  @scaleFactor.SET
  def _setScaleFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPinchGesturePrivate::scaleFactor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('scaleFactor', value, int, float)
    #  writes the data member qreal QPinchGesturePrivate::scaleFactor
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate11scaleFactor', value,
    )

  @totalRotationAngle.SET
  def _setTotalRotationAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPinchGesturePrivate::totalRotationAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('totalRotationAngle', value, int, float)
    #  writes the data member qreal QPinchGesturePrivate::totalRotationAngle
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate18totalRotationAngle', value,
    )

  @lastRotationAngle.SET
  def _setLastRotationAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPinchGesturePrivate::lastRotationAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lastRotationAngle', value, int, float)
    #  writes the data member qreal QPinchGesturePrivate::lastRotationAngle
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate17lastRotationAngle', value,
    )

  @rotationAngle.SET
  def _setRotationAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPinchGesturePrivate::rotationAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotationAngle', value, int, float)
    #  writes the data member qreal QPinchGesturePrivate::rotationAngle
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate13rotationAngle', value,
    )

  @isNewSequence.SET
  def _setIsNewSequence(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPinchGesturePrivate::isNewSequence'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isNewSequence', value, bool)
    #  writes the data member bool QPinchGesturePrivate::isNewSequence
    self.uglySide.call(
        'ritual_set_20QPinchGesturePrivate13isNewSequence', value,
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
    'QPinchGesturePrivate::QPinchGesturePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpinchgestureprivate.html#QPinchGesturePrivate
    """
    #  QPinchGesturePrivate::QPinchGesturePrivate()
    self._noteCreation(QPinchGesturePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QPinchGesturePrivateC1Ev',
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

  def q_func(self) -> Optional[QPinchGesture]:
    """
    Calls Qt's 'QPinchGesture *QPinchGesturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpinchgestureprivate.html#q_func

    Returns
    -------

    Optional[QPinchGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPinchGesture *QPinchGesturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QPinchGesturePrivate6q_funcEv')
    return QPinchGesture._cuteAt(address)
