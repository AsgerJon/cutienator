"""
TestWatchedFuture has a program watch something that goes on, by what Qt
builds its watchers on: how far it is, its results, its pauses and its end.
By hand: Charon runs nothing beside itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any

from cutienator.QtCore import QCoreApplication, QEvent, QFutureInterfaceBase
from cutienator.QtCore import QFutureWatcherBase

from tests.kept_test import KeptTest

SIGNALS = (
    'started', 'finished', 'canceled', 'paused', 'suspending', 'suspended',
    'resumed', 'resultReadyAt', 'resultsReadyAt', 'progressRangeChanged',
    'progressValueChanged', 'progressTextChanged')


class Watcher(QFutureWatcherBase):
  """Watches one, and notes what it is told."""

  def __init__(self, work: QFutureInterfaceBase) -> None:
    """Begins."""
    super().__init__()
    self.work, self.told = work, []  # type: Any
    for name in SIGNALS:
      getattr(self, name).connect(
          lambda *args, name=name: self.told.append((name, *args)))
    self.connectOutputInterface()

  def futureInterface(self) -> QFutureInterfaceBase:
    """What is watched."""
    return self.work

  def event(self, event: QEvent) -> bool:
    """Hands all on."""
    return super().event(event)


class TestWatchedFuture(KeptTest):
  """QFutureWatcherBase and QFutureInterfaceBase."""

  @classmethod
  def setUpClass(cls) -> None:
    """What is told comes by events."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def both(self) -> Any:
    """Gives work that has begun, and what watches it."""
    work = QFutureInterfaceBase()
    one = Watcher(work)
    work.reportStarted()
    self.app.processEvents()
    self.assertIn(('started',), one.told)
    del one.told[:]
    return work, one

  def test_progress(self) -> None:
    """How far it is."""
    work, one = self.both()
    self.assertTrue(one.isStarted() and one.isRunning())
    self.assertFalse(one.isFinished() or one.isCanceled())
    work.setProgressRange(0, 10)
    work.setProgressValueAndText(4, 'at four')
    self.until(lambda: ('progressTextChanged', 'at four') in one.told)
    self.assertIn(('progressRangeChanged', 0, 10), one.told)
    self.assertIn(('progressValueChanged', 4), one.told)
    self.assertEqual(
        (one.progressMinimum(), one.progressMaximum(), one.progressValue(),
         one.progressText()), (0, 10, 4, 'at four'))
    work.reportFinished()
    self.until(lambda: ('finished',) in one.told)
    self.assertTrue(one.isFinished())
    self.assertFalse(one.isRunning())
    one.waitForFinished()

  def test_paused(self) -> None:
    """It is held, goes on, and is given up."""
    work, one = self.both()
    one.suspend()
    self.assertTrue(one.isSuspending())
    self.until(lambda: ('suspending',) in one.told)
    work.reportSuspended()
    self.until(lambda: ('suspended',) in one.told)
    self.assertTrue(one.isSuspended())
    one.resume()
    self.until(lambda: ('resumed',) in one.told)
    self.assertFalse(one.isSuspended() or one.isSuspending())
    one.toggleSuspended()
    self.assertTrue(one.isSuspending())
    one.setSuspended(False)
    self.assertFalse(one.isSuspending())
    one.cancel()
    self.assertTrue(one.isCanceled())
    self.until(lambda: ('canceled',) in one.told)
    work.reportFinished()
    self.until(lambda: ('finished',) in one.told)

  def test_old_words(self) -> None:
    """What Qt called it before 6.0, which it still takes."""
    work, one = self.both()
    one.pause()
    self.assertTrue(one.isPaused())
    one.setPaused(False)
    self.assertFalse(one.isPaused())
    one.togglePaused()
    self.assertTrue(one.isPaused())
    self.until(lambda: ('paused',) in one.told)
    one.resume()
    one.setPendingResultsLimit(3)
    work.reportFinished()
