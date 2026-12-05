"""
QGesturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGesturePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGesture


class QGesturePrivate(QObjectPrivate):
  """
  The cute side of Qt's QGesturePrivate: a plain Python object standing in
  front of one C++ QGesturePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGesturePrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGesturePrivate that has a ritual and that Python
  can call so far, 1 name in all: 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QGesturePrivate that Python
  can read are attributes, 6 in all: 'gestureType', 'state', 'hotSpot',
  'sceneHotSpot', 'isHotSpotSet', 'gestureCancelPolicy'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGesture *QGesturePrivate::q_func() const': takes in Python
    what 'QGesture *QGesturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QGesturePrivate is created at the first use, not by
    'QGesturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGesturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGesturePrivate'

  #  A C++ QGesturePrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGesturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGesturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  gestureType = Field()
  state = Field()
  hotSpot = Field()
  sceneHotSpot = Field()
  isHotSpotSet = Field()
  gestureCancelPolicy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gestureType.GET
  def _getGestureType(self) -> Qt.GestureType:
    """
    Reads Qt's data member 'Qt::GestureType QGesturePrivate::gestureType'.
    """
    #  reads the data member Qt::GestureType QGesturePrivate::gestureType
    return Qt.GestureType(self.uglySide.call(
        'ritual_get_15QGesturePrivate11gestureType',
    ))

  @state.GET
  def _getState(self) -> Qt.GestureState:
    """
    Reads Qt's data member 'Qt::GestureState QGesturePrivate::state'.
    """
    #  reads the data member Qt::GestureState QGesturePrivate::state
    return Qt.GestureState(self.uglySide.call(
        'ritual_get_15QGesturePrivate5state',
    ))

  @hotSpot.GET
  def _getHotSpot(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QGesturePrivate::hotSpot' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QGesturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QGesturePrivate::hotSpot
    address = self.uglySide.call('ritual_get_15QGesturePrivate7hotSpot')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @sceneHotSpot.GET
  def _getSceneHotSpot(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QGesturePrivate::sceneHotSpot' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGesturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QGesturePrivate::sceneHotSpot
    address = self.uglySide.call(
        'ritual_get_15QGesturePrivate12sceneHotSpot',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @isHotSpotSet.GET
  def _getIsHotSpotSet(self) -> int:
    """
    Reads Qt's data member 'uint QGesturePrivate::isHotSpotSet'.
    """
    #  reads the data member uint QGesturePrivate::isHotSpotSet
    return self.uglySide.call('ritual_get_15QGesturePrivate12isHotSpotSet')

  @gestureCancelPolicy.GET
  def _getGestureCancelPolicy(self) -> int:
    """
    Reads Qt's data member 'uint QGesturePrivate::gestureCancelPolicy'.
    """
    #  reads the data member uint QGesturePrivate::gestureCancelPolicy
    return self.uglySide.call(
        'ritual_get_15QGesturePrivate19gestureCancelPolicy',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gestureType.SET
  def _setGestureType(self, value: Qt.GestureType) -> None:
    """
    Writes Qt's data member 'Qt::GestureType QGesturePrivate::gestureType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.GestureType):
      raise TypeException('gestureType', value, Qt.GestureType)
    #  writes the data member Qt::GestureType QGesturePrivate::gestureType
    self.uglySide.call(
        'ritual_set_15QGesturePrivate11gestureType', value.value,
    )

  @state.SET
  def _setState(self, value: Qt.GestureState) -> None:
    """
    Writes Qt's data member 'Qt::GestureState QGesturePrivate::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.GestureState):
      raise TypeException('state', value, Qt.GestureState)
    #  writes the data member Qt::GestureState QGesturePrivate::state
    self.uglySide.call('ritual_set_15QGesturePrivate5state', value.value)

  @hotSpot.SET
  def _setHotSpot(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QGesturePrivate::hotSpot'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('hotSpot', value, QPointF)
    #  writes the data member QPointF QGesturePrivate::hotSpot
    self.uglySide.call(
        'ritual_set_15QGesturePrivate7hotSpot',
        self._valueOf(value, 'QPointF'),
    )

  @sceneHotSpot.SET
  def _setSceneHotSpot(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QGesturePrivate::sceneHotSpot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('sceneHotSpot', value, QPointF)
    #  writes the data member QPointF QGesturePrivate::sceneHotSpot
    self.uglySide.call(
        'ritual_set_15QGesturePrivate12sceneHotSpot',
        self._valueOf(value, 'QPointF'),
    )

  @isHotSpotSet.SET
  def _setIsHotSpotSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGesturePrivate::isHotSpotSet'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isHotSpotSet', value, int)
    #  writes the data member uint QGesturePrivate::isHotSpotSet
    self.uglySide.call('ritual_set_15QGesturePrivate12isHotSpotSet', value)

  @gestureCancelPolicy.SET
  def _setGestureCancelPolicy(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGesturePrivate::gestureCancelPolicy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gestureCancelPolicy', value, int)
    #  writes the data member uint QGesturePrivate::gestureCancelPolicy
    self.uglySide.call(
        'ritual_set_15QGesturePrivate19gestureCancelPolicy', value,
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
    Notes what was given, for Qt's 'QGesturePrivate::QGesturePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgestureprivate.html#QGesturePrivate
    """
    #  QGesturePrivate::QGesturePrivate()
    self._noteCreation(QGesturePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QGesturePrivateC1Ev',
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

  def q_func(self) -> Optional[QGesture]:
    """
    Calls Qt's 'QGesture *QGesturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgestureprivate.html#q_func

    Returns
    -------

    Optional[QGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGesture *QGesturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QGesturePrivate6q_funcEv')
    from . import QGesture
    return QGesture._cuteAt(address)
