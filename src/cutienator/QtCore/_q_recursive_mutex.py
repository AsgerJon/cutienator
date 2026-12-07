"""
QRecursiveMutex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qmutex.h,
#  Qt 6.12.0. Changes made here are lost, save '_createDeadline',
#  'try_lock_for', 'try_lock_until', written by hand on 2026-12-06 and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from datetime import datetime, timedelta
  from typing import Never, Optional

  from . import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']


class QRecursiveMutex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRecursiveMutex: a plain Python object standing in
  front of one C++ QRecursiveMutex.

  What exists
  -----------

  Every function of Qt's QRecursiveMutex that has a ritual and that Python
  can call so far, 4 names in all: 'lock', 'tryLock', 'unlock', 'try_lock'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QRecursiveMutex that Python can read are attributes, 1 in all:
  'count'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRecursiveMutex::~QRecursiveMutex()': the destructor: Python never
    removes a C++ QRecursiveMutex.

  What has no ritual
  ------------------

  6 of the 13 functions Qt declares: 4 forbidden; 2 a template.

  What to expect
  --------------

  - The C++ QRecursiveMutex is created at the first use, not by
    'QRecursiveMutex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRecursiveMutex.
  - Qt's templates taking their type from the argument, 'try_lock_for',
    'try_lock_until', are written by hand: Python's duration is
    'datetime.timedelta' and its point in time is 'datetime.datetime', as
    'try_lock_for(timedelta(seconds=2))'. Anything else is refused in
    Python, with 'TypeException'.
  """

  @staticmethod
  def _createDeadline(remaining: timedelta) -> QDeadlineTimer:
    """Gives the QDeadlineTimer that runs out when 'remaining' has passed
    from now, as Qt's 'QDeadlineTimer(std::chrono::duration<Rep, Period>
    remaining)' makes it: one that never runs out for 'timedelta.max',
    which is C++'s 'duration::max()', else one set by
    'setPreciseRemainingTime' to the duration in whole nanoseconds, so
    nothing of a timedelta is lost. A duration whose nanoseconds do not
    fit in the 64 bits Qt counts them in, about 292 years, is refused
    with 'OverflowError'. Written by hand, for 'try_lock_for' and
    'try_lock_until'."""
    from datetime import timedelta
    from . import QDeadlineTimer
    if remaining == timedelta.max:
      return QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)
    nsecs = (remaining // timedelta(microseconds=1)) * 1000
    if not -2 ** 63 <= nsecs < 2 ** 63:
      infoSpec = """Qt counts the time to wait in nanoseconds of 64 bits,
      about 292 years at most, and %r is beyond that. A wait without end
      is 'timedelta.max'."""
      raise OverflowError(' '.join((infoSpec % (remaining,)).split()))
    deadline = QDeadlineTimer()
    deadline.setPreciseRemainingTime(0, nsecs)
    return deadline

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRecursiveMutex'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRecursiveMutex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  count = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'uint QRecursiveMutex::count'.
    """
    #  reads the data member uint QRecursiveMutex::count
    return self.uglySide.call('ritual_get_15QRecursiveMutex5count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRecursiveMutex::count'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member uint QRecursiveMutex::count
    self.uglySide.call('ritual_set_15QRecursiveMutex5count', value)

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
    Notes what was given, for Qt's 'QRecursiveMutex::QRecursiveMutex()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrecursivemutex.html#QRecursiveMutex
    """
    #  QRecursiveMutex::QRecursiveMutex()
    self._noteCreation(QRecursiveMutex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QRecursiveMutexC1Ev',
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

  def lock(self) -> None:
    """
    Calls Qt's 'void QRecursiveMutex::lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qrecursivemutex.html#lock
    """
    #  void QRecursiveMutex::lock()
    self.uglySide.call('ritual_ZN15QRecursiveMutex4lockEv')

  @overload(int)
  def tryLock(self, timeout: int) -> bool:
    """
    Calls Qt's 'bool QRecursiveMutex::tryLock(int timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qrecursivemutex.html#tryLock

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  bool QRecursiveMutex::tryLock(int timeout)
    return self.uglySide.call(
        'ritual_ZN15QRecursiveMutex7tryLockEi', timeout,
    )

  @overload()
  @overload(QDeadlineTimer)
  def tryLock(self, timer: Optional[QDeadlineTimer] = None) -> bool:
    """
    Calls Qt's 'bool QRecursiveMutex::tryLock(QDeadlineTimer timer)'.

    Qt's own words: https://doc.qt.io/qt-6/qrecursivemutex.html#tryLock

    Parameters
    ----------

    timer : Optional[QDeadlineTimer]
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own. May be left out, as in Qt: a new 'QDeadlineTimer()' is
      then passed on.
    """
    #  bool QRecursiveMutex::tryLock(QDeadlineTimer timer)
    if timer is None:
      from . import QDeadlineTimer
      timer = QDeadlineTimer()
    return self.uglySide.call(
        'ritual_ZN15QRecursiveMutex7tryLockE14QDeadlineTimer',
        self._valueOf(timer),
    )

  def unlock(self) -> None:
    """
    Calls Qt's 'void QRecursiveMutex::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qrecursivemutex.html#unlock
    """
    #  void QRecursiveMutex::unlock()
    self.uglySide.call('ritual_ZN15QRecursiveMutex6unlockEv')

  def try_lock(self) -> bool:
    """
    Calls Qt's 'bool QRecursiveMutex::try_lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qrecursivemutex.html#try_lock
    """
    #  bool QRecursiveMutex::try_lock()
    return self.uglySide.call('ritual_ZN15QRecursiveMutex8try_lockEv')

  def try_lock_for(self, duration: timedelta) -> bool:
    """
    Tries to lock the mutex, waiting no longer than 'duration', as Qt's
    template 'bool QRecursiveMutex::try_lock_for<Rep, Period>(
    std::chrono::duration<Rep, Period> duration)': C++ takes the type of
    the duration from the argument, and Python's duration is
    'datetime.timedelta'. Written by hand, as Qt's: 'tryLock' with the
    QDeadlineTimer of the duration.

    Qt's own words:
    https://doc.qt.io/qt-6/qrecursivemutex.html#try_lock_for

    Parameters
    ----------

    duration : timedelta
      The longest time to wait, counted in whole nanoseconds, so nothing
      of a timedelta is lost. Zero or a negative duration is one try
      without waiting. 'timedelta.max' is a wait without end, as C++'s
      'duration::max()'.

    Returns
    -------

    bool
      True if the mutex was locked, False if the time ran out first.

    Raises
    ------

    TypeException
      'duration' is no timedelta. A whole number of milliseconds is taken
      by 'tryLock'.

    OverflowError
      The duration is beyond what Qt counts: its nanoseconds do not fit
      in 64 bits, about 292 years.
    """
    #  template <class Rep, class Period> bool
    #      QRecursiveMutex::try_lock_for(std::chrono::duration<Rep, Period>
    #      duration)
    from datetime import timedelta
    if not isinstance(duration, timedelta):
      raise TypeException('duration', duration, timedelta)
    return self.tryLock(QRecursiveMutex._createDeadline(duration))

  def try_lock_until(self, timePoint: datetime) -> bool:
    """
    Tries to lock the mutex, waiting no longer than until 'timePoint', as
    Qt's template 'bool QRecursiveMutex::try_lock_until<Clock, Duration>(
    std::chrono::time_point<Clock, Duration> timePoint)': C++ takes the
    type of the point in time from the argument, and Python's point in
    time is 'datetime.datetime'. Written by hand, as Qt's: 'tryLock' with
    the QDeadlineTimer of the time left from now to the point.

    Qt's own words:
    https://doc.qt.io/qt-6/qrecursivemutex.html#try_lock_until

    Parameters
    ----------

    timePoint : datetime
      When to give up. One with a time zone is counted against the time
      now in UTC. A naive one, with no time zone, is counted against
      'datetime.now()', the local time of this machine, as Python counts
      with naive datetimes: a change of the clocks in between is not
      seen. A point in the past is one try without waiting.
      'datetime.max', with or without a time zone, is a wait without end,
      as C++'s 'time_point::max()'.

    Returns
    -------

    bool
      True if the mutex was locked, False if the time ran out first.

    Raises
    ------

    TypeException
      'timePoint' is no datetime.

    OverflowError
      The point is further from now than Qt counts: the nanoseconds in
      between do not fit in 64 bits, about 292 years.
    """
    #  template <class Clock, class Duration> bool
    #      QRecursiveMutex::try_lock_until(std::chrono::time_point<Clock,
    #      Duration> timePoint)
    from datetime import datetime, timedelta, timezone
    if not isinstance(timePoint, datetime):
      raise TypeException('timePoint', timePoint, datetime)
    if timePoint.replace(tzinfo=None) == datetime.max:
      remaining = timedelta.max
    elif timePoint.utcoffset() is None:
      remaining = timePoint - datetime.now()
    else:
      remaining = timePoint - datetime.now(timezone.utc)
    return self.tryLock(QRecursiveMutex._createDeadline(remaining))
