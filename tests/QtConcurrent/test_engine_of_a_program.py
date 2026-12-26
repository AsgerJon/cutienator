"""
TestEngineOfAProgram writes the work of an engine of QtConcurrent, runs it in
this thread and in those of a pool, and tries the two small things it counts
with. By hand: what a round of work does is the program's part.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import threading
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QThreadPool
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtConcurrent' not in Rituals.getInstalledParts():
  raise SkipTest('QtConcurrent is not installed here')

from cutienator import QtConcurrent

RESULT = QtConcurrent.ThreadFunctionResult


class Engine(QtConcurrent.ThreadEngineBase):
  """Works so many rounds, and hands on what Qt has of its own."""

  def __init__(self, pool: Any, rounds: int) -> None:
    """Nothing is done yet."""
    super().__init__(pool)
    self.left, self.notes = rounds, []  # type: Any
    self.threads, self.lock = set(), threading.Lock()
    self.isOver = threading.Event()

  def start(self) -> None:
    """Before the first round."""
    self.notes.append(('start', super().start()))

  def finish(self) -> None:
    """After the last."""
    self.notes.append(('finish', super().finish()))

  def asynchronousFinish(self) -> None:
    """The last thread is out of it, and somebody watches: nobody here."""
    self.notes.append('watched')

  def threadFunction(self) -> Any:
    """One round."""
    with self.lock:
      self.threads.add(threading.get_ident())
      self.left -= 1
      if self.left > 0:
        return RESULT.ThrottleThread
      self.notes.append(('last', super().threadFunction()))
    self.isOver.set()
    return super().threadFunction()

  def shouldStartThread(self) -> bool:
    """One thread is enough; Qt's own wants all there are."""
    self.notes.append(('more', super().shouldStartThread()))
    return False

  def shouldThrottleThread(self) -> bool:
    """Never; nor does Qt's own, where nobody watches."""
    self.notes.append(('less', super().shouldThrottleThread()))
    return False


class TestEngineOfAProgram(KeptTest):
  """ThreadEngineBase, ThreadEngineBarrier and BlockSizeManager."""

  def test_in_this_thread(self) -> None:
    """Begins, works until a round says it is the last, and ends."""
    one = Engine(QThreadPool(), 3)
    one.startSingleThreaded()
    self.assertEqual(one.notes, [
        ('start', None), ('last', RESULT.ThreadFinished), ('finish', None)])
    self.assertEqual(one.left, 0)
    self.assertEqual(one.threads, {threading.get_ident()})

  def test_run_by_hand(self) -> None:
    """What a pool would run, run here. A round that wants a pause gets
    none, as there is no other thread at it."""
    one = Engine(QThreadPool(), 2)
    #  The thread that runs it is counted first, as 'startThread' does.
    one.acquireBarrierSemaphore()
    one.run()
    #  Qt asks both before it starts more threads.
    self.assertEqual(one.notes, [
        ('less', False), ('more', True), ('last', RESULT.ThreadFinished)])
    self.assertEqual(one.left, 0)

  def test_in_a_pool(self) -> None:
    """Runs in a thread of the pool."""
    pool = QThreadPool()
    one = Engine(pool, 4)
    one.startThread()
    self.assertTrue(one.isOver.wait(20))
    self.assertTrue(pool.waitForDone(20000))
    self.assertEqual(one.left, 0)
    self.assertNotIn(threading.get_ident(), one.threads)
    self.assertEqual(len(one.threads), 1)

  def test_nobody_watches(self) -> None:
    """Without a future there is nobody to tell how far it is, and nothing
    to wait for."""
    one = Engine(QThreadPool(), 1)
    self.assertFalse(one.isCanceled())
    self.assertFalse(one.isProgressReportingEnabled())
    one.setProgressRange(0, 9)
    one.setProgressValue(4)
    one.waitForResume()
    one.reportIfSuspensionDone()
    one.acquireBarrierSemaphore()
    self.assertEqual(one.notes, [])

  def test_barrier(self) -> None:
    """Counts the threads that are at it, and waits for the last."""
    one = QtConcurrent.ThreadEngineBarrier()
    self.assertEqual(one.currentCount(), 0)
    #  Nobody is at it: there is nothing to wait for.
    one.wait()
    one.acquire()
    one.acquire()
    self.assertEqual(one.currentCount(), 2)
    self.assertTrue(one.releaseUnlessLast())
    self.assertFalse(one.releaseUnlessLast())
    self.assertEqual(one.currentCount(), 1)
    one.acquire()
    heard = []  # type: List[int]
    other = threading.Thread(target=lambda: (one.wait(), heard.append(1)))
    other.start()
    #  Below 0 as long as somebody waits.
    self.until(lambda: one.currentCount() < 0)
    self.assertEqual((one.currentCount(), heard), (-2, []))
    self.assertEqual(one.release(), 1)
    self.assertEqual(one.release(), 0)
    other.join(20)
    self.assertEqual((one.currentCount(), heard), (0, [1]))

  def test_size_of_a_block(self) -> None:
    """The more of the time goes for the counting, the larger the blocks, up
    to what every thread gets twice."""
    pool = QThreadPool()
    pool.setMaxThreadCount(1)
    one, sizes = QtConcurrent.BlockSizeManager(pool, 64), []
    self.assertEqual(one.blockSize(), 1)
    for _ in range(200):
      one.timeBeforeUser()
      one.timeAfterUser()
      sizes.append(one.blockSize())
    self.assertEqual(sizes, sorted(sizes))
    self.assertEqual(sizes[-1], 32)
    self.assertLessEqual(set(sizes), {1, 2, 4, 8, 16, 32})
