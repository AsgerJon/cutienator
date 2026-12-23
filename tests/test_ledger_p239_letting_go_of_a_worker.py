"""
Ledger P239: the program lets go of a worker while the thread it lives in
removes it: 'worker.done.connect(worker.deleteLater)', as Qt's own words on
QThread have it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
from typing import Any
from unittest import TestCase, mock

from cutienator.cute import Signal
from cutienator.occult import Rituals, Ugly
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import QThread, QTimer


class Worker(QObject):
  """Tells of its work, and goes."""

  start = Signal()
  done = Signal()

  def work(self) -> None:
    """Runs in the other thread."""
    self.done.emit()


class TestLettingGoOfAWorker(TestCase):
  """Both threads get to it at once."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_nothing_is_said(self) -> None:
    """Python has nothing to complain about."""
    said, before = [], sys.unraisablehook
    sys.unraisablehook = said.append
    threads = [QThread() for _ in range(4)]
    try:
      for thread in threads:
        thread.start()
      ends = time.monotonic() + 2
      while time.monotonic() < ends:
        for thread in threads:
          worker = Worker()
          worker.moveToThread(thread)
          worker.start.connect(worker.work)
          worker.done.connect(worker.deleteLater)
          worker.start.emit()
          del worker
        self.app.processEvents()
    finally:
      for thread in threads:
        thread.quit()
        thread.wait()
      sys.unraisablehook = before
    self.assertEqual([str(one.exc_value) for one in said], [])

  def test_one_with_a_parent_stays(self) -> None:
    """Nobody lets go of that but its parent, nor of one that is gone."""
    parent, child = QObject(), QObject()
    child.setParent(parent)
    going, watchers = QObject(), []
    for each in (child, going):
      watchers.append(each.uglySide.__watcher_address__)  # type: Any
    self.assertFalse(Rituals.callFrom(
        'QtCore', Ugly.__remove_ritual__, watchers[0]))
    going.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
    self.assertFalse(Rituals.callFrom(
        'QtCore', Ugly.__remove_ritual__, watchers[1]))
    self.assertFalse(child.uglySide.isGone())

  def test_no_lock_while_python_runs(self) -> None:
    """Python's collector may run in the middle of it, and what it takes
    wait for a thread that is removing QObjects."""

    class Remover(QThread):
      """Removes one after the other."""

      def run(self) -> None:
        """Runs in the thread."""
        while not self.isInterruptionRequested():
          QObject().deleteLater()
          QCoreApplication.sendPostedEvents(
              None, QEvent.Type.DeferredDelete.value)

    class Timer(QTimer):
      """Has a function of the program handed to Qt."""

      def timerEvent(self, event: Any) -> None:
        """Asked by Qt."""

    done, waited = Rituals.callFrom.__func__, []

    def callFrom(cls: type, partName: str, name: str, *args: Any) -> Any:
      """Waits for the thread between two rituals of 'letGo'."""
      out = done(cls, partName, name, *args)
      if name == Ugly.__take_back_ritual__ and not waited:
        waited.append(1)
        remover.requestInterruption()
        waited.append(remover.wait(5000))
      return out

    remover, timer = Remover(), Timer()
    remover.start()
    with mock.patch.object(Rituals, 'callFrom', classmethod(callFrom)):
      del timer
    self.assertEqual(waited, [1, True])
