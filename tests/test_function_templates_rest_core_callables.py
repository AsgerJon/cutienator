"""
TestFunctionTemplatesRestCoreCallables tests the templates of QtCore that
take a function of the caller, written by hand on 2026-12-06: any
callable of Python is taken, as 'QThread::create(f, args...)' is
'QThread.create(f, *args)', and a class C++ writes in angle brackets is
an argument after the values. They run against the real target files.
Where a check stands on a ritual the target files here do not have yet
(one written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
import sys
import threading
import time
import weakref
from typing import TYPE_CHECKING
from unittest.mock import patch

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _Counter:
  """A callable object that is no function: counts its calls."""

  def __init__(self) -> None:
    self.calls = []

  def __call__(self, *args: Any) -> None:
    self.calls.append(args)


class TestFunctionTemplatesRestCoreCallables(BaseTest):
  """A function of the caller handed to Qt."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _spin(self, done: Callable, seconds: float = 3.0) -> bool:
    """Runs Qt's events until 'done' says so or the time is up, and
    gives what 'done' says then."""
    end = time.time() + seconds
    while not done() and time.time() < end:
      self.app.processEvents()
    return done()

  def _remove(self, gone: Any) -> None:
    """Has Qt remove a QObject now, as 'delete' of C++ does."""
    from cutienator.QtCore import QCoreApplication, QEvent
    gone.deleteLater()
    QCoreApplication.sendPostedEvents(
        gone, QEvent.Type.DeferredDelete.value)

  def _binding(self, function: Any, cls: type, *more: type) -> Any:
    """Gives a binding of a function of Python, made by the table
    'createFor' gives for its class."""
    from cutienator.QtCore import QMetaType, QPropertyBindingSourceLocation
    from cutienator.QtCore import QtPrivate, QUntypedPropertyBinding
    table = QtPrivate.BindingFunctionVTable.createFor(type(function), *more)
    binding = QUntypedPropertyBinding(
        QMetaType.fromType(cls), table.uglySide.getAddress(),
        ctypes.py_object(function), QPropertyBindingSourceLocation())
    #  Qt moves the functor into the binding as it is made, at once.
    binding.uglySide
    return binding

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QChronoTimer.callOnTimeout   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_call_on_timeout(self) -> None:
    """A function alone, and with a context: a lambda, a callable
    object, a function of the class of the context, a static one and a
    method, with and without the type of connection."""
    from cutienator.QtCore import QChronoTimer, QMetaObject, QObject, Qt
    seen = []

    class Receiver(QObject):
      """Counts its ticks."""

      def tick(self) -> None:
        seen.append(('tick', self))

      @staticmethod
      def free() -> None:
        seen.append('free')

    timer = QChronoTimer()
    timer.setInterval(1000000)
    timer.setSingleShot(True)
    receiver, counter = Receiver(), _Counter()
    made = timer.callOnTimeout(lambda: seen.append('alone'))
    self.assertIsInstance(made, QMetaObject.Connection)
    timer.callOnTimeout(receiver, counter)
    timer.callOnTimeout(receiver, Receiver.tick)
    timer.callOnTimeout(receiver, Receiver.free)
    timer.callOnTimeout(
        receiver, receiver.tick, Qt.ConnectionType.DirectConnection)
    timer.callOnTimeout(
        receiver, lambda: seen.append('queued'),
        Qt.ConnectionType.QueuedConnection)
    timer.start()
    self.assertTrue(self._spin(lambda: 'queued' in seen))
    self.assertEqual(seen.count('alone'), 1)
    self.assertEqual(seen.count('free'), 1)
    self.assertEqual(seen.count(('tick', receiver)), 2)
    self.assertEqual(counter.calls, [()])

  def test_call_on_timeout_refusals_and_lifetime(self) -> None:
    """What is no function, and no context, refused; what the function
    raises raised where Python was; the function held until the
    connection is ended, and not called once the context is removed."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QChronoTimer, QObject
    timer, context = QChronoTimer(), QObject()
    for wrong in ((5,), (None, print), (context, 5), ()):
      with self.assertRaises(DispatchException):
        timer.callOnTimeout(*wrong)
    counter = _Counter()
    held = weakref.ref(counter)
    connection = timer.callOnTimeout(context, counter)
    del counter
    gc.collect()
    self.assertIsNotNone(held())
    self.assertTrue(timer.timeout.disconnect(connection))
    del connection
    gc.collect()
    self.assertIsNone(held())

    def fail() -> None:
      raise ValueError('raised at the timeout')

    timer.setInterval(1000000)
    timer.setSingleShot(True)
    failing = timer.callOnTimeout(fail)
    timer.start()
    with self.assertRaises(ValueError):
      self._spin(lambda: False, 1.0)
    timer.timeout.disconnect(failing)
    late = _Counter()
    timer.callOnTimeout(context, late)
    self._remove(context)
    timer.start()
    self._spin(lambda: not timer.isActive(), 1.0)
    self.assertEqual(late.calls, [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QEventLoopLocker.visit   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPluginMetaData.copy   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_copy_of_arrays(self) -> None:
    """The size of an array is the length of the value: every item of
    'out' is written from the first items of 'in_'."""
    from cutienator.QtCore import QPluginMetaData
    copy = QPluginMetaData.copy
    out = bytearray(12)
    self.assertIsNone(copy(out, b'QTMETADATA !'))
    self.assertEqual(out, bytearray(b'QTMETADATA !'))
    out = bytearray(2)
    copy(out, b'QTMETADATA !')
    self.assertEqual(out, bytearray(b'QT'))
    out = [None] * 3
    copy(out, 'abcdef')
    self.assertEqual(out, ['a', 'b', 'c'])
    out = array.array('i', [0, 0])
    copy(out, (7, 8, 9))
    self.assertEqual(out.tolist(), [7, 8])
    out = (ctypes.c_int * 2)()
    copy(out, range(5, 9))
    self.assertEqual(list(out), [5, 6])
    out = (ctypes.c_char * 4)()
    copy(out, [b'a', b'b', b'c', b'd'])
    self.assertEqual(out.raw, b'abcd')
    raw = bytearray(4)
    copy(memoryview(raw), b'wxyz')
    self.assertEqual(raw, bytearray(b'wxyz'))
    out = []
    copy(out, b'')
    self.assertEqual(out, [])
    both = [1, 2, 3]
    copy(both, both)
    self.assertEqual(both, [1, 2, 3])

  def test_copy_refusals(self) -> None:
    """An 'out' longer than 'in_', as the C++ compiler refuses it, and
    what is no array; an item 'out' refuses leaves it as it was."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QPluginMetaData
    copy = QPluginMetaData.copy
    out = bytearray(b'keep')
    with self.assertRaises(TypeError) as caught:
      copy(out, b'abc')
    self.assertIn('fully initialized', str(caught.exception))
    for wrong in ((b'abcd', b'abcd'), ((1, 2), [1, 2]), (out, 5),
                  ({}, {}), (out, {0: 1, 1: 2, 2: 3, 3: 4}),
                  (memoryview(b'ab'), b'ab'), (out, iter(b'abcd')),
                  (out, None), (None, b'abcd'), ('ab', 'ab')):
      with self.assertRaises(TypeError):
        copy(*wrong)
    with self.assertRaises(ValueError):
      copy(out, [1, 2, 300, 4])
    self.assertEqual(out, bytearray(b'keep'))
    with self.assertRaises(DispatchException):
      copy(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtPrivate.ResultStoreBase.emplaceResult   # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtPrivate.FunctorCallBase.call_internal   # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _written(self, cls: type, value: Any, name: str = '') -> Any:
    """Gives the name of the type and what a value of it holds after
    'call_internal' wrote 'value' into it as 'cls': the value is one Qt
    made by the type's QMetaType, as Qt makes the place of a slot's
    answer."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QMetaType, QtPrivate, QVariant
    if name:
      metaType = QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', name.encode()))
    else:
      metaType = QMetaType.fromType(cls)
    place = metaType.create()
    try:
      argv = (ctypes.c_void_p * 1)(place)
      QtPrivate.FunctorCallBase.call_internal(argv, lambda: value, cls)
      box = QVariant._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', metaType.id(), place))
      return metaType.name(), box.value()
    finally:
      metaType.destroy(place)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtPrivate.BindingFunctionVTable.createFor   # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QCoreApplication.nativeInterface   # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_native_interface(self) -> None:
    """An interface of the application by its class: None where the
    application has none here; an interface of another application
    class, and what is no interface, refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QUrl
    from cutienator.QtGui import QGuiApplication, QNativeInterface

    class QAndroidApplication:
      """Stands for the one interface of a QCoreApplication, which Qt
      has on Android alone: no system of the tests has it."""
      __qt_class__ = 'QNativeInterface::QAndroidApplication'

      @classmethod
      def _cuteAt(cls, address: Any) -> Any:
        return address

    self.assertIsNone(self.app.nativeInterface(QAndroidApplication))
    for cls in (QNativeInterface.QX11Application,
                QNativeInterface.QWaylandApplication):
      if isinstance(self.app, QGuiApplication):
        found = self.app.nativeInterface(cls)
        self.assertTrue(found is None or isinstance(found, cls))
      else:
        with self.assertRaises(TypeError):
          self.app.nativeInterface(cls)
    for wrong in (QUrl, int, QGuiApplication):
      with self.assertRaises(TypeError):
        self.app.nativeInterface(wrong)
    for wrong in ((5,), (None,), ()):
      with self.assertRaises(DispatchException):
        self.app.nativeInterface(*wrong)

  def test_native_interface_asks_by_name_and_revision(self) -> None:
    """Qt is asked by the name Qt gives the interface, without what it
    is written inside, and the revision Qt declares for it."""
    from cutienator.QtCore import QCoreApplication
    asked = []

    def resolve(made: Any, name: str, revision: int) -> Any:
      """Notes what 'nativeInterface' asks of Qt."""
      asked.append((name, revision))
      return None

    class QAndroidApplication:
      """Stands for Qt's interface of that name."""
      __qt_class__ = 'QNativeInterface::QAndroidApplication'

      @classmethod
      def _cuteAt(cls, address: Any) -> Any:
        return address

    #  In the place of Qt's, which no class of a program can write anew: it
    #  is not virtual (the ledger's P232).
    with patch.object(QCoreApplication, 'resolveInterface', resolve):
      self.assertIsNone(self.app.nativeInterface(QAndroidApplication))
    self.assertEqual(asked, [('QAndroidApplication', 1)])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QCoreApplication.requestPermission   # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_request_permission(self) -> None:
    """The function is called from Qt's loop of events with the
    permission answered, or with nothing where it takes nothing: alone,
    with a context, as a function of the class of the context, and with
    None for no context."""
    from cutienator.QtCore import QObject, QPermission, Qt
    seen = []

    class Receiver(QObject):
      """Notes the answer."""

      def answered(self, permission: Any) -> None:
        seen.append(('answered', self, permission.status()))

    self._orSkip(lambda: self.app.requestPermission(
        QPermission(), seen.append))
    self.assertEqual(seen, [])
    counter, context, receiver = _Counter(), QObject(), Receiver()
    self.app.requestPermission(QPermission(), lambda: seen.append('none'))
    self.app.requestPermission(QPermission(), context, counter)
    self.app.requestPermission(QPermission(), receiver, Receiver.answered)
    self.app.requestPermission(QPermission(), None, seen.append)
    self.assertTrue(self._spin(lambda: len(seen) >= 4 and counter.calls))
    first = seen[0]
    self.assertIsInstance(first, QPermission)
    self.assertTrue(first.uglySide.isOwned())
    answers = (Qt.PermissionStatus.Granted, Qt.PermissionStatus.Denied)
    self.assertIn(first.status(), answers)
    self.assertEqual(seen.count('none'), 1)
    self.assertIn(('answered', receiver, first.status()), seen)
    self.assertEqual(len(counter.calls), 1)
    self.assertIsInstance(counter.calls[0][0], QPermission)

  def test_request_permission_lifetime_and_refusals(self) -> None:
    """Python holds the function until Qt is done with the request; it
    is not called once the context is removed; what it raises is raised
    where Python was; a function taking two arguments is refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QObject, QPermission
    counter, context = _Counter(), QObject()
    held = weakref.ref(counter)
    self._orSkip(lambda: self.app.requestPermission(
        QPermission(), context, counter))
    del counter
    gc.collect()
    self.assertIsNotNone(held())
    self._remove(context)
    self._spin(lambda: held() is None, 1.0)
    gc.collect()
    self.assertIsNone(held())

    def fail(permission: Any) -> None:
      raise ValueError('raised at the answer')

    self.app.requestPermission(QPermission(), fail)
    with self.assertRaises(ValueError):
      self._spin(lambda: False, 1.0)
    with self.assertRaises(TypeError):
      self.app.requestPermission(QPermission(), lambda one, two: None)
    for wrong in ((QPermission(), 5), (5, print), (QPermission(),),
                  (QPermission(), 5, print)):
      with self.assertRaises(DispatchException):
        self.app.requestPermission(*wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRunnable.create   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_runnable_of_a_function(self) -> None:
    """A QRunnable of a function, run by a QThreadPool in another
    thread; Python holds the function until Qt removes the runnable."""
    from cutienator.QtCore import QRunnable, QThread, QThreadPool
    pool = QThreadPool.globalInstance()
    ran = []
    runnable = self._orSkip(lambda: QRunnable.create(
        lambda: ran.append((QThread.isMainThread(), threading.get_ident()))))
    self.assertIsInstance(runnable, QRunnable)
    self.assertTrue(runnable.autoDelete())
    pool.start(runnable)
    self.assertTrue(pool.waitForDone(10000))
    self.assertEqual(len(ran), 1)
    self.assertFalse(ran[0][0])
    self.assertNotEqual(ran[0][1], threading.get_ident())
    counter = _Counter()
    held = weakref.ref(counter)
    pool.start(QRunnable.create(counter))
    del counter
    self.assertTrue(pool.waitForDone(10000))
    gc.collect()
    self.assertIsNone(held())
    kept = _Counter()
    twice = QRunnable.create(kept)
    twice.setAutoDelete(False)
    for _ in range(2):
      pool.start(twice)
      self.assertTrue(pool.waitForDone(10000))
    self.assertEqual(kept.calls, [(), ()])
    lock, count = threading.Lock(), []

    def add() -> None:
      with lock:
        count.append(1)

    for _ in range(100):
      pool.start(QRunnable.create(add))
    self.assertTrue(pool.waitForDone(20000))
    self.assertEqual(len(count), 100)

  def test_runnable_refusals_and_what_it_raises(self) -> None:
    """A function that takes an argument, None and what is no function
    are refused; what the function raises in the pool's thread is raised
    where Python next comes back from Qt."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QRunnable, QThreadPool
    with self.assertRaises(TypeError):
      QRunnable.create(lambda one: None)
    for wrong in ((None,), (5,), (), (print, print)):
      with self.assertRaises(DispatchException):
        QRunnable.create(*wrong)

    def fail() -> None:
      raise KeyError('raised in the pool')

    pool = QThreadPool.globalInstance()
    pool.start(self._orSkip(lambda: QRunnable.create(fail)))
    with self.assertRaises(KeyError):
      pool.waitForDone(10000)
    self.assertTrue(pool.waitForDone(10000))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QThread.create   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_thread_of_a_function(self) -> None:
    """A QThread of a function and its arguments: not started by
    'create', run in the new thread after 'start'; the function and the
    arguments are let go once it has run."""
    from cutienator.QtCore import QThread
    ran = []

    class Given:
      """An argument, to see it let go."""

    def note(first: Any, second: Any) -> None:
      ran.append((type(first), second, QThread.isMainThread(),
                  QThread.currentThread()))

    given = Given()
    held = weakref.ref(given)
    thread = self._orSkip(lambda: QThread.create(note, given, 'two'))
    del given
    self.assertIsInstance(thread, QThread)
    self.assertFalse(thread.isRunning())
    self.assertEqual(ran, [])
    finished = _Counter()
    thread.finished.connect(finished)
    thread.start()
    self.assertTrue(thread.wait(10000))
    self.assertEqual(ran, [(Given, 'two', False, thread)])
    ran.clear()
    gc.collect()
    self.assertIsNone(held())
    self.assertTrue(self._spin(lambda: bool(finished.calls)))
    self._remove(thread)
    plain = QThread.create(lambda: ran.append('plain'))
    plain.start()
    self.assertTrue(plain.wait(10000))
    self.assertEqual(ran, ['plain'])
    self._remove(plain)

  def test_thread_never_started_and_refusals(self) -> None:
    """A thread never started lets go of its function when Qt removes
    it; what the function raises in the thread is raised where Python
    next comes back from Qt; what cannot be called so is refused."""
    from cutienator.QtCore import QThread
    counter = _Counter()
    held = weakref.ref(counter)
    thread = self._orSkip(lambda: QThread.create(counter))
    del counter
    gc.collect()
    self.assertIsNotNone(held())
    self._remove(thread)
    gc.collect()
    self.assertIsNone(held())

    def fail(text: str) -> None:
      raise IndexError(text)

    failing = QThread.create(fail, 'raised in the thread')
    #  A thread that is quick raises before 'start' has come back.
    with self.assertRaises(IndexError):
      failing.start()
      failing.wait(10000)
    self.assertTrue(failing.wait(10000))
    self._remove(failing)
    for wrong in ((lambda one: None,), (lambda: None, 1), (5,), (None,), ()):
      with self.assertRaises(TypeError):
        QThread.create(*wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Left as stubs  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
