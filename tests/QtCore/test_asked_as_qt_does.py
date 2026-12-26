"""
TestAskedAsQtDoes calls what Qt calls of a program, a thread, a watcher, an
animation and a translator, the way it goes for those Qt made itself:
Python asks C++, and C++ asks the object. Beside them stand a lock whose
state is read from its number, and small values that are copied. By hand:
Charon has no class of a program, and leaves the program itself alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import os
from typing import Any, List

from worktoy.dispatch import overload

from cutienator.QtCore import QAbstractAnimation, QAbstractEventDispatcher
from cutienator.QtCore import QAbstractEventDispatcherV2, QAnimationDriver
from cutienator.QtCore import QAnimationGroup, QAssociativeIterable
from cutienator.QtCore import QBasicReadWriteLock, QCollator
from cutienator.QtCore import QCollatorSortKey, QCoreApplication
from cutienator.QtCore import QDeadlineTimer, QEvent, QEventLoop
from cutienator.QtCore import QFactoryInterface, QFutureWatcherBase
from cutienator.QtCore import QLocale
from cutienator.QtCore import QMetaObject, QMetaType, QObject, QObjectData
from cutienator.QtCore import QSemaphore, QSemaphoreReleaser
from cutienator.QtCore import QSequentialIterable, QSettings
from cutienator.QtCore import QStringConverter, QStringList
from cutienator.QtCore import QStringListModel
from cutienator.QtCore import QThread, QTimer, QTimerEvent, QTranslator
from cutienator.QtCore import QVariant, Qt, qfloat16
from cutienator.cute import EldritchError

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written
from tests.in_folder import InFolder

KIND = QEvent.Type
#  What Qt's 'QReadWriteLockPrivate' keeps in the number of a lock.
FOR_READ, FOR_WRITE = 1, 2


class TestAskedAsQtDoes(AskedThroughCpp, InFolder):
  """The program, threads, watchers, animations, a translator, a lock."""

  @classmethod
  def setUpClass(cls) -> None:
    """Events need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_program(self) -> None:
    """The program hands an event to an object, and ends its loops."""
    heard, base = [], QCoreApplication  # type: Any

    class Own(QObject):
      """Notes its events."""

      def event(self, event: QEvent) -> bool:
        """Takes one of them, and not the other."""
        heard.append(event.type())
        return event.type() == KIND.User

    one = Own()
    with asQts(self.app):
      self.assertIs(base.notify(self.app, one, QEvent(KIND.User)), True)
      self.assertIs(base.notify(self.app, one, QEvent(KIND.Show)), False)
    self.assertEqual(heard, [KIND.User, KIND.Show])

  def test_program_ended(self) -> None:
    """The program ends its loop by an event."""
    if type(self.app) is not QCoreApplication:
      self.skipTest('this program has windows, which others still use')
    base = QCoreApplication
    for isOurs in (True, False):
      with self.subTest(isOurs=isOurs):
        said = []  # type: List[bool]

        def end() -> None:
          """Tells the program to end."""
          ugly = self.app.uglySide
          ugly.__is_ours__ = isOurs
          try:
            said.append(base.event(self.app, QEvent(KIND.Quit)))
            said.append(base.event(self.app, QEvent(KIND.Show)))
          finally:
            ugly.__is_ours__ = True

        late = QTimer()
        late.setSingleShot(True)
        late.timeout.connect(lambda: base.exit(5))
        late.start(30000)
        QTimer.singleShot(0, end)
        #  By the loop of the program: after 'exit' no other one runs.
        self.assertEqual(self.app.exec(), 0)
        self.assertEqual(said, [True, False])

  def test_thread(self) -> None:
    """A thread ends its loop by an event, and runs what it is told."""
    ran = []  # type: List[Any]

    class Own(QThread):
      """Runs twice: as Qt asks it to, and as the test does."""

      def run(self) -> None:
        """Goes through C++ the first time."""
        ran.append(QThread.currentThread() is self)
        if len(ran) == 1:
          with asQts(self):
            QThread.run(self)
          ran.append('back')

    one = Own()
    one.start()
    self.assertTrue(one.wait(QDeadlineTimer(30000)))
    self.assertEqual(ran, [True, True, 'back'])
    for isOurs in (True, False):
      with self.subTest(isOurs=isOurs):
        one, told = QThread(), []
        one.finished.connect(lambda: told.append(1))
        one.start()
        try:
          one.uglySide.__is_ours__ = isOurs
          self.assertIs(one.event(QEvent(KIND.Show)), False)
          self.assertFalse(one.wait(20))
          self.assertIs(one.event(QEvent(KIND.Quit)), True)
          self.assertTrue(one.wait(QDeadlineTimer(30000)))
        finally:
          one.uglySide.__is_ours__ = True
          one.quit()
          one.wait()
        self.until(lambda: told)

  def test_settings(self) -> None:
    """Settings are written when an event asks for it."""
    for number, isOurs in enumerate((True, False)):
      with self.subTest(isOurs=isOurs):
        name = 'hay%d.ini' % number
        one = QSettings(name, QSettings.Format.IniFormat)
        one.setValue('needle', QVariant(7))
        one.uglySide.__is_ours__ = isOurs
        self.assertIs(one.event(QEvent(KIND.Show)), False)
        self.assertFalse(os.path.exists(name))
        self.assertIs(one.event(QEvent(KIND.UpdateRequest)), True)
        one.uglySide.__is_ours__ = True
        self.assertIn(b'needle=7', self.read(name))

  def test_dispatcher(self) -> None:
    """A dispatcher is told that a thread begins and ends."""
    base = QAbstractEventDispatcher
    for name in ('startingUp', 'closingDown'):
      self.asked(base, name)
      #  Qt's own do nothing.
      self.assertIsNone(getattr(written(base)(), name)())
    one = written(base)()
    self.assertIsInstance(one, QObject)
    holder = QObject()
    other = written(base)(holder)
    self.assertIs(other.parent(), holder)
    until = QDeadlineTimer(77, Qt.TimerType.PreciseTimer)
    flags = QEventLoop.ProcessEventsFlag
    both = flags.ExcludeSocketNotifiers | flags.WaitForMoreEvents
    heard = []  # type: List[Any]

    class Own(QAbstractEventDispatcherV2):
      """The least that Qt has a dispatcher write."""

      def processEventsWithDeadline(self, how: Any, end: Any) -> bool:
        """Notes the call."""
        heard.append((how, end))
        return True

      def processEvents(self, how: Any) -> bool:
        """Nothing."""
        return False

      def registerSocketNotifier(self, notifier: Any) -> None:
        """Nothing."""

      def unregisterSocketNotifier(self, notifier: Any) -> None:
        """Nothing."""

      @overload(Qt.TimerId, int, Qt.TimerType, QObject)
      def registerTimer(self, number: Any, length: int, kind: Any,
                        one: Any) -> None:
        """Nothing."""

      @overload(Qt.TimerId)
      def unregisterTimer(self, number: Any) -> bool:
        """Nothing."""
        return False

      def unregisterTimers(self, one: Any) -> bool:
        """Nothing."""
        return False

      @overload(QObject)
      def timersForObject(self, one: Any) -> list:
        """Nothing."""
        return []

      @overload(Qt.TimerId)
      def remainingTime(self, number: Any) -> int:
        """Nothing."""
        return -1

      def wakeUp(self) -> None:
        """Nothing."""

      def interrupt(self) -> None:
        """Nothing."""

    with asQts(Own()) as one:
      self.assertIs(QAbstractEventDispatcherV2.processEventsWithDeadline(
          one, both, until), True)
    self.assertEqual(heard, [(both, until)])

  def test_timers_by_number(self) -> None:
    """Timers of the dispatcher Qt made for this thread."""
    one, kind = QAbstractEventDispatcher.instance(), Qt.TimerType
    heard = []  # type: List[int]

    class Own(QObject):
      """Notes its timers."""

      def timerEvent(self, event: QTimerEvent) -> None:
        """Notes the number."""
        heard.append(event.timerId())

    timed, other = Own(), QObject()
    #  This one takes nanoseconds, and those by a number milliseconds.
    number = one.registerTimer(3000000, kind.PreciseTimer, timed).value
    self.assertEqual(
        [(each.timerId, each.interval, each.timerType)
         for each in one.registeredTimers(timed)],
        [(number, 3, kind.PreciseTimer)])
    self.assertEqual([*one.registeredTimers(other)], [])
    self.until(lambda: heard)
    self.assertEqual({*heard}, {number})
    base = QAbstractEventDispatcher
    self.assertIs(base.unregisterTimer(one, number), True)
    self.assertIs(base.unregisterTimer(one, number), False)
    #  Qt says so by the smallest number there is, in C++ as well.
    self.assertLess(base.remainingTime(one, number), 0)
    #  The same with a number the program chose.
    base.registerTimer(one, number, 90000, kind.VeryCoarseTimer, timed)
    self.assertTrue(80000 < base.remainingTime(one, number) <= 94500)
    self.assertEqual(
        [(each.timerId, each.interval, each.timerType)
         for each in base.registeredTimers(one, timed)],
        [(number, 90000, kind.VeryCoarseTimer)])
    self.assertEqual([*base.registeredTimers(one, other)], [])
    self.assertIs(base.unregisterTimer(one, number), True)
    self.assertEqual([*base.registeredTimers(one, timed)], [])

  def test_animations(self) -> None:
    """How long one is, and where it stands."""
    base = QAbstractAnimation
    self.asked(base, 'duration', answer=1234)
    self.asked(base, 'updateCurrentTime', 77)
    one = written(base, duration=9)()
    group = written(QAnimationGroup, duration=9)()
    for each, kind in ((one, base), (group, QAnimationGroup)):
      with self.subTest(kind=kind.__name__), asQts(each):
        self.assertIs(kind.event(each, QTimerEvent(5)), True)
        self.assertIs(kind.event(each, QEvent(KIND.Show)), False)
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)
    self.asked(QAnimationGroup, 'event', QEvent(KIND.Show), answer=True)
    self.asked(QAnimationDriver, 'elapsed', answer=2 ** 40)
    plain = QAnimationDriver()
    with asQts(plain):
      #  It does not run.
      self.assertEqual(plain.elapsed(), 0)

  def test_watcher(self) -> None:
    """A watcher is told who hears it."""
    base = QFutureWatcherBase
    method = QObject().metaObject().method(0)
    self.asked(base, 'connectNotify', method)
    self.asked(base, 'disconnectNotify', method)
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)

  def test_translator(self) -> None:
    """A text by its place, its meaning and a number."""
    self.asked(QTranslator, 'translate', 'Place', 'needle', 'sharp', 3,
               answer='three needles')
    for answer in (True, False):
      self.asked(QTranslator, 'isEmpty', answer=answer)
    plain = QTranslator()
    with asQts(plain):
      self.assertIs(plain.isEmpty(), True)
      self.assertEqual(plain.translate('Place', 'needle'), '')

  def test_plugin_and_data(self) -> None:
    """The keys of a factory, and the class behind the data of Qt."""
    keys = QStringList(['hay', 'needle'])
    self.asked(QFactoryInterface, 'keys', answer=keys)
    #  Qt hands out no such data, and that of a program has no class.
    with asQts(written(QObjectData)()) as one:
      with self.assertRaises(RuntimeError):
        QObjectData.dynamicMetaObject(one)

  def test_lock_by_its_number(self) -> None:
    """What a lock nobody waits for says of itself is a number."""
    base, soon = QBasicReadWriteLock, QDeadlineTimer(0)
    #  The bits above the state count who else reads.
    for number, wanted in (
        (None, 0), (FOR_READ, FOR_READ), (FOR_WRITE, FOR_WRITE),
        (FOR_READ + 3 * 16, FOR_READ)):
      self.assertEqual(base.describeLockInternal(number), wanted)
    one = base()
    self.assertIs(one.contendedTryLockForWrite(soon, None), True)
    self.assertIs(one.tryLockForRead(), False)
    self.assertIs(one.contendedTryLockForRead(soon, FOR_WRITE), False)
    self.assertIs(one.contendedTryLockForWrite(soon, FOR_WRITE), False)
    one.contendedUnlock(FOR_WRITE)
    self.assertIs(one.contendedTryLockForRead(soon, None), True)
    self.assertIs(one.contendedTryLockForRead(soon, FOR_READ), True)
    self.assertIs(one.tryLockForWrite(), False)
    one.contendedUnlock(FOR_READ + 16)
    self.assertIs(one.tryLockForWrite(), False)
    one.contendedUnlock(FOR_READ)
    self.assertIs(one.tryLockForWriteInternal(soon, 0), True)
    self.assertIs(one.tryLockForWriteInternal(soon, 0), False)
    one.unlock()
    self.assertIs(one.tryLockForRead(), True)
    one.unlock()

  def test_walked(self) -> None:
    """A map as Qt walks through one whose types it does not know."""
    held = QVariant({'a': 1, 'b': 2})
    self.assertEqual(held.metaType(), QMetaType.fromName(b'QVariantMap'))
    #  It stands on the map inside of 'held', as in C++ (P386).
    one = held.value(QAssociativeIterable)
    at = one.begin()
    self.assertEqual((at.key().value(), at.value().value()), ('a', 1))
    self.assertEqual(at, one.constBegin())
    self.assertNotEqual(at, one.constEnd())
    at = one.find(QVariant('b'))
    self.assertEqual((at.key().value(), at.value().value()), ('b', 2))
    self.assertNotEqual(at, one.begin())
    #  A list in the same way, and it keeps the box it stands on.
    one = QVariant([5, 6, 7]).value(QSequentialIterable)
    self.assertEqual([one.at(place).value() for place in range(3)],
                     [5, 6, 7])
    for held, kind in ((QVariant({'a': 1}), QSequentialIterable),
                       (QVariant(5), QAssociativeIterable)):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(TypeError):
          held.value(kind)

  def test_called_by_its_number(self) -> None:
    """The function behind a class of Qt is asked for a value."""
    model = QStringListModel()
    about = model.metaObject()
    while about.className() != 'QAbstractItemModel':
      about = about.superClass()
    signal = about.method(about.methodOffset())
    self.assertEqual(bytes(signal.name()), b'dataChanged')
    wanted = signal.parameterMetaType(2)
    self.assertEqual(wanted.name(), 'QList<int>')
    kind = QMetaObject.Call.RegisterMethodArgumentMetaType
    #  The third value of its first signal is a list of numbers, and for the
    #  first Qt has nothing to say: 0. A QMetaType is one address.
    behind = ctypes.c_void_p.from_address(wanted.uglySide.getAddress())
    self.assertTrue(behind.value)
    for place, said in ((2, behind.value), (0, None)):
      with self.subTest(place=place):
        room, number = ctypes.c_void_p(1), ctypes.c_int(place)
        handed = (ctypes.c_void_p * 2)(
            ctypes.addressof(room), ctypes.addressof(number))
        self.assertEqual(
            about.static_metacall(kind, 0, bytearray(bytes(handed))), -1)
        self.assertEqual(room.value, said)

  def test_key_of_a_word(self) -> None:
    """Qt makes what sorts a word, and a program only copies it."""
    with self.assertRaises(EldritchError):
      QCollatorSortKey(None)
    words = QCollator(QLocale(QLocale.Language.English))
    first, second = words.sortKey('hay'), words.sortKey('needle')
    copied = copy.copy(first)
    self.assertNotEqual(first.uglySide.getAddress(),
                        copied.uglySide.getAddress())
    self.assertEqual(copied.compare(first), 0)
    self.assertLess(copied.compare(second), 0)

  def test_copied(self) -> None:
    """A copy is one more, at an address of its own."""
    first = QStringConverter.Interface()
    other = QStringConverter.Interface(first)
    self.assertNotEqual(first.uglySide.getAddress(),
                        other.uglySide.getAddress())
    shared = QVariant.PrivateShared.create(16, 8)
    copied = QVariant.PrivateShared(shared)
    self.assertNotEqual(shared.uglySide.getAddress(),
                        copied.uglySide.getAddress())
    self.assertEqual(copied.data() - copied.uglySide.getAddress(),
                     shared.data() - shared.uglySide.getAddress())
    QVariant.PrivateShared.free(shared)
    #  What is in it is anything at all; one that is made of it is not.
    number = qfloat16(Qt.Initialization.Uninitialized)
    self.assertIs(type(float(number)), float)
    self.assertIsNone(QSemaphoreReleaser(None, 3).semaphore())
    held = QSemaphore(1)
    held.acquire()
    keeper = QSemaphoreReleaser(held, 3)
    self.assertIs(keeper.semaphore(), held)
    self.assertIs(keeper.cancel(), held)
    del keeper
    self.assertEqual(held.available(), 0)
    keeper = QSemaphoreReleaser(held, 3)
    self.assertEqual(held.available(), 0)
    #  It gives back as many as it was told to, once it goes.
    del keeper
    self.assertEqual(held.available(), 3)
