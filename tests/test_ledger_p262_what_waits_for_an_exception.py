"""
TestWhatWaits tests that nothing is lost while an exception the program
catches is on its way out of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import threading
import time
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QEventLoop, QObject
from cutienator.QtCore import QThread, QTimer, Qt
from cutienator.cute import Signal
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


class Mine(Exception):
  """What the tests raise."""


class Teller(QObject):
  """Tells a number."""

  told = Signal(int)


class Hearer(QObject):
  """Notes the events of its own."""

  def __init__(self, seen: list) -> None:
    """Notes into 'seen'."""
    QObject.__init__(self)
    self.seen = seen

  def customEvent(self, event: QEvent) -> None:
    """Notes one, and raises at the first."""
    self.seen.append(int(event.type()))
    if len(self.seen) == 1:
      raise Mine('first')

  def timerEvent(self, event: Any) -> None:
    """Notes a timer."""
    self.seen.append('timer')


class TestWhatWaits(BaseTest):
  """The ledger's P262."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """What was noted."""
    self.seen = []  # type: List[Any]

  def tearDown(self) -> None:
    """Nothing is left on its way."""
    self.assertFalse(Rituals.hasKeptException())

  def _fails(self, *args: Any) -> None:
    """Notes it and raises."""
    self.seen.append('raised')
    raise Mine('mine')

  def _spin(self, msec: int = 40) -> None:
    """Lets the loop turn for a while."""
    end = time.perf_counter() + msec / 1000.
    while time.perf_counter() < end:
      QCoreApplication.processEvents()
      time.sleep(0.001)

  def _catches(self, turns: Callable) -> None:
    """Calls what turns the events, and catches what comes out."""
    try:
      turns()
    except Mine:
      self.seen.append('caught')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TIMERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_timers_due_together(self) -> None:
    """Those that fire once still fire, where they were due as another one
    raised: 'app.exec()' waited for one for ever."""
    for turns in (QEventLoop().exec, QCoreApplication.processEvents):
      with self.subTest(turns=turns.__name__):
        del self.seen[:]
        timers = []
        for index, slot in enumerate((
            self._fails, lambda: self.seen.append(1),
            lambda: self.seen.append(2))):
          timer = QTimer()
          timer.setSingleShot(True)
          timer.timeout.connect(slot)
          timer.start(1 + index)
          timers.append(timer)
        time.sleep(0.02)
        self._catches(turns)
        self.assertEqual(self.seen, ['raised', 'caught'])
        self._spin()
        self.assertEqual(self.seen, ['raised', 'caught', 1, 2])

  def test_a_timer_stopped_meanwhile(self) -> None:
    """One the program stops as it catches the exception does not fire."""
    first, second = QTimer(), QTimer()
    for timer in (first, second):
      timer.setSingleShot(True)
    first.timeout.connect(self._fails)
    second.timeout.connect(lambda: self.seen.append('second'))
    first.start(1)
    second.start(2)
    time.sleep(0.02)
    self._catches(QCoreApplication.processEvents)
    second.stop()
    self._spin()
    self.assertEqual(self.seen, ['raised', 'caught'])

  def test_a_timer_of_an_object(self) -> None:
    """'timerEvent' of a class of the program is called as well, once for
    each time it is due."""
    hearer, timer = Hearer(self.seen), QTimer()
    timer.setSingleShot(True)
    timer.timeout.connect(self._fails)
    timer.start(1)
    number = hearer.startTimer(5)
    time.sleep(0.02)
    self._catches(QCoreApplication.processEvents)
    QCoreApplication.processEvents()
    hearer.killTimer(number)
    self.assertEqual(self.seen[:3], ['raised', 'caught', 'timer'])
    count = len(self.seen)
    self._spin(20)
    self.assertEqual(len(self.seen), count)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS POSTED # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_queued_signals(self) -> None:
    """The rest of what a queue holds comes, in its order, and what is sent
    after that behind it."""
    teller = Teller()

    def hears(number: int) -> None:
      """Raises at one of them."""
      self.seen.append(number)
      if number == 1:
        raise Mine('mine')

    teller.told.connect(hears, Qt.ConnectionType.QueuedConnection)
    for number in range(5):
      teller.told.emit(number)
    self._catches(QCoreApplication.processEvents)
    self.assertEqual(self.seen, [0, 1, 'caught'])
    teller.told.emit(5)
    self._spin()
    self.assertEqual(self.seen, [0, 1, 'caught', 2, 3, 4, 5])

  def test_posted_events(self) -> None:
    """So do the events a program posts to an object of its own."""
    hearer = Hearer(self.seen)
    first = int(QEvent.Type.User)
    for number in range(4):
      QCoreApplication.postEvent(
          hearer, QEvent(QEvent.Type(first + number)))
    self._catches(QCoreApplication.processEvents)
    self.assertEqual(self.seen, [first, 'caught'])
    self._spin()
    self.assertEqual(
        self.seen, [first, 'caught', first + 1, first + 2, first + 3])

  def test_by_priority(self) -> None:
    """What waited comes by its priority, as Qt has it."""
    hearer = Hearer(self.seen)
    first = int(QEvent.Type.User)
    for number, priority in ((0, 9), (1, 0), (2, 5), (3, 5), (4, -1)):
      QCoreApplication.postEvent(
          hearer, QEvent(QEvent.Type(first + number)), priority)
    self._catches(QCoreApplication.processEvents)
    self.assertEqual(self.seen, [first, 'caught'])
    QCoreApplication.postEvent(
        hearer, QEvent(QEvent.Type(first + 5)), 5)
    self._spin()
    self.assertEqual(self.seen, [first, 'caught', *(
        first + number for number in (2, 3, 5, 1, 4))])

  def test_an_object_that_goes(self) -> None:
    """What waits for an object that goes meanwhile goes with it."""
    teller, hearer = Teller(), Hearer([0])
    teller.told.connect(self._fails, Qt.ConnectionType.QueuedConnection)
    teller.told.emit(1)
    for _ in range(3):
      QCoreApplication.postEvent(hearer, QEvent(QEvent.Type.User))
    self._catches(QCoreApplication.processEvents)
    hearer.deleteLater()
    QCoreApplication.sendPostedEvents(
        hearer, QEvent.Type.DeferredDelete.value)
    self._spin()
    self.assertEqual(self.seen, ['raised', 'caught'])

  def test_a_worker(self) -> None:
    """Every signal of another thread is heard once and in order, however
    many of them raise."""
    teller, count = Teller(), 400

    def hears(number: int) -> None:
      """Raises at every seventh."""
      self.seen.append(number)
      if not number % 7:
        raise Mine('mine')

    teller.told.connect(hears, Qt.ConnectionType.QueuedConnection)

    def tells() -> None:
      """Sends them."""
      for number in range(count):
        teller.told.emit(number)
        if not number % 50:
          time.sleep(0.001)

    thread, caught = threading.Thread(target=tells), 0
    thread.start()
    end = time.perf_counter() + 20
    while len(self.seen) < count and time.perf_counter() < end:
      try:
        QCoreApplication.processEvents()
      except Mine:
        caught += 1
    thread.join()
    self.assertEqual(self.seen, [*range(count)])
    self.assertEqual(caught, len(range(0, count, 7)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT DOES NOT WAIT # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_rest_of_an_emission(self) -> None:
    """A second function of the very emission is not called, as a line after
    one that raises is not run."""
    teller = Teller()
    teller.told.connect(self._fails)
    teller.told.connect(self.seen.append)
    self._catches(lambda: teller.told.emit(3))
    self._spin()
    self.assertEqual(self.seen, ['raised', 'caught'])

  def test_an_application_that_ends(self) -> None:
    """One nobody catches comes out of 'app.exec()', and what was due then
    is told by the next loop."""
    for index, slot in enumerate(
        (self._fails, lambda: self.seen.append('later'))):
      QTimer.singleShot(1 + index, slot)
    time.sleep(0.02)
    with self.assertRaises(Mine):
      self.app.exec()
    self.assertEqual(self.seen, ['raised'])
    self._spin()
    self.assertEqual(self.seen, ['raised', 'later'])

  def test_in_a_thread(self) -> None:
    """The loop of another thread does as that of the application."""
    seen = self.seen

    class Worker(QThread):
      """Turns a loop of its own."""

      def run(self) -> None:
        """Catches what one of two timers raises."""
        loop, timers = QEventLoop(), []

        def fails() -> None:
          """Raises."""
          raise Mine('mine')

        for index, slot in enumerate((fails, lambda: seen.append('second'))):
          timer = QTimer()
          timer.setSingleShot(True)
          timer.timeout.connect(slot, Qt.ConnectionType.DirectConnection)
          timer.start(1 + index)
          timers.append(timer)
        time.sleep(0.02)
        try:
          loop.exec()
        except Mine:
          seen.append('caught')
        QTimer.singleShot(20, loop.quit)
        loop.exec()

    worker = Worker()
    worker.start()
    self.assertTrue(worker.wait(20000))
    self._spin(10)
    self.assertEqual(seen, ['caught', 'second'])


if __name__ == '__main__':
  unittest.main()
