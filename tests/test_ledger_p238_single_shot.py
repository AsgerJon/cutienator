"""
Ledger P238: 'QTimer.singleShot(0, worker.work)' and 'QTimer.singleShot(0,
worker, function)' run in the thread the worker lives in, as in Qt, and never
once it is gone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import functools
import gc
import threading
from typing import Any, Callable
from unittest import TestCase, mock

from cutienator.cute import Signal
from cutienator.QtCore import QCoreApplication, QEventLoop, QObject  # NOQA
from cutienator.QtCore import Qt, QThread, QTimer


class Worker(QObject):
  """Notes the thread each of its functions runs in."""

  told = Signal(int)

  def __init__(self) -> None:
    super().__init__()
    self.ranIn = []

  def work(self) -> None:
    """Called by a timer."""
    self.ranIn.append(threading.get_ident())
    self.told.emit(7)


class TestSingleShot(TestCase):
  """Where the function of a single shot runs, and whether it does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.here = threading.get_ident()

  def _wait(self, isDone: Callable, limit: int = 5000) -> None:
    """Runs Qt's loop until something is so, or for a while."""
    loop, looks = QEventLoop(), QTimer()
    looks.timeout.connect(lambda: loop.quit() if isDone() else None)
    looks.start(2)
    ends = QTimer()
    ends.setSingleShot(True)
    ends.timeout.connect(loop.quit)
    ends.start(limit)
    loop.exec()

  def _moved(self, worker: QObject) -> QThread:
    """Moves an object to a thread that runs, and ends with the test."""
    thread = QThread()
    thread.start()
    worker.moveToThread(thread)

    def end() -> None:
      """The thread goes first, and what lives in it after it."""
      thread.quit()
      thread.wait()

    self.addCleanup(end)
    return thread

  def test_a_method_of_a_worker(self) -> None:
    """It runs where the worker lives."""
    worker = Worker()
    self._moved(worker)
    for msec in (0, 1, 5):
      QTimer.singleShot(msec, worker.work)
      QTimer.singleShot(msec, Qt.TimerType.PreciseTimer, worker.work)
    self._wait(lambda: len(worker.ranIn) == 6)
    self.assertEqual(len(worker.ranIn), 6)
    self.assertNotIn(self.here, worker.ranIn)
    self.assertEqual(len({*worker.ranIn}), 1)

  def test_a_function_beside_a_worker(self) -> None:
    """So does any function given the worker."""
    worker, ranIn = Worker(), []
    self._moved(worker)

    def note() -> None:
      """Notes the thread."""
      ranIn.append(threading.get_ident())

    QTimer.singleShot(0, worker, note)
    QTimer.singleShot(1, Qt.TimerType.CoarseTimer, worker, note)
    self._wait(lambda: len(ranIn) == 2)
    self.assertEqual(len(ranIn), 2)
    self.assertNotIn(self.here, ranIn)

  def test_moved_after_the_call(self) -> None:
    """The thread is that of the worker as the time is up."""
    worker = Worker()
    QTimer.singleShot(20, worker.work)
    self._moved(worker)
    self._wait(lambda: worker.ranIn)
    self.assertEqual(len(worker.ranIn), 1)
    self.assertNotEqual(worker.ranIn, [self.here])

  def test_here(self) -> None:
    """All else runs in the thread of the call, once."""
    ranIn, worker = [], Worker()
    QTimer.singleShot(0, lambda: ranIn.append(threading.get_ident()))
    QTimer.singleShot(0, worker, lambda: ranIn.append(
        threading.get_ident()))
    QTimer.singleShot(0, worker.work)
    self._wait(lambda: len(ranIn) + len(worker.ranIn) > 2)
    self._wait(lambda: False, 30)
    self.assertEqual(ranIn, [self.here] * 2)
    self.assertEqual(worker.ranIn, [self.here])
    self.assertFalse(worker.children())

  def test_a_worker_that_is_gone(self) -> None:
    """Nothing is called of one, nor beside one, that Qt has removed."""
    ran, first, second = [], Worker(), Worker()
    first.told.connect(ran.append)
    QTimer.singleShot(20, first.work)
    QTimer.singleShot(20, second, lambda: ran.append('beside'))
    first.deleteLater()
    second.deleteLater()
    self._wait(lambda: False, 80)
    self.assertEqual(ran, [])

  def test_nobody_else_holds_it(self) -> None:
    """The timer holds an object of the program until its time is up."""
    ran = []

    class Plain:
      """No object of Qt."""

      def work(self) -> None:
        """Called by the timer."""
        ran.append('plain')

    def start() -> None:
      """Holds neither."""
      worker = Worker()
      worker.told.connect(ran.append)
      QTimer.singleShot(5, worker.work)
      QTimer.singleShot(5, Plain().work)

    start()
    gc.collect()
    self._wait(lambda: len(ran) == 2)
    self.assertCountEqual(ran, [7, 'plain'])

  def test_a_function_that_runs_a_loop(self) -> None:
    """As a dialog opened by it does: the shot is not fired again, and is
    let go of after it."""
    ran = []

    def opens() -> None:
      """Runs a loop of its own."""
      ran.append('in')
      self._wait(lambda: False, 30)
      ran.append('out')

    QTimer.singleShot(0, opens)
    self._wait(lambda: len(ran) == 2)
    self._wait(lambda: False, 20)
    self.assertEqual(ran, ['in', 'out'])
    self.assertFalse(vars(QTimer).get('__single_shots__', None))

  def test_an_error_in_it(self) -> None:
    """It is raised where the loop runs, and the shot is let go of."""

    def fails() -> Any:
      """Raises."""
      raise KeyError('mine')

    QTimer.singleShot(0, fails)
    with self.assertRaises(KeyError):
      self._wait(lambda: False, 30)
    self._wait(lambda: False, 20)
    self.assertFalse(vars(QTimer).get('__single_shots__', None))

  def test_a_function_of_qt(self) -> None:
    """As 'loop.quit', and the 'emit' of a signal."""
    loop, worker, told = QEventLoop(), Worker(), []
    worker.told.connect(told.append)
    QTimer.singleShot(0, lambda: worker.told.emit(3))
    QTimer.singleShot(10, loop.quit)
    loop.exec()
    self.assertEqual(told, [3])

  def test_a_moved_worker_nobody_names(self) -> None:
    """It is held until its own thread has got to it."""
    ran, thread = [], QThread()
    thread.start()
    self.addCleanup(lambda: (thread.quit(), thread.wait()))

    class Moved(QObject):
      """Notes where it runs."""

      def work(self) -> None:
        """Called by the timer."""
        ran.append(threading.get_ident())

    def start() -> None:
      """Holds none of them."""
      for _ in range(20):
        worker = Moved()
        worker.moveToThread(thread)
        QTimer.singleShot(0, worker.work)

    start()
    self._wait(lambda: len(ran) == 20)
    self.assertEqual(len(ran), 20)
    self.assertNotIn(self.here, ran)

  def test_any_thing_that_can_be_called(self) -> None:
    """Nothing is asked of it before the time is up."""
    stands, box = mock.Mock(), []
    QTimer.singleShot(0, stands)
    QTimer.singleShot(0, functools.partial(box.append, 1))
    self._wait(lambda: box)
    stands.assert_called_once_with()
    self.assertEqual(box, [1])
