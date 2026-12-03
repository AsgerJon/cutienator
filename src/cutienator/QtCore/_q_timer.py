"""
QTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qtimer.h,
#  Qt 6.12.0. Changes made here are lost, save 'callOnTimeout', 'singleShot',
#  written by hand on 2026-12-03 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt, QObject, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QMetaObject, QTimerEvent, QTimerPrivate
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
  far, 26 names in all: 'metaObject', 'tr', 'isActive', 'timerId', 'id',
  'setInterval', 'interval', 'remainingTime', 'setTimerType', 'timerType',
  'setSingleShot', 'isSingleShot', 'singleShot', 'start', 'stop', 'timeout',
  'intervalAsDuration', 'remainingTimeAsDuration', 'timerEvent', 'd_func',
  'from_msecs', 'toDuration', 'startTimer', 'killTimer', 'defaultTypeFor',
  'singleShotImpl'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTimer::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QTimer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QTimer::~QTimer()': the destructor: Python never removes a C++
    QTimer.
  - Qt's 'QBindable<bool> QTimer::bindableActive()': gives a binding of Qt's
    properties, 'QBindable<bool>', which has no cute class: the property is
    read and written by its own getter and setter.
  - Qt's 'QBindable<int> QTimer::bindableInterval()': gives a binding of Qt's
    properties, 'QBindable<int>', which has no cute class: the property is
    read and written by its own getter and setter.
  - Qt's 'QBindable<Qt::TimerType> QTimer::bindableTimerType()': gives a
    binding of Qt's properties, 'QBindable<Qt::TimerType>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<bool> QTimer::bindableSingleShot()': gives a binding of
    Qt's properties, 'QBindable<bool>', which has no cute class: the property
    is read and written by its own getter and setter.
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
  - Qt's 'const QTimerPrivate *QTimer::d_func() const': takes in Python what
    'QTimerPrivate *QTimer::d_func()' takes.
  - Qt's 'std::chrono::nanoseconds
    QTimer::toDuration(std::chrono::nanoseconds ns)': takes in Python what
    'std::chrono::nanoseconds QTimer::toDuration(int msecs)' takes.
  - Qt's 'Qt::TimerType QTimer::defaultTypeFor(std::chrono::nanoseconds
    interval)': takes in Python what 'Qt::TimerType
    QTimer::defaultTypeFor(int msecs)' takes.

  What has no ritual
  ------------------

  9 of the 52 functions Qt declares: 5 a template; 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QTimer is created at the first use, not by 'QTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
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
    return Rituals.call(
        'ritual_ZN6QTimer2trEPKcS1_i',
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
    Rituals.call(
        'ritual_ZN6QTimer10singleShotEiPK7QObjectPKc',
        msec, CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member),
    )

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
    Rituals.call(
        'ritual_ZN6QTimer10singleShotEiN2Qt9TimerTypeEPK7QObjectPKc',
        msec, timerType.value, CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member),
    )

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
    fires. Given a QObject, the timer is its child: when Qt removes the
    object first, the function is never called, as in Qt. The timer runs
    in the thread of the call, so the QObject is to live there too.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#singleShot-2

    Parameters
    ----------

    msec : int
      The time to wait, in milliseconds.

    timerType : Qt.TimerType
      How exact the time is; when left out, 'defaultTypeFor(msec)', as Qt
      chooses.

    context : QObject
      The object the call goes with.

    functor : Callable
      The function, called with no arguments.
    """
    function = args[-1]
    timerType = args[0] if isinstance(args[0], Qt.TimerType) else None
    context = args[-2] if len(args) > 1 and isinstance(
        args[-2], QObject) else None
    if timerType is None:
      timerType = QTimer.defaultTypeFor(msec)
    timer = QTimer(context)
    timer.setSingleShot(True)
    timer.setTimerType(timerType)
    #  The timers waiting to fire, kept alive here by number.
    shots = vars(QTimer).get('__single_shots__', None)
    if shots is None:
      shots = {}
      type.__setattr__(QTimer, '__single_shots__', shots)
    key = id(timer)

    def fire() -> None:
      shots.pop(key, None)
      timer.deleteLater()
      function()

    timer.timeout.connect(fire)
    timer.destroyed.connect(lambda: shots.pop(key, None))
    shots[key] = timer
    timer.start(msec)

  @staticmethod
  @overload(int)
  def from_msecs(ms: int) -> int:
    """
    Calls Qt's 'std::chrono::nanoseconds
    QTimer::from_msecs(std::chrono::milliseconds a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#from_msecs

    Parameters
    ----------

    ms : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::nanoseconds' says.
    """
    #  std::chrono::nanoseconds QTimer::from_msecs(std::chrono::milliseconds
    #      a0)
    return Rituals.call(
        'ritual_ZN6QTimer10from_msecsENSt6chrono8durationIlSt5ratioILl1ELl1'
        '000EEEE',
        ms,
    )

  @staticmethod
  @overload(int)
  def toDuration(msecs: int) -> int:
    """
    Calls Qt's 'std::chrono::nanoseconds QTimer::toDuration(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#toDuration

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::nanoseconds' says.
    """
    #  std::chrono::nanoseconds QTimer::toDuration(int msecs)
    return Rituals.call('ritual_ZN6QTimer10toDurationEi', msecs)

  @staticmethod
  @overload(int)
  def defaultTypeFor(msecs: int) -> Qt.TimerType:
    """
    Calls Qt's 'Qt::TimerType QTimer::defaultTypeFor(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#defaultTypeFor

    Parameters
    ----------

    msecs : int
      Passed on as it is.

    Returns
    -------

    Qt.TimerType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerType(number)'
      gives.
    """
    #  Qt::TimerType QTimer::defaultTypeFor(int msecs)
    return Qt.TimerType(Rituals.call(
        'ritual_ZN6QTimer14defaultTypeForEi', msecs,
    ))

  @staticmethod
  @overload(int, Qt.TimerType, QObject, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(int, Qt.TimerType, QObject, NoneType)
  @overload(int, Qt.TimerType, NoneType, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(int, Qt.TimerType, NoneType, NoneType)
  def singleShotImpl(
      interval: int,
      timerType: Qt.TimerType,
      receiver: Optional[QObject],
      slotObj: Optional[QtPrivate.QSlotObjectBase],
  ) -> None:
    """
    Calls Qt's 'void QTimer::singleShotImpl(std::chrono::nanoseconds
    interval, Qt::TimerType timerType, const QObject *receiver,
    QtPrivate::QSlotObjectBase *slotObj)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#singleShotImpl

    Parameters
    ----------

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::nanoseconds' says. Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTimer::singleShotImpl(std::chrono::nanoseconds interval,
    #      Qt::TimerType timerType, const QObject *receiver,
    #      QtPrivate::QSlotObjectBase *slotObj)
    Rituals.call(
        'ritual_ZN6QTimer14singleShotImplENSt6chrono8durationIlSt5ratioILl1'
        'ELl1000000000EEEEN2Qt9TimerTypeEPK7QObjectPN9QtPrivate15QSlotObjec'
        'tBaseE',
        interval, timerType.value, CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
    )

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
    Notes what was given, for Qt's 'QTimer::QTimer(QObject *parent)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#QTimer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTimer::QTimer(QObject *parent)
    self._noteCreation(QTimer, lambda: Rituals.call(
        'ritual_ZN6QTimerC1EP7QObject', self._addressOf(parent, 'QObject'),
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
    Calls Qt's 'void QTimer::timeout(QPrivateSignal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#timeout
    """
    #  void QTimer::timeout(QPrivateSignal a0)
    self.uglySide.call('ritual_ZN6QTimer7timeoutENS_14QPrivateSignalE')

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
    ritual = 'ritual_ZN6QTimer10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QTimer10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  def d_func(self) -> Optional[QTimerPrivate]:
    """
    Calls Qt's 'QTimerPrivate *QTimer::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#d_func

    Returns
    -------

    Optional[QTimerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTimerPrivate *QTimer::d_func()
    address = self.uglySide.call('ritual_ZN6QTimer6d_funcEv')
    from . import QTimerPrivate
    return QTimerPrivate._cuteAt(address)

  @overload(int)
  def startTimer(self, a0: int) -> int:
    """
    Calls Qt's 'int QTimer::startTimer(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#startTimer

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  int QTimer::startTimer(int a0)
    return self.uglySide.call('ritual_ZN6QTimer10startTimerEi', a0)

  @overload(int)
  def killTimer(self, id: int) -> None:
    """
    Calls Qt's 'void QTimer::killTimer(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimer.html#killTimer

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QTimer::killTimer(int a0)
    self.uglySide.call('ritual_ZN6QTimer9killTimerEi', id)

  @staticmethod
  def bindableActive(*__, **_) -> Never:
    """
    Qt's 'QBindable<bool> QTimer::bindableActive()': gives a binding of Qt's
    properties, 'QBindable<bool>', which has no cute class: the property is
    read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QTimer.bindableActive' has no cute function yet. Qt's "
        "'QBindable<bool> QTimer::bindableActive()': gives a binding of "
        "Qt's properties, 'QBindable<bool>', which has no cute class: the "
        "property is read and written by its own getter and setter.")

  @staticmethod
  def bindableInterval(*__, **_) -> Never:
    """
    Qt's 'QBindable<int> QTimer::bindableInterval()': gives a binding of Qt's
    properties, 'QBindable<int>', which has no cute class: the property is
    read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QTimer.bindableInterval' has no cute function yet. Qt's "
        "'QBindable<int> QTimer::bindableInterval()': gives a binding of "
        "Qt's properties, 'QBindable<int>', which has no cute class: the "
        "property is read and written by its own getter and setter.")

  @staticmethod
  def bindableSingleShot(*__, **_) -> Never:
    """
    Qt's 'QBindable<bool> QTimer::bindableSingleShot()': gives a binding of
    Qt's properties, 'QBindable<bool>', which has no cute class: the property
    is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QTimer.bindableSingleShot' has no cute function yet. Qt's "
        "'QBindable<bool> QTimer::bindableSingleShot()': gives a binding of "
        "Qt's properties, 'QBindable<bool>', which has no cute class: the "
        "property is read and written by its own getter and setter.")

  @staticmethod
  def bindableTimerType(*__, **_) -> Never:
    """
    Qt's 'QBindable<Qt::TimerType> QTimer::bindableTimerType()': gives a
    binding of Qt's properties, 'QBindable<Qt::TimerType>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QTimer.bindableTimerType' has no cute function yet. Qt's "
        "'QBindable<Qt::TimerType> QTimer::bindableTimerType()': gives a "
        "binding of Qt's properties, 'QBindable<Qt::TimerType>', which has "
        "no cute class: the property is read and written by its own getter "
        "and setter.")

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
