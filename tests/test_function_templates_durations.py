"""
TestFunctionTemplatesDurations tests the templates of Qt that take a
duration or a point in time from the argument, written by hand on
2026-12-06: Python's duration is 'datetime.timedelta' and its point in
time is 'datetime.datetime', as C++'s 'mutex.try_lock_for(2s)' is
'mutex.try_lock_for(timedelta(seconds=2))'. They run against the real
target files, on rituals those have already: another thread holds the
lock, the call gives False after about the time asked, and True once the
lock is released.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import threading
import time
from datetime import date, datetime, timedelta, timezone
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Tuple

#  The time a call is asked to wait where it has to give up.
_ASKED = timedelta(milliseconds=150)
#  The seconds such a call takes at least. Qt never gives up early; the
#  rest is room for clocks that tick coarsely.
_AT_LEAST = 0.1
#  The seconds a call that does not wait, or one waiting for a lock that
#  is released meanwhile, takes at most on a machine busy with other work.
_AT_MOST = 10.0
#  What the templates refuse: no duration and no point in time. A plain
#  number is none, whether seconds or milliseconds were meant, nor a bool.
_NEITHER = (5, 0.5, True, None, '5', date(2026, 12, 6))


def _timed(call: Callable) -> Tuple[Any, float]:
  """Gives what 'call' gives, and the seconds it took."""
  start = time.perf_counter()
  got = call()
  return got, time.perf_counter() - start


def _holdElsewhere(mutex: Any) -> Tuple[threading.Event, threading.Thread]:
  """Locks 'mutex' in another thread, and gives the event that has that
  thread unlock it, with the thread. Left alone it unlocks after a
  minute, so a call wrongly waiting without end still ends."""
  held, free = threading.Event(), threading.Event()

  def hold() -> None:
    mutex.lock()
    held.set()
    free.wait(60)
    mutex.unlock()

  thread = threading.Thread(target=hold, daemon=True)
  thread.start()
  held.wait()
  return free, thread


class TestFunctionTemplatesDurations(BaseTest):
  """The duration and the point in time, taken from the argument."""

  def _checkGivesUp(self, attempt: Callable) -> None:
    """'attempt' gives False, after about the time asked."""
    got, took = _timed(attempt)
    self.assertIs(got, False)
    self.assertGreaterEqual(took, _AT_LEAST)
    self.assertLess(took, _AT_MOST)

  def _checkOneTry(self, attempt: Callable) -> None:
    """'attempt' gives False without waiting, where waiting would take an
    hour or have no end."""
    got, took = _timed(attempt)
    self.assertIs(got, False)
    self.assertLess(took, _AT_MOST)

  def _checkWaitsForRelease(self, attempt: Callable, free: Any) -> None:
    """'attempt' gives True once 'free' is called, a tenth of a second
    into its waiting."""
    timer = threading.Timer(0.1, free)
    timer.start()
    got, took = _timed(attempt)
    timer.join()
    self.assertIs(got, True)
    self.assertLess(took, _AT_MOST)

  def _checkMutex(self, mutex: Any) -> None:
    """What QMutex and QRecursiveMutex share: 'try_lock_for' and
    'try_lock_until' while another thread holds the lock, and once it is
    released."""
    hour = timedelta(hours=1)
    far = timezone(timedelta(hours=5, minutes=30))
    free, thread = _holdElsewhere(mutex)
    #  A duration: given up after it, at once for none or less.
    self._checkGivesUp(lambda: mutex.try_lock_for(_ASKED))
    self._checkOneTry(lambda: mutex.try_lock_for(timedelta(0)))
    self._checkOneTry(lambda: mutex.try_lock_for(-hour))
    #  A point in time: naive, in UTC, in another time zone, in the past.
    self._checkGivesUp(
        lambda: mutex.try_lock_until(datetime.now() + _ASKED))
    self._checkGivesUp(
        lambda: mutex.try_lock_until(datetime.now(timezone.utc) + _ASKED))
    self._checkGivesUp(
        lambda: mutex.try_lock_until(datetime.now(far) + _ASKED))
    self._checkOneTry(lambda: mutex.try_lock_until(datetime.now() - hour))
    self._checkOneTry(
        lambda: mutex.try_lock_until(datetime.now(far) - hour))
    #  Released while the call waits: True, long before the time is up.
    self._checkWaitsForRelease(lambda: mutex.try_lock_for(hour), free.set)
    thread.join()
    mutex.unlock()
    free, thread = _holdElsewhere(mutex)
    self._checkWaitsForRelease(
        lambda: mutex.try_lock_until(datetime.now() + hour), free.set)
    thread.join()
    mutex.unlock()
    #  No end to the waiting: the last of each type.
    never = datetime.max.replace(tzinfo=timezone.utc)
    for attempt in (
        lambda: mutex.try_lock_for(timedelta.max),
        lambda: mutex.try_lock_until(datetime.max),
        lambda: mutex.try_lock_until(never),
    ):
      free, thread = _holdElsewhere(mutex)
      self._checkWaitsForRelease(attempt, free.set)
      thread.join()
      mutex.unlock()

  def _checkRefusals(
      self,
      forDuration: Callable,
      untilPoint: Callable,
  ) -> None:
    """Anything but a timedelta, or a datetime, is refused before C++,
    and so is a time Qt cannot count."""
    for wrong in (*_NEITHER, datetime.now()):
      with self.assertRaises(TypeError):
        forDuration(wrong)
    for wrong in (*_NEITHER, timedelta(seconds=1)):
      with self.assertRaises(TypeError):
        untilPoint(wrong)
    #  2 ** 63 nanoseconds are about 292 years.
    fits = timedelta(microseconds=(2 ** 63 - 1) // 1000)
    for beyond in (fits + timedelta(microseconds=1), timedelta(days=-200000),
                   timedelta.min):
      with self.assertRaises(OverflowError):
        forDuration(beyond)
    for beyond in (datetime(1500, 1, 1), datetime.min,
                   datetime(9000, 1, 1, tzinfo=timezone.utc)):
      with self.assertRaises(OverflowError):
        untilPoint(beyond)

  def test_mutex(self) -> None:
    """QMutex: free, held by another thread, released."""
    from cutienator.QtCore import QMutex
    mutex = QMutex()
    self.assertIs(mutex.try_lock_for(_ASKED), True)
    self.assertIs(mutex.try_lock_for(_ASKED), False)
    mutex.unlock()
    self.assertIs(mutex.try_lock_until(datetime.now() + _ASKED), True)
    mutex.unlock()
    #  A free lock is taken by the one try of no time, or of the past.
    self.assertIs(mutex.try_lock_for(timedelta(0)), True)
    mutex.unlock()
    self.assertIs(mutex.try_lock_until(datetime(2000, 1, 1)), True)
    mutex.unlock()
    self._checkMutex(mutex)

  def test_recursive_mutex(self) -> None:
    """QRecursiveMutex: the thread holding it locks it again."""
    from cutienator.QtCore import QRecursiveMutex
    mutex = QRecursiveMutex()
    self.assertIs(mutex.try_lock_for(_ASKED), True)
    self.assertIs(mutex.try_lock_for(timedelta(0)), True)
    self.assertIs(mutex.try_lock_until(datetime.now() + _ASKED), True)
    self.assertIs(mutex.try_lock_until(datetime.max), True)
    for _ in range(4):
      mutex.unlock()
    self._checkMutex(mutex)

  def test_semaphore(self) -> None:
    """QSemaphore: one resource at a time, released by another thread."""
    from cutienator.QtCore import QSemaphore
    semaphore = QSemaphore(2)
    hour = timedelta(hours=1)
    self.assertIs(semaphore.try_acquire_for(_ASKED), True)
    self.assertEqual(semaphore.available(), 1)
    self.assertIs(semaphore.try_acquire_until(datetime.now() + _ASKED), True)
    self.assertEqual(semaphore.available(), 0)
    self._checkGivesUp(lambda: semaphore.try_acquire_for(_ASKED))
    self._checkOneTry(lambda: semaphore.try_acquire_for(timedelta(0)))
    self._checkOneTry(lambda: semaphore.try_acquire_for(-hour))
    self._checkGivesUp(
        lambda: semaphore.try_acquire_until(datetime.now() + _ASKED))
    self._checkGivesUp(lambda: semaphore.try_acquire_until(
        datetime.now(timezone.utc) + _ASKED))
    self._checkOneTry(
        lambda: semaphore.try_acquire_until(datetime.now() - hour))
    never = datetime.max.replace(tzinfo=timezone.utc)
    for attempt in (
        lambda: semaphore.try_acquire_for(hour),
        lambda: semaphore.try_acquire_until(datetime.now() + hour),
        lambda: semaphore.try_acquire_for(timedelta.max),
        lambda: semaphore.try_acquire_until(datetime.max),
        lambda: semaphore.try_acquire_until(never),
    ):
      self._checkWaitsForRelease(attempt, semaphore.release)
      self.assertEqual(semaphore.available(), 0)

  def test_what_is_refused(self) -> None:
    """No duration, no point in time, or more than Qt counts."""
    from cutienator.QtCore import QMutex, QRecursiveMutex, QSemaphore
    mutex, recursive, semaphore = QMutex(), QRecursiveMutex(), QSemaphore()
    self._checkRefusals(mutex.try_lock_for, mutex.try_lock_until)
    self._checkRefusals(recursive.try_lock_for, recursive.try_lock_until)
    self._checkRefusals(
        semaphore.try_acquire_for, semaphore.try_acquire_until)
    #  Nothing was locked or acquired on the way.
    self.assertIs(mutex.try_lock(), True)
    mutex.unlock()
    self.assertEqual(recursive.count, 0)
    self.assertEqual(semaphore.available(), 0)
    #  The longest time Qt counts is taken: the lock is free.
    fits = timedelta(microseconds=(2 ** 63 - 1) // 1000)
    self.assertIs(recursive.try_lock_for(fits), True)
    recursive.unlock()

  def test_the_deadline(self) -> None:
    """The QDeadlineTimer each class makes of a duration, as Qt's: never,
    run out, or the time from now to the nanosecond."""
    from cutienator.QtCore import QDeadlineTimer, QMutex, QRecursiveMutex
    from cutienator.QtCore import QSemaphore
    #  Half a millisecond over the hour: cut off or rounded to whole
    #  milliseconds, the deadline falls outside the two readings of now.
    odd = timedelta(hours=1, microseconds=500)
    nsecs = 3600 * 10 ** 9 + 500 * 1000
    for cls in (QMutex, QRecursiveMutex, QSemaphore):
      self.assertTrue(cls._createDeadline(timedelta.max).isForever())
      for gone in (timedelta(0), timedelta(microseconds=-1), -odd):
        deadline = cls._createDeadline(gone)
        self.assertFalse(deadline.isForever())
        self.assertTrue(deadline.hasExpired())
      before = QDeadlineTimer.current().deadlineNSecs()
      deadline = cls._createDeadline(odd)
      after = QDeadlineTimer.current().deadlineNSecs()
      self.assertFalse(deadline.isForever())
      self.assertFalse(deadline.hasExpired())
      self.assertGreaterEqual(deadline.deadlineNSecs(), before + nsecs)
      self.assertLessEqual(deadline.deadlineNSecs(), after + nsecs)
