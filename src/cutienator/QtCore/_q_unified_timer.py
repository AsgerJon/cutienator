"""
QUnifiedTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QUnifiedTimer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractAnimationTimer, QAnimationDriver, QMetaObject
  from . import QTimerEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimationTimer = WAIT['QAbstractAnimationTimer']
  QAnimationDriver = WAIT['QAnimationDriver']
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUnifiedTimer(QObject):
  """
  The cute side of Qt's QUnifiedTimer: a plain Python object standing in
  front of one C++ QUnifiedTimer.

  It is built on the cute 'QObject', as Qt's QUnifiedTimer is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QUnifiedTimer that has a ritual and that Python can
  call so far, 27 names in all: 'metaObject', 'tr', 'instance',
  'startAnimationTimer', 'stopAnimationTimer', 'pauseAnimationTimer',
  'resumeAnimationTimer', 'setTimingInterval', 'setConsistentTiming',
  'getSpeedModifier', 'setSpeedModifier', 'installAnimationDriver',
  'uninstallAnimationDriver', 'canUninstallAnimationDriver', 'restart',
  'maybeUpdateAnimationsToCurrentTime', 'updateAnimationTimers',
  'runningAnimationCount', 'registerProfilerCallback',
  'startAnimationDriver', 'stopAnimationDriver', 'elapsed', 'timerEvent',
  'startTimers', 'stopTimer', 'localRestart',
  'closestPausedAnimationTimerTimeToFinish'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QUnifiedTimer that Python can
  read are attributes, 18 in all: 'driver', 'time', 'lastTick',
  'timingInterval', 'currentAnimationIdx', 'insideTick', 'insideRestart',
  'consistentTiming', 'startTimersPending', 'stopTimerPending',
  'allowNegativeDelta', 'speedModifier', 'animationTimers',
  'animationTimersToStart', 'pausedAnimationTimers', 'profilerCallback',
  'driverStartTime', 'temporalDrift'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QUnifiedTimer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QUnifiedTimer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QUnifiedTimer::~QUnifiedTimer()': the destructor: Python never
    removes a C++ QUnifiedTimer.
  - Qt's 'writes the data member void (*)(qint64)
    QUnifiedTimer::profilerCallback': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QUnifiedTimer is created at the first use, not by
    'QUnifiedTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QUnifiedTimer.
  - Qt tells when it has removed the C++ QUnifiedTimer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QUnifiedTimer::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#tr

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
    #  QString QUnifiedTimer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QUnifiedTimer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload()
  def instance() -> Optional[QUnifiedTimer]:
    """
    Calls Qt's 'QUnifiedTimer *QUnifiedTimer::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#instance

    Returns
    -------

    Optional[QUnifiedTimer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QUnifiedTimer *QUnifiedTimer::instance()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QUnifiedTimer8instanceEv',
    )
    return QUnifiedTimer._cuteAt(address)

  @staticmethod
  @overload(bool)
  def instance(create: bool) -> Optional[QUnifiedTimer]:
    """
    Calls Qt's 'QUnifiedTimer *QUnifiedTimer::instance(bool create)'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#instance

    Parameters
    ----------

    create : bool
      Passed on as it is.

    Returns
    -------

    Optional[QUnifiedTimer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QUnifiedTimer *QUnifiedTimer::instance(bool create)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QUnifiedTimer8instanceEb', create,
    )
    return QUnifiedTimer._cuteAt(address)

  @staticmethod
  @overload(QAbstractAnimationTimer)
  @overload(NoneType)
  def startAnimationTimer(timer: Optional[QAbstractAnimationTimer]) -> None:
    """
    Calls Qt's 'void
    QUnifiedTimer::startAnimationTimer(QAbstractAnimationTimer *timer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#startAnimationTimer

    Parameters
    ----------

    timer : Optional[QAbstractAnimationTimer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QUnifiedTimer::startAnimationTimer(QAbstractAnimationTimer
    #      *timer)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QUnifiedTimer19startAnimationTimerEP23QAbstractAnimatio'
        'nTimer',
        CuteMixin._addressOf(timer),
    )

  @staticmethod
  @overload(QAbstractAnimationTimer)
  @overload(NoneType)
  def stopAnimationTimer(timer: Optional[QAbstractAnimationTimer]) -> None:
    """
    Calls Qt's 'void
    QUnifiedTimer::stopAnimationTimer(QAbstractAnimationTimer *timer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#stopAnimationTimer

    Parameters
    ----------

    timer : Optional[QAbstractAnimationTimer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QUnifiedTimer::stopAnimationTimer(QAbstractAnimationTimer *timer)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QUnifiedTimer18stopAnimationTimerEP23QAbstractAnimation'
        'Timer',
        CuteMixin._addressOf(timer),
    )

  @staticmethod
  @overload(QAbstractAnimationTimer, int)
  @overload(NoneType, int)
  def pauseAnimationTimer(
      timer: Optional[QAbstractAnimationTimer],
      duration: int,
  ) -> None:
    """
    Calls Qt's 'void
    QUnifiedTimer::pauseAnimationTimer(QAbstractAnimationTimer *timer, int
    duration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#pauseAnimationTimer

    Parameters
    ----------

    timer : Optional[QAbstractAnimationTimer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    duration : int
      Passed on as it is.
    """
    #  void QUnifiedTimer::pauseAnimationTimer(QAbstractAnimationTimer
    #      *timer, int duration)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QUnifiedTimer19pauseAnimationTimerEP23QAbstractAnimatio'
        'nTimeri',
        CuteMixin._addressOf(timer), duration,
    )

  @staticmethod
  @overload(QAbstractAnimationTimer)
  @overload(NoneType)
  def resumeAnimationTimer(timer: Optional[QAbstractAnimationTimer]) -> None:
    """
    Calls Qt's 'void
    QUnifiedTimer::resumeAnimationTimer(QAbstractAnimationTimer *timer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#resumeAnimationTimer

    Parameters
    ----------

    timer : Optional[QAbstractAnimationTimer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QUnifiedTimer::resumeAnimationTimer(QAbstractAnimationTimer
    #      *timer)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QUnifiedTimer20resumeAnimationTimerEP23QAbstractAnimati'
        'onTimer',
        CuteMixin._addressOf(timer),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUnifiedTimer'

  #  A C++ QUnifiedTimer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QUnifiedTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUnifiedTimer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  driver = Field()
  time = Field()
  lastTick = Field()
  timingInterval = Field()
  currentAnimationIdx = Field()
  insideTick = Field()
  insideRestart = Field()
  consistentTiming = Field()
  startTimersPending = Field()
  stopTimerPending = Field()
  allowNegativeDelta = Field()
  speedModifier = Field()
  animationTimers = Field()
  animationTimersToStart = Field()
  pausedAnimationTimers = Field()
  profilerCallback = Field()
  driverStartTime = Field()
  temporalDrift = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @driver.GET
  def _getDriver(self) -> Optional[QAnimationDriver]:
    """
    Reads Qt's data member 'QAnimationDriver * QUnifiedTimer::driver'.
    """
    #  reads the data member QAnimationDriver * QUnifiedTimer::driver
    address = self.uglySide.call('ritual_get_13QUnifiedTimer6driver')
    from . import QAnimationDriver
    return QAnimationDriver._cuteAt(address)

  @time.GET
  def _getTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QUnifiedTimer::time' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QUnifiedTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer QUnifiedTimer::time
    address = self.uglySide.call('ritual_get_13QUnifiedTimer4time')
    from . import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @lastTick.GET
  def _getLastTick(self) -> int:
    """
    Reads Qt's data member 'qint64 QUnifiedTimer::lastTick'.
    """
    #  reads the data member qint64 QUnifiedTimer::lastTick
    return self.uglySide.call('ritual_get_13QUnifiedTimer8lastTick')

  @timingInterval.GET
  def _getTimingInterval(self) -> int:
    """
    Reads Qt's data member 'int QUnifiedTimer::timingInterval'.
    """
    #  reads the data member int QUnifiedTimer::timingInterval
    return self.uglySide.call('ritual_get_13QUnifiedTimer14timingInterval')

  @currentAnimationIdx.GET
  def _getCurrentAnimationIdx(self) -> int:
    """
    Reads Qt's data member 'int QUnifiedTimer::currentAnimationIdx'.
    """
    #  reads the data member int QUnifiedTimer::currentAnimationIdx
    return self.uglySide.call(
        'ritual_get_13QUnifiedTimer19currentAnimationIdx',
    )

  @insideTick.GET
  def _getInsideTick(self) -> bool:
    """
    Reads Qt's data member 'bool QUnifiedTimer::insideTick'.
    """
    #  reads the data member bool QUnifiedTimer::insideTick
    return self.uglySide.call('ritual_get_13QUnifiedTimer10insideTick')

  @insideRestart.GET
  def _getInsideRestart(self) -> bool:
    """
    Reads Qt's data member 'bool QUnifiedTimer::insideRestart'.
    """
    #  reads the data member bool QUnifiedTimer::insideRestart
    return self.uglySide.call('ritual_get_13QUnifiedTimer13insideRestart')

  @consistentTiming.GET
  def _getConsistentTiming(self) -> bool:
    """
    Reads Qt's data member 'bool QUnifiedTimer::consistentTiming'.
    """
    #  reads the data member bool QUnifiedTimer::consistentTiming
    return self.uglySide.call('ritual_get_13QUnifiedTimer16consistentTiming')

  @startTimersPending.GET
  def _getStartTimersPending(self) -> bool:
    """
    Reads Qt's data member 'bool QUnifiedTimer::startTimersPending'.
    """
    #  reads the data member bool QUnifiedTimer::startTimersPending
    return self.uglySide.call(
        'ritual_get_13QUnifiedTimer18startTimersPending',
    )

  @stopTimerPending.GET
  def _getStopTimerPending(self) -> bool:
    """
    Reads Qt's data member 'bool QUnifiedTimer::stopTimerPending'.
    """
    #  reads the data member bool QUnifiedTimer::stopTimerPending
    return self.uglySide.call('ritual_get_13QUnifiedTimer16stopTimerPending')

  @allowNegativeDelta.GET
  def _getAllowNegativeDelta(self) -> bool:
    """
    Reads Qt's data member 'bool QUnifiedTimer::allowNegativeDelta'.
    """
    #  reads the data member bool QUnifiedTimer::allowNegativeDelta
    return self.uglySide.call(
        'ritual_get_13QUnifiedTimer18allowNegativeDelta',
    )

  @speedModifier.GET
  def _getSpeedModifier(self) -> float:
    """
    Reads Qt's data member 'qreal QUnifiedTimer::speedModifier'.
    """
    #  reads the data member qreal QUnifiedTimer::speedModifier
    return self.uglySide.call('ritual_get_13QUnifiedTimer13speedModifier')

  @animationTimers.GET
  def _getAnimationTimers(self) -> QList[QAbstractAnimationTimer]:
    """
    Reads Qt's data member 'QList<QAbstractAnimationTimer *>
    QUnifiedTimer::animationTimers' in place: what it gives stands for the
    member itself, and a change made through it changes this QUnifiedTimer.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationTimer *>
    #      QUnifiedTimer::animationTimers
    address = self.uglySide.call(
        'ritual_get_13QUnifiedTimer15animationTimers',
    )
    from . import QAbstractAnimationTimer
    return QList[QAbstractAnimationTimer]._cuteInside(address, self)

  @animationTimersToStart.GET
  def _getAnimationTimersToStart(self) -> QList[QAbstractAnimationTimer]:
    """
    Reads Qt's data member 'QList<QAbstractAnimationTimer *>
    QUnifiedTimer::animationTimersToStart' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QUnifiedTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationTimer *>
    #      QUnifiedTimer::animationTimersToStart
    address = self.uglySide.call(
        'ritual_get_13QUnifiedTimer22animationTimersToStart',
    )
    from . import QAbstractAnimationTimer
    return QList[QAbstractAnimationTimer]._cuteInside(address, self)

  @pausedAnimationTimers.GET
  def _getPausedAnimationTimers(self) -> QList[QAbstractAnimationTimer]:
    """
    Reads Qt's data member 'QList<QAbstractAnimationTimer *>
    QUnifiedTimer::pausedAnimationTimers' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QUnifiedTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationTimer *>
    #      QUnifiedTimer::pausedAnimationTimers
    address = self.uglySide.call(
        'ritual_get_13QUnifiedTimer21pausedAnimationTimers',
    )
    from . import QAbstractAnimationTimer
    return QList[QAbstractAnimationTimer]._cuteInside(address, self)

  @profilerCallback.GET
  def _getProfilerCallback(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(qint64)
    QUnifiedTimer::profilerCallback'.
    """
    #  reads the data member void (*)(qint64) QUnifiedTimer::profilerCallback
    return self.uglySide.call('ritual_get_13QUnifiedTimer16profilerCallback')

  @driverStartTime.GET
  def _getDriverStartTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QUnifiedTimer::driverStartTime'.
    """
    #  reads the data member qint64 QUnifiedTimer::driverStartTime
    return self.uglySide.call('ritual_get_13QUnifiedTimer15driverStartTime')

  @temporalDrift.GET
  def _getTemporalDrift(self) -> int:
    """
    Reads Qt's data member 'qint64 QUnifiedTimer::temporalDrift'.
    """
    #  reads the data member qint64 QUnifiedTimer::temporalDrift
    return self.uglySide.call('ritual_get_13QUnifiedTimer13temporalDrift')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QUnifiedTimer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QUnifiedTimer::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QUnifiedTimer10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def getSpeedModifier(self) -> float:
    """
    Calls Qt's 'qreal QUnifiedTimer::getSpeedModifier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#getSpeedModifier
    """
    #  qreal QUnifiedTimer::getSpeedModifier() const
    return self.uglySide.call(
        'ritual_ZNK13QUnifiedTimer16getSpeedModifierEv',
    )

  def runningAnimationCount(self) -> int:
    """
    Calls Qt's 'qsizetype QUnifiedTimer::runningAnimationCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#runningAnimationCount
    """
    #  qsizetype QUnifiedTimer::runningAnimationCount() const
    return self.uglySide.call(
        'ritual_ZNK13QUnifiedTimer21runningAnimationCountEv',
    )

  def elapsed(self) -> int:
    """
    Calls Qt's 'qint64 QUnifiedTimer::elapsed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#elapsed
    """
    #  qint64 QUnifiedTimer::elapsed() const
    return self.uglySide.call('ritual_ZNK13QUnifiedTimer7elapsedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @driver.SET
  def _setDriver(self, value: QAnimationDriver) -> None:
    """
    Writes Qt's data member 'QAnimationDriver * QUnifiedTimer::driver'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAnimationDriver
    if not isinstance(value, (QAnimationDriver, NoneType)):
      raise TypeException('driver', value, QAnimationDriver, NoneType)
    #  writes the data member QAnimationDriver * QUnifiedTimer::driver
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer6driver', self._addressOf(value),
    )

  @time.SET
  def _setTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QUnifiedTimer::time'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('time', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QUnifiedTimer::time
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer4time', self._valueOf(value),
    )

  @lastTick.SET
  def _setLastTick(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QUnifiedTimer::lastTick'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTick', value, int)
    #  writes the data member qint64 QUnifiedTimer::lastTick
    self.uglySide.call('ritual_set_13QUnifiedTimer8lastTick', value)

  @timingInterval.SET
  def _setTimingInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUnifiedTimer::timingInterval'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timingInterval', value, int)
    #  writes the data member int QUnifiedTimer::timingInterval
    self.uglySide.call('ritual_set_13QUnifiedTimer14timingInterval', value)

  @currentAnimationIdx.SET
  def _setCurrentAnimationIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUnifiedTimer::currentAnimationIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentAnimationIdx', value, int)
    #  writes the data member int QUnifiedTimer::currentAnimationIdx
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer19currentAnimationIdx', value,
    )

  @insideTick.SET
  def _setInsideTick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUnifiedTimer::insideTick'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideTick', value, bool)
    #  writes the data member bool QUnifiedTimer::insideTick
    self.uglySide.call('ritual_set_13QUnifiedTimer10insideTick', value)

  @insideRestart.SET
  def _setInsideRestart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUnifiedTimer::insideRestart'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideRestart', value, bool)
    #  writes the data member bool QUnifiedTimer::insideRestart
    self.uglySide.call('ritual_set_13QUnifiedTimer13insideRestart', value)

  @consistentTiming.SET
  def _setConsistentTiming(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUnifiedTimer::consistentTiming'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('consistentTiming', value, bool)
    #  writes the data member bool QUnifiedTimer::consistentTiming
    self.uglySide.call('ritual_set_13QUnifiedTimer16consistentTiming', value)

  @startTimersPending.SET
  def _setStartTimersPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUnifiedTimer::startTimersPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('startTimersPending', value, bool)
    #  writes the data member bool QUnifiedTimer::startTimersPending
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer18startTimersPending', value,
    )

  @stopTimerPending.SET
  def _setStopTimerPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUnifiedTimer::stopTimerPending'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stopTimerPending', value, bool)
    #  writes the data member bool QUnifiedTimer::stopTimerPending
    self.uglySide.call('ritual_set_13QUnifiedTimer16stopTimerPending', value)

  @allowNegativeDelta.SET
  def _setAllowNegativeDelta(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QUnifiedTimer::allowNegativeDelta'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowNegativeDelta', value, bool)
    #  writes the data member bool QUnifiedTimer::allowNegativeDelta
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer18allowNegativeDelta', value,
    )

  @speedModifier.SET
  def _setSpeedModifier(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QUnifiedTimer::speedModifier'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('speedModifier', value, int, float)
    #  writes the data member qreal QUnifiedTimer::speedModifier
    self.uglySide.call('ritual_set_13QUnifiedTimer13speedModifier', value)

  @animationTimers.SET
  def _setAnimationTimers(
      self,
      value: QList[QAbstractAnimationTimer],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimationTimer *>
    QUnifiedTimer::animationTimers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractAnimationTimer
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimationTimer](value)
    if not isinstance(value, QList[QAbstractAnimationTimer]):
      raise TypeException(
          'animationTimers', value, QList[QAbstractAnimationTimer])
    #  writes the data member QList<QAbstractAnimationTimer *>
    #      QUnifiedTimer::animationTimers
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer15animationTimers', self._valueOf(value),
    )

  @animationTimersToStart.SET
  def _setAnimationTimersToStart(
      self,
      value: QList[QAbstractAnimationTimer],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimationTimer *>
    QUnifiedTimer::animationTimersToStart'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractAnimationTimer
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimationTimer](value)
    if not isinstance(value, QList[QAbstractAnimationTimer]):
      raise TypeException(
          'animationTimersToStart', value, QList[QAbstractAnimationTimer])
    #  writes the data member QList<QAbstractAnimationTimer *>
    #      QUnifiedTimer::animationTimersToStart
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer22animationTimersToStart',
        self._valueOf(value),
    )

  @pausedAnimationTimers.SET
  def _setPausedAnimationTimers(
      self,
      value: QList[QAbstractAnimationTimer],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimationTimer *>
    QUnifiedTimer::pausedAnimationTimers'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstractAnimationTimer
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimationTimer](value)
    if not isinstance(value, QList[QAbstractAnimationTimer]):
      raise TypeException(
          'pausedAnimationTimers', value, QList[QAbstractAnimationTimer])
    #  writes the data member QList<QAbstractAnimationTimer *>
    #      QUnifiedTimer::pausedAnimationTimers
    self.uglySide.call(
        'ritual_set_13QUnifiedTimer21pausedAnimationTimers',
        self._valueOf(value),
    )

  @driverStartTime.SET
  def _setDriverStartTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QUnifiedTimer::driverStartTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('driverStartTime', value, int)
    #  writes the data member qint64 QUnifiedTimer::driverStartTime
    self.uglySide.call('ritual_set_13QUnifiedTimer15driverStartTime', value)

  @temporalDrift.SET
  def _setTemporalDrift(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QUnifiedTimer::temporalDrift'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('temporalDrift', value, int)
    #  writes the data member qint64 QUnifiedTimer::temporalDrift
    self.uglySide.call('ritual_set_13QUnifiedTimer13temporalDrift', value)

  @overload(int)
  def setTimingInterval(self, interval: int) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::setTimingInterval(int interval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#setTimingInterval

    Parameters
    ----------

    interval : int
      Passed on as it is.
    """
    #  void QUnifiedTimer::setTimingInterval(int interval)
    self.uglySide.call(
        'ritual_ZN13QUnifiedTimer17setTimingIntervalEi', interval,
    )

  @overload(bool)
  def setConsistentTiming(self, consistent: bool) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::setConsistentTiming(bool consistent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#setConsistentTiming

    Parameters
    ----------

    consistent : bool
      Passed on as it is.
    """
    #  void QUnifiedTimer::setConsistentTiming(bool consistent)
    self.uglySide.call(
        'ritual_ZN13QUnifiedTimer19setConsistentTimingEb', consistent,
    )

  @overload(float)
  def setSpeedModifier(self, speed: float) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::setSpeedModifier(qreal speed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#setSpeedModifier

    Parameters
    ----------

    speed : float
      Passed on as it is.
    """
    #  void QUnifiedTimer::setSpeedModifier(qreal speed)
    self.uglySide.call('ritual_ZN13QUnifiedTimer16setSpeedModifierEd', speed)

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
    Notes what was given, for Qt's 'QUnifiedTimer::QUnifiedTimer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#QUnifiedTimer
    """
    #  QUnifiedTimer::QUnifiedTimer()
    self._noteCreation(QUnifiedTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QUnifiedTimerC1Ev',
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

  @overload(QAnimationDriver)
  @overload(NoneType)
  def installAnimationDriver(
      self,
      driver: Optional[QAnimationDriver],
  ) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::installAnimationDriver(QAnimationDriver
    *driver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#installAnimationDriver

    Parameters
    ----------

    driver : Optional[QAnimationDriver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QUnifiedTimer::installAnimationDriver(QAnimationDriver *driver)
    self.uglySide.call(
        'ritual_ZN13QUnifiedTimer22installAnimationDriverEP16QAnimationDriv'
        'er',
        self._addressOf(driver),
    )

  @overload(QAnimationDriver)
  @overload(NoneType)
  def uninstallAnimationDriver(
      self,
      driver: Optional[QAnimationDriver],
  ) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::uninstallAnimationDriver(QAnimationDriver
    *driver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#uninstallAnimationDriver

    Parameters
    ----------

    driver : Optional[QAnimationDriver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QUnifiedTimer::uninstallAnimationDriver(QAnimationDriver *driver)
    self.uglySide.call(
        'ritual_ZN13QUnifiedTimer24uninstallAnimationDriverEP16QAnimationDr'
        'iver',
        self._addressOf(driver),
    )

  @overload(QAnimationDriver)
  @overload(NoneType)
  def canUninstallAnimationDriver(
      self,
      driver: Optional[QAnimationDriver],
  ) -> bool:
    """
    Calls Qt's 'bool
    QUnifiedTimer::canUninstallAnimationDriver(QAnimationDriver *driver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#canUninstallAnimationDriver

    Parameters
    ----------

    driver : Optional[QAnimationDriver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QUnifiedTimer::canUninstallAnimationDriver(QAnimationDriver
    #      *driver)
    return self.uglySide.call(
        'ritual_ZN13QUnifiedTimer27canUninstallAnimationDriverEP16QAnimatio'
        'nDriver',
        self._addressOf(driver),
    )

  def restart(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::restart()'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#restart
    """
    #  void QUnifiedTimer::restart()
    self.uglySide.call('ritual_ZN13QUnifiedTimer7restartEv')

  def maybeUpdateAnimationsToCurrentTime(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::maybeUpdateAnimationsToCurrentTime()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html
    """
    #  void QUnifiedTimer::maybeUpdateAnimationsToCurrentTime()
    self.uglySide.call(
        'ritual_ZN13QUnifiedTimer34maybeUpdateAnimationsToCurrentTimeEv',
    )

  def updateAnimationTimers(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::updateAnimationTimers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#updateAnimationTimers
    """
    #  void QUnifiedTimer::updateAnimationTimers()
    self.uglySide.call('ritual_ZN13QUnifiedTimer21updateAnimationTimersEv')

  @overload(int)
  @overload(NoneType)
  def registerProfilerCallback(self, cb: Optional[int]) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::registerProfilerCallback(void (*)(qint64)
    cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#registerProfilerCallback

    Parameters
    ----------

    cb : Optional[int]
      The address of a 'void (*)(qint64)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QUnifiedTimer::registerProfilerCallback(void (*)(qint64) cb)
    self.uglySide.call(
        'ritual_ZN13QUnifiedTimer24registerProfilerCallbackEPFvxE', cb,
    )

  def startAnimationDriver(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::startAnimationDriver()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#startAnimationDriver
    """
    #  void QUnifiedTimer::startAnimationDriver()
    self.uglySide.call('ritual_ZN13QUnifiedTimer20startAnimationDriverEv')

  def stopAnimationDriver(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::stopAnimationDriver()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html#stopAnimationDriver
    """
    #  void QUnifiedTimer::stopAnimationDriver()
    self.uglySide.call('ritual_ZN13QUnifiedTimer19stopAnimationDriverEv')

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::timerEvent(QTimerEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QUnifiedTimer::timerEvent(QTimerEvent *a0)
    ritual = 'ritual_ZN13QUnifiedTimer10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QUnifiedTimer10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  def startTimers(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::startTimers()'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#startTimers
    """
    #  void QUnifiedTimer::startTimers()
    self.uglySide.call('ritual_ZN13QUnifiedTimer11startTimersEv')

  def stopTimer(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::stopTimer()'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#stopTimer
    """
    #  void QUnifiedTimer::stopTimer()
    self.uglySide.call('ritual_ZN13QUnifiedTimer9stopTimerEv')

  def localRestart(self) -> None:
    """
    Calls Qt's 'void QUnifiedTimer::localRestart()'.

    Qt's own words: https://doc.qt.io/qt-6/qunifiedtimer.html#localRestart
    """
    #  void QUnifiedTimer::localRestart()
    self.uglySide.call('ritual_ZN13QUnifiedTimer12localRestartEv')

  def closestPausedAnimationTimerTimeToFinish(self) -> int:
    """
    Calls Qt's 'int
    QUnifiedTimer::closestPausedAnimationTimerTimeToFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qunifiedtimer.html
    """
    #  int QUnifiedTimer::closestPausedAnimationTimerTimeToFinish()
    return self.uglySide.call(
        'ritual_ZN13QUnifiedTimer39closestPausedAnimationTimerTimeToFinishE'
        'v',
    )
