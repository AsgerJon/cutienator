"""
TestFuturesReported tells by hand what a watcher of a future tells, and has
the one who works and the one who waits for it in two threads. By hand:
Charon runs nothing beside itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import threading
import time
from typing import Any, List

from cutienator.QtCore import QCoreApplication, QFutureInterfaceBase
from cutienator.QtCore import QFutureWatcherBase, QMetaMethod, QRunnable
from cutienator.QtCore import QThreadPool

from tests.kept_test import KeptTest


class Watcher(QFutureWatcherBase):
  """Watches nothing yet, and notes who listens to it."""

  def __init__(self) -> None:
    """Work of its own, which has not begun."""
    super().__init__()
    self.work = QFutureInterfaceBase()
    self.notes = []  # type: List[Any]

  def futureInterface(self) -> QFutureInterfaceBase:
    """What is watched."""
    return self.work

  def connectNotify(self, signal: QMetaMethod) -> None:
    """Somebody listens."""
    self.notes.append(('on', bytes(signal.name())))
    super().connectNotify(signal)

  def disconnectNotify(self, signal: QMetaMethod) -> None:
    """Nobody does any more."""
    self.notes.append(('off', bytes(signal.name())))
    super().disconnectNotify(signal)


class Work(QRunnable):
  """Reports that it is done."""

  def __init__(self, work: QFutureInterfaceBase) -> None:
    """The program keeps it."""
    super().__init__()
    self.setAutoDelete(False)
    self.work, self.where = work, 0

  def run(self) -> None:
    """In whose thread."""
    self.where = threading.get_ident()
    self.work.reportFinished()


class Hold(QRunnable):
  """Keeps a thread of a pool busy."""

  def __init__(self) -> None:
    """Until it is told."""
    super().__init__()
    self.setAutoDelete(False)
    self.isIn, self.mayGo = threading.Event(), threading.Event()

  def run(self) -> None:
    """Waits."""
    self.isIn.set()
    self.mayGo.wait(20)


class TestFuturesReported(KeptTest):
  """QFutureWatcherBase and QFutureInterfaceBase."""

  @classmethod
  def setUpClass(cls) -> None:
    """What is told comes by events."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_told_by_hand(self) -> None:
    """Each signal, as a class built on it tells it."""
    one = Watcher()
    for name, given in (
        ('started', ()), ('finished', ()), ('canceled', ()), ('paused', ()),
        ('suspending', ()), ('suspended', ()), ('resumed', ()),
        ('resultReadyAt', (3,)), ('resultsReadyAt', (1, 4)),
        ('progressRangeChanged', (2, 9)), ('progressValueChanged', (5,)),
        ('progressTextChanged', ('half',))):
      with self.subTest(name=name):
        told = []  # type: List[Any]

        def hear(*args: Any) -> None:
          """Notes it."""
          told.append(args)

        signal = getattr(one, name)
        signal.connect(hear)
        self.assertEqual(one.notes.pop(), ('on', name.encode()))
        signal.emit(*given)
        self.assertEqual(told, [given])
        signal.disconnect(hear)
        self.assertEqual(one.notes, [('off', name.encode())])
        del one.notes[:]
        signal.emit(*given)
        self.assertEqual(told, [given])

  def test_waited_for(self) -> None:
    """Whoever waits runs the work itself while no thread of the pool has
    come to it."""
    pool, hold = QThreadPool(), Hold()
    pool.setMaxThreadCount(1)
    pool.start(hold)
    self.assertTrue(hold.isIn.wait(20))
    for wait in (lambda one: one.waitForFinished(),
                 lambda one: one.waitForResult(0)):
      one = QFutureInterfaceBase()
      work = Work(one)
      one.setThreadPool(pool)
      one.setRunnable(work)
      self.assertIs(one.threadPool(), pool)
      one.reportStarted()
      pool.start(work)
      self.assertFalse(one.isFinished())
      wait(one)
      self.assertTrue(one.isFinished())
      self.assertEqual(work.where, threading.get_ident())
    hold.mayGo.set()
    self.assertTrue(pool.waitForDone(20000))

  def test_finished_elsewhere(self) -> None:
    """Whoever waits is woken by the thread that works."""
    for name in ('waitForFinished', 'waitForNextResult'):
      with self.subTest(name=name):
        one, notes = QFutureInterfaceBase(), []  # type: Any
        one.reportStarted()

        def finish() -> None:
          """A little later."""
          time.sleep(0.05)
          notes.append('done')
          one.reportFinished()

        other = threading.Thread(target=finish)
        other.start()
        given = getattr(one, name)()
        self.assertEqual(notes, ['done'])
        #  There was no result, and there comes none.
        self.assertEqual(
            given, False if name == 'waitForNextResult' else None)
        other.join(20)

  def test_lock_of_it(self) -> None:
    """What it reports is behind one lock, which a program may take."""
    one = QFutureInterfaceBase()
    lock = one.mutex()
    self.assertTrue(lock.tryLock())
    taken = []  # type: List[bool]
    other = threading.Thread(target=lambda: taken.append(lock.tryLock()))
    other.start()
    other.join(20)
    self.assertEqual(taken, [False])
    lock.unlock()
    one.reportStarted()
    self.assertTrue(one.isStarted())
