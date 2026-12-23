"""
QTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qtimer.h,
#  Qt 6.12.0. Changes made here are lost, save 'callOnTimeout', 'singleShot',
#  'timeout', written by hand on 2026-12-03 (and 2026-12-08) and kept by
#  hand, and 'bindableActive', 'bindableInterval', 'bindableSingleShot',
#  'bindableTimerType', written by hand on 2026-12-04, and 'callOnTimeout',
#  written by hand on 2026-12-17, and 'singleShot', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import functools
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteJoin, CuteMixin, Signal, WAIT
from ..occult import Rituals
from . import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QBindable, QMetaObject, QTimerEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTimer(QObject):
  """
  The cute side of Qt's QTimer: a plain Python object standing in front of
  one C++ QTimer.

  It is built on the cute 'QObject', as Qt's QTimer is built on Qt's QObject,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTimer that has a ritual and that Python can call so
  far, 23 names in all: 'metaObject', 'tr', 'isActive', 'timerId', 'id',
  'setInterval', 'interval', 'remainingTime', 'setTimerType', 'timerType',
  'setSingleShot', 'isSingleShot', 'singleShot', 'start', 'stop', 'timeout',
  'intervalAsDuration', 'remainingTimeAsDuration', 'timerEvent',
  'bindableActive', 'bindableInterval', 'bindableSingleShot',
  'bindableTimerType'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTimer::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QTimer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QTimer::~QTimer()': the destructor: Python never removes a C++
    QTimer.
  - Qt's 'void QTimer::setInterval(std::chrono::milliseconds value)': takes
    in Python what 'void QTimer::setInterval(int msec)' takes.
  - Qt's 'void QTimer::singleShot(std::chrono::nanoseconds value, const
    QObject *receiver, const char *member)': takes in Python what 'void
    QTimer::singleShot(int msec, const QObject *receiver, const char
    *member)' takes.
  - Qt's 'void QTimer::singleShot(std::chrono::nanoseconds interval,
    Qt::TimerType timerType, const QObject *receiver, const char *member)':
    takes in Python what 'void QTimer::singleShot(int msec, Qt::TimerType
    timerType, const QObject *receiver, const char *member)' takes.
  - Qt's 'void QTimer::start(std::chrono::milliseconds value)': takes in
    Python what 'void QTimer::start(int msec)' takes.

  What has no ritual
  ------------------

  9 of the 52 functions Qt declares: 5 a template; 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QTimer is created at the first use, not by 'QTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QTimer.
  - Qt tells when it has removed the C++ QTimer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QTimer that has no cute function yet, 'bindableActive',
    'bindableInterval', 'bindableSingleShot', 'bindableTimerType',
    'callOnTimeout', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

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
    Calls Qt's 'QString QTimer::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#tr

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
    #  QString QTimer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN6QTimer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QObject, str)
  @overload(int, QObject, NoneType)
  @overload(int, NoneType, str)
  @overload(int, NoneType, NoneType)
  def singleShot(
      msec: int,
      receiver: Optional[QObject],
      member: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QTimer::singleShot(int msec, const QObject *receiver,
    const char *member)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#singleShot

    Parameters
    ----------

    msec : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QTimer::singleShot(int msec, const QObject *receiver, const char
    #      *member)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN6QTimer10singleShotEiPK7QObjectPKc', msec,
        CuteMixin._lentAddressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member))

  @staticmethod
  @overload(int, Qt.TimerType, QObject, str)
  @overload(int, Qt.TimerType, QObject, NoneType)
  @overload(int, Qt.TimerType, NoneType, str)
  @overload(int, Qt.TimerType, NoneType, NoneType)
  def singleShot(
      msec: int,
      timerType: Qt.TimerType,
      receiver: Optional[QObject],
      member: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QTimer::singleShot(int msec, Qt::TimerType timerType,
    const QObject *receiver, const char *member)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#singleShot

    Parameters
    ----------

    msec : int
      Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QTimer::singleShot(int msec, Qt::TimerType timerType, const
    #      QObject *receiver, const char *member)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN6QTimer10singleShotEiN2Qt9TimerTypeEPK7QObjectPKc', msec,
        timerType.value, CuteMixin._lentAddressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member))

  @staticmethod
  @overload(int, Callable)
  @overload(int, Qt.TimerType, Callable)
  @overload(int, QObject, Callable)
  @overload(int, Qt.TimerType, QObject, Callable)
  def singleShot(msec: int, *args: Any) -> None:
    """
    Calls a function once, 'msec' milliseconds from now, as Qt's
    templates 'void QTimer::singleShot(Duration interval, [Qt::TimerType
    timerType,] [const QObject *context,] Functor &&functor)' call a
    functor. Written by hand: a template is no single function the
    generator can call. This is a QTimer of its own, single shot, its
    'timeout' connected to the function, started; it is let go after it
    fires. It runs in the thread of the call.

    Given a QObject, the function is called in the thread that object lives
    in, and never where Qt has removed it first, as in Qt. So is a method of
    a QObject: 'QTimer.singleShot(0, worker.work)' has a worker that was
    moved to another thread work there (by hand on 2026-12-23, the ledger's
    P238).

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#singleShot-2

    Parameters
    ----------

    msec : int
      The time to wait, in milliseconds.

    timerType : Qt.TimerType
      How exact the time is; when left out, as Qt's 'defaultTypeFor(msec)'
      chooses.

    context : QObject
      The object the call goes with, and whose thread it runs in.

    functor : Callable
      The function, called with no arguments.
    """
    function = args[-1]
    timerType = args[0] if isinstance(args[0], Qt.TimerType) else None
    context = args[-2] if len(args) > 1 and isinstance(
        args[-2], QObject) else None
    if timerType is None:
      #  As Qt's inline 'QTimer::defaultTypeFor', which Qt declares
      #  private: a precise timer for a shot, a coarse one from two
      #  seconds on (by hand on 2026-12-08).
      timerType = Qt.TimerType.CoarseTimer if msec >= 2000 else (
          Qt.TimerType.PreciseTimer)
    timer = QTimer()
    timer.setSingleShot(True)
    timer.setTimerType(timerType)
    #  The timers waiting to fire, kept alive here by number.
    shots = vars(QTimer).get('__single_shots__', None)
    if shots is None:
      shots = {}
      type.__setattr__(QTimer, '__single_shots__', shots)
    key = id(timer)

    def end() -> None:
      """The time is up."""
      shots.pop(key, None)
      timer.deleteLater()

    #  Before the function: nothing else is called once that raises.
    timer.timeout.connect(end)
    if context is None and isinstance(
        getattr(function, '__self__', None), QObject):
      context = function.__self__
    #  A connection to a method does not hold its object, which nobody else
    #  may, until the thread that lives in gets to it; one to this does.
    function = functools.partial(function)
    if context is None:
      timer.timeout.connect(function)
    else:
      timer.callOnTimeout(context, function)
    shots[key] = timer
    timer.start(msec)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimer'
  #  The signals Qt declares in QTimer, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('timeout',)

  #  A C++ QTimer Python makes is of a Cute++ class, in which Python can take
  #  functions over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTimer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTimer::metaObject() const
    address = self.uglySide.call('ritual_ZNK6QTimer10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QTimer::isActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#isActive
    """
    #  bool QTimer::isActive() const
    return self.uglySide.call('ritual_ZNK6QTimer8isActiveEv')

  def timerId(self) -> int:
    """
    Calls Qt's 'int QTimer::timerId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#timerId
    """
    #  int QTimer::timerId() const
    return self.uglySide.call('ritual_ZNK6QTimer7timerIdEv')

  def id(self) -> Qt.TimerId:
    """
    Calls Qt's 'Qt::TimerId QTimer::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#id

    Returns
    -------

    Qt.TimerId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerId(number)'
      gives.
    """
    #  Qt::TimerId QTimer::id() const
    return Qt.TimerId(self.uglySide.call('ritual_ZNK6QTimer2idEv'))

  def interval(self) -> int:
    """
    Calls Qt's 'int QTimer::interval() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#interval
    """
    #  int QTimer::interval() const
    return self.uglySide.call('ritual_ZNK6QTimer8intervalEv')

  def remainingTime(self) -> int:
    """
    Calls Qt's 'int QTimer::remainingTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#remainingTime
    """
    #  int QTimer::remainingTime() const
    return self.uglySide.call('ritual_ZNK6QTimer13remainingTimeEv')

  def timerType(self) -> Qt.TimerType:
    """
    Calls Qt's 'Qt::TimerType QTimer::timerType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#timerType

    Returns
    -------

    Qt.TimerType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerType(number)'
      gives.
    """
    #  Qt::TimerType QTimer::timerType() const
    return Qt.TimerType(self.uglySide.call('ritual_ZNK6QTimer9timerTypeEv'))

  def isSingleShot(self) -> bool:
    """
    Calls Qt's 'bool QTimer::isSingleShot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#isSingleShot
    """
    #  bool QTimer::isSingleShot() const
    return self.uglySide.call('ritual_ZNK6QTimer12isSingleShotEv')

  def intervalAsDuration(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds QTimer::intervalAsDuration()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#intervalAsDuration

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QTimer::intervalAsDuration() const
    return self.uglySide.call('ritual_ZNK6QTimer18intervalAsDurationEv')

  def remainingTimeAsDuration(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds QTimer::remainingTimeAsDuration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimer.html#remainingTimeAsDuration

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QTimer::remainingTimeAsDuration() const
    return self.uglySide.call('ritual_ZNK6QTimer23remainingTimeAsDurationEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setInterval(self, msec: int) -> None:
    """
    Calls Qt's 'void QTimer::setInterval(int msec)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#setInterval

    Parameters
    ----------

    msec : int
      Passed on as it is.
    """
    #  void QTimer::setInterval(int msec)
    self.uglySide.call('ritual_ZN6QTimer11setIntervalEi', msec)

  @overload(Qt.TimerType)
  def setTimerType(self, atype: Qt.TimerType) -> None:
    """
    Calls Qt's 'void QTimer::setTimerType(Qt::TimerType atype)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#setTimerType

    Parameters
    ----------

    atype : Qt.TimerType
      Passed on as its number.
    """
    #  void QTimer::setTimerType(Qt::TimerType atype)
    self.uglySide.call(
        'ritual_ZN6QTimer12setTimerTypeEN2Qt9TimerTypeE', atype.value,
    )

  @overload(bool)
  def setSingleShot(self, singleShot: bool) -> None:
    """
    Calls Qt's 'void QTimer::setSingleShot(bool singleShot)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#setSingleShot

    Parameters
    ----------

    singleShot : bool
      Passed on as it is.
    """
    #  void QTimer::setSingleShot(bool singleShot)
    self.uglySide.call('ritual_ZN6QTimer13setSingleShotEb', singleShot)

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
    Calls Qt's 'QTimer::QTimer(QObject *parent)' at once: Qt watches the
    object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#QTimer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTimer::QTimer(QObject *parent)
    self._noteCreation(QTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QTimerC1EP7QObject', self._addressOf(parent),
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

  @overload(int)
  def start(self, msec: int) -> None:
    """
    Calls Qt's 'void QTimer::start(int msec)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#start

    Parameters
    ----------

    msec : int
      Passed on as it is.
    """
    #  void QTimer::start(int msec)
    self.uglySide.call('ritual_ZN6QTimer5startEi', msec)

  @overload()
  def start(self) -> None:
    """
    Calls Qt's 'void QTimer::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#start
    """
    #  void QTimer::start()
    self.uglySide.call('ritual_ZN6QTimer5startEv')

  def stop(self) -> None:
    """
    Calls Qt's 'void QTimer::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#stop
    """
    #  void QTimer::stop()
    self.uglySide.call('ritual_ZN6QTimer4stopEv')

  def timeout(self) -> None:
    """
    Qt's 'void QTimer::timeout(QPrivateSignal a0)': an eldritch signal. C++
    lets the class alone emit it, so no ritual does; emitting it from Python
    goes through Qt's meta-object, see 'Signal.emitThroughMeta'. A program
    connects to it as to any signal.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#timeout
    """
    Signal.emitThroughMeta(self, 'timeout')

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, e: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QTimer::timerEvent(QTimerEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#timerEvent

    Parameters
    ----------

    e : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTimer::timerEvent(QTimerEvent *a0)
    self._needEvent(e)
    ritual = 'ritual_ZN6QTimer10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QTimer10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  def bindableActive(self) -> QBindable:
    """
    Gives the binding of the property 'active', as Qt's 'QBindable<bool>
    QTimer::bindableActive()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'active')

  def bindableInterval(self) -> QBindable:
    """
    Gives the binding of the property 'interval', as Qt's 'QBindable<int>
    QTimer::bindableInterval()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'interval')

  def bindableSingleShot(self) -> QBindable:
    """
    Gives the binding of the property 'singleShot', as Qt's 'QBindable<bool>
    QTimer::bindableSingleShot()' does; see 'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'singleShot')

  def bindableTimerType(self) -> QBindable:
    """
    Gives the binding of the property 'timerType', as Qt's
    'QBindable<Qt::TimerType> QTimer::bindableTimerType()' does; see
    'QBindable'.
    """
    from . import QBindable
    return QBindable(self, 'timerType')

  @overload(QObject, Callable)
  @overload(QObject, Callable, Qt.ConnectionType)
  @overload(QObject, Callable, CuteJoin)
  def callOnTimeout(
      self,
      context: QObject,
      slot: Callable,
      connectionType: Any = Qt.ConnectionType.AutoConnection,
  ) -> Any:
    """
    Connects a function to 'timeout' in the context of an object, as Qt's
    'QMetaObject::Connection QTimer::callOnTimeout(const QObject *context,
    Functor slot, Qt::ConnectionType connectionType)' does. Written by hand,
    as the one of QChronoTimer; see 'CuteMixin._connectIn'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#callOnTimeout-1

    Parameters
    ----------

    context : QObject
      The object the connection goes with: Qt calls the function in its
      thread, and no more once it has removed it.

    slot : Callable
      The function, called at each timeout.

    connectionType : Union[Qt.ConnectionType, CuteJoin]
      How Qt calls the function. May be left out, as in Qt: it is then
      Qt.ConnectionType.AutoConnection.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made.
    """
    return self._connectIn(self.timeout, context, slot, connectionType)

  @overload(object)
  @overload(object, object)
  def callOnTimeout(self, slot: Any, type_: Any = None) -> Any:
    """
    Connects a function to 'timeout', as Qt's template 'QMetaObject::
    Connection QTimer::callOnTimeout(Args &&...args)' connects a functor.
    Written by hand: a template is no single function the generator can
    call; this is 'self.timeout.connect(slot, type_)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#callOnTimeout

    Parameters
    ----------

    slot : Any
      The function, called at each timeout.

    type_ : Any
      A 'Qt.ConnectionType'; 'AutoConnection' when left out.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made.
    """
    return self.timeout.connect(slot, type_)
