"""
QSwipeGesturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSwipeGesturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QGesturePrivate, QSwipeGesture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSwipeGesturePrivate(QGesturePrivate):
  """
  The cute side of Qt's QSwipeGesturePrivate: a plain Python object standing
  in front of one C++ QSwipeGesturePrivate.

  It is built on the cute 'QGesturePrivate', as Qt's QSwipeGesturePrivate is
  built on Qt's QGesturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSwipeGesturePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'velocity',
  'setVelocity'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSwipeGesturePrivate that Python can read are
  attributes, 6 in all: 'horizontalDirection', 'verticalDirection',
  'swipeAngle', 'state', 'velocityValue', 'time'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSwipeGesture *QSwipeGesturePrivate::q_func() const': takes
    in Python what 'QSwipeGesture *QSwipeGesturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QSwipeGesturePrivate is created at the first use, not by
    'QSwipeGesturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSwipeGesturePrivate.
  """

  #  The enums Qt writes inside QSwipeGesturePrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QSwipeGesturePrivate::State' of Qt, with the 3 names Qt gives
    in it.
    """

    NoGesture = Kee[int](0)
    Started = Kee[int](1)
    ThreePointsReached = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSwipeGesturePrivate'

  #  A C++ QSwipeGesturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSwipeGesturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSwipeGesturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  horizontalDirection = Field()
  verticalDirection = Field()
  swipeAngle = Field()
  state = Field()
  velocityValue = Field()
  time = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @horizontalDirection.GET
  def _getHorizontalDirection(self) -> QSwipeGesture.SwipeDirection:
    """
    Reads Qt's data member 'QSwipeGesture::SwipeDirection
    QSwipeGesturePrivate::horizontalDirection'.
    """
    #  reads the data member QSwipeGesture::SwipeDirection
    #      QSwipeGesturePrivate::horizontalDirection
    return QSwipeGesture.SwipeDirection(self.uglySide.call(
        'ritual_get_20QSwipeGesturePrivate19horizontalDirection',
    ))

  @verticalDirection.GET
  def _getVerticalDirection(self) -> QSwipeGesture.SwipeDirection:
    """
    Reads Qt's data member 'QSwipeGesture::SwipeDirection
    QSwipeGesturePrivate::verticalDirection'.
    """
    #  reads the data member QSwipeGesture::SwipeDirection
    #      QSwipeGesturePrivate::verticalDirection
    return QSwipeGesture.SwipeDirection(self.uglySide.call(
        'ritual_get_20QSwipeGesturePrivate17verticalDirection',
    ))

  @swipeAngle.GET
  def _getSwipeAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QSwipeGesturePrivate::swipeAngle'.
    """
    #  reads the data member qreal QSwipeGesturePrivate::swipeAngle
    return self.uglySide.call(
        'ritual_get_20QSwipeGesturePrivate10swipeAngle',
    )

  @state.GET
  def _getState(self) -> State:
    """
    Reads Qt's data member 'QSwipeGesturePrivate::State
    QSwipeGesturePrivate::state'.
    """
    #  reads the data member State QSwipeGesturePrivate::state
    return QSwipeGesturePrivate.State(self.uglySide.call(
        'ritual_get_20QSwipeGesturePrivate5state',
    ))

  @velocityValue.GET
  def _getVelocityValue(self) -> float:
    """
    Reads Qt's data member 'qreal QSwipeGesturePrivate::velocityValue'.
    """
    #  reads the data member qreal QSwipeGesturePrivate::velocityValue
    return self.uglySide.call(
        'ritual_get_20QSwipeGesturePrivate13velocityValue',
    )

  @time.GET
  def _getTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QSwipeGesturePrivate::time' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSwipeGesturePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QSwipeGesturePrivate::time
    address = self.uglySide.call('ritual_get_20QSwipeGesturePrivate4time')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  def velocity(self) -> float:
    """
    Calls Qt's 'qreal QSwipeGesturePrivate::velocity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qswipegestureprivate.html#velocity
    """
    #  qreal QSwipeGesturePrivate::velocity() const
    return self.uglySide.call('ritual_ZNK20QSwipeGesturePrivate8velocityEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @horizontalDirection.SET
  def _setHorizontalDirection(
      self,
      value: QSwipeGesture.SwipeDirection,
  ) -> None:
    """
    Writes Qt's data member 'QSwipeGesture::SwipeDirection
    QSwipeGesturePrivate::horizontalDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSwipeGesture.SwipeDirection):
      raise TypeException(
          'horizontalDirection', value, QSwipeGesture.SwipeDirection)
    #  writes the data member QSwipeGesture::SwipeDirection
    #      QSwipeGesturePrivate::horizontalDirection
    self.uglySide.call(
        'ritual_set_20QSwipeGesturePrivate19horizontalDirection',
        value.value,
    )

  @verticalDirection.SET
  def _setVerticalDirection(
      self,
      value: QSwipeGesture.SwipeDirection,
  ) -> None:
    """
    Writes Qt's data member 'QSwipeGesture::SwipeDirection
    QSwipeGesturePrivate::verticalDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSwipeGesture.SwipeDirection):
      raise TypeException(
          'verticalDirection', value, QSwipeGesture.SwipeDirection)
    #  writes the data member QSwipeGesture::SwipeDirection
    #      QSwipeGesturePrivate::verticalDirection
    self.uglySide.call(
        'ritual_set_20QSwipeGesturePrivate17verticalDirection', value.value,
    )

  @swipeAngle.SET
  def _setSwipeAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSwipeGesturePrivate::swipeAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('swipeAngle', value, int, float)
    #  writes the data member qreal QSwipeGesturePrivate::swipeAngle
    self.uglySide.call(
        'ritual_set_20QSwipeGesturePrivate10swipeAngle', value,
    )

  @state.SET
  def _setState(self, value: State) -> None:
    """
    Writes Qt's data member 'QSwipeGesturePrivate::State
    QSwipeGesturePrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSwipeGesturePrivate.State):
      raise TypeException('state', value, QSwipeGesturePrivate.State)
    #  writes the data member State QSwipeGesturePrivate::state
    self.uglySide.call(
        'ritual_set_20QSwipeGesturePrivate5state', value.value,
    )

  @velocityValue.SET
  def _setVelocityValue(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSwipeGesturePrivate::velocityValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('velocityValue', value, int, float)
    #  writes the data member qreal QSwipeGesturePrivate::velocityValue
    self.uglySide.call(
        'ritual_set_20QSwipeGesturePrivate13velocityValue', value,
    )

  @time.SET
  def _setTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QSwipeGesturePrivate::time'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('time', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QSwipeGesturePrivate::time
    self.uglySide.call(
        'ritual_set_20QSwipeGesturePrivate4time', self._valueOf(value),
    )

  @overload(float)
  def setVelocity(self, value: float) -> None:
    """
    Calls Qt's 'void QSwipeGesturePrivate::setVelocity(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qswipegestureprivate.html#setVelocity

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QSwipeGesturePrivate::setVelocity(qreal value)
    self.uglySide.call(
        'ritual_ZN20QSwipeGesturePrivate11setVelocityEd', value,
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
    'QSwipeGesturePrivate::QSwipeGesturePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qswipegestureprivate.html#QSwipeGesturePrivate
    """
    #  QSwipeGesturePrivate::QSwipeGesturePrivate()
    self._noteCreation(QSwipeGesturePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QSwipeGesturePrivateC1Ev',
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

  def q_func(self) -> Optional[QSwipeGesture]:
    """
    Calls Qt's 'QSwipeGesture *QSwipeGesturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qswipegestureprivate.html#q_func

    Returns
    -------

    Optional[QSwipeGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSwipeGesture *QSwipeGesturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QSwipeGesturePrivate6q_funcEv')
    return QSwipeGesture._cuteAt(address)
