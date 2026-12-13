"""
QSemaphore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsemaphore.h, Qt 6.12.0. Changes made here are lost, save
#  '_createDeadline', 'try_acquire_for', 'try_acquire_until', written by hand
#  on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from datetime import datetime, timedelta
  from typing import Never

  from . import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']


class QSemaphore(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSemaphore: a plain Python object standing in front
  of one C++ QSemaphore.

  What exists
  -----------

  Every function of Qt's QSemaphore that has a ritual and that Python can
  call so far, 5 names in all: 'acquire', 'tryAcquire', 'release',
  'available', 'try_acquire'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSemaphore::~QSemaphore()': the destructor: Python never removes a
    C++ QSemaphore.

  What has no ritual
  ------------------

  5 of the 14 functions Qt declares: 3 a template; 2 forbidden.

  What to expect
  --------------

  - The C++ QSemaphore is created at the first use, not by 'QSemaphore(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSemaphore.
  - Qt's templates taking their type from the argument, 'try_acquire_for',
    'try_acquire_until', are written by hand: Python's duration is
    'datetime.timedelta' and its point in time is 'datetime.datetime', as
    'try_acquire_for(timedelta(seconds=2))'. Anything else is refused in
    Python, with 'TypeException'. The third template, 'tryAcquire' taking a
    number and a duration, has no cute form yet: 'tryAcquire' takes a
    QDeadlineTimer or milliseconds there.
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
    with 'OverflowError'. Written by hand, for 'try_acquire_for'."""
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
  __qt_class__ = 'QSemaphore'

  #  Qt's '~QSemaphore()'. C++ cannot copy the class, and nothing of Qt takes
  #  one over, so Python owns the C++ QSemaphore behind a cute one a program
  #  made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN10QSemaphoreD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def available(self) -> int:
    """
    Calls Qt's 'int QSemaphore::available() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#available
    """
    #  int QSemaphore::available() const
    return self.uglySide.call('ritual_ZNK10QSemaphore9availableEv')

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
  @overload(int)
  def __init__(self, n: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QSemaphore::QSemaphore(int n)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#QSemaphore

    Parameters
    ----------

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QSemaphore::QSemaphore(int n)
    self._noteCreation(QSemaphore, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QSemaphoreC1Ei', n,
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

  @overload()
  @overload(int)
  def acquire(self, n: int = 1) -> None:
    """
    Calls Qt's 'void QSemaphore::acquire(int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#acquire

    Parameters
    ----------

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QSemaphore::acquire(int n)
    self.uglySide.call('ritual_ZN10QSemaphore7acquireEi', n)

  @overload()
  @overload(int)
  def tryAcquire(self, n: int = 1) -> bool:
    """
    Calls Qt's 'bool QSemaphore::tryAcquire(int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#tryAcquire

    Parameters
    ----------

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QSemaphore::tryAcquire(int n)
    return self.uglySide.call('ritual_ZN10QSemaphore10tryAcquireEi', n)

  @overload(int, int)
  def tryAcquire(self, n: int, timeout: int) -> bool:
    """
    Calls Qt's 'bool QSemaphore::tryAcquire(int n, int timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#tryAcquire

    Parameters
    ----------

    n : int
      Passed on as it is.

    timeout : int
      Passed on as it is.
    """
    #  bool QSemaphore::tryAcquire(int n, int timeout)
    return self.uglySide.call(
        'ritual_ZN10QSemaphore10tryAcquireEii', n, timeout,
    )

  @overload(int, QDeadlineTimer)
  def tryAcquire(self, n: int, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool QSemaphore::tryAcquire(int n, QDeadlineTimer timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#tryAcquire

    Parameters
    ----------

    n : int
      Passed on as it is.

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QSemaphore::tryAcquire(int n, QDeadlineTimer timeout)
    return self.uglySide.call(
        'ritual_ZN10QSemaphore10tryAcquireEi14QDeadlineTimer',
        n, self._valueOf(timeout),
    )

  @overload()
  @overload(int)
  def release(self, n: int = 1) -> None:
    """
    Calls Qt's 'void QSemaphore::release(int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#release

    Parameters
    ----------

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QSemaphore::release(int n)
    self.uglySide.call('ritual_ZN10QSemaphore7releaseEi', n)

  def try_acquire(self) -> bool:
    """
    Calls Qt's 'bool QSemaphore::try_acquire()'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#try_acquire
    """
    #  bool QSemaphore::try_acquire()
    return self.uglySide.call('ritual_ZN10QSemaphore11try_acquireEv')

  def try_acquire_for(self, timeout: timedelta) -> bool:
    """
    Tries to acquire one resource, waiting no longer than 'timeout', as
    Qt's template 'bool QSemaphore::try_acquire_for<Rep, Period>(const
    std::chrono::duration<Rep, Period> &timeout)': C++ takes the type of
    the duration from the argument, and Python's duration is
    'datetime.timedelta'. Written by hand, as Qt's: 'tryAcquire' of 1
    with the QDeadlineTimer of the duration.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#try_acquire_for

    Parameters
    ----------

    timeout : timedelta
      The longest time to wait, counted in whole nanoseconds, so nothing
      of a timedelta is lost. Zero or a negative duration is one try
      without waiting. 'timedelta.max' is a wait without end, as C++'s
      'duration::max()'.

    Returns
    -------

    bool
      True if the resource was acquired, False if the time ran out first.

    Raises
    ------

    TypeException
      'timeout' is no timedelta. A whole number of milliseconds is taken
      by 'tryAcquire'.

    OverflowError
      The duration is beyond what Qt counts: its nanoseconds do not fit
      in 64 bits, about 292 years.
    """
    #  template <typename Rep, typename Period> bool
    #      QSemaphore::try_acquire_for(const std::chrono::duration<Rep,
    #      Period> &timeout)
    from datetime import timedelta
    from worktoy.waitaminute import TypeException
    if not isinstance(timeout, timedelta):
      raise TypeException('timeout', timeout, timedelta)
    return self.tryAcquire(1, QSemaphore._createDeadline(timeout))

  def try_acquire_until(self, tp: datetime) -> bool:
    """
    Tries to acquire one resource, waiting no longer than until 'tp', as
    Qt's template 'bool QSemaphore::try_acquire_until<Clock, Duration>(
    const std::chrono::time_point<Clock, Duration> &tp)': C++ takes the
    type of the point in time from the argument, and Python's point in
    time is 'datetime.datetime'. Written by hand, as Qt's:
    'try_acquire_for' with the time left from now to the point.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphore.html#try_acquire_until

    Parameters
    ----------

    tp : datetime
      When to give up. One with a time zone is counted against the time
      now in UTC. A naive one, with no time zone, is counted against
      'datetime.now()', the local time of this machine, as Python counts
      with naive datetimes: a change of the clocks in between is not
      seen. A point in the past is one try without waiting.
      'datetime.max', with or without a time zone, is a wait without end:
      it is passed on as 'timedelta.max', since the time left to it is
      more than Qt counts, and C++'s 'time_point::max()' is as good as
      never there too.

    Returns
    -------

    bool
      True if the resource was acquired, False if the time ran out first.

    Raises
    ------

    TypeException
      'tp' is no datetime.

    OverflowError
      The point is further from now than Qt counts: the nanoseconds in
      between do not fit in 64 bits, about 292 years.
    """
    #  template <typename Clock, typename Duration> bool
    #      QSemaphore::try_acquire_until(const std::chrono::time_point<Clock,
    #      Duration> &tp)
    from datetime import datetime, timedelta, timezone
    from worktoy.waitaminute import TypeException
    if not isinstance(tp, datetime):
      raise TypeException('tp', tp, datetime)
    if tp.replace(tzinfo=None) == datetime.max:
      return self.try_acquire_for(timedelta.max)
    if tp.utcoffset() is None:
      return self.try_acquire_for(tp - datetime.now())
    return self.try_acquire_for(tp - datetime.now(timezone.utc))
