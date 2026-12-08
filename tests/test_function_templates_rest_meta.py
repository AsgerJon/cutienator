"""
TestFunctionTemplatesRestMeta tests the templates of Qt's meta-object
classes written by hand on 2026-12-06: 'QVariant.emplace' with its inner
steps and 'fromStdVariant', the inner steps of 'QMetaType.registerConverter'
and 'registerMutableView', 'QMetaEnum.value_helper',
'QMetaMethod.fromSignal', 'QMetaObject.invokeMethod' with a function (on
Qt's public template since 2026-12-08) and the two functions of
'QtMetaTypePrivate.QPairVariantInterfaceImpl'. They run
against the real target files. Where a check stands on a ritual the target
files here do not have yet (one written by hand on 2026-12-06), it is
skipped, saying so: the four horsemen build them.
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

  def test_value_helper_as_qt_chooses(self) -> None:
    """With no mode, the value is the one 'value64' gives, for an enum
    with a sign, one without, and one with the top bit set."""
    from cutienator.QtCore import QMetaEnum, Qt
    from cutienator.QtNetwork import QAbstractSocket
    for cls in (QAbstractSocket.SocketError, Qt.WindowType, Qt.GestureType,
                Qt.Orientation):
      found = QMetaEnum.fromType(cls)
      self.assertGreater(found.keyCount(), 0)
      for index in range(found.keyCount()):
        self.assertEqual(found.value_helper(index), found.value64(index))

  def test_value_helper_modes(self) -> None:
    """The mode says how the 32 bits are read: with a sign below 0,
    without one at 0."""
    from cutienator.QtCore import QMetaEnum, Qt
    from cutienator.QtNetwork import QAbstractSocket
    errors = QMetaEnum.fromType(QAbstractSocket.SocketError)
    last = errors.keyCount() - 1
    self.assertEqual(errors.key(last), 'UnknownSocketError')
    self.assertEqual(errors.value(last), -1)
    self.assertEqual(errors.value_helper(last), 2 ** 64 - 1)
    self.assertEqual(errors.value_helper(last, -1), 2 ** 64 - 1)
    self.assertEqual(errors.value_helper(last, -64), 2 ** 64 - 1)
    self.assertEqual(errors.value_helper(last, 0), 2 ** 32 - 1)
    self.assertEqual(errors.value_helper(last, False), 2 ** 32 - 1)
    self.assertEqual(errors.value_helper(0, -1), errors.value(0))
    self.assertEqual(errors.value_helper(0, 0), errors.value(0))
    windows = QMetaEnum.fromType(Qt.WindowType)
    top = windows.keyCount() - 1
    self.assertEqual(windows.key(top), 'WindowFullscreenButtonHint')
    self.assertEqual(windows.value_helper(top), 2 ** 31)
    self.assertEqual(windows.value_helper(top, 0), 2 ** 31)
    self.assertEqual(windows.value_helper(top, -1), 2 ** 64 - 2 ** 31)

  def test_value_helper_refused(self) -> None:
    """A place with no key, all 64 bits of an enum of 32, and two modes
    are refused before C++."""
    from cutienator.QtCore import QMetaEnum, Qt
    found = QMetaEnum.fromType(Qt.Orientation)
    self.assertFalse(found.is64Bit())
    with self.assertRaises(IndexError):
      found.value_helper(found.keyCount())
    with self.assertRaises(IndexError):
      found.value_helper(-1)
    with self.assertRaises(IndexError):
      found.value_helper(found.keyCount(), 0)
    with self.assertRaises(IndexError):
      QMetaEnum().value_helper(0)
    with self.assertRaises(ValueError):
      found.value_helper(0, 64)
    with self.assertRaises(ValueError):
      found.value_helper(0, True)
    with self.assertRaises(DispatchException):
      found.value_helper(0, -1, 0)
    with self.assertRaises(DispatchException):
      found.value_helper('first')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QVariant.emplace   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_verify_suitable_for_emplace(self) -> None:
    """A class a QVariant can hold gives nothing; one Qt has no QMetaType
    of is refused."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, QPoint, QTimer, QVariant, Qt
    box = QVariant(5)
    for cls in (bool, int, float, str, bytes, list, dict, quint8, QPoint,
                QVariant, Qt.Orientation, QObject, QTimer):
      self.assertIsNone(box.verifySuitableForEmplace(cls))
    with self.assertRaises(TypeError):
      box.verifySuitableForEmplace(object)
    with self.assertRaises(TypeException):
      box.verifySuitableForEmplace(5)
    with self.assertRaises(TypeError):
      box.verifySuitableForEmplace()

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
    self.assertFalse(QVariant.fromStdVariantImpl(None).isValid())
    self.assertEqual(QVariant.fromStdVariantImpl(True).typeName(), 'bool')
    with self.assertRaises(TypeError):
      QVariant.fromStdVariant(object())
    with self.assertRaises(TypeError):
      QVariant.fromStdVariant()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaType.registerConverterImpl, registerMutableViewImpl  # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_converter_impl(self) -> None:
    """Qt converts by a function of Python taking the two addresses; it
    is held until the pair of types is unregistered."""
    from cutienator.QtCore import QMetaType, QPointF, QSizeF, QVariant
    sizeType = QMetaType.fromType(QSizeF)
    pointType = QMetaType.fromType(QPointF)
    key = (sizeType.id(), pointType.id())
    seen = []

    def converter(source: int, target: int) -> bool:
      """Reads the two numbers of a QSizeF and writes a QPointF."""
      seen.append((source, target))
      pair = (ctypes.c_double * 2).from_address(source)
      written = (ctypes.c_double * 2).from_address(target)
      written[0], written[1] = pair[0] * 10, pair[1] * 10
      return True

    self.assertFalse(
        QMetaType.hasRegisteredConverterFunction(sizeType, pointType))
    done = QMetaType.registerConverterImpl(
        QSizeF, QPointF, converter, sizeType, pointType)
    try:
      self.assertTrue(done)
      self.assertTrue(
          QMetaType.hasRegisteredConverterFunction(sizeType, pointType))
      self.assertIn(key, QMetaType.__converters__)
      found = QVariant.fromValue(QSizeF(3, 4)).value(QPointF)
      self.assertEqual((found.x(), found.y()), (30.0, 40.0))
      self.assertEqual(len(seen), 1)
      self.assertTrue(all(isinstance(each, int) for each in seen[0]))
      again = QMetaType.registerConverterImpl(
          QSizeF, QPointF, lambda source, target: False, sizeType,
          pointType)
      self.assertFalse(again)
      gc.collect()
      found = QVariant.fromValue(QSizeF(5, 6)).value(QPointF)
      self.assertEqual((found.x(), found.y()), (50.0, 60.0))
    finally:
      QMetaType.unregisterConverterFunction(sizeType, pointType)
    self.assertFalse(
        QMetaType.hasRegisteredConverterFunction(sizeType, pointType))
    self.assertNotIn(key, QMetaType.__converters__)

  def test_converter_impl_answers(self) -> None:
    """False says the converter could not; what it raises is raised
    where Python was, and so is an answer that is neither."""
    from cutienator.QtCore import QMetaType, QPointF, QSizeF, QVariant
    sizeType = QMetaType.fromType(QSizeF)
    pointType = QMetaType.fromType(QPointF)

    def failing(source: int, target: int) -> bool:
      """Raises."""
      raise ZeroDivisionError('inside the converter')

    answers = (
        (lambda source, target: False, TypeError),
        (failing, ZeroDivisionError),
        (lambda source, target: None, TypeError),
        (lambda source, target: 1, TypeError),
    )
    for converter, error in answers:
      self.assertTrue(QMetaType.registerConverterImpl(
          QSizeF, QPointF, converter, sizeType, pointType))
      try:
        with self.assertRaises(error):
          QVariant.fromValue(QSizeF(1, 2)).value(QPointF)
      finally:
        QMetaType.unregisterConverterFunction(sizeType, pointType)
    with self.assertRaises(TypeException):
      QMetaType.registerConverterImpl(
          QSizeF, QPointF, 5, sizeType, pointType)
    #  A converter not taking the two addresses is refused before Qt.
    with self.assertRaises(TypeError):
      QMetaType.registerConverterImpl(
          QSizeF, QPointF, lambda source: True, sizeType, pointType)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableViewImpl(
          QSizeF, QPointF, lambda: True, sizeType, pointType)
    with self.assertRaises(DispatchException):
      QMetaType.registerConverterImpl(failing, sizeType, pointType)
    with self.assertRaises(DispatchException):
      QMetaType.registerConverterImpl(
          QSizeF, QPointF, failing, QSizeF, QPointF)
    self.assertFalse(
        QMetaType.hasRegisteredConverterFunction(sizeType, pointType))

  def test_mutable_view_impl(self) -> None:
    """Qt views by a function of Python taking the two addresses, which
    changes the value viewed where it is."""
    from cutienator.QtCore import QLineF, QMetaType, QRectF, QVariant
    lineType = QMetaType.fromType(QLineF)
    rectType = QMetaType.fromType(QRectF)
    key = (lineType.id(), rectType.id())

    def view(source: int, target: int) -> bool:
      """Moves the line Qt hands over and writes its numbers."""
      four = (ctypes.c_double * 4).from_address(source)
      four[0] += 100
      written = (ctypes.c_double * 4).from_address(target)
      for place in range(4):
        written[place] = four[place]
      return True

    done = QMetaType.registerMutableViewImpl(
        QLineF, QRectF, view, lineType, rectType)
    try:
      self.assertTrue(done)
      self.assertTrue(
          QMetaType.hasRegisteredMutableViewFunction(lineType, rectType))
      self.assertTrue(QMetaType.canView(lineType, rectType))
      self.assertIn(key, QMetaType.__mutable_views__)
      line = QVariant.fromValue(QLineF(1, 2, 3, 4))
      rect = QVariant.fromValue(QRectF())
      self.assertTrue(
          QMetaType.view(lineType, line.data(), rectType, rect.data()))
      self.assertEqual(line.value().x1(), 101.0)
      seen = rect.value()
      self.assertEqual(
          (seen.x(), seen.y(), seen.width(), seen.height()),
          (101.0, 2.0, 3.0, 4.0))
      self.assertTrue(line.view(rectType.id(), rect.data()))
      self.assertEqual(line.value().x1(), 201.0)
      again = QMetaType.registerMutableViewImpl(
          QLineF, QRectF, lambda source, target: False, lineType, rectType)
      self.assertFalse(again)
    finally:
      QMetaType.unregisterMutableViewFunction(lineType, rectType)
    self.assertFalse(
        QMetaType.hasRegisteredMutableViewFunction(lineType, rectType))
    self.assertNotIn(key, QMetaType.__mutable_views__)
    with self.assertRaises(TypeException):
      QMetaType.registerMutableViewImpl(
          QLineF, QRectF, 'view', lineType, rectType)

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
