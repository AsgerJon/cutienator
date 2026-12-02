"""
QAbstractAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractanimation.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractAnimationPrivate, QAnimationGroup, QEvent
  from . import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimationPrivate = WAIT['QAbstractAnimationPrivate']
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAnimation(QObject):
  """
  The cute side of Qt's QAbstractAnimation: a plain Python object standing in
  front of one C++ QAbstractAnimation.

  It is built on the cute 'QObject', as Qt's QAbstractAnimation is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractAnimation that has a ritual and that Python
  can call so far, 28 names in all: 'metaObject', 'tr', 'state', 'group',
  'direction', 'setDirection', 'currentTime', 'currentLoopTime', 'loopCount',
  'setLoopCount', 'currentLoop', 'duration', 'totalDuration', 'finished',
  'stateChanged', 'currentLoopChanged', 'directionChanged', 'start', 'pause',
  'resume', 'setPaused', 'stop', 'setCurrentTime', 'event',
  'updateCurrentTime', 'updateState', 'updateDirection', 'd_func'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractAnimation::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QAbstractAnimation::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractAnimation::~QAbstractAnimation()': the destructor: Python
    never removes a C++ QAbstractAnimation.
  - Qt's 'QBindable<QAbstractAnimation::State>
    QAbstractAnimation::bindableState() const': gives a binding of Qt's
    properties, 'QBindable<QAbstractAnimation::State>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<Direction> QAbstractAnimation::bindableDirection()':
    gives a binding of Qt's properties,
    'QBindable<QAbstractAnimation::Direction>', which has no cute class: the
    property is read and written by its own getter and setter.
  - Qt's 'QBindable<int> QAbstractAnimation::bindableCurrentTime()': gives a
    binding of Qt's properties, 'QBindable<int>', which has no cute class:
    the property is read and written by its own getter and setter.
  - Qt's 'QBindable<int> QAbstractAnimation::bindableLoopCount()': gives a
    binding of Qt's properties, 'QBindable<int>', which has no cute class:
    the property is read and written by its own getter and setter.
  - Qt's 'QBindable<int> QAbstractAnimation::bindableCurrentLoop() const':
    gives a binding of Qt's properties, 'QBindable<int>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'const QAbstractAnimationPrivate *QAbstractAnimation::d_func()
    const': takes in Python what 'QAbstractAnimationPrivate
    *QAbstractAnimation::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 43 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractAnimation is created at the first use, not by
    'QAbstractAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractAnimation.
  - Qt tells when it has removed the C++ QAbstractAnimation. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstractAnimation that has no cute function yet,
    'bindableCurrentLoop', 'bindableCurrentTime', 'bindableDirection',
    'bindableLoopCount', 'bindableState', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QAbstractAnimation, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DeletionPolicy(CuteNum):
    """
    The enum 'QAbstractAnimation::DeletionPolicy' of Qt, with the 2 names Qt
    gives in it.
    """

    KeepWhenStopped = Kee[int](0)
    DeleteWhenStopped = Kee[int](1)

  class Direction(CuteNum):
    """
    The enum 'QAbstractAnimation::Direction' of Qt, with the 2 names Qt gives
    in it.
    """

    Forward = Kee[int](0)
    Backward = Kee[int](1)

  class State(CuteNum):
    """
    The enum 'QAbstractAnimation::State' of Qt, with the 3 names Qt gives in
    it.
    """

    Stopped = Kee[int](0)
    Paused = Kee[int](1)
    Running = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QAbstractAnimation::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractAnimation::tr(const char *s, const char *c, int n)
    return Rituals.call(
        'ritual_ZN18QAbstractAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractAnimation'
  #  The signals Qt declares in QAbstractAnimation, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'finished', 'stateChanged', 'currentLoopChanged', 'directionChanged',
  )

  #  What C++ makes a QAbstractAnimation of, unasked, where a
  #  QAbstractAnimation is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QAbstractAnimation is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject', 'QAbstractAnimationPrivate',)

  #  A C++ QAbstractAnimation Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractAnimation'

  #  The functions Qt calls itself that QAbstractAnimation is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'duration': (
          ('_ZNK18QAbstractAnimation8durationEv',
           ('int', 'number', ''),
           ()),
      ),
      'updateCurrentTime': (
          ('_ZN18QAbstractAnimation17updateCurrentTimeEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'updateState': (
          ('_ZN18QAbstractAnimation11updateStateENS_5StateES0_',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtCore:QAbstractAnimation.State'),
               ('int', 'enum', 'QtCore:QAbstractAnimation.State'),
           )),
      ),
      'updateDirection': (
          ('_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtCore:QAbstractAnimation.Direction'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractAnimation::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def state(self) -> State:
    """
    Calls Qt's 'State QAbstractAnimation::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#state

    Returns
    -------

    State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
    """
    #  State QAbstractAnimation::state() const
    return QAbstractAnimation.State(self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation5stateEv',
    ))

  def group(self) -> Optional[QAnimationGroup]:
    """
    Calls Qt's 'QAnimationGroup *QAbstractAnimation::group() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#group

    Returns
    -------

    Optional[QAnimationGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationGroup *QAbstractAnimation::group() const
    address = self.uglySide.call('ritual_ZNK18QAbstractAnimation5groupEv')
    from . import QAnimationGroup
    return QAnimationGroup._cuteAt(address)

  def direction(self) -> Direction:
    """
    Calls Qt's 'Direction QAbstractAnimation::direction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#direction

    Returns
    -------

    Direction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Direction(number)' gives.
    """
    #  Direction QAbstractAnimation::direction() const
    return QAbstractAnimation.Direction(self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation9directionEv',
    ))

  def currentTime(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimation::currentTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#currentTime
    """
    #  int QAbstractAnimation::currentTime() const
    return self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation11currentTimeEv',
    )

  def currentLoopTime(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimation::currentLoopTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#currentLoopTime
    """
    #  int QAbstractAnimation::currentLoopTime() const
    return self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation15currentLoopTimeEv',
    )

  def loopCount(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimation::loopCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#loopCount
    """
    #  int QAbstractAnimation::loopCount() const
    return self.uglySide.call('ritual_ZNK18QAbstractAnimation9loopCountEv')

  def currentLoop(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimation::currentLoop() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#currentLoop
    """
    #  int QAbstractAnimation::currentLoop() const
    return self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation11currentLoopEv',
    )

  @abstract
  def duration(self) -> int:
    """
    Qt's 'int QAbstractAnimation::duration() const', an abstract method: a
    class built on QAbstractAnimation writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#duration
    """

  def totalDuration(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimation::totalDuration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#totalDuration
    """
    #  int QAbstractAnimation::totalDuration() const
    return self.uglySide.call(
        'ritual_ZNK18QAbstractAnimation13totalDurationEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Direction)
  def setDirection(self, direction: Direction) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::setDirection(Direction direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#setDirection

    Parameters
    ----------

    direction : Direction
      Passed on as its number.
    """
    #  void QAbstractAnimation::setDirection(Direction direction)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation12setDirectionENS_9DirectionE',
        direction.value,
    )

  @overload(int)
  def setLoopCount(self, loopCount: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::setLoopCount(int loopCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#setLoopCount

    Parameters
    ----------

    loopCount : int
      Passed on as it is.
    """
    #  void QAbstractAnimation::setLoopCount(int loopCount)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation12setLoopCountEi', loopCount,
    )

  @overload(bool)
  def setPaused(self, paused: bool) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::setPaused(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#setPaused

    Parameters
    ----------

    paused : bool
      Passed on as it is.
    """
    #  void QAbstractAnimation::setPaused(bool a0)
    self.uglySide.call('ritual_ZN18QAbstractAnimation9setPausedEb', paused)

  @overload(int)
  def setCurrentTime(self, msecs: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::setCurrentTime(int msecs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#setCurrentTime

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  void QAbstractAnimation::setCurrentTime(int msecs)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation14setCurrentTimeEi', msecs,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractAnimation::QAbstractAnimation(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#QAbstractAnimation

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractAnimation::QAbstractAnimation(QObject *parent)
    self._noteCreation(QAbstractAnimation, lambda: Rituals.call(
        'ritual_ZN18QAbstractAnimationC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QAbstractAnimationPrivate)
  @overload(QAbstractAnimationPrivate, QObject)
  @overload(QAbstractAnimationPrivate, NoneType)
  def __init__(
      self,
      dd: QAbstractAnimationPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractAnimation::QAbstractAnimation(QAbstractAnimationPrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#QAbstractAnimation

    Parameters
    ----------

    dd : QAbstractAnimationPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractAnimation::QAbstractAnimation(QAbstractAnimationPrivate &dd,
    #      QObject *parent)
    self._noteCreation(QAbstractAnimation, lambda: Rituals.call(
        'ritual_ZN18QAbstractAnimationC1ER25QAbstractAnimationPrivateP7QObj'
        'ect',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def finished(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::finished()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#finished
    """
    #  void QAbstractAnimation::finished()
    self.uglySide.call('ritual_ZN18QAbstractAnimation8finishedEv')

  @overload(State, State)
  def stateChanged(self, newState: State, oldState: State) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimation::stateChanged(QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#stateChanged

    Parameters
    ----------

    newState : State
      Passed on as its number.

    oldState : State
      Passed on as its number.
    """
    #  void QAbstractAnimation::stateChanged(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation12stateChangedENS_5StateES0_',
        newState.value, oldState.value,
    )

  @overload(int)
  def currentLoopChanged(self, currentLoop: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::currentLoopChanged(int
    currentLoop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#currentLoopChanged

    Parameters
    ----------

    currentLoop : int
      Passed on as it is.
    """
    #  void QAbstractAnimation::currentLoopChanged(int currentLoop)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation18currentLoopChangedEi', currentLoop,
    )

  @overload(Direction)
  def directionChanged(self, a0: Direction) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimation::directionChanged(QAbstractAnimation::Direction a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#directionChanged

    Parameters
    ----------

    a0 : Direction
      Passed on as its number.
    """
    #  void
    #      QAbstractAnimation::directionChanged(QAbstractAnimation::Direction
    #      a0)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation16directionChangedENS_9DirectionE',
        a0.value,
    )

  @overload()
  @overload(DeletionPolicy)
  def start(
      self,
      policy: DeletionPolicy = DeletionPolicy.KeepWhenStopped,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimation::start(QAbstractAnimation::DeletionPolicy policy)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#start

    Parameters
    ----------

    policy : DeletionPolicy
      Passed on as its number. May be left out, as in Qt: it is then
      DeletionPolicy.KeepWhenStopped.
    """
    #  void QAbstractAnimation::start(QAbstractAnimation::DeletionPolicy
    #      policy)
    self.uglySide.call(
        'ritual_ZN18QAbstractAnimation5startENS_14DeletionPolicyE',
        policy.value,
    )

  def pause(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::pause()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#pause
    """
    #  void QAbstractAnimation::pause()
    self.uglySide.call('ritual_ZN18QAbstractAnimation5pauseEv')

  def resume(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::resume()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#resume
    """
    #  void QAbstractAnimation::resume()
    self.uglySide.call('ritual_ZN18QAbstractAnimation6resumeEv')

  def stop(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimation::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#stop
    """
    #  void QAbstractAnimation::stop()
    self.uglySide.call('ritual_ZN18QAbstractAnimation4stopEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimation::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractAnimation::event(QEvent *event)
    ritual = 'ritual_ZN18QAbstractAnimation5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractAnimation5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(int)
  @abstract
  def updateCurrentTime(self, currentTime: int) -> None:
    """
    Qt's 'void QAbstractAnimation::updateCurrentTime(int currentTime)', an
    abstract method: a class built on QAbstractAnimation writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#updateCurrentTime

    Parameters
    ----------

    currentTime : int
      Passed on as it is.
    """

  @overload(State, State)
  def updateState(self, newState: State, oldState: State) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimation::updateState(QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#updateState

    Parameters
    ----------

    newState : State
      Passed on as its number.

    oldState : State
      Passed on as its number.
    """
    #  void QAbstractAnimation::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    ritual = 'ritual_ZN18QAbstractAnimation11updateStateENS_5StateES0_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QAbstractAnimation11updateStateENS_5StateES0_'
    self.uglySide.call(ritual, newState.value, oldState.value)

  @overload(Direction)
  def updateDirection(self, direction: Direction) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimation.html#updateDirection

    Parameters
    ----------

    direction : Direction
      Passed on as its number.
    """
    #  void QAbstractAnimation::updateDirection(QAbstractAnimation::Direction
    #      direction)
    ritual = 'ritual_ZN18QAbstractAnimation15updateDirectionENS_9DirectionE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QAbstractAnimation15updateDirectionENS_9Direction'
          'E')
    self.uglySide.call(ritual, direction.value)

  def d_func(self) -> Optional[QAbstractAnimationPrivate]:
    """
    Calls Qt's 'QAbstractAnimationPrivate *QAbstractAnimation::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimation.html#d_func

    Returns
    -------

    Optional[QAbstractAnimationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAnimationPrivate *QAbstractAnimation::d_func()
    address = self.uglySide.call('ritual_ZN18QAbstractAnimation6d_funcEv')
    from . import QAbstractAnimationPrivate
    return QAbstractAnimationPrivate._cuteAt(address)

  @staticmethod
  def bindableCurrentLoop(*__, **_) -> Never:
    """
    Qt's 'QBindable<int> QAbstractAnimation::bindableCurrentLoop() const':
    gives a binding of Qt's properties, 'QBindable<int>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QAbstractAnimation.bindableCurrentLoop' has no cute function yet. "
        "Qt's 'QBindable<int> QAbstractAnimation::bindableCurrentLoop() "
        "const': gives a binding of Qt's properties, 'QBindable<int>', "
        "which has no cute class: the property is read and written by its "
        "own getter and setter.")

  @staticmethod
  def bindableCurrentTime(*__, **_) -> Never:
    """
    Qt's 'QBindable<int> QAbstractAnimation::bindableCurrentTime()': gives a
    binding of Qt's properties, 'QBindable<int>', which has no cute class:
    the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QAbstractAnimation.bindableCurrentTime' has no cute function yet. "
        "Qt's 'QBindable<int> QAbstractAnimation::bindableCurrentTime()': "
        "gives a binding of Qt's properties, 'QBindable<int>', which has no "
        "cute class: the property is read and written by its own getter and "
        "setter.")

  @staticmethod
  def bindableDirection(*__, **_) -> Never:
    """
    Qt's 'QBindable<Direction> QAbstractAnimation::bindableDirection()':
    gives a binding of Qt's properties,
    'QBindable<QAbstractAnimation::Direction>', which has no cute class: the
    property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QAbstractAnimation.bindableDirection' has no cute function yet. "
        "Qt's 'QBindable<Direction> "
        "QAbstractAnimation::bindableDirection()': gives a binding of Qt's "
        "properties, 'QBindable<QAbstractAnimation::Direction>', which has "
        "no cute class: the property is read and written by its own getter "
        "and setter.")

  @staticmethod
  def bindableLoopCount(*__, **_) -> Never:
    """
    Qt's 'QBindable<int> QAbstractAnimation::bindableLoopCount()': gives a
    binding of Qt's properties, 'QBindable<int>', which has no cute class:
    the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QAbstractAnimation.bindableLoopCount' has no cute function yet. "
        "Qt's 'QBindable<int> QAbstractAnimation::bindableLoopCount()': "
        "gives a binding of Qt's properties, 'QBindable<int>', which has no "
        "cute class: the property is read and written by its own getter and "
        "setter.")

  @staticmethod
  def bindableState(*__, **_) -> Never:
    """
    Qt's 'QBindable<QAbstractAnimation::State>
    QAbstractAnimation::bindableState() const': gives a binding of Qt's
    properties, 'QBindable<QAbstractAnimation::State>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QAbstractAnimation.bindableState' has no cute function yet. Qt's "
        "'QBindable<QAbstractAnimation::State> "
        "QAbstractAnimation::bindableState() const': gives a binding of "
        "Qt's properties, 'QBindable<QAbstractAnimation::State>', which has "
        "no cute class: the property is read and written by its own getter "
        "and setter.")


#  Qt's 'QList<QAbstractAnimation *>': the list of QAbstractAnimation, which
#  'QList[QAbstractAnimation]' gives. It is made here, so that there is one
#  as soon as there can be a QAbstractAnimation.
QList.createKind(
    QAbstractAnimation, 'address',
    make='ritual_list_make_QAbstractAnimation_ptr',
    add='ritual_list_add_QAbstractAnimation_ptr',
    size='ritual_list_size_QAbstractAnimation_ptr',
    at='ritual_list_at_QAbstractAnimation_ptr',
    drop='ritual_list_drop_QAbstractAnimation_ptr',
)
