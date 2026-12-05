"""
QPanGesturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QPanGesturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QGesturePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPanGesture


class QPanGesturePrivate(QGesturePrivate):
  """
  The cute side of Qt's QPanGesturePrivate: a plain Python object standing in
  front of one C++ QPanGesturePrivate.

  It is built on the cute 'QGesturePrivate', as Qt's QPanGesturePrivate is
  built on Qt's QGesturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPanGesturePrivate that has a ritual and that Python
  can call so far, 5 names in all: 'q_func', 'horizontalVelocity',
  'setHorizontalVelocity', 'verticalVelocity', 'setVerticalVelocity'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QPanGesturePrivate that Python can read are attributes, 7 in all:
  'lastOffset', 'offset', 'startPosition', 'acceleration', 'xVelocity',
  'yVelocity', 'pointCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPanGesture *QPanGesturePrivate::q_func() const': takes in
    Python what 'QPanGesture *QPanGesturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QPanGesturePrivate is created at the first use, not by
    'QPanGesturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPanGesturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPanGesturePrivate'

  #  A C++ QPanGesturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPanGesturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPanGesturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lastOffset = Field()
  offset = Field()
  startPosition = Field()
  acceleration = Field()
  xVelocity = Field()
  yVelocity = Field()
  pointCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastOffset.GET
  def _getLastOffset(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPanGesturePrivate::lastOffset' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPanGesturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPanGesturePrivate::lastOffset
    address = self.uglySide.call(
        'ritual_get_18QPanGesturePrivate10lastOffset',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @offset.GET
  def _getOffset(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPanGesturePrivate::offset' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPanGesturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPanGesturePrivate::offset
    address = self.uglySide.call('ritual_get_18QPanGesturePrivate6offset')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @startPosition.GET
  def _getStartPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QPanGesturePrivate::startPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPanGesturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QPanGesturePrivate::startPosition
    address = self.uglySide.call(
        'ritual_get_18QPanGesturePrivate13startPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @acceleration.GET
  def _getAcceleration(self) -> float:
    """
    Reads Qt's data member 'qreal QPanGesturePrivate::acceleration'.
    """
    #  reads the data member qreal QPanGesturePrivate::acceleration
    return self.uglySide.call(
        'ritual_get_18QPanGesturePrivate12acceleration',
    )

  @xVelocity.GET
  def _getXVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QPanGesturePrivate::xVelocity'.
    """
    #  reads the data member qreal QPanGesturePrivate::xVelocity
    return self.uglySide.call('ritual_get_18QPanGesturePrivate9xVelocity')

  @yVelocity.GET
  def _getYVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QPanGesturePrivate::yVelocity'.
    """
    #  reads the data member qreal QPanGesturePrivate::yVelocity
    return self.uglySide.call('ritual_get_18QPanGesturePrivate9yVelocity')

  @pointCount.GET
  def _getPointCount(self) -> int:
    """
    Reads Qt's data member 'int QPanGesturePrivate::pointCount'.
    """
    #  reads the data member int QPanGesturePrivate::pointCount
    return self.uglySide.call('ritual_get_18QPanGesturePrivate10pointCount')

  def horizontalVelocity(self) -> float:
    """
    Calls Qt's 'qreal QPanGesturePrivate::horizontalVelocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangestureprivate.html#horizontalVelocity
    """
    #  qreal QPanGesturePrivate::horizontalVelocity() const
    return self.uglySide.call(
        'ritual_ZNK18QPanGesturePrivate18horizontalVelocityEv',
    )

  def verticalVelocity(self) -> float:
    """
    Calls Qt's 'qreal QPanGesturePrivate::verticalVelocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangestureprivate.html#verticalVelocity
    """
    #  qreal QPanGesturePrivate::verticalVelocity() const
    return self.uglySide.call(
        'ritual_ZNK18QPanGesturePrivate16verticalVelocityEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastOffset.SET
  def _setLastOffset(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPanGesturePrivate::lastOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastOffset', value, QPointF)
    #  writes the data member QPointF QPanGesturePrivate::lastOffset
    self.uglySide.call(
        'ritual_set_18QPanGesturePrivate10lastOffset',
        self._valueOf(value, 'QPointF'),
    )

  @offset.SET
  def _setOffset(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPanGesturePrivate::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('offset', value, QPointF)
    #  writes the data member QPointF QPanGesturePrivate::offset
    self.uglySide.call(
        'ritual_set_18QPanGesturePrivate6offset',
        self._valueOf(value, 'QPointF'),
    )

  @startPosition.SET
  def _setStartPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QPanGesturePrivate::startPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('startPosition', value, QPoint)
    #  writes the data member QPoint QPanGesturePrivate::startPosition
    self.uglySide.call(
        'ritual_set_18QPanGesturePrivate13startPosition',
        self._valueOf(value),
    )

  @acceleration.SET
  def _setAcceleration(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPanGesturePrivate::acceleration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('acceleration', value, int, float)
    #  writes the data member qreal QPanGesturePrivate::acceleration
    self.uglySide.call(
        'ritual_set_18QPanGesturePrivate12acceleration', value,
    )

  @xVelocity.SET
  def _setXVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPanGesturePrivate::xVelocity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xVelocity', value, int, float)
    #  writes the data member qreal QPanGesturePrivate::xVelocity
    self.uglySide.call('ritual_set_18QPanGesturePrivate9xVelocity', value)

  @yVelocity.SET
  def _setYVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPanGesturePrivate::yVelocity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yVelocity', value, int, float)
    #  writes the data member qreal QPanGesturePrivate::yVelocity
    self.uglySide.call('ritual_set_18QPanGesturePrivate9yVelocity', value)

  @pointCount.SET
  def _setPointCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPanGesturePrivate::pointCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointCount', value, int)
    #  writes the data member int QPanGesturePrivate::pointCount
    self.uglySide.call('ritual_set_18QPanGesturePrivate10pointCount', value)

  @overload(float)
  def setHorizontalVelocity(self, value: float) -> None:
    """
    Calls Qt's 'void QPanGesturePrivate::setHorizontalVelocity(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangestureprivate.html#setHorizontalVelocity

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QPanGesturePrivate::setHorizontalVelocity(qreal value)
    self.uglySide.call(
        'ritual_ZN18QPanGesturePrivate21setHorizontalVelocityEd', value,
    )

  @overload(float)
  def setVerticalVelocity(self, value: float) -> None:
    """
    Calls Qt's 'void QPanGesturePrivate::setVerticalVelocity(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangestureprivate.html#setVerticalVelocity

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QPanGesturePrivate::setVerticalVelocity(qreal value)
    self.uglySide.call(
        'ritual_ZN18QPanGesturePrivate19setVerticalVelocityEd', value,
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
    'QPanGesturePrivate::QPanGesturePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpangestureprivate.html#QPanGesturePrivate
    """
    #  QPanGesturePrivate::QPanGesturePrivate()
    self._noteCreation(QPanGesturePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QPanGesturePrivateC1Ev',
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

  def q_func(self) -> Optional[QPanGesture]:
    """
    Calls Qt's 'QPanGesture *QPanGesturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpangestureprivate.html#q_func

    Returns
    -------

    Optional[QPanGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPanGesture *QPanGesturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QPanGesturePrivate6q_funcEv')
    from . import QPanGesture
    return QPanGesture._cuteAt(address)
