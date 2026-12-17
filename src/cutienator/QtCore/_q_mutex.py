"""
QMutex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qmutex.h,
#  Qt 6.12.0. Changes made here are lost, save '_createDeadline',
#  'try_lock_for', 'try_lock_until', written by hand on 2026-12-06, and
#  'tryLock', written by hand on 2026-12-17, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QBasicMutex

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from datetime import datetime, timedelta
  from typing import Never

  from . import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']


class QMutex(QBasicMutex):
  """
  The cute side of Qt's QMutex: a plain Python object standing in front of
  one C++ QMutex.

  It is built on the cute 'QBasicMutex', as Qt's QMutex is built on Qt's
  QBasicMutex, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMutex that has a ritual and that Python can call so
  far, 2 names in all: 'try_lock', 'tryLock'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMutex::~QMutex()': the destructor: Python never removes a C++
    QMutex.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QMutex is created at the first use, not by 'QMutex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMutex.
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
  __qt_class__ = 'QMutex'

  #  Qt's '~QMutex()'. C++ cannot copy the class, and nothing of Qt takes one
  #  over, so Python owns the C++ QMutex behind a cute one a program made,
  #  and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN6QMutexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QMutex::QMutex()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qmutex.html#QMutex
    """
    #  QMutex::QMutex()
    self._noteCreation(QMutex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QMutexC1Ev',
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

  def try_lock(self) -> bool:
    """
    Calls Qt's 'bool QMutex::try_lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qmutex.html#try_lock
    """
    #  bool QMutex::try_lock()
    return self.uglySide.call('ritual_ZN6QMutex8try_lockEv')

  @overload(int)
  def tryLock(self, timeout: int) -> bool:
    """
    Calls Qt's 'bool QMutex::tryLock(int timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutex.html#tryLock

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  bool QMutex::tryLock(int timeout)
    return self.uglySide.call('ritual_ZN6QMutex7tryLockEi', timeout)

  @overload(QDeadlineTimer)
  def tryLock(self, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool QMutex::tryLock(QDeadlineTimer timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutex.html#tryLock

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QMutex::tryLock(QDeadlineTimer timeout)
    return self.uglySide.call(
        'ritual_ZN6QMutex7tryLockE14QDeadlineTimer', self._valueOf(timeout),
    )

  @overload()
  def tryLock(self) -> bool:
    """
    Calls Qt's 'bool QBasicMutex::tryLock()', which QMutex takes on by 'using
    QBasicMutex::tryLock': locks the mutex where nobody has it, and does not
    wait.
    """
    #  bool QBasicMutex::tryLock()
    return super().tryLock()

  def try_lock_for(self, duration: timedelta) -> bool:
    """
    Tries to lock the mutex, waiting no longer than 'duration', as Qt's
    template 'bool QMutex::try_lock_for<Rep, Period>(
    std::chrono::duration<Rep, Period> duration)': C++ takes the type of
    the duration from the argument, and Python's duration is
    'datetime.timedelta'. Written by hand, as Qt's: 'tryLock' with the
    QDeadlineTimer of the duration.

    Qt's own words: https://doc.qt.io/qt-6/qmutex.html#try_lock_for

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
    #  template <class Rep, class Period> bool QMutex::try_lock_for(
    #      std::chrono::duration<Rep, Period> duration)
    from datetime import timedelta
    from worktoy.waitaminute import TypeException
    if not isinstance(duration, timedelta):
      raise TypeException('duration', duration, timedelta)
    return self.tryLock(QMutex._createDeadline(duration))

  def try_lock_until(self, timePoint: datetime) -> bool:
    """
    Tries to lock the mutex, waiting no longer than until 'timePoint', as
    Qt's template 'bool QMutex::try_lock_until<Clock, Duration>(
    std::chrono::time_point<Clock, Duration> timePoint)': C++ takes the
    type of the point in time from the argument, and Python's point in
    time is 'datetime.datetime'. Written by hand, as Qt's: 'tryLock' with
    the QDeadlineTimer of the time left from now to the point.

    Qt's own words: https://doc.qt.io/qt-6/qmutex.html#try_lock_until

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
    #  template <class Clock, class Duration> bool QMutex::try_lock_until(
    #      std::chrono::time_point<Clock, Duration> timePoint)
    from datetime import datetime, timedelta, timezone
    from worktoy.waitaminute import TypeException
    if not isinstance(timePoint, datetime):
      raise TypeException('timePoint', timePoint, datetime)
    if timePoint.replace(tzinfo=None) == datetime.max:
      remaining = timedelta.max
    elif timePoint.utcoffset() is None:
      remaining = timePoint - datetime.now()
    else:
      remaining = timePoint - datetime.now(timezone.utc)
    return self.tryLock(QMutex._createDeadline(remaining))
