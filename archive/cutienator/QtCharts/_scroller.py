"""
Scroller binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/scroller_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Scroller to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtWidgets import QGraphicsSceneMouseEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scroller(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Scroller: a plain Python object standing in front of
  one C++ Scroller.

  What exists
  -----------

  Every function of Qt's Scroller that has a ritual and that Python can call
  so far, 11 names in all: 'setOffset', 'offset', 'move', 'scrollTo',
  'handleMousePressEvent', 'handleMouseMoveEvent', 'handleMouseReleaseEvent',
  'scrollTick', 'startTicker', 'stopTicker', 'lowerSpeed'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's Scroller
  that Python can read are attributes, 9 in all: 'm_timeStamp', 'm_speed',
  'm_fraction', 'm_timeTresholdMin', 'm_timeTresholdMax', 'm_state',
  'm_pressPos', 'm_lastPos', 'm_treshold'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Scroller::~Scroller()': the destructor: Python never removes a C++
    Scroller.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ Scroller is created at the first use, not by 'Scroller(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Scroller.
  """

  #  The enums Qt writes inside Scroller, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """The enum 'Scroller::State' of Qt, with the 4 names Qt gives in it."""

    Idle = Kee[int](0)
    Pressed = Kee[int](1)
    Move = Kee[int](2)
    Scroll = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Scroller'

  #  A C++ Scroller Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Scroller'

  #  The functions Qt calls itself that Scroller is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setOffset': (
          ('_ZN8Scroller9setOffsetERK7QPointF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
      'offset': (
          ('_ZNK8Scroller6offsetEv',
           ('address', 'value', 'QtCore:QPointF'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Scroller, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_timeStamp = Field()
  m_speed = Field()
  m_fraction = Field()
  m_timeTresholdMin = Field()
  m_timeTresholdMax = Field()
  m_state = Field()
  m_pressPos = Field()
  m_lastPos = Field()
  m_treshold = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timeStamp.GET
  def _getM_timeStamp(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer Scroller::m_timeStamp' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Scroller. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer Scroller::m_timeStamp
    address = self._callAs('Scroller', 'ritual_get_8Scroller11m_timeStamp')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_speed.GET
  def _getM_speed(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF Scroller::m_speed' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Scroller. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF Scroller::m_speed
    address = self._callAs('Scroller', 'ritual_get_8Scroller7m_speed')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_fraction.GET
  def _getM_fraction(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF Scroller::m_fraction' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Scroller. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF Scroller::m_fraction
    address = self._callAs('Scroller', 'ritual_get_8Scroller10m_fraction')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_timeTresholdMin.GET
  def _getM_timeTresholdMin(self) -> int:
    """
    Reads Qt's data member 'int Scroller::m_timeTresholdMin'.
    """
    #  reads the data member int Scroller::m_timeTresholdMin
    return self._callAs(
        'Scroller', 'ritual_get_8Scroller17m_timeTresholdMin',
    )

  @m_timeTresholdMax.GET
  def _getM_timeTresholdMax(self) -> int:
    """
    Reads Qt's data member 'int Scroller::m_timeTresholdMax'.
    """
    #  reads the data member int Scroller::m_timeTresholdMax
    return self._callAs(
        'Scroller', 'ritual_get_8Scroller17m_timeTresholdMax',
    )

  @m_state.GET
  def _getM_state(self) -> State:
    """
    Reads Qt's data member 'Scroller::State Scroller::m_state'.
    """
    #  reads the data member State Scroller::m_state
    return Scroller.State(self._callAs(
        'Scroller', 'ritual_get_8Scroller7m_state',
    ))

  @m_pressPos.GET
  def _getM_pressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF Scroller::m_pressPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Scroller. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF Scroller::m_pressPos
    address = self._callAs('Scroller', 'ritual_get_8Scroller10m_pressPos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_lastPos.GET
  def _getM_lastPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF Scroller::m_lastPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Scroller. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF Scroller::m_lastPos
    address = self._callAs('Scroller', 'ritual_get_8Scroller9m_lastPos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_treshold.GET
  def _getM_treshold(self) -> float:
    """
    Reads Qt's data member 'qreal Scroller::m_treshold'.
    """
    #  reads the data member qreal Scroller::m_treshold
    return self._callAs('Scroller', 'ritual_get_8Scroller10m_treshold')

  @abstract
  def offset(self) -> QPointF:
    """
    Qt's 'QPointF Scroller::offset() const', an abstract method: a class
    built on Scroller writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#offset

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timeStamp.SET
  def _setM_timeStamp(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer Scroller::m_timeStamp'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_timeStamp', value, QElapsedTimer)
    #  writes the data member QElapsedTimer Scroller::m_timeStamp
    self._callAs(
        'Scroller', 'ritual_set_8Scroller11m_timeStamp',
        self._valueOf(value),
    )

  @m_speed.SET
  def _setM_speed(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF Scroller::m_speed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_speed', value, QPointF)
    #  writes the data member QPointF Scroller::m_speed
    self._callAs(
        'Scroller', 'ritual_set_8Scroller7m_speed',
        self._valueOf(value, 'QPointF'),
    )

  @m_fraction.SET
  def _setM_fraction(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF Scroller::m_fraction'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_fraction', value, QPointF)
    #  writes the data member QPointF Scroller::m_fraction
    self._callAs(
        'Scroller', 'ritual_set_8Scroller10m_fraction',
        self._valueOf(value, 'QPointF'),
    )

  @m_timeTresholdMin.SET
  def _setM_timeTresholdMin(self, value: int) -> None:
    """
    Writes Qt's data member 'int Scroller::m_timeTresholdMin'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeTresholdMin', value, int)
    #  writes the data member int Scroller::m_timeTresholdMin
    self._callAs(
        'Scroller', 'ritual_set_8Scroller17m_timeTresholdMin', value,
    )

  @m_timeTresholdMax.SET
  def _setM_timeTresholdMax(self, value: int) -> None:
    """
    Writes Qt's data member 'int Scroller::m_timeTresholdMax'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeTresholdMax', value, int)
    #  writes the data member int Scroller::m_timeTresholdMax
    self._callAs(
        'Scroller', 'ritual_set_8Scroller17m_timeTresholdMax', value,
    )

  @m_state.SET
  def _setM_state(self, value: State) -> None:
    """
    Writes Qt's data member 'Scroller::State Scroller::m_state'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Scroller.State):
      raise TypeException('m_state', value, Scroller.State)
    #  writes the data member State Scroller::m_state
    self._callAs('Scroller', 'ritual_set_8Scroller7m_state', value.value)

  @m_pressPos.SET
  def _setM_pressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF Scroller::m_pressPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_pressPos', value, QPointF)
    #  writes the data member QPointF Scroller::m_pressPos
    self._callAs(
        'Scroller', 'ritual_set_8Scroller10m_pressPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_lastPos.SET
  def _setM_lastPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF Scroller::m_lastPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_lastPos', value, QPointF)
    #  writes the data member QPointF Scroller::m_lastPos
    self._callAs(
        'Scroller', 'ritual_set_8Scroller9m_lastPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_treshold.SET
  def _setM_treshold(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Scroller::m_treshold'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_treshold', value, int, float)
    #  writes the data member qreal Scroller::m_treshold
    self._callAs('Scroller', 'ritual_set_8Scroller10m_treshold', value)

  @overload(QPointF)
  @abstract
  def setOffset(self, point: QPointF) -> None:
    """
    Qt's 'void Scroller::setOffset(const QPointF &point)', an abstract
    method: a class built on Scroller writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#setOffset

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """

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
    Notes what was given, for Qt's 'Scroller::Scroller()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#Scroller
    """
    #  Scroller::Scroller()
    self._noteCreation(Scroller, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN8ScrollerC1Ev',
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

  @overload(QPointF)
  def move(self, delta: QPointF) -> None:
    """
    Calls Qt's 'void Scroller::move(const QPointF &delta)'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#move

    Parameters
    ----------

    delta : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void Scroller::move(const QPointF &delta)
    self._callAs(
        'Scroller', 'ritual_ZN8Scroller4moveERK7QPointF',
        self._valueOf(delta, 'QPointF'),
    )

  @overload(QPointF)
  def scrollTo(self, delta: QPointF) -> None:
    """
    Calls Qt's 'void Scroller::scrollTo(const QPointF &delta)'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#scrollTo

    Parameters
    ----------

    delta : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void Scroller::scrollTo(const QPointF &delta)
    self._callAs(
        'Scroller', 'ritual_ZN8Scroller8scrollToERK7QPointF',
        self._valueOf(delta, 'QPointF'),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def handleMousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void Scroller::handleMousePressEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scroller.html#handleMousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scroller::handleMousePressEvent(QGraphicsSceneMouseEvent *event)
    self._callAs(
        'Scroller',
        'ritual_ZN8Scroller21handleMousePressEventEP24QGraphicsSceneMouseEv'
        'ent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def handleMouseMoveEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void Scroller::handleMouseMoveEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#handleMouseMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scroller::handleMouseMoveEvent(QGraphicsSceneMouseEvent *event)
    self._callAs(
        'Scroller',
        'ritual_ZN8Scroller20handleMouseMoveEventEP24QGraphicsSceneMouseEve'
        'nt',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def handleMouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    Scroller::handleMouseReleaseEvent(QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scroller.html#handleMouseReleaseEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scroller::handleMouseReleaseEvent(QGraphicsSceneMouseEvent
    #      *event)
    self._callAs(
        'Scroller',
        'ritual_ZN8Scroller23handleMouseReleaseEventEP24QGraphicsSceneMouse'
        'Event',
        self._addressOf(event),
    )

  def scrollTick(self) -> None:
    """
    Calls Qt's 'void Scroller::scrollTick()'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#scrollTick
    """
    #  void Scroller::scrollTick()
    self._callAs('Scroller', 'ritual_ZN8Scroller10scrollTickEv')

  @overload(int)
  def startTicker(self, interval: int) -> None:
    """
    Calls Qt's 'void Scroller::startTicker(int interval)'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#startTicker

    Parameters
    ----------

    interval : int
      Passed on as it is.
    """
    #  void Scroller::startTicker(int interval)
    self._callAs('Scroller', 'ritual_ZN8Scroller11startTickerEi', interval)

  def stopTicker(self) -> None:
    """
    Calls Qt's 'void Scroller::stopTicker()'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#stopTicker
    """
    #  void Scroller::stopTicker()
    self._callAs('Scroller', 'ritual_ZN8Scroller10stopTickerEv')

  @overload(QPointF)
  @overload(QPointF, float)
  def lowerSpeed(self, speed: QPointF, maxSpeed: float = 100.0) -> None:
    """
    Calls Qt's 'void Scroller::lowerSpeed(QPointF &speed, qreal maxSpeed)'.

    Qt's own words: https://doc.qt.io/qt-6/scroller.html#lowerSpeed

    Parameters
    ----------

    speed : QPointF
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    maxSpeed : float
      Passed on as it is. May be left out, as in Qt: it is then 100.0.
    """
    #  void Scroller::lowerSpeed(QPointF &speed, qreal maxSpeed)
    self._callAs(
        'Scroller', 'ritual_ZN8Scroller10lowerSpeedER7QPointFd',
        self._addressOf(speed, 'QPointF'), maxSpeed,
    )
