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

  def test_visit_of_a_locker(self) -> None:
    """The function is called at once with what the locker operates on,
    the event loop, the thread or the application; not called for a
    locker of nothing; what it raises is raised."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QEventLoop, QEventLoopLocker, QThread
    loop, thread = QEventLoop(), QThread()
    for locker, held in ((QEventLoopLocker(loop), loop),
                         (QEventLoopLocker(thread), thread),
                         (QEventLoopLocker(), self.app)):
      seen = []
      self.assertIsNone(locker.visit(seen.append))
      self.assertEqual(len(seen), 1)
      self.assertIs(seen[0], held)
    counter = _Counter()
    QEventLoopLocker(None).visit(counter)
    self.assertEqual(counter.calls, [])
    first, second = QEventLoopLocker(loop), QEventLoopLocker(thread)
    first.swap(second)
    seen = []
    first.visit(seen.append)
    second.visit(seen.append)
    self.assertIs(seen[0], thread)
    self.assertIs(seen[1], loop)

    def fail(held: Any) -> None:
      raise KeyError(type(held).__name__)

    with self.assertRaises(KeyError):
      first.visit(fail)
    for wrong in ((5,), (None,), ()):
      with self.assertRaises(DispatchException):
        first.visit(*wrong)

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

  def test_emplaced_results(self) -> None:
    """A result made of the arguments, of the class that comes last:
    Python's own types, value classes of Qt by their constructors, and
    a QObject by its address."""
    from cutienator.QtCore import QPoint, QtPrivate, QTimer, QUrl, QVariant
    store = QtPrivate.ResultStoreBase()
    self.assertEqual(store.emplaceResult(0, 41, int), 0)
    self.assertEqual(store.emplaceResult(0, 42, int), -1)
    self.assertEqual(store.emplaceResult(-1, int), 1)
    first = self._orSkip(lambda: store.resultAt(0).value(int))
    self.assertEqual(first, 41)
    self.assertEqual(store.resultAt(1).value(int), 0)
    store.clear(int)
    for given, cls, value in (
        ((), int, 0), ((True,), int, 1), ((2.0,), int, 2),
        ((-2 ** 31,), int, -2 ** 31), ((), float, 0.0), ((5,), float, 5.0),
        ((), bool, False), ((1,), bool, True), ((), str, ''),
        (('x',), str, 'x'), ((b'ab',), str, 'ab'), ((), bytes, b''),
        (('ab',), bytes, b'ab'), ((), list, []),
        ((['a', 1],), list, ['a', 1]), ((), dict, {}),
        (({'a': 1},), dict, {'a': 1})):
      self.assertEqual(store.emplaceResult(0, *given, cls), 0)
      found = store.resultAt(0).value(cls)
      self.assertIs(type(found), cls)
      self.assertEqual(found, value)
      store.clear(cls)
    self.assertEqual(store.emplaceResult(0, 'http://a.b/c', QUrl), 0)
    found = store.resultAt(0).value(QUrl)
    self.assertEqual(found.toString(), 'http://a.b/c')
    store.clear(QUrl)
    store.emplaceResult(0, QUrl)
    self.assertEqual(store.resultAt(0).value(QUrl).toString(), '')
    store.clear(QUrl)
    store.emplaceResult(0, 3, 4, QPoint)
    self.assertEqual(store.resultAt(0).value(QPoint).y(), 4)
    store.clear(QPoint)
    store.emplaceResult(0, 5, QVariant)
    self.assertEqual(store.resultAt(0).value(QVariant).value(), 5)
    store.clear(QVariant)
    timer = QTimer()
    self.assertEqual(store.emplaceResult(0, timer, QTimer), 0)
    self.assertIs(store.resultAt(0).value(QTimer), timer)
    store.clear(QTimer)
    self.assertEqual(store.count(), 0)

  def test_emplaced_refusals(self) -> None:
    """No class last, arguments that make no value of the class, a new
    QObject in the store, and a number C++'s 'int' cannot hold: refused
    before anything is added."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QPoint, QtPrivate, QTimer, QUrl
    store = QtPrivate.ResultStoreBase()
    timer = QTimer()
    for wrong in ((0,), (0, 5), (0, None), (0, 2.5, int), (0, '5', int),
                  (0, 1, 2, int), (0, QTimer), (0, timer, QUrl),
                  (0, timer, timer, QTimer), (0, 5, quint8),
                  (0, 'a', 'b', 'c', QPoint), ('a', 5, int), (0, tuple),
                  (0, 2, bool)):
      with self.assertRaises(TypeError):
        store.emplaceResult(*wrong)
    for wrong in (2 ** 31, -2 ** 31 - 1, 2 ** 70):
      with self.assertRaises(OverflowError):
        store.emplaceResult(0, wrong, int)
    #  The index is an 'int' of C++: neither cut nor taken from a bool
    #  or a float.
    for wrong in (2 ** 31, 2 ** 32, -2 ** 31 - 1):
      with self.assertRaises(OverflowError):
        store.emplaceResult(wrong, 5, int)
    for wrong in (True, 0.0, 2.0, None):
      with self.assertRaises(TypeError):
        store.emplaceResult(wrong, 5, int)
    self.assertEqual(store.count(), 0)
    self.assertFalse(store.contains(0))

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

  def test_call_internal_writes_the_value(self) -> None:
    """What the function gives is written where Qt asked for it, as the
    class says: numbers, text, lists, enums, values of Qt, sized
    numbers, and a QObject by its address."""
    from cutienator.cute import qint16, quint8, quint64
    from cutienator.QtCore import QObject, Qt, QtPrivate, QTimer, QUrl
    for cls, value, name, wanted in (
        (int, 5, 'int', 5), (int, -2 ** 31, 'int', -2 ** 31),
        (int, True, 'int', 1), (int, 2.0, 'int', 2),
        (float, 2.5, 'double', 2.5), (float, 3, 'double', 3.0),
        (bool, True, 'bool', True), (bool, 0, 'bool', False),
        (str, 'hej', 'QString', 'hej'), (str, b'ab', 'QString', 'ab'),
        (bytes, b'\x00\xff', 'QByteArray', b'\x00\xff'),
        (list, [1, 'a', 2.5], 'QVariantList', [1, 'a', 2.5]),
        (list, ['a', 'b'], 'QVariantList', ['a', 'b']),
        (dict, {'a': [1]}, 'QVariantMap', {'a': [1]})):
      self.assertEqual(self._written(cls, value), (name, wanted))
    name, found = self._written(QUrl, QUrl('http://a.b/c'))
    self.assertEqual((name, found.toString()), ('QUrl', 'http://a.b/c'))
    self.assertEqual(self._written(Qt.Key, Qt.Key.Key_A)[0], 'Qt::Key')
    for cls, value, name in (
        (quint8, 200, 'uchar'), (quint8, quint8(7), 'uchar'),
        (quint64, 2 ** 64 - 1, 'qulonglong'), (qint16, -5, 'short')):
      self.assertEqual(self._written(cls, value, name), (name, int(value)))
    call = QtPrivate.FunctorCallBase.call_internal
    key = ctypes.c_int(0)
    call((ctypes.c_void_p * 1)(ctypes.addressof(key)),
         lambda: Qt.Key.Key_A, Qt.Key)
    self.assertEqual(key.value, Qt.Key.Key_A.value)
    flags = ctypes.c_int(0)
    both = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    call((ctypes.c_void_p * 1)(ctypes.addressof(flags)),
         lambda: both, Qt.AlignmentFlag)
    self.assertEqual(flags.value, both.value)
    slot = ctypes.c_void_p(0)
    argv = (ctypes.c_void_p * 1)(ctypes.addressof(slot))
    timer = QTimer()
    call(argv, lambda: timer, QTimer)
    self.assertIs(QObject._cuteAt(slot.value), timer)
    call(ctypes.addressof(argv), lambda: None, QObject)
    self.assertIsNone(slot.value)

  def test_call_internal_writes_nothing(self) -> None:
    """With None for the class, where the function gives None, and
    where Qt asked for no value, the function is called and nothing is
    written; what it raises is raised."""
    from cutienator.QtCore import QtPrivate
    call = QtPrivate.FunctorCallBase.call_internal
    counter = _Counter()
    self.assertIsNone(call(None, counter, None))
    self.assertIsNone(call(None, counter, type(None)))
    self.assertEqual(len(counter.calls), 2)
    number = ctypes.c_int(77)
    argv = (ctypes.c_void_p * 1)(ctypes.addressof(number))
    call(argv, counter, int)
    self.assertEqual((number.value, len(counter.calls)), (77, 3))
    call((ctypes.c_void_p * 1)(None), lambda: counter() or 5, int)
    self.assertEqual((number.value, len(counter.calls)), (77, 4))
    call(argv, lambda: 12, int)
    self.assertEqual(number.value, 12)

    def fail() -> int:
      raise KeyError('raised by the function')

    with self.assertRaises(KeyError):
      call(argv, fail, int)
    self.assertEqual(number.value, 12)

  def test_call_internal_refusals(self) -> None:
    """What is no value of the class, a number C++ cannot hold, a class
    Qt has no type for, and no array where one is read: refused, and
    nothing written."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, Qt, QtPrivate, QTimer, QUrl
    call = QtPrivate.FunctorCallBase.call_internal
    number = ctypes.c_int(77)
    argv = (ctypes.c_void_p * 1)(ctypes.addressof(number))
    for cls, value in ((int, 2.5), (int, 'a'), (quint8, 'a'), (float, 'a'),
                       (str, 5), (list, (1, 2)), (QUrl, 'http://a'),
                       (QTimer, QObject()), (Qt.Key, 65),
                       (Qt.Key, Qt.AlignmentFlag.AlignLeft), (tuple, (1,)),
                       (object, 1), (bool, 2)):
      with self.assertRaises(TypeError):
        call(argv, lambda: value, cls)
    for cls, value in ((int, 2 ** 31), (int, -2 ** 31 - 1), (quint8, 256),
                       (quint8, -1), (list, [2 ** 70]),
                       (dict, {'a': 2 ** 70})):
      with self.assertRaises(OverflowError):
        call(argv, lambda: value, cls)
    with self.assertRaises(TypeError):
      call(None, lambda: 5, int)
    for wrong in ((argv, 5, int), (argv, lambda: 5), (argv, lambda: 5, 5)):
      with self.assertRaises(DispatchException):
        call(*wrong)
    self.assertEqual(number.value, 77)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtPrivate.BindingFunctionVTable.createFor   # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_binding_table_typed(self) -> None:
    """A binding Qt makes of a function of Python by the table of its
    class: Qt calls it at once and again when a property it read
    changes, for a whole number, a bool, text and an enum."""
    from cutienator.QtCore import QBindable, Qt, QtPrivate, QTimer
    fast, slow = QTimer(), QTimer()
    fast.setInterval(25)

    def tenfold() -> int:
      return fast.interval() * 10

    create = QtPrivate.BindingFunctionVTable.createFor
    table = create(type(tenfold), int)
    self.assertIsInstance(table, QtPrivate.BindingFunctionVTable)
    self.assertEqual(table.size, ctypes.sizeof(ctypes.c_void_p))
    self.assertIs(create(type(tenfold), int), table)
    self.assertIsNot(create(type(tenfold), bool), table)
    slow.bindableInterval().setBinding(self._binding(tenfold, int, int))
    self.assertEqual(slow.interval(), 250)
    self.assertTrue(slow.bindableInterval().hasBinding())
    fast.setInterval(30)
    self.assertEqual(slow.interval(), 300)
    timer = QTimer()
    for name, cls, function, read, wanted in (
        ('singleShot', bool, lambda: True, timer.isSingleShot, True),
        ('timerType', Qt.TimerType, lambda: Qt.TimerType.PreciseTimer,
         timer.timerType, Qt.TimerType.PreciseTimer),
        ('objectName', str, lambda: 'named', timer.objectName, 'named')):
      QBindable(timer, name).setBinding(self._binding(function, cls, cls))
      self.assertEqual(read(), wanted)
    counter = _Counter()
    counted = QTimer()
    counted.setInterval(4)
    with self.assertRaises(TypeError):
      #  A callable object giving None, where Qt needs an int.
      counted.bindableInterval().setBinding(
          self._binding(counter, int, int))
    self.assertEqual(counted.interval(), 4)
    self.assertEqual(counter.calls, [()])
    with self.assertRaises(TypeError):
      #  The table of a float for a property that holds an int: C++
      #  would write eight bytes where four are.
      counted.bindableInterval().setBinding(
          self._binding(lambda: 2.5, int, float))
    self.assertEqual(counted.interval(), 4)

  def test_binding_table_of_objects(self) -> None:
    """A property holding a QObject holds its address: the table writes
    the address of the object the function gives, says so only where it
    changed, and refuses a property that holds no QObject."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QMetaType, QObject, QtPrivate

    def addressOf(metaType: Any) -> Any:
      """Gives the one address a QMetaType is, as C++ hands one over."""
      held = metaType.uglySide.getAddress()
      return ctypes.c_void_p.from_address(held).value

    target = QObject()
    given = [target]

    def give() -> Any:
      return given[0]

    create = QtPrivate.BindingFunctionVTable.createFor
    table = create(type(give), QObject)
    #  Qt's table, as C lays it out: its first address is the function
    #  evaluating a binding, called here as Qt calls it; its last number
    #  the size of a functor.
    laidOut = (ctypes.c_void_p * 4).from_address(table.uglySide.getAddress())
    self.assertEqual(laidOut[3], ctypes.sizeof(ctypes.c_void_p))
    shape = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
    evaluate = shape(laidOut[0])
    functor = ctypes.py_object(give)
    place = ctypes.c_void_p(None)
    star = addressOf(QMetaType(QMetaType.Type.QObjectStar.value))
    where = (ctypes.addressof(place), ctypes.addressof(functor))
    self.assertTrue(evaluate(star, *where))
    self.assertIs(QObject._cuteAt(place.value), target)
    self.assertFalse(evaluate(star, *where))
    given[0] = None
    self.assertTrue(evaluate(star, *where))
    self.assertIsNone(place.value)
    self.assertFalse(evaluate(addressOf(QMetaType.fromType(int)), *where))
    with self.assertRaises(TypeError):
      Rituals._raiseKept()
    self.assertIsNone(place.value)

  def test_binding_table_untyped(self) -> None:
    """Qt's untyped form: the function is handed the QMetaType of the
    property and its data, writes the value itself and says whether it
    changed it."""
    from cutienator.QtCore import QMetaType, QtPrivate, QTimer
    from cutienator.QtCore import QUntypedPropertyData
    seen = []

    def write(metaType: Any, data: Any) -> bool:
      seen.append((type(metaType), metaType.name(), type(data)))
      there = ctypes.c_int.from_address(data.uglySide.getAddress())
      if there.value == 777:
        return False
      there.value = 777
      return True

    table = QtPrivate.BindingFunctionVTable.createFor(type(write))
    self.assertEqual(table.size, ctypes.sizeof(ctypes.c_void_p))
    timer = QTimer()
    timer.bindableInterval().setBinding(self._binding(write, int))
    self.assertEqual(timer.interval(), 777)
    self.assertEqual(seen[0], (QMetaType, 'int', QUntypedPropertyData))
    other = QTimer()
    other.setInterval(5)
    with self.assertRaises(TypeError):
      #  The untyped function has to say True or False.
      other.bindableInterval().setBinding(
          self._binding(lambda metaType, data: None, int))
    self.assertEqual(other.interval(), 5)

  def test_binding_table_lifetime_and_refusals(self) -> None:
    """Python holds the function as long as Qt keeps the binding, and
    lets go when Qt removes it; what the function raises is raised where
    Python was; a class that cannot be called, and one Qt has no type
    for, are refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QtPrivate, QTimer

    class Five:
      """Gives five."""

      def __call__(self) -> int:
        return 5

    five = Five()
    held = weakref.ref(five)
    binding = self._binding(five, int, int)
    del five
    gc.collect()
    self.assertIsNotNone(held())
    timer = QTimer()
    timer.bindableInterval().setBinding(binding)
    del binding
    gc.collect()
    self.assertEqual(timer.interval(), 5)
    self.assertIsNotNone(held())
    timer.setInterval(9)
    gc.collect()
    self.assertIsNone(held())
    self.assertEqual(timer.interval(), 9)

    def fail() -> int:
      raise ValueError('raised by the binding')

    failing = QTimer()
    failing.setInterval(3)
    with self.assertRaises(ValueError):
      failing.bindableInterval().setBinding(self._binding(fail, int, int))
    self.assertEqual(failing.interval(), 3)
    create = QtPrivate.BindingFunctionVTable.createFor
    for wrong in ((int,), (int, int), (type(fail), tuple),
                  (type(fail), object)):
      with self.assertRaises(TypeError):
        create(*wrong)
    for wrong in ((5,), (type(fail), 5), (), (fail,)):
      with self.assertRaises(DispatchException):
        create(*wrong)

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

    class Asked(QCoreApplication):
      """Notes what 'nativeInterface' asks, and makes no application:
      only its functions are used, on the application there is."""

      def resolveInterface(self, name: str, revision: int) -> Any:
        asked.append((name, revision))
        return None

    class QAndroidApplication:
      """Stands for Qt's interface of that name."""
      __qt_class__ = 'QNativeInterface::QAndroidApplication'

      @classmethod
      def _cuteAt(cls, address: Any) -> Any:
        return address

    made = Asked.__new__(Asked)
    self.assertIsNone(
        QCoreApplication.nativeInterface(made, QAndroidApplication))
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
    failing.start()
    with self.assertRaises(IndexError):
      failing.wait(10000)
    self.assertTrue(failing.wait(10000))
    self._remove(failing)
    for wrong in ((lambda one: None,), (lambda: None, 1), (5,), (None,), ()):
      with self.assertRaises(TypeError):
        QThread.create(*wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Left as stubs  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_templates_over_a_future_stay_stubs(self) -> None:
    """Qt's templates over a QFuture, which has no cute class yet, say
    so when called."""
    from cutienator.QtCore import QFutureInterfaceBase, QtPrivate
    with self.assertRaises(NotImplementedError):
      QFutureInterfaceBase.get(None)
    with self.assertRaises(NotImplementedError):
      QtPrivate.UnwrapHandler.unwrapImpl(None)
