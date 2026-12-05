"""
QScrollerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qscroller_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QScrollerPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from . import QScroller

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPointF
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScrollerPrivate(QObject):
  """
  The cute side of Qt's QScrollerPrivate: a plain Python object standing in
  front of one C++ QScrollerPrivate.

  It is built on the cute 'QObject', as Qt's QScrollerPrivate is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScrollerPrivate that has a ritual and that Python
  can call so far, 13 names in all: 'metaObject', 'q_func', 'init', 'dpi',
  'setDpi', 'setDpiFromWidget', 'scrollingSegmentsEndPos',
  'scrollingSegmentsValid', 'nextSnapPos', 'frameRateSkip', 'stateName',
  'inputName', 'targetDestroyed'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QScrollerPrivate that Python can read are attributes, 28 in all:
  'target', 'properties', 'recognizer', 'recognizerType', 'viewportSize',
  'contentPosRange', 'contentPosition', 'overshootPosition', 'enabled',
  'state', 'firstScroll', 'oldVelocity', 'pressPosition', 'lastPosition',
  'pressTimestamp', 'lastTimestamp', 'dragDistance', 'snapPositionsX',
  'snapFirstX', 'snapIntervalX', 'snapPositionsY', 'snapFirstY',
  'snapIntervalY', 'pixelPerMeter', 'monotonicTimer', 'releaseVelocity',
  'scrollTimer', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScrollerPrivate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QScrollerPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QScroller *QScrollerPrivate::q_func() const': takes in Python
    what 'QScroller *QScrollerPrivate::q_func()' takes.
  - Qt's 'qreal QScrollerPrivate::nextSegmentPosition(QQueue<ScrollSegment>
    &segments, qint64 now, qreal oldPos)': names
    'QQueue<QScrollerPrivate::ScrollSegment>', which has no cute class yet.
  - Qt's 'writes the data member QScrollTimer *
    QScrollerPrivate::scrollTimer': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  25 of the 42 functions Qt declares: 16 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 7 leans on
  'QScrollerPrivate; 2 not a gap.

  What to expect
  --------------

  - The C++ QScrollerPrivate is created at the first use, not by
    'QScrollerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScrollerPrivate.
  - Qt tells when it has removed the C++ QScrollerPrivate. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QScrollerPrivate that has no cute function yet,
    '__init__', 'createScrollToSegments', 'createScrollingSegments',
    'handleDrag', 'moveWhileDragging', 'moveWhilePressed',
    'nextSegmentPosition', 'prepareScrolling', 'pressWhileInactive',
    'pressWhileScrolling', 'pushSegment', 'recalcScrollingSegments',
    'releaseWhileDragging', 'releaseWhilePressed', 'sendEvent',
    'setContentPositionHelperDragging', 'setContentPositionHelperScrolling',
    'setState', 'timerEventWhileDragging', 'timerEventWhileScrolling',
    'timerTick', 'updateVelocity', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QScrollerPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ScrollType(CuteNum):
    """
    The enum 'QScrollerPrivate::ScrollType' of Qt, with the 3 names Qt gives
    in it.
    """

    ScrollTypeFlick = Kee[int](0)
    ScrollTypeScrollTo = Kee[int](1)
    ScrollTypeOvershoot = Kee[int](2)

  #  The classes Qt writes inside QScrollerPrivate, each a class in here as
  #  in C++.

  class ScrollSegment(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScrollerPrivate::ScrollSegment: a plain Python
    object standing in front of one C++ QScrollerPrivate::ScrollSegment.

    C++ hands a QScrollerPrivate::ScrollSegment around as a copy, so every
    C++ QScrollerPrivate::ScrollSegment behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QScrollerPrivate::ScrollSegment yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QScrollerPrivate::ScrollSegment that Python can read are attributes, 7 in
    all: 'startTime', 'deltaTime', 'startPos', 'deltaPos', 'curve',
    'stopProgress', 'stopPos'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScrollerPrivate::ScrollSegment::~ScrollSegment()': the
      destructor: Python removes its C++ QScrollerPrivate::ScrollSegment by
      it, and has no other use for it.
    - Qt's 'reads the data member ScrollType
      QScrollerPrivate::ScrollSegment::type': gives the enum
      'QScrollerPrivate::ScrollType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QScrollerPrivate::ScrollSegment is created at the first use,
      not by 'QScrollerPrivate::ScrollSegment(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScrollerPrivate::ScrollSegment back gives a copy
      the ritual made for Python, in a new cute
      QScrollerPrivate::ScrollSegment.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScrollerPrivate::ScrollSegment'

    #  Qt's '~QScrollerPrivate::ScrollSegment()'. Naming it makes this a
    #  value class: Python owns every C++ QScrollerPrivate::ScrollSegment
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QScrollerPrivate13ScrollSegmentD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QScrollerPrivate::ScrollSegment, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    startTime = Field()
    deltaTime = Field()
    startPos = Field()
    deltaPos = Field()
    curve = Field()
    stopProgress = Field()
    stopPos = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startTime.GET
    def _getStartTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      QScrollerPrivate::ScrollSegment::startTime'.
      """
      #  reads the data member qint64
      #      QScrollerPrivate::ScrollSegment::startTime
      return self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment9startTime',
      )

    @deltaTime.GET
    def _getDeltaTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      QScrollerPrivate::ScrollSegment::deltaTime'.
      """
      #  reads the data member qint64
      #      QScrollerPrivate::ScrollSegment::deltaTime
      return self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment9deltaTime',
      )

    @startPos.GET
    def _getStartPos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::startPos'.
      """
      #  reads the data member qreal
      #      QScrollerPrivate::ScrollSegment::startPos
      return self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment8startPos',
      )

    @deltaPos.GET
    def _getDeltaPos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::deltaPos'.
      """
      #  reads the data member qreal
      #      QScrollerPrivate::ScrollSegment::deltaPos
      return self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment8deltaPos',
      )

    @curve.GET
    def _getCurve(self) -> QEasingCurve:
      """
      Reads Qt's data member 'QEasingCurve
      QScrollerPrivate::ScrollSegment::curve' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QScrollerPrivate::ScrollSegment. It keeps this object alive while it is
      held.
      """
      #  reads the data member QEasingCurve
      #      QScrollerPrivate::ScrollSegment::curve
      address = self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment5curve',
      )
      from ..QtCore import QEasingCurve
      return QEasingCurve._cuteInside(address, self)

    @stopProgress.GET
    def _getStopProgress(self) -> float:
      """
      Reads Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::stopProgress'.
      """
      #  reads the data member qreal
      #      QScrollerPrivate::ScrollSegment::stopProgress
      return self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment12stopProgress',
      )

    @stopPos.GET
    def _getStopPos(self) -> float:
      """
      Reads Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::stopPos'.
      """
      #  reads the data member qreal QScrollerPrivate::ScrollSegment::stopPos
      return self.uglySide.call(
          'ritual_get_16QScrollerPrivate13ScrollSegment7stopPos',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startTime.SET
    def _setStartTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QScrollerPrivate::ScrollSegment::startTime'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('startTime', value, int)
      #  writes the data member qint64
      #      QScrollerPrivate::ScrollSegment::startTime
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment9startTime', value,
      )

    @deltaTime.SET
    def _setDeltaTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QScrollerPrivate::ScrollSegment::deltaTime'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('deltaTime', value, int)
      #  writes the data member qint64
      #      QScrollerPrivate::ScrollSegment::deltaTime
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment9deltaTime', value,
      )

    @startPos.SET
    def _setStartPos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::startPos'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('startPos', value, int, float)
      #  writes the data member qreal
      #      QScrollerPrivate::ScrollSegment::startPos
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment8startPos', value,
      )

    @deltaPos.SET
    def _setDeltaPos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::deltaPos'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('deltaPos', value, int, float)
      #  writes the data member qreal
      #      QScrollerPrivate::ScrollSegment::deltaPos
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment8deltaPos', value,
      )

    @curve.SET
    def _setCurve(self, value: QEasingCurve) -> None:
      """
      Writes Qt's data member 'QEasingCurve
      QScrollerPrivate::ScrollSegment::curve'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QEasingCurve
      if not isinstance(value, QEasingCurve):
        raise TypeException('curve', value, QEasingCurve)
      #  writes the data member QEasingCurve
      #      QScrollerPrivate::ScrollSegment::curve
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment5curve',
          self._valueOf(value),
      )

    @stopProgress.SET
    def _setStopProgress(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::stopProgress'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('stopProgress', value, int, float)
      #  writes the data member qreal
      #      QScrollerPrivate::ScrollSegment::stopProgress
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment12stopProgress',
          value,
      )

    @stopPos.SET
    def _setStopPos(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QScrollerPrivate::ScrollSegment::stopPos'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('stopPos', value, int, float)
      #  writes the data member qreal
      #      QScrollerPrivate::ScrollSegment::stopPos
      self.uglySide.call(
          'ritual_set_16QScrollerPrivate13ScrollSegment7stopPos', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScrollSegment:
      """
      Gives a new QScrollerPrivate::ScrollSegment made by Qt's copy
      constructor: a C++ QScrollerPrivate::ScrollSegment of its own, which
      Python owns, holding what this one holds.
      """
      return QScrollerPrivate.ScrollSegment(self)

    def __deepcopy__(self, memo: dict) -> ScrollSegment:
      """As '__copy__': C++ copies a QScrollerPrivate::ScrollSegment whole."""
      return QScrollerPrivate.ScrollSegment(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScrollerPrivate::ScrollSegment::ScrollSegment()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscrollerprivate-scrollsegment.html
      """
      #  QScrollerPrivate::ScrollSegment::ScrollSegment()
      self._noteCreation(
          QScrollerPrivate.ScrollSegment, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN16QScrollerPrivate13ScrollSegmentC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QScrollerPrivate.ScrollSegment) -> None:
      """
      Notes what was given, for Qt's
      'QScrollerPrivate::ScrollSegment::ScrollSegment(const
      QScrollerPrivate::ScrollSegment &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscrollerprivate-scrollsegment.html

      Parameters
      ----------

      other : QScrollerPrivate.ScrollSegment
        Passed on as a value: Qt reads the C++
        QScrollerPrivate::ScrollSegment, which stays Python's own.
      """
      #  QScrollerPrivate::ScrollSegment::ScrollSegment(const
      #      QScrollerPrivate::ScrollSegment &other)
      self._noteCreation(
          QScrollerPrivate.ScrollSegment, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QScrollerPrivate13ScrollSegmentC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QScroller.State)
  def stateName(state: QScroller.State) -> Optional[str]:
    """
    Calls Qt's 'const char *QScrollerPrivate::stateName(QScroller::State
    state)'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#stateName

    Parameters
    ----------

    state : QScroller.State
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QScrollerPrivate::stateName(QScroller::State state)
    chars = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN16QScrollerPrivate9stateNameEN9QScroller5StateE',
        state.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QScroller.Input)
  def inputName(input: QScroller.Input) -> Optional[str]:
    """
    Calls Qt's 'const char *QScrollerPrivate::inputName(QScroller::Input
    input)'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#inputName

    Parameters
    ----------

    input : QScroller.Input
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QScrollerPrivate::inputName(QScroller::Input input)
    chars = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN16QScrollerPrivate9inputNameEN9QScroller5InputE',
        input.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScrollerPrivate'

  #  A C++ QScrollerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScrollerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScrollerPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  target = Field()
  properties = Field()
  recognizer = Field()
  recognizerType = Field()
  viewportSize = Field()
  contentPosRange = Field()
  contentPosition = Field()
  overshootPosition = Field()
  enabled = Field()
  state = Field()
  firstScroll = Field()
  oldVelocity = Field()
  pressPosition = Field()
  lastPosition = Field()
  pressTimestamp = Field()
  lastTimestamp = Field()
  dragDistance = Field()
  snapPositionsX = Field()
  snapFirstX = Field()
  snapIntervalX = Field()
  snapPositionsY = Field()
  snapFirstY = Field()
  snapIntervalY = Field()
  pixelPerMeter = Field()
  monotonicTimer = Field()
  releaseVelocity = Field()
  scrollTimer = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QScrollerPrivate::target'.
    """
    #  reads the data member QObject * QScrollerPrivate::target
    address = self.uglySide.call('ritual_get_16QScrollerPrivate6target')
    return QObject._cuteAt(address)

  @properties.GET
  def _getProperties(self) -> QScrollerProperties:
    """
    Reads Qt's data member 'QScrollerProperties QScrollerPrivate::properties'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QScrollerProperties QScrollerPrivate::properties
    address = self.uglySide.call('ritual_get_16QScrollerPrivate10properties')
    from . import QScrollerProperties
    return QScrollerProperties._cuteInside(address, self)

  @recognizer.GET
  def _getRecognizer(self) -> Optional[QFlickGestureRecognizer]:
    """
    Reads Qt's data member 'QFlickGestureRecognizer *
    QScrollerPrivate::recognizer'.
    """
    #  reads the data member QFlickGestureRecognizer *
    #      QScrollerPrivate::recognizer
    address = self.uglySide.call('ritual_get_16QScrollerPrivate10recognizer')
    from . import QFlickGestureRecognizer
    return QFlickGestureRecognizer._cuteAt(address)

  @recognizerType.GET
  def _getRecognizerType(self) -> Qt.GestureType:
    """
    Reads Qt's data member 'Qt::GestureType
    QScrollerPrivate::recognizerType'.
    """
    #  reads the data member Qt::GestureType QScrollerPrivate::recognizerType
    return Qt.GestureType(self.uglySide.call(
        'ritual_get_16QScrollerPrivate14recognizerType',
    ))

  @viewportSize.GET
  def _getViewportSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QScrollerPrivate::viewportSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScrollerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QScrollerPrivate::viewportSize
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate12viewportSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @contentPosRange.GET
  def _getContentPosRange(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QScrollerPrivate::contentPosRange' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QScrollerPrivate::contentPosRange
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate15contentPosRange',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @contentPosition.GET
  def _getContentPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::contentPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollerPrivate::contentPosition
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate15contentPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @overshootPosition.GET
  def _getOvershootPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::overshootPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollerPrivate::overshootPosition
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate17overshootPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QScrollerPrivate::enabled'.
    """
    #  reads the data member bool QScrollerPrivate::enabled
    return self.uglySide.call('ritual_get_16QScrollerPrivate7enabled')

  @state.GET
  def _getState(self) -> QScroller.State:
    """
    Reads Qt's data member 'QScroller::State QScrollerPrivate::state'.
    """
    #  reads the data member QScroller::State QScrollerPrivate::state
    return QScroller.State(self.uglySide.call(
        'ritual_get_16QScrollerPrivate5state',
    ))

  @firstScroll.GET
  def _getFirstScroll(self) -> bool:
    """
    Reads Qt's data member 'bool QScrollerPrivate::firstScroll'.
    """
    #  reads the data member bool QScrollerPrivate::firstScroll
    return self.uglySide.call('ritual_get_16QScrollerPrivate11firstScroll')

  @oldVelocity.GET
  def _getOldVelocity(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::oldVelocity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScrollerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QScrollerPrivate::oldVelocity
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate11oldVelocity',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pressPosition.GET
  def _getPressPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::pressPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollerPrivate::pressPosition
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate13pressPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastPosition.GET
  def _getLastPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::lastPosition' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScrollerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QScrollerPrivate::lastPosition
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate12lastPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pressTimestamp.GET
  def _getPressTimestamp(self) -> int:
    """
    Reads Qt's data member 'qint64 QScrollerPrivate::pressTimestamp'.
    """
    #  reads the data member qint64 QScrollerPrivate::pressTimestamp
    return self.uglySide.call(
        'ritual_get_16QScrollerPrivate14pressTimestamp',
    )

  @lastTimestamp.GET
  def _getLastTimestamp(self) -> int:
    """
    Reads Qt's data member 'qint64 QScrollerPrivate::lastTimestamp'.
    """
    #  reads the data member qint64 QScrollerPrivate::lastTimestamp
    return self.uglySide.call('ritual_get_16QScrollerPrivate13lastTimestamp')

  @dragDistance.GET
  def _getDragDistance(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::dragDistance' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScrollerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QScrollerPrivate::dragDistance
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate12dragDistance',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @snapPositionsX.GET
  def _getSnapPositionsX(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QScrollerPrivate::snapPositionsX' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QScrollerPrivate::snapPositionsX
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate14snapPositionsX',
    )
    return QList[float]._cuteInside(address, self)

  @snapFirstX.GET
  def _getSnapFirstX(self) -> float:
    """
    Reads Qt's data member 'qreal QScrollerPrivate::snapFirstX'.
    """
    #  reads the data member qreal QScrollerPrivate::snapFirstX
    return self.uglySide.call('ritual_get_16QScrollerPrivate10snapFirstX')

  @snapIntervalX.GET
  def _getSnapIntervalX(self) -> float:
    """
    Reads Qt's data member 'qreal QScrollerPrivate::snapIntervalX'.
    """
    #  reads the data member qreal QScrollerPrivate::snapIntervalX
    return self.uglySide.call('ritual_get_16QScrollerPrivate13snapIntervalX')

  @snapPositionsY.GET
  def _getSnapPositionsY(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QScrollerPrivate::snapPositionsY' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QScrollerPrivate::snapPositionsY
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate14snapPositionsY',
    )
    return QList[float]._cuteInside(address, self)

  @snapFirstY.GET
  def _getSnapFirstY(self) -> float:
    """
    Reads Qt's data member 'qreal QScrollerPrivate::snapFirstY'.
    """
    #  reads the data member qreal QScrollerPrivate::snapFirstY
    return self.uglySide.call('ritual_get_16QScrollerPrivate10snapFirstY')

  @snapIntervalY.GET
  def _getSnapIntervalY(self) -> float:
    """
    Reads Qt's data member 'qreal QScrollerPrivate::snapIntervalY'.
    """
    #  reads the data member qreal QScrollerPrivate::snapIntervalY
    return self.uglySide.call('ritual_get_16QScrollerPrivate13snapIntervalY')

  @pixelPerMeter.GET
  def _getPixelPerMeter(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::pixelPerMeter' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollerPrivate::pixelPerMeter
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate13pixelPerMeter',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @monotonicTimer.GET
  def _getMonotonicTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QScrollerPrivate::monotonicTimer'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QScrollerPrivate::monotonicTimer
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate14monotonicTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @releaseVelocity.GET
  def _getReleaseVelocity(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QScrollerPrivate::releaseVelocity' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScrollerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QScrollerPrivate::releaseVelocity
    address = self.uglySide.call(
        'ritual_get_16QScrollerPrivate15releaseVelocity',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @scrollTimer.GET
  def _getScrollTimer(self) -> Optional[int]:
    """
    Reads Qt's data member 'QScrollTimer * QScrollerPrivate::scrollTimer'.
    """
    #  reads the data member QScrollTimer * QScrollerPrivate::scrollTimer
    return self.uglySide.call('ritual_get_16QScrollerPrivate11scrollTimer')

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QScroller]:
    """
    Reads Qt's data member 'QScroller * QScrollerPrivate::q_ptr'.
    """
    #  reads the data member QScroller * QScrollerPrivate::q_ptr
    address = self.uglySide.call('ritual_get_16QScrollerPrivate5q_ptr')
    return QScroller._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QScrollerPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScrollerPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QScrollerPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def dpi(self) -> QPointF:
    """
    Calls Qt's 'QPointF QScrollerPrivate::dpi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#dpi

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QScrollerPrivate::dpi() const
    address = self.uglySide.call('ritual_ZNK16QScrollerPrivate3dpiEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(Qt.Orientation)
  def scrollingSegmentsEndPos(self, orientation: Qt.Orientation) -> float:
    """
    Calls Qt's 'qreal
    QScrollerPrivate::scrollingSegmentsEndPos(Qt::Orientation orientation)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerprivate.html#scrollingSegmentsEndPos

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  qreal QScrollerPrivate::scrollingSegmentsEndPos(Qt::Orientation
    #      orientation) const
    return self.uglySide.call(
        'ritual_ZNK16QScrollerPrivate23scrollingSegmentsEndPosEN2Qt11Orient'
        'ationE',
        orientation.value,
    )

  @overload(Qt.Orientation)
  def scrollingSegmentsValid(self, orientation: Qt.Orientation) -> bool:
    """
    Calls Qt's 'bool QScrollerPrivate::scrollingSegmentsValid(Qt::Orientation
    orientation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerprivate.html#scrollingSegmentsValid

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  bool QScrollerPrivate::scrollingSegmentsValid(Qt::Orientation
    #      orientation) const
    return self.uglySide.call(
        'ritual_ZNK16QScrollerPrivate22scrollingSegmentsValidEN2Qt11Orienta'
        'tionE',
        orientation.value,
    )

  @overload(float, int, Qt.Orientation)
  def nextSnapPos(
      self,
      p: float,
      dir: int,
      orientation: Qt.Orientation,
  ) -> float:
    """
    Calls Qt's 'qreal QScrollerPrivate::nextSnapPos(qreal p, int dir,
    Qt::Orientation orientation) const'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#nextSnapPos

    Parameters
    ----------

    p : float
      Passed on as it is.

    dir : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  qreal QScrollerPrivate::nextSnapPos(qreal p, int dir, Qt::Orientation
    #      orientation) const
    return self.uglySide.call(
        'ritual_ZNK16QScrollerPrivate11nextSnapPosEdiN2Qt11OrientationE',
        p, dir, orientation.value,
    )

  def frameRateSkip(self) -> int:
    """
    Calls Qt's 'int QScrollerPrivate::frameRateSkip() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerprivate.html#frameRateSkip
    """
    #  int QScrollerPrivate::frameRateSkip() const
    return self.uglySide.call(
        'ritual_ZNK16QScrollerPrivate13frameRateSkipEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QScrollerPrivate::target'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('target', value, QObject, NoneType)
    #  writes the data member QObject * QScrollerPrivate::target
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate6target',
        self._addressOf(value, 'QObject'),
    )

  @properties.SET
  def _setProperties(self, value: QScrollerProperties) -> None:
    """
    Writes Qt's data member 'QScrollerProperties
    QScrollerPrivate::properties'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QScrollerProperties
    if not isinstance(value, QScrollerProperties):
      raise TypeException('properties', value, QScrollerProperties)
    #  writes the data member QScrollerProperties
    #      QScrollerPrivate::properties
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate10properties', self._valueOf(value),
    )

  @recognizer.SET
  def _setRecognizer(self, value: QFlickGestureRecognizer) -> None:
    """
    Writes Qt's data member 'QFlickGestureRecognizer *
    QScrollerPrivate::recognizer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QFlickGestureRecognizer
    if not isinstance(value, (QFlickGestureRecognizer, NoneType)):
      raise TypeException(
          'recognizer', value, QFlickGestureRecognizer, NoneType)
    #  writes the data member QFlickGestureRecognizer *
    #      QScrollerPrivate::recognizer
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate10recognizer', self._addressOf(value),
    )

  @recognizerType.SET
  def _setRecognizerType(self, value: Qt.GestureType) -> None:
    """
    Writes Qt's data member 'Qt::GestureType
    QScrollerPrivate::recognizerType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.GestureType):
      raise TypeException('recognizerType', value, Qt.GestureType)
    #  writes the data member Qt::GestureType
    #      QScrollerPrivate::recognizerType
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate14recognizerType', value.value,
    )

  @viewportSize.SET
  def _setViewportSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QScrollerPrivate::viewportSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('viewportSize', value, QSizeF)
    #  writes the data member QSizeF QScrollerPrivate::viewportSize
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate12viewportSize', self._valueOf(value),
    )

  @contentPosRange.SET
  def _setContentPosRange(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QScrollerPrivate::contentPosRange'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('contentPosRange', value, QRectF)
    #  writes the data member QRectF QScrollerPrivate::contentPosRange
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate15contentPosRange',
        self._valueOf(value),
    )

  @contentPosition.SET
  def _setContentPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::contentPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('contentPosition', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::contentPosition
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate15contentPosition',
        self._valueOf(value, 'QPointF'),
    )

  @overshootPosition.SET
  def _setOvershootPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::overshootPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('overshootPosition', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::overshootPosition
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate17overshootPosition',
        self._valueOf(value, 'QPointF'),
    )

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QScrollerPrivate::enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QScrollerPrivate::enabled
    self.uglySide.call('ritual_set_16QScrollerPrivate7enabled', value)

  @state.SET
  def _setState(self, value: QScroller.State) -> None:
    """
    Writes Qt's data member 'QScroller::State QScrollerPrivate::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QScroller.State):
      raise TypeException('state', value, QScroller.State)
    #  writes the data member QScroller::State QScrollerPrivate::state
    self.uglySide.call('ritual_set_16QScrollerPrivate5state', value.value)

  @firstScroll.SET
  def _setFirstScroll(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QScrollerPrivate::firstScroll'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('firstScroll', value, bool)
    #  writes the data member bool QScrollerPrivate::firstScroll
    self.uglySide.call('ritual_set_16QScrollerPrivate11firstScroll', value)

  @oldVelocity.SET
  def _setOldVelocity(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::oldVelocity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('oldVelocity', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::oldVelocity
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate11oldVelocity',
        self._valueOf(value, 'QPointF'),
    )

  @pressPosition.SET
  def _setPressPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::pressPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pressPosition', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::pressPosition
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate13pressPosition',
        self._valueOf(value, 'QPointF'),
    )

  @lastPosition.SET
  def _setLastPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::lastPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastPosition', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::lastPosition
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate12lastPosition',
        self._valueOf(value, 'QPointF'),
    )

  @pressTimestamp.SET
  def _setPressTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QScrollerPrivate::pressTimestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressTimestamp', value, int)
    #  writes the data member qint64 QScrollerPrivate::pressTimestamp
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate14pressTimestamp', value,
    )

  @lastTimestamp.SET
  def _setLastTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QScrollerPrivate::lastTimestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTimestamp', value, int)
    #  writes the data member qint64 QScrollerPrivate::lastTimestamp
    self.uglySide.call('ritual_set_16QScrollerPrivate13lastTimestamp', value)

  @dragDistance.SET
  def _setDragDistance(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::dragDistance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('dragDistance', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::dragDistance
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate12dragDistance',
        self._valueOf(value, 'QPointF'),
    )

  @snapPositionsX.SET
  def _setSnapPositionsX(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QScrollerPrivate::snapPositionsX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('snapPositionsX', value, QList[float])
    #  writes the data member QList<qreal> QScrollerPrivate::snapPositionsX
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate14snapPositionsX',
        self._valueOf(value),
    )

  @snapFirstX.SET
  def _setSnapFirstX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QScrollerPrivate::snapFirstX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('snapFirstX', value, int, float)
    #  writes the data member qreal QScrollerPrivate::snapFirstX
    self.uglySide.call('ritual_set_16QScrollerPrivate10snapFirstX', value)

  @snapIntervalX.SET
  def _setSnapIntervalX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QScrollerPrivate::snapIntervalX'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('snapIntervalX', value, int, float)
    #  writes the data member qreal QScrollerPrivate::snapIntervalX
    self.uglySide.call('ritual_set_16QScrollerPrivate13snapIntervalX', value)

  @snapPositionsY.SET
  def _setSnapPositionsY(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QScrollerPrivate::snapPositionsY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('snapPositionsY', value, QList[float])
    #  writes the data member QList<qreal> QScrollerPrivate::snapPositionsY
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate14snapPositionsY',
        self._valueOf(value),
    )

  @snapFirstY.SET
  def _setSnapFirstY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QScrollerPrivate::snapFirstY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('snapFirstY', value, int, float)
    #  writes the data member qreal QScrollerPrivate::snapFirstY
    self.uglySide.call('ritual_set_16QScrollerPrivate10snapFirstY', value)

  @snapIntervalY.SET
  def _setSnapIntervalY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QScrollerPrivate::snapIntervalY'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('snapIntervalY', value, int, float)
    #  writes the data member qreal QScrollerPrivate::snapIntervalY
    self.uglySide.call('ritual_set_16QScrollerPrivate13snapIntervalY', value)

  @pixelPerMeter.SET
  def _setPixelPerMeter(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::pixelPerMeter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pixelPerMeter', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::pixelPerMeter
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate13pixelPerMeter',
        self._valueOf(value, 'QPointF'),
    )

  @monotonicTimer.SET
  def _setMonotonicTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QScrollerPrivate::monotonicTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('monotonicTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QScrollerPrivate::monotonicTimer
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate14monotonicTimer',
        self._valueOf(value),
    )

  @releaseVelocity.SET
  def _setReleaseVelocity(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QScrollerPrivate::releaseVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('releaseVelocity', value, QPointF)
    #  writes the data member QPointF QScrollerPrivate::releaseVelocity
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate15releaseVelocity',
        self._valueOf(value, 'QPointF'),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QScroller) -> None:
    """
    Writes Qt's data member 'QScroller * QScrollerPrivate::q_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QScroller, NoneType)):
      raise TypeException('q_ptr', value, QScroller, NoneType)
    #  writes the data member QScroller * QScrollerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_16QScrollerPrivate5q_ptr', self._addressOf(value),
    )

  @overload(QPointF)
  def setDpi(self, dpi: QPointF) -> None:
    """
    Calls Qt's 'void QScrollerPrivate::setDpi(const QPointF &dpi)'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#setDpi

    Parameters
    ----------

    dpi : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QScrollerPrivate::setDpi(const QPointF &dpi)
    self.uglySide.call(
        'ritual_ZN16QScrollerPrivate6setDpiERK7QPointF',
        self._valueOf(dpi, 'QPointF'),
    )

  @overload(QWidget)
  @overload(NoneType)
  def setDpiFromWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QScrollerPrivate::setDpiFromWidget(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerprivate.html#setDpiFromWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScrollerPrivate::setDpiFromWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN16QScrollerPrivate16setDpiFromWidgetEP7QWidget',
        self._addressOf(widget),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QScrollerPrivate::QScrollerPrivate(QScroller *q, QObject *target)':
    leans on 'QScrollerPrivate::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.__init__' has no cute function yet. Qt's "
        "'QScrollerPrivate::QScrollerPrivate(QScroller *q, QObject "
        "*target)': leans on "
        "'QScrollerPrivate::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def q_func(self) -> Optional[QScroller]:
    """
    Calls Qt's 'QScroller *QScrollerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#q_func

    Returns
    -------

    Optional[QScroller]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScroller *QScrollerPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QScrollerPrivate6q_funcEv')
    return QScroller._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QScrollerPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollerprivate.html#init
    """
    #  void QScrollerPrivate::init()
    self.uglySide.call('ritual_ZN16QScrollerPrivate4initEv')

  def targetDestroyed(self) -> None:
    """
    Calls Qt's 'void QScrollerPrivate::targetDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollerprivate.html#targetDestroyed
    """
    #  void QScrollerPrivate::targetDestroyed()
    self.uglySide.call('ritual_ZN16QScrollerPrivate15targetDestroyedEv')

  @staticmethod
  def createScrollToSegments(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::createScrollToSegments(qreal v, qreal
    deltaTime, qreal endPos, Qt::Orientation orientation, ScrollType type)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'lcScroller'; did you mean
    'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.createScrollToSegments' has no cute function "
        "yet. Qt's 'void QScrollerPrivate::createScrollToSegments(qreal v, "
        "qreal deltaTime, qreal endPos, Qt::Orientation orientation, "
        "ScrollType type)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: unknown type "
        "name 'lcScroller'; did you mean 'QScroller'?.")

  @staticmethod
  def createScrollingSegments(*__, **_) -> Never:
    """
    - Qt's 'void QScrollerPrivate::createScrollingSegments(qreal v, qreal
      startPos, qreal deltaTime, qreal deltaPos, Qt::Orientation
      orientation)': Qt's library has no name for it, and its code in Qt's
      source does not compile apart from its file: unknown type name
      'lcScroller'; did you mean 'QScroller'?.
    - Qt's 'void QScrollerPrivate::createScrollingSegments(const QPointF &v,
      const QPointF &startPos, const QPointF &ppm)': Qt's library has no name
      for it, and its code in Qt's source does not compile apart from its
      file: use of undeclared identifier 'differentialForProgress'.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.createScrollingSegments' has no cute function "
        "yet. Qt's 'void QScrollerPrivate::createScrollingSegments(qreal v, "
        "qreal startPos, qreal deltaTime, qreal deltaPos, Qt::Orientation "
        "orientation)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'lcScroller'; did you mean 'QScroller'?. Qt's 'void "
        "QScrollerPrivate::createScrollingSegments(const QPointF &v, const "
        "QPointF &startPos, const QPointF &ppm)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'differentialForProgress'.")

  @staticmethod
  def handleDrag(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::handleDrag(const QPointF &position, qint64
    timestamp)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'lcScroller'; did
    you mean 'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.handleDrag' has no cute function yet. Qt's 'void "
        "QScrollerPrivate::handleDrag(const QPointF &position, qint64 "
        "timestamp)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'lcScroller'; did you mean 'QScroller'?.")

  @staticmethod
  def moveWhileDragging(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::moveWhileDragging(const QPointF &position,
    qint64 timestamp)': leans on 'QScrollerPrivate::handleDrag(QPointF
    const&, long long)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.moveWhileDragging' has no cute function yet. "
        "Qt's 'bool QScrollerPrivate::moveWhileDragging(const QPointF "
        "&position, qint64 timestamp)': leans on "
        "'QScrollerPrivate::handleDrag(QPointF const&, long long)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def moveWhilePressed(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::moveWhilePressed(const QPointF &position,
    qint64 timestamp)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: invalid operands to binary
    expression ('QPointF' and 'QPointF').
    """
    raise NotImplementedError(
        "'QScrollerPrivate.moveWhilePressed' has no cute function yet. Qt's "
        "'bool QScrollerPrivate::moveWhilePressed(const QPointF &position, "
        "qint64 timestamp)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: invalid "
        "operands to binary expression ('QPointF' and 'QPointF').")

  @staticmethod
  def nextSegmentPosition(*__, **_) -> Never:
    """
    Qt's 'qreal QScrollerPrivate::nextSegmentPosition(QQueue<ScrollSegment>
    &segments, qint64 now, qreal oldPos)': names
    'QQueue<QScrollerPrivate::ScrollSegment>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.nextSegmentPosition' has no cute function yet. "
        "Qt's 'qreal "
        "QScrollerPrivate::nextSegmentPosition(QQueue<ScrollSegment> "
        "&segments, qint64 now, qreal oldPos)': names "
        "'QQueue<QScrollerPrivate::ScrollSegment>', which has no cute class "
        "yet.")

  @staticmethod
  def prepareScrolling(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::prepareScrolling(const QPointF &position)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'lcScroller'; did you mean
    'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.prepareScrolling' has no cute function yet. Qt's "
        "'bool QScrollerPrivate::prepareScrolling(const QPointF "
        "&position)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'lcScroller'; did you mean 'QScroller'?.")

  @staticmethod
  def pressWhileInactive(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::pressWhileInactive(const QPointF &position,
    qint64 timestamp)': leans on 'QScrollerPrivate::prepareScrolling(QPointF
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.pressWhileInactive' has no cute function yet. "
        "Qt's 'bool QScrollerPrivate::pressWhileInactive(const QPointF "
        "&position, qint64 timestamp)': leans on "
        "'QScrollerPrivate::prepareScrolling(QPointF const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def pressWhileScrolling(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::pressWhileScrolling(const QPointF &position,
    qint64 timestamp)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: invalid operands to binary
    expression ('QPointF' and 'qreal' (aka 'double')).
    """
    raise NotImplementedError(
        "'QScrollerPrivate.pressWhileScrolling' has no cute function yet. "
        "Qt's 'bool QScrollerPrivate::pressWhileScrolling(const QPointF "
        "&position, qint64 timestamp)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "invalid operands to binary expression ('QPointF' and 'qreal' (aka "
        "'double')).")

  @staticmethod
  def pushSegment(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::pushSegment(ScrollType type, qreal
    deltaTime, qreal stopProgress, qreal startPos, qreal deltaPos, qreal
    stopPos, QEasingCurve::Type curve, Qt::Orientation orientation)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcScroller'; did you mean
    'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.pushSegment' has no cute function yet. Qt's "
        "'void QScrollerPrivate::pushSegment(ScrollType type, qreal "
        "deltaTime, qreal stopProgress, qreal startPos, qreal deltaPos, "
        "qreal stopPos, QEasingCurve::Type curve, Qt::Orientation "
        "orientation)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'lcScroller'; did you mean 'QScroller'?.")

  @staticmethod
  def recalcScrollingSegments(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::recalcScrollingSegments(bool forceRecalc)':
    leans on 'QScrollerPrivate::createScrollingSegments(QPointF const&,
    QPointF const&, QPointF const&)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.recalcScrollingSegments' has no cute function "
        "yet. Qt's 'void QScrollerPrivate::recalcScrollingSegments(bool "
        "forceRecalc)': leans on "
        "'QScrollerPrivate::createScrollingSegments(QPointF const&, QPointF "
        "const&, QPointF const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def releaseWhileDragging(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::releaseWhileDragging(const QPointF
    &position, qint64 timestamp)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: invalid
    operands to binary expression ('QPointF' and 'QPointF').
    """
    raise NotImplementedError(
        "'QScrollerPrivate.releaseWhileDragging' has no cute function yet. "
        "Qt's 'bool QScrollerPrivate::releaseWhileDragging(const QPointF "
        "&position, qint64 timestamp)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "invalid operands to binary expression ('QPointF' and 'QPointF').")

  @staticmethod
  def releaseWhilePressed(*__, **_) -> Never:
    """
    Qt's 'bool QScrollerPrivate::releaseWhilePressed(const QPointF &position,
    qint64 timestamp)': leans on
    'QScrollerPrivate::setState(QScroller::State)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.releaseWhilePressed' has no cute function yet. "
        "Qt's 'bool QScrollerPrivate::releaseWhilePressed(const QPointF "
        "&position, qint64 timestamp)': leans on "
        "'QScrollerPrivate::setState(QScroller::State)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def sendEvent(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::sendEvent(QObject *o, QEvent *e)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'qt_sendSpontaneousEvent'.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.sendEvent' has no cute function yet. Qt's 'void "
        "QScrollerPrivate::sendEvent(QObject *o, QEvent *e)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'qt_sendSpontaneousEvent'.")

  @staticmethod
  def setContentPositionHelperDragging(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::setContentPositionHelperDragging(const
    QPointF &deltaPos)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: unknown type name
    'lcScroller'; did you mean 'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.setContentPositionHelperDragging' has no cute "
        "function yet. Qt's 'void "
        "QScrollerPrivate::setContentPositionHelperDragging(const QPointF "
        "&deltaPos)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'lcScroller'; did you mean 'QScroller'?.")

  @staticmethod
  def setContentPositionHelperScrolling(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::setContentPositionHelperScrolling()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcScroller'; did you mean
    'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.setContentPositionHelperScrolling' has no cute "
        "function yet. Qt's 'void "
        "QScrollerPrivate::setContentPositionHelperScrolling()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'lcScroller'; did "
        "you mean 'QScroller'?.")

  @staticmethod
  def setState(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::setState(QScroller::State s)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'lcScroller'; did you mean 'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.setState' has no cute function yet. Qt's 'void "
        "QScrollerPrivate::setState(QScroller::State s)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcScroller'; did you mean "
        "'QScroller'?.")

  @staticmethod
  def timerEventWhileDragging(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::timerEventWhileDragging()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: unknown type name 'lcScroller'; did you mean 'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.timerEventWhileDragging' has no cute function "
        "yet. Qt's 'void QScrollerPrivate::timerEventWhileDragging()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'lcScroller'; did "
        "you mean 'QScroller'?.")

  @staticmethod
  def timerEventWhileScrolling(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::timerEventWhileScrolling()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'lcScroller'; did you mean 'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.timerEventWhileScrolling' has no cute function "
        "yet. Qt's 'void QScrollerPrivate::timerEventWhileScrolling()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name 'lcScroller'; "
        "did you mean 'QScroller'?.")

  @staticmethod
  def timerTick(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::timerTick()': leans on
    'QScrollerPrivate::timerEventWhileDragging()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.timerTick' has no cute function yet. Qt's 'void "
        "QScrollerPrivate::timerTick()': leans on "
        "'QScrollerPrivate::timerEventWhileDragging()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def updateVelocity(*__, **_) -> Never:
    """
    Qt's 'void QScrollerPrivate::updateVelocity(const QPointF &deltaPixelRaw,
    qint64 deltaTime)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: unknown type name
    'lcScroller'; did you mean 'QScroller'?.
    """
    raise NotImplementedError(
        "'QScrollerPrivate.updateVelocity' has no cute function yet. Qt's "
        "'void QScrollerPrivate::updateVelocity(const QPointF "
        "&deltaPixelRaw, qint64 deltaTime)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: unknown type name 'lcScroller'; did you mean 'QScroller'?.")
