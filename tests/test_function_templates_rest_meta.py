"""
TestFunctionTemplatesRestMeta tests the templates of Qt's meta-object
classes written by hand on 2026-12-06: 'QVariant.emplace' (on Qt's
public 'swap' and 'data' since 2026-12-08) and 'fromStdVariant',
'QMetaMethod.fromSignal', 'QMetaObject.invokeMethod' with a function (on
Qt's public template since 2026-12-08) and the two functions of
'QtMetaTypePrivate.QPairVariantInterfaceImpl'. (The tests of Qt's
private 'registerConverterImpl', 'registerMutableViewImpl' and
'value_helper' went with them on 2026-12-08.) They run against the real
target files. Where a check stands on a ritual the target files here do
not have yet (one written by hand on 2026-12-06), it is skipped, saying
so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import threading
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _ReturnPlace(ctypes.Structure):
  """Qt's QMetaMethodReturnArgument as C lays it out: the type of a
  value, the name of the type, and where the value is."""
  _fields_ = [
      ('metaType', ctypes.c_void_p), ('name', ctypes.c_char_p),
      ('data', ctypes.c_void_p)]


class TestFunctionTemplatesRestMeta(BaseTest):
  """The templates of the meta-object classes, written by hand."""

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

  @staticmethod
  def _placeIn(box: Any) -> Tuple[Any, Any]:
    """Gives a QMetaMethodReturnArgument naming the value a QVariant
    holds as the place for what a function gives, by the name of its type
    and its address, as 'qReturnArg' does, with the memory it stands in,
    which the caller keeps. The cute class cannot write its 'data' yet, so
    the test lays it out as C does; its 'metaType', a private type of Qt,
    is left empty."""
    from cutienator.QtCore import QMetaMethodReturnArgument
    raw = _ReturnPlace(None, box.typeName().encode(), box.data())
    return raw, QMetaMethodReturnArgument._cuteAt(ctypes.addressof(raw))

  @staticmethod
  def _held() -> dict:
    """Gives the functions 'invokeMethod' holds for Qt, by key, which
    its module keeps; none before its first call."""
    import cutienator.QtCore._q_meta_object as module
    state = vars(module).get('__invoke_functions__', None)
    return dict() if state is None else state[0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaEnum.value_helper   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QVariant.emplace   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_refuse_unsuitable(self) -> None:
    """A class a QVariant can hold gives nothing; one Qt has no QMetaType
    of is refused."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, QPoint, QTimer, QVariant, Qt
    box = QVariant(5)
    for cls in (bool, int, float, str, bytes, list, dict, quint8, QPoint,
                QVariant, Qt.Orientation, QObject, QTimer):
      self.assertIsNone(box._refuseUnsuitable(cls))
    with self.assertRaises(TypeError):
      box._refuseUnsuitable(object)
    with self.assertRaises(TypeException):
      box._refuseUnsuitable(5)
    with self.assertRaises(TypeError):
      box._refuseUnsuitable()

  def test_emplace_values_of_python(self) -> None:
    """A new value of each type Python has as its own, of nothing and of
    one value; a number comes back in place."""
    from cutienator.QtCore import QVariant
    box = QVariant('before')
    whole = box.emplace(7, int)
    self.assertEqual((box.typeName(), box.value()), ('int', 7))
    self.assertFalse(box.isNull())
    whole.value = 9
    self.assertEqual(box.value(), 9)
    self.assertEqual(box.emplace(int).value, 0)
    self.assertEqual((box.typeName(), box.value()), ('int', 0))
    self.assertEqual(box.emplace(True, int).value, 1)
    self.assertEqual(box.emplace(-2 ** 31, int).value, -2 ** 31)
    self.assertEqual(box.emplace(2.5, float).value, 2.5)
    self.assertEqual((box.typeName(), box.value()), ('double', 2.5))
    self.assertEqual(box.emplace(3, float).value, 3.0)
    self.assertEqual(box.emplace(float).value, 0.0)
    self.assertIs(box.emplace(1, bool).value, True)
    self.assertEqual((box.typeName(), box.value()), ('bool', True))
    self.assertIs(box.emplace(bool).value, False)
    self.assertEqual(box.emplace('text', str), 'text')
    self.assertEqual((box.typeName(), box.value()), ('QString', 'text'))
    self.assertEqual(box.emplace(str), '')
    self.assertEqual(box.typeName(), 'QString')
    self.assertEqual(box.emplace(b'by', bytes), b'by')
    self.assertEqual((box.typeName(), box.value()), ('QByteArray', b'by'))
    self.assertEqual(box.emplace(['a', 'b'], list), ['a', 'b'])
    self.assertEqual(box.typeName(), 'QVariantList')
    self.assertEqual(box.emplace([1, 'b', 2.5], list), [1, 'b', 2.5])
    self.assertEqual(box.emplace(list), [])
    self.assertEqual(box.emplace({'k': 1}, dict), {'k': 1})
    self.assertEqual(box.typeName(), 'QVariantMap')
    self.assertEqual(box.value(), {'k': 1})

  def test_emplace_sized_numbers_and_enums(self) -> None:
    """A sized number is the number of C++ of its width; an enum is
    made of one member of it."""
    from cutienator.cute import qint64, quint8, quint32
    from cutienator.QtCore import QVariant, Qt
    box = QVariant()
    small = box.emplace(200, quint8)
    self.assertEqual((box.typeName(), box.value()), ('uchar', 200))
    small.value = 201
    self.assertEqual(box.value(), 201)
    self.assertEqual(box.emplace(2 ** 40, qint64).value, 2 ** 40)
    self.assertEqual(box.typeName(), 'qlonglong')
    self.assertEqual(box.emplace(quint32).value, 0)
    self.assertEqual(box.typeName(), 'uint')
    turned = box.emplace(Qt.Orientation.Vertical, Qt.Orientation)
    self.assertEqual(box.typeName(), 'Qt::Orientation')
    self.assertEqual(turned.value, Qt.Orientation.Vertical.value)
    self.assertEqual(box.value(Qt.Orientation), Qt.Orientation.Vertical)
    self.assertEqual(box.emplace(Qt.Orientation).value, 0)
    joined = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    self.assertEqual(box.emplace(joined, Qt.AlignmentFlag).value, 33)
    self.assertEqual(box.value(int), 33)

  def test_emplace_values_of_qt(self) -> None:
    """A value of a class of Qt is made by its own constructors and
    comes back in place; a QVariant may hold a QVariant."""
    from cutienator.QtCore import QPoint, QRect, QUrl, QVariant
    box = QVariant('before')
    point = box.emplace(3, 4, QPoint)
    self.assertEqual(box.typeName(), 'QPoint')
    self.assertEqual((box.value().x(), box.value().y()), (3, 4))
    point.setX(11)
    self.assertEqual(box.value().x(), 11)
    self.assertEqual(box.emplace(QPoint).isNull(), True)
    self.assertEqual(box.emplace(1, 2, 3, 4, QRect).width(), 3)
    self.assertEqual(box.typeName(), 'QRect')
    self.assertEqual(
        box.emplace('https://a.b/c', QUrl).toString(), 'https://a.b/c')
    self.assertEqual(box.value().host(), 'a.b')
    inner = box.emplace(QVariant(5), QVariant)
    self.assertEqual(box.typeName(), 'QVariant')
    self.assertEqual((inner.typeName(), inner.value()), ('int', 5))
    #  A value in the box itself is copied before the box lets go of it.
    point = box.emplace(3, 4, QPoint)
    again = box.emplace(point, QPoint)
    self.assertEqual((again.x(), again.y()), (3, 4))

  def test_emplace_memory(self) -> None:
    """A value too large to lie inside the box has memory of its own:
    another box sharing it keeps the old value. (Qt's private way of
    putting the new value in the memory the box has is not Qt's public
    API, so where the value lies is not asked.)"""
    from cutienator.QtCore import QLineF, QRectF, QVariant
    box = QVariant()
    box.emplace(1, 2, 3, 4, QLineF)
    other = QVariant(box)
    #  The copy is made at its first use: now, before the box changes.
    self.assertEqual(other.typeName(), 'QLineF')
    self.assertFalse(box.isDetached())
    rect = box.emplace(5, 6, 7, 8, QRectF)
    self.assertEqual((rect.x(), rect.width()), (5.0, 7.0))
    self.assertEqual(other.typeName(), 'QLineF')
    self.assertEqual(other.value().x1(), 1.0)
    self.assertEqual((box.typeName(), box.value().height()), ('QRectF', 8.0))
    self.assertTrue(box.isDetached())
    line = box.emplace(9, 8, 7, 6, QLineF)
    self.assertEqual((line.x1(), box.value().y2()), (9.0, 6.0))
    self.assertFalse(box.isNull())

  def test_emplace_objects(self) -> None:
    """A QObject class stands for the address of an object, as the box
    'fromValue' makes of one holds it."""
    from cutienator.QtCore import QObject, QTimer, QVariant
    timer = QTimer()
    box = QVariant(5)
    place = box.emplace(timer, QTimer)
    self.assertEqual(box.typeName(), 'QObject*')
    self.assertEqual(place.value, timer._addressAs('QObject'))
    self.assertIs(box.value(), timer)
    self.assertIs(box.value(QTimer), timer)
    self.assertIsNone(box.emplace(None, QObject).value)
    self.assertEqual(box.typeName(), 'QObject*')
    self.assertIsNone(box.value())
    self.assertIsNone(box.emplace(QTimer).value)

  def test_emplace_refused(self) -> None:
    """What the C++ compiler refuses is refused before C++, and the box
    keeps what it held."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, QPoint, QTimer, QVariant, Qt
    box = QVariant()
    box.emplace(3, 4, QPoint)
    refused = (
        (TypeError, (5,)), (TypeError, ()), (TypeError, ('a', QPoint)),
        (TypeError, (1, 2, 3, QPoint)), (TypeError, ('5', int)),
        (TypeError, (2.5, int)), (TypeError, (1, 2, int)),
        (OverflowError, (2 ** 31, int)), (OverflowError, (300, quint8)),
        (OverflowError, (-1, quint8)), (TypeError, (2.5, quint8)),
        (TypeError, ('1', float)), (TypeError, (5, str)),
        (TypeError, ('a', 'b', str)), (TypeError, ('a', bytes)),
        (TypeError, ((1, 2), list)), (TypeError, ({1: 2}, dict)),
        (TypeError, (2, Qt.Orientation)),
        (TypeError, (Qt.AlignmentFlag.AlignLeft, Qt.Orientation)),
        (TypeError, (QObject(), QTimer)), (TypeError, (5, QTimer)),
        (TypeError, (object,)), (TypeError, (5, object)),
    )
    for error, args in refused:
      with self.assertRaises(error, msg=repr(args)):
        box.emplace(*args)
      self.assertEqual(box.typeName(), 'QPoint', msg=repr(args))
      self.assertEqual(box.value().x(), 3, msg=repr(args))

  def test_from_std_variant(self) -> None:
    """The value a std::variant holds is the value itself; None is the
    one that holds nothing."""
    from cutienator.QtCore import QPoint, QTimer, QVariant
    self.assertEqual(QVariant.fromStdVariant(7).typeName(), 'int')
    self.assertEqual(QVariant.fromStdVariant(7).value(), 7)
    self.assertEqual(QVariant.fromStdVariant(2.5).typeName(), 'double')
    self.assertEqual(QVariant.fromStdVariant('a').typeName(), 'QString')
    self.assertEqual(QVariant.fromStdVariant(b'a').value(), b'a')
    point = QVariant.fromStdVariant(QPoint(3, 4))
    self.assertEqual((point.typeName(), point.value().y()), ('QPoint', 4))
    timer = QTimer()
    self.assertIs(QVariant.fromStdVariant(timer).value(), timer)
    empty = QVariant.fromStdVariant(None)
    self.assertFalse(empty.isValid())
    self.assertEqual(QVariant.fromStdVariant(True).typeName(), 'bool')
    #  As 'fromValue', any object of Python since the ledger's P221.
    thing = object()
    self.assertIs(QVariant.fromStdVariant(thing).value(), thing)
    with self.assertRaises(TypeError):
      QVariant.fromStdVariant()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaType.registerConverterImpl, registerMutableViewImpl  # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaMethod.fromSignal   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_from_signal_of_qt(self) -> None:
    """The signal of a cute class, read through the class, a class built
    on it or an object, is the method Qt's meta-object has for it."""
    from cutienator.QtCore import QAbstractItemModel, QMetaMethod, QObject
    from cutienator.QtCore import QProcess, QTimer
    timer = QTimer()
    found = QMetaMethod.fromSignal(QTimer.timeout)
    self.assertTrue(found.isValid())
    self.assertEqual(bytes(found.methodSignature()), b'timeout()')
    self.assertEqual(found.methodType(), QMetaMethod.MethodType.Signal)
    self.assertEqual(found.enclosingMetaObject().className(), 'QTimer')
    meta = timer.metaObject()
    self.assertEqual(found, meta.method(meta.indexOfSignal('timeout()')))
    self.assertEqual(QMetaMethod.fromSignal(timer.timeout), found)
    #  A signal the class has from the one it is built on, and the full
    #  form where Qt makes a second one of a default argument.
    gone = QMetaMethod.fromSignal(QTimer.destroyed)
    self.assertEqual(bytes(gone.methodSignature()), b'destroyed(QObject*)')
    self.assertEqual(gone.enclosingMetaObject().className(), 'QObject')
    self.assertEqual(QMetaMethod.fromSignal(QObject.destroyed), gone)
    named = QMetaMethod.fromSignal(timer.objectNameChanged)
    self.assertEqual(
        bytes(named.methodSignature()), b'objectNameChanged(QString)')
    changed = QMetaMethod.fromSignal(QAbstractItemModel.dataChanged)
    self.assertEqual(
        bytes(changed.methodSignature()),
        b'dataChanged(QModelIndex,QModelIndex,QList<int>)')
    finished = QMetaMethod.fromSignal(QProcess.finished)
    self.assertEqual(
        bytes(finished.methodSignature()),
        b'finished(int,QProcess::ExitStatus)')

  def test_from_signal_of_a_program(self) -> None:
    """A signal a class of a program declares is found in the
    meta-object made for that class; of several forms, the first."""
    from cutienator.cute import Signal
    from cutienator.QtCore import QMetaMethod, QObject
    from worktoy.dispatch import overload

    class Counter(QObject):
      """A QObject with signals of its own."""
      changed = Signal(int)
      derp = Signal()

      @derp.connect
      @overload(int, int)
      def derpSlot(self, a: int, b: int) -> None:
        """Takes two."""

      @derp.connect
      @overload(int)
      def derpSlot(self, a: int) -> None:
        """Takes one."""

    class Later(Counter):
      """Built on it, with nothing of its own."""

    found = QMetaMethod.fromSignal(Counter.changed)
    self.assertEqual(bytes(found.methodSignature()), b'changed(qlonglong)')
    self.assertEqual(found.enclosingMetaObject().className(), 'Counter')
    counter = Later()
    meta = counter.metaObject()
    self.assertEqual(
        found, meta.method(meta.indexOfSignal('changed(qlonglong)')))
    self.assertEqual(QMetaMethod.fromSignal(Later.changed), found)
    self.assertEqual(QMetaMethod.fromSignal(counter.changed), found)
    first = QMetaMethod.fromSignal(Counter.derp)
    self.assertEqual(
        bytes(first.methodSignature()), b'derp(qlonglong,qlonglong)')

  def test_from_signal_refused(self) -> None:
    """What is no signal, and a signal in no class of Qt, is refused."""
    from cutienator.cute import Signal
    from cutienator.QtCore import QMetaMethod, QObject

    class Plain:
      """No QObject."""
      ping = Signal(int)

    with self.assertRaises(TypeException):
      QMetaMethod.fromSignal(QObject.deleteLater)
    with self.assertRaises(TypeException):
      QMetaMethod.fromSignal(None)
    with self.assertRaises(TypeException):
      QMetaMethod.fromSignal('timeout()')
    with self.assertRaises(TypeError):
      QMetaMethod.fromSignal(Signal(int))
    with self.assertRaises(TypeError):
      QMetaMethod.fromSignal(Plain.ping)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtMetaTypePrivate.QPairVariantInterfaceImpl  # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaObject.invokeMethod with a function  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_invoke_at_once(self) -> None:
    """Qt calls the function before the call returns, with each argument
    as Python has it, and Python lets go of the function after."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QMetaMethodReturnArgument, QMetaObject
    from cutienator.QtCore import QObject, QPoint, QVariant, Qt
    invoke = QMetaObject.invokeMethod
    direct = Qt.ConnectionType.DirectConnection
    receiver, nowhere, seen = QObject(), QMetaMethodReturnArgument(), []
    done = self._orSkip(lambda: invoke(
        receiver, lambda *given: seen.append(given), direct, nowhere,
        1, 2.5, 'text', True, b'by', [1, 'a'], {'k': 2}, quint8(200),
        2 ** 40, QPoint(3, 4), receiver, QVariant('boxed'), ['x', 'y']))
    self.assertTrue(done)
    given = seen.pop()
    self.assertEqual(
        given[:9],
        (1, 2.5, 'text', True, b'by', [1, 'a'], {'k': 2}, 200, 2 ** 40))
    self.assertIs(type(given[3]), bool)
    self.assertIs(type(given[7]), quint8)
    self.assertIsInstance(given[9], QPoint)
    self.assertEqual((given[9].x(), given[9].y()), (3, 4))
    self.assertIs(given[10], receiver)
    self.assertIsInstance(given[11], QVariant)
    self.assertEqual(given[11].value(), 'boxed')
    self.assertEqual(given[12], ['x', 'y'])
    links = self._held()
    self.assertEqual(len(links), 0)
    self.assertTrue(invoke(
        receiver, lambda: seen.append('none'), direct, nowhere))
    auto = Qt.ConnectionType.AutoConnection
    self.assertTrue(invoke(
        receiver, lambda word: seen.append(word), auto, nowhere, 'auto'))
    self.assertEqual(seen, ['none', 'auto'])
    self.assertFalse(invoke(None, seen.append, direct, nowhere, 'never'))
    self.assertEqual(seen, ['none', 'auto'])
    self.assertEqual(len(links), 0)

  def test_invoke_later(self) -> None:
    """A queued call is made from the loop of events, with the copies
    Qt made when it was asked; the function is held until then, and let
    go without a call where Qt takes the call back."""
    from cutienator.QtCore import QCoreApplication, QMetaObject, QObject
    from cutienator.QtCore import QMetaMethodReturnArgument, QPoint, Qt
    invoke = QMetaObject.invokeMethod
    queued = Qt.ConnectionType.QueuedConnection
    receiver, nowhere, seen = QObject(), QMetaMethodReturnArgument(), []
    point = QPoint(1, 1)
    done = self._orSkip(lambda: invoke(
        receiver, lambda given, number: seen.append((given.x(), number)),
        queued, nowhere, point, 7))
    self.assertTrue(done)
    links = self._held()
    self.assertEqual((seen, len(links)), ([], 1))
    point.setX(99)
    self.app.processEvents()
    self.assertEqual((seen, len(links)), ([(1, 7)], 0))

    class Called:
      """A function of its own class, so it can be watched."""

      def __call__(self) -> None:
        """Notes the call."""
        seen.append('called')

    function = Called()
    watch = weakref.ref(function)
    self.assertTrue(invoke(receiver, function, queued, nowhere))
    del function
    gc.collect()
    self.assertIsNotNone(watch())
    self.app.processEvents()
    gc.collect()
    self.assertIsNone(watch())
    self.assertEqual(seen.pop(), 'called')
    #  Qt takes back what waits for the object, as it does when the
    #  object is removed: no call, and the function is let go.
    function = Called()
    watch = weakref.ref(function)
    self.assertTrue(invoke(receiver, function, queued, nowhere))
    del function
    self.assertEqual(len(links), 1)
    QCoreApplication.removePostedEvents(receiver)
    gc.collect()
    self.assertIsNone(watch())
    self.assertEqual(len(links), 0)
    self.app.processEvents()
    self.assertEqual(seen, [(1, 7)])

  def test_invoke_raising(self) -> None:
    """What the function raises is raised where Python was: at the call
    made at once, and where the events are run for a later one."""
    from cutienator.QtCore import QMetaMethodReturnArgument, QMetaObject
    from cutienator.QtCore import QObject, Qt
    invoke = QMetaObject.invokeMethod
    receiver, nowhere = QObject(), QMetaMethodReturnArgument()

    def failing() -> None:
      """Raises."""
      raise ZeroDivisionError('inside the function')

    try:
      invoke(receiver, failing, Qt.ConnectionType.DirectConnection, nowhere)
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])
    except ZeroDivisionError:
      pass
    else:
      self.fail('the exception vanished')
    self.assertTrue(invoke(
        receiver, failing, Qt.ConnectionType.QueuedConnection, nowhere))
    with self.assertRaises(ZeroDivisionError):
      self.app.processEvents()
    self.assertEqual(len(self._held()), 0)

  def test_invoke_giving_back(self) -> None:
    """What the function gives is put where 'ret' says, as the type it
    names; what does not fit is raised and the place keeps its value."""
    from cutienator.QtCore import QMetaObject, QObject, QPoint, QVariant, Qt
    invoke = QMetaObject.invokeMethod
    direct = Qt.ConnectionType.DirectConnection
    receiver = QObject()
    box = QVariant('before')
    raw, place = self._placeIn(box)
    done = self._orSkip(lambda: invoke(
        receiver, lambda number: 'got %d' % number, direct, place, 5))
    self.assertTrue(done)
    self.assertEqual(box.value(), 'got 5')
    box = QVariant(0)
    raw, place = self._placeIn(box)
    self.assertTrue(invoke(receiver, lambda: 41 + 1, direct, place))
    self.assertEqual((box.typeName(), box.value()), ('int', 42))
    with self.assertRaises(OverflowError):
      invoke(receiver, lambda: 2 ** 40, direct, place)
    with self.assertRaises(TypeError):
      invoke(receiver, lambda: 2.7, direct, place)
    with self.assertRaises(TypeError):
      invoke(receiver, lambda: QPoint(1, 2), direct, place)
    with self.assertRaises(TypeError):
      invoke(receiver, lambda: None, direct, place)
    self.assertEqual((box.typeName(), box.value()), ('int', 42))
    box = QVariant.fromValue(QPoint(0, 0))
    raw, place = self._placeIn(box)
    self.assertTrue(invoke(receiver, lambda: QPoint(8, 9), direct, place))
    self.assertEqual((box.value().x(), box.value().y()), (8, 9))
    #  A number for a number of C++ is written as C has it.
    box = QVariant(0.0)
    raw, place = self._placeIn(box)
    self.assertTrue(invoke(receiver, lambda: 2 ** 80, direct, place))
    self.assertEqual(box.value(), float(2 ** 80))
    with self.assertRaises(OverflowError):
      invoke(receiver, lambda: 10 ** 400, direct, place)
    box = QVariant(False)
    raw, place = self._placeIn(box)
    self.assertTrue(invoke(receiver, lambda: 1, direct, place))
    self.assertIs(box.value(), True)
    with self.assertRaises(OverflowError):
      invoke(receiver, lambda: 5, direct, place)
    #  Qt makes no later call that names a place, and says so.
    queued = Qt.ConnectionType.QueuedConnection
    self.assertFalse(invoke(receiver, lambda: QPoint(1, 1), queued, place))
    self.assertEqual(len(self._held()), 0)

  def test_invoke_in_another_thread(self) -> None:
    """The function runs in the thread the object lives in; a blocking
    call waits for it and takes what it gives."""
    from cutienator.QtCore import QMetaMethodReturnArgument, QMetaObject
    from cutienator.QtCore import QObject, QThread, QVariant, Qt
    invoke = QMetaObject.invokeMethod
    blocking = Qt.ConnectionType.BlockingQueuedConnection
    nowhere, here, seen = QMetaMethodReturnArgument(), QObject(), []
    self._orSkip(lambda: invoke(
        here, seen.clear, Qt.ConnectionType.DirectConnection, nowhere))
    thread, worker = QThread(), QObject()
    worker.moveToThread(thread)
    thread.start()
    try:
      main = threading.get_ident()
      self.assertTrue(invoke(
          worker, lambda number: seen.append(
              (threading.get_ident() != main, number)),
          blocking, nowhere, 3))
      self.assertEqual(seen, [(True, 3)])
      box = QVariant(0)
      raw, place = self._placeIn(box)
      self.assertTrue(invoke(
          worker, lambda left, right: left * right, blocking, place, 6, 7))
      self.assertEqual(box.value(), 42)
      ran = threading.Event()

      def later() -> None:
        """Notes the thread and says it ran."""
        seen.append(threading.get_ident() != main)
        ran.set()

      auto = Qt.ConnectionType.AutoConnection
      self.assertTrue(invoke(worker, later, auto, nowhere))
      self.assertTrue(ran.wait(10))
      self.assertIs(seen[-1], True)
    finally:
      thread.quit()
      thread.wait()
    self.assertEqual(len(self._held()), 0)

  def test_invoke_refused(self) -> None:
    """A function that does not take the arguments, an argument Qt has
    no value of and a call that would wait for itself are refused
    before C++; so nothing is held."""
    from cutienator.QtCore import QMetaMethodReturnArgument, QMetaObject
    from cutienator.QtCore import QObject, Qt
    invoke = QMetaObject.invokeMethod
    direct = Qt.ConnectionType.DirectConnection
    receiver, nowhere = QObject(), QMetaMethodReturnArgument()
    with self.assertRaises(TypeError):
      invoke(receiver, lambda one: None, direct, nowhere, 1, 2)
    with self.assertRaises(TypeError):
      invoke(receiver, lambda one, two: None, direct, nowhere, 1)
    with self.assertRaises(TypeError):
      invoke(receiver, lambda one: None, direct, nowhere, None)
    with self.assertRaises(TypeError):
      invoke(receiver, lambda one: None, direct, nowhere, object())
    with self.assertRaises(TypeException):
      invoke(receiver, 5, direct, nowhere)
    with self.assertRaises(DispatchException):
      invoke(5, print, direct, nowhere)
    with self.assertRaises(RuntimeError):
      invoke(receiver, lambda: None,
             Qt.ConnectionType.BlockingQueuedConnection, nowhere)
    self.assertEqual(len(self._held()), 0)
