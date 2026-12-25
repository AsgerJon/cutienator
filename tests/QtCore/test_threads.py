"""
TestThreads runs functions of Python in threads of Qt. By hand: Charon leaves
what starts threads to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import threading
import time

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QDeadlineTimer, QRunnable
from cutienator.QtCore import QSemaphore, QThread, QThreadPool, Qt

#  Long enough for the slowest machine; none waits that long.
WAIT = 60000


class Job(QRunnable):
  """Notes the thread it runs in, once it may."""

  def __init__(self, notes: list, gate: QSemaphore) -> None:
    """Takes where it notes, and what it waits for."""
    super().__init__()
    self.notes, self.gate = notes, gate

  def run(self) -> None:
    """Waits for the gate, and says that it was here."""
    self.gate.acquire()
    self.notes.append(threading.get_ident())


class Worker(QThread):
  """A thread with a loop of its own."""

  def __init__(self) -> None:
    """It has seen nothing yet."""
    super().__init__()
    self.seen = []

  def run(self) -> None:
    """Notes what a thread knows of itself, and waits to be ended."""
    self.seen.append(QThread.currentThread() is self)
    self.seen.append(QThread.isMainThread())
    self.seen.append(self.isCurrentThread())
    self.seen.append(self.exec())


class TestThreads(BaseTest):
  """QThread and QThreadPool."""

  @classmethod
  def setUpClass(cls) -> None:
    """The first thread is that of the application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_loop_of_a_thread(self) -> None:
    """Started, asked and ended with a number."""
    one = Worker()
    self.assertFalse(one.isRunning())
    self.assertFalse(one.isFinished())
    started = threading.Event()
    #  In the thread itself: this one waits, and takes no call meanwhile.
    one.started.connect(started.set, Qt.ConnectionType.DirectConnection)
    one.start(QThread.Priority.LowPriority)
    self.assertTrue(started.wait(60))
    self.assertTrue(one.isRunning())
    self.assertFalse(one.isCurrentThread())
    self.assertFalse(one.wait(1))
    self.assertFalse(one.wait(QDeadlineTimer(1)))
    while one.loopLevel() < 1:
      QThread.msleep(1)
    one.exit(5)
    self.assertTrue(one.wait(WAIT))
    self.assertEqual(one.seen, [True, False, True, 5])
    self.assertTrue(one.isFinished())
    self.assertFalse(one.isRunning())
    one.start()
    while one.loopLevel() < 1:
      QThread.msleep(1)
    one.quit()
    self.assertTrue(one.wait())
    self.assertEqual(one.seen[-1], 0)

  def test_asked_to_stop(self) -> None:
    """A function that looks whether it is to go on."""
    turns = []

    def work() -> None:
      """Goes on until it is asked not to."""
      while not QThread.currentThread().isInterruptionRequested():
        turns.append(1)
        QThread.yieldCurrentThread()

    one = QThread.create(work)
    one.start()
    while not turns:
      time.sleep(.001)
    one.requestInterruption()
    self.assertTrue(one.wait(WAIT))
    self.assertTrue(one.isFinished())

  def test_what_is_set(self) -> None:
    """Room for its stack, how it is served, and how urgent it is."""
    one = QThread()
    self.assertEqual(one.stackSize(), 0)
    one.setStackSize(1 << 20)
    self.assertEqual(one.stackSize(), 1 << 20)
    kind = QThread.QualityOfService
    self.assertEqual(one.serviceLevel(), kind.Auto)
    one.setServiceLevel(kind.High)
    self.assertEqual(one.serviceLevel(), kind.High)
    self.assertEqual(one.priority(), QThread.Priority.InheritPriority)
    self.assertIsNone(one.eventDispatcher())
    self.assertGreaterEqual(QThread.idealThreadCount(), 1)
    self.assertTrue(QThread.isMainThread())
    self.assertTrue(QThread.currentThread().isCurrentThread())
    self.assertIsNotNone(QThread.currentThreadId())

  def test_slept(self) -> None:
    """At least as long as it is told."""
    for sleep, much, least in ((QThread.msleep, 20, .019),
                               (QThread.usleep, 20000, .019),
                               (QThread.sleep, 0, 0.)):
      start = time.monotonic()
      sleep(much)
      self.assertGreaterEqual(time.monotonic() - start, least)

  def test_pool(self) -> None:
    """Two at a time, and the others wait."""
    pool, notes, gate = QThreadPool(), [], QSemaphore(0)
    self.assertEqual(pool.expiryTimeout(), 30000)
    pool.setMaxThreadCount(2)
    self.assertEqual(pool.maxThreadCount(), 2)
    pool.setExpiryTimeout(5)
    self.assertEqual(pool.expiryTimeout(), 5)
    jobs = [Job(notes, gate) for _ in range(4)]
    for job in jobs:
      job.setAutoDelete(False)
    pool.start(jobs[0])
    self.assertTrue(pool.tryStart(jobs[1]))
    self.assertFalse(pool.tryStart(jobs[2]))
    pool.start(jobs[2])
    pool.start(jobs[3], 5)
    self.assertEqual(pool.activeThreadCount(), 2)
    self.assertTrue(pool.tryTake(jobs[3]))
    self.assertFalse(pool.tryTake(jobs[3]))
    self.assertFalse(pool.waitForDone(1))
    gate.release(3)
    self.assertTrue(pool.waitForDone(WAIT))
    self.assertEqual(len(notes), 3)
    self.assertNotIn(threading.get_ident(), notes)
    self.assertEqual(pool.activeThreadCount(), 0)

  def test_pool_of_functions(self) -> None:
    """A function of Python instead of a QRunnable."""
    pool, notes = QThreadPool(), []
    pool.start(lambda: notes.append(1))
    self.assertTrue(pool.tryStart(lambda: notes.append(2)))
    self.assertTrue(pool.waitForDone(QDeadlineTimer(WAIT)))
    self.assertEqual(sorted(notes), [1, 2])
    pool.setMaxThreadCount(1)
    pool.reserveThread()
    self.assertEqual(pool.activeThreadCount(), 1)
    pool.startOnReservedThread(lambda: notes.append(4))
    self.assertTrue(pool.waitForDone(WAIT))
    self.assertEqual(sorted(notes), [1, 2, 4])
    self.assertEqual(pool.activeThreadCount(), 0)
    pool.reserveThread()
    pool.releaseThread()
    self.assertEqual(pool.activeThreadCount(), 0)

  def test_pool_forgets(self) -> None:
    """What has not begun is let go of."""
    pool, notes, gate = QThreadPool(), [], QSemaphore(0)
    pool.setMaxThreadCount(1)
    #  Python keeps them: Qt calls a function of each.
    jobs = [Job(notes, gate) for _ in range(3)]
    for job in jobs:
      pool.start(job)
    pool.clear()
    gate.release(3)
    self.assertTrue(pool.waitForDone(WAIT))
    self.assertEqual(len(notes), 1)

  def test_what_is_set_on_a_pool(self) -> None:
    """For each thread it will make."""
    pool = QThreadPool()
    pool.setStackSize(1 << 20)
    self.assertEqual(pool.stackSize(), 1 << 20)
    pool.setThreadPriority(QThread.Priority.LowPriority)
    self.assertEqual(pool.threadPriority(), QThread.Priority.LowPriority)
    pool.setServiceLevel(QThread.QualityOfService.Eco)
    self.assertEqual(pool.serviceLevel(), QThread.QualityOfService.Eco)
    inside, said = [], []

    def work() -> None:
      """Asks the pool whether it has this thread."""
      inside.append(pool.contains(QThread.currentThread()))
      said.append(QThread.currentThread().stackSize())

    pool.start(work)
    self.assertTrue(pool.waitForDone(WAIT))
    self.assertEqual(inside, [True])
    self.assertEqual(said, [1 << 20])
    self.assertFalse(pool.contains(QThread.currentThread()))
    self.assertIs(QThreadPool.globalInstance(), QThreadPool.globalInstance())
