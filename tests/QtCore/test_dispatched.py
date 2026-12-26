"""
TestDispatched asks the event dispatcher of the program for its timers and
its sockets, has a thread run on a dispatcher the program wrote, and hears
all that a QFutureWatcher tells. By hand: without its loop a dispatcher ends
the program, and what is told is told by others.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import socket
import threading
import time
from typing import Any, List

from worktoy.dispatch import overload

from cutienator.QtCore import QAbstractEventDispatcher
from cutienator.QtCore import QAbstractEventDispatcherV2, QCoreApplication
from cutienator.QtCore import QDeadlineTimer, QEvent, QEventLoop, QObject
from cutienator.QtCore import QSocketNotifier, QThread, QTimerEvent, Qt

from tests.kept_test import KeptTest

NoneType = type(None)
EXACT = Qt.TimerType.PreciseTimer
ALL = QEventLoop.ProcessEventsFlag.AllEvents
WAIT = QEventLoop.ProcessEventsFlag.WaitForMoreEvents


class Counter(QObject):
  """Notes the timers it hears."""

  def __init__(self) -> None:
    """None heard yet."""
    super().__init__()
    self.heard = []  # type: List[int]

  def timerEvent(self, event: QTimerEvent) -> None:
    """Notes its number."""
    self.heard.append(event.timerId())


class Own(QAbstractEventDispatcherV2):
  """The smallest dispatcher that serves a thread: it hands out what is
  posted, and its timers as their time has come."""

  def __init__(self) -> None:
    """Nothing to do yet."""
    super().__init__()
    self.notes, self.timers = [], {}  # type: Any
    self.ready = threading.Event()

  def processEvents(self, flags: Any) -> bool:
    """One round."""
    self.notes.append('processEvents')
    QCoreApplication.sendPostedEvents()
    now, done = time.monotonic_ns(), False
    for number, held in [*self.timers.items()]:
      if held[0] <= now:
        held[0] = now + held[1]
        QCoreApplication.sendEvent(held[3], QTimerEvent(Qt.TimerId(number)))
        done = True
    if not done and flags & WAIT:
      self.aboutToBlock.emit()
      self.ready.wait(0.005)
      self.awake.emit()
    self.ready.clear()
    return done

  def registerSocketNotifier(self, notifier: Any) -> None:
    """Noted alone."""
    self.notes.append(('socket', notifier.socket()))

  def unregisterSocketNotifier(self, notifier: Any) -> None:
    """Noted alone."""
    self.notes.append(('no socket', notifier.socket()))

  @overload(Qt.TimerId, int, Qt.TimerType, QObject)
  @overload(Qt.TimerId, int, Qt.TimerType, NoneType)
  def registerTimer(self, number: Any, length: int, kind: Any,
                    one: Any) -> None:
    """Kept with the time it is due, in nanoseconds."""
    self.timers[number.value] = [
        time.monotonic_ns() + length, length, kind, one]

  @overload(Qt.TimerId)
  def unregisterTimer(self, number: Any) -> bool:
    """Forgotten."""
    return self.timers.pop(number.value, None) is not None

  def unregisterTimers(self, one: Any) -> bool:
    """All of an object."""
    mine = [n for n, held in self.timers.items() if held[3] is one]
    for number in mine:
      del self.timers[number]
    return bool(mine)

  @overload(QObject)
  @overload(NoneType)
  def timersForObject(self, one: Any) -> list:
    """What Qt wants to know of each."""
    out = []
    for number, held in self.timers.items():
      if held[3] is one:
        info = QAbstractEventDispatcher.TimerInfoV2()
        info.timerId = Qt.TimerId(number)
        info.interval, info.timerType = held[1], held[2]
        out.append(info)
    return out

  @overload(Qt.TimerId)
  def remainingTime(self, number: Any) -> int:
    """In nanoseconds, or -1."""
    held = self.timers.get(number.value)
    return -1 if held is None else max(held[0] - time.monotonic_ns(), 0)

  def wakeUp(self) -> None:
    """Ends the waiting."""
    self.notes.append('wakeUp')
    self.ready.set()

  def interrupt(self) -> None:
    """The same."""
    self.notes.append('interrupt')
    self.ready.set()


class TestDispatched(KeptTest):
  """QAbstractEventDispatcher, its second version, and QThread."""

  @classmethod
  def setUpClass(cls) -> None:
    """The program has a dispatcher once it has its application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_timers(self) -> None:
    """Those of an object: by what they are called, how long they run, and
    what is left."""
    one, heard = QAbstractEventDispatcher.instance(), Counter()
    self.assertFalse(one.uglySide.isOurs())
    first = one.registerTimer(3600 * 10 ** 9, EXACT, heard)
    one.registerTimer(0x3000001, 20, EXACT, heard)
    known = one.registeredTimers(heard)
    self.assertEqual(
        {(each.timerId, each.interval, each.timerType) for each in known},
        {(first.value, 3600000, EXACT), (0x3000001, 20, EXACT)})
    left = one.remainingTime(first.value)
    self.assertGreater(left, 3000000)
    self.assertLessEqual(left, 3600000)
    self.until(lambda: heard.heard)
    self.assertEqual({*heard.heard}, {0x3000001})
    self.assertTrue(one.unregisterTimer(0x3000001))
    self.assertFalse(one.unregisterTimer(0x3000001))
    self.assertEqual(len(one.registeredTimers(heard)), 1)
    self.assertTrue(one.unregisterTimers(heard))
    self.assertEqual(len(one.registeredTimers(heard)), 0)
    #  The lowest number there is: Qt's word for a timer it does not know.
    self.assertEqual(one.remainingTime(first.value), -2 ** 31)

  def test_second_version(self) -> None:
    """The same with a TimerId, in nanoseconds."""
    one, heard = QAbstractEventDispatcher.instance(), Counter()
    number = Qt.TimerId(0x3000002)
    one.registerTimer(number, 7 * 10 ** 12, EXACT, heard)
    known = one.timersForObject(heard)
    self.assertEqual(
        [(each.timerId, each.interval, each.timerType) for each in known],
        [(number, 7 * 10 ** 12, EXACT)])
    left = one.remainingTime(number)
    self.assertGreater(left, 6 * 10 ** 12)
    self.assertLessEqual(left, 7 * 10 ** 12)
    self.assertTrue(one.unregisterTimer(number))
    self.assertFalse(one.unregisterTimer(number))

  def test_sockets(self) -> None:
    """A socket is watched, and no longer, and again."""
    one, heard = QAbstractEventDispatcher.instance(), []
    near, far = socket.socketpair()
    self.addCleanup(near.close)
    self.addCleanup(far.close)
    watch = QSocketNotifier(near.fileno(), QSocketNotifier.Type.Read)
    watch.activated.connect(lambda *_: heard.append(near.recv(9)))
    far.send(b'x')
    self.until(lambda: heard)
    one.unregisterSocketNotifier(watch)
    far.send(b'y')
    end = QDeadlineTimer(60)
    while not end.hasExpired():
      one.processEvents(ALL)
    self.assertEqual(heard, [b'x'])
    one.registerSocketNotifier(watch)
    self.until(lambda: len(heard) == 2)
    self.assertEqual(heard, [b'x', b'y'])
    watch.setEnabled(False)

  def test_woken(self) -> None:
    """It says that it goes to sleep and that it is awake, and another
    thread wakes it."""
    one, told = QAbstractEventDispatcher.instance(), []
    asleep = one.aboutToBlock.connect(lambda: told.append('asleep'))
    awake = one.awake.connect(lambda: told.append('awake'))
    waker = threading.Timer(0.05, one.wakeUp)
    waker.start()
    end = QDeadlineTimer(20000)
    while 'awake' not in told[told.index('asleep'):] if (
        'asleep' in told) else True:
      one.processEvents(WAIT)
      self.assertFalse(end.hasExpired())
    waker.join()
    one.aboutToBlock.disconnect()
    one.awake.disconnect()
    self.assertLess(told.index('asleep'), len(told) - 1)
    del asleep, awake
    one.interrupt()

  def test_infos(self) -> None:
    """What is said of a timer, made by a program and copied."""
    kind = QAbstractEventDispatcher.TimerInfo
    one = kind(3, 40, EXACT)
    same = kind(one)
    one.timerId, one.interval = 4, 50
    self.assertEqual((same.timerId, same.interval, same.timerType),
                     (3, 40, EXACT))
    self.assertEqual((one.timerId, one.interval), (4, 50))
    other = QAbstractEventDispatcher.TimerInfoV2()
    other.timerId = Qt.TimerId(9)
    self.assertEqual(
        QAbstractEventDispatcher.TimerInfoV2(other).timerId, Qt.TimerId(9))

  def test_of_a_program(self) -> None:
    """A thread runs on it: a timer there is heard, and it ends."""
    thread, own, told = QThread(), Own(), []
    own.aboutToBlock.connect(
        lambda: told.append('asleep'), Qt.ConnectionType.DirectConnection)
    own.awake.connect(
        lambda: told.append('awake'), Qt.ConnectionType.DirectConnection)
    thread.setEventDispatcher(own)
    self.assertIs(thread.eventDispatcher(), own)
    heard = Counter()
    heard.moveToThread(thread)
    started = threading.Event()

    class Begin(QObject):
      """Begins the timer in the thread it lives in."""

      def event(self, event: QEvent) -> bool:
        """The one event posted to it."""
        if event.type() == QEvent.Type.User:
          own.registerTimer(Qt.TimerId(5), 2000000, EXACT, heard)
          started.set()
          return True
        return super().event(event)

    begin = Begin()
    begin.moveToThread(thread)
    thread.start()
    QCoreApplication.postEvent(begin, QEvent(QEvent.Type.User))
    self.assertTrue(started.wait(20))
    self.until(lambda: len(heard.heard) > 2)
    self.assertEqual({*heard.heard}, {5})
    thread.quit()
    self.assertTrue(thread.wait(QDeadlineTimer(20000)))
    self.assertTrue(thread.isFinished())
    self.assertIn('processEvents', own.notes)
    self.assertTrue({'wakeUp', 'interrupt'} & {*own.notes})
    self.assertEqual(told[:2], ['asleep', 'awake'])

  def test_asked_as_a_base(self) -> None:
    """The old functions with numbers lead to the new ones, as in C++."""
    own, heard = Own(), Counter()
    own.registerTimer(6, 1500, EXACT, heard)
    self.assertEqual(own.timers[6][1], 1500 * 10 ** 6)
    left = own.remainingTime(6)
    self.assertGreater(left, 1000)
    self.assertLessEqual(left, 1500)
    known = own.registeredTimers(heard)
    self.assertEqual(
        [(each.timerId, each.interval) for each in known], [(6, 1500)])
    self.assertTrue(own.unregisterTimer(6))
    self.assertEqual(own.timers, {})
    self.assertFalse(own.processEventsWithDeadline(
        ALL, QDeadlineTimer(5)))
    self.assertIn('processEvents', own.notes)
