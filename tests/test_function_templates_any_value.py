"""
TestFunctionTemplatesAnyValue tests the templates of Qt that take their
type from the argument, written by hand on 2026-12-06: Python takes it
from the value given, as 'QJSEngine::toScriptValue<int>(5)' is
'toScriptValue(5)'. They run against the real target files. Where a
check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06, or MetaTypeExpert's), it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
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


class TestFunctionTemplatesAnyValue(BaseTest):
  """The type taken from the value given."""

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

  def test_script_values(self) -> None:
    """A JavaScript value of each type Python has as its own, of a
    sized number, of a value and an object of Qt, and of a QVariant."""
    from cutienator.cute import qint64, quint8, quint64
    from cutienator.QtCore import QTimer, QUrl, QVariant
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    whole = engine.toScriptValue(5)
    self.assertTrue(whole.isNumber())
    self.assertEqual(whole.toInt(), 5)
    self.assertEqual(engine.toScriptValue(-2 ** 31).toInt(), -2 ** 31)
    self.assertEqual(engine.toScriptValue(2 ** 40).toNumber(), 2.0 ** 40)
    self.assertEqual(engine.toScriptValue(1.5).toNumber(), 1.5)
    self.assertTrue(engine.toScriptValue(True).isBool())
    self.assertFalse(engine.toScriptValue(False).toBool())
    text = engine.toScriptValue('hej')
    self.assertTrue(text.isString())
    self.assertEqual(text.toString(), 'hej')
    self.assertEqual(engine.toScriptValue('').toString(), '')
    self.assertEqual(engine.toScriptValue(quint8(200)).toInt(), 200)
    self.assertEqual(
        engine.toScriptValue(qint64(2 ** 40)).toNumber(), 2.0 ** 40)
    most = engine.toScriptValue(quint64(2 ** 64 - 1))
    self.assertEqual(most.toNumber(), 2.0 ** 64)
    with self.assertRaises(OverflowError):
      engine.toScriptValue(2 ** 63)
    with self.assertRaises(OverflowError):
      engine.toScriptValue([1, {'a': (2 ** 70,)}])
    several = engine.toScriptValue([1, 'a', 2.5])
    self.assertEqual(several.property('length').toInt(), 3)
    self.assertEqual(engine.toScriptValue({'a': 7}).property('a').toInt(), 7)
    url = engine.toScriptValue(QUrl('http://a.b/c'))
    self.assertEqual(url.toString(), 'http://a.b/c')
    self.assertEqual(engine.toScriptValue(QVariant(3.5)).toNumber(), 3.5)
    self.assertTrue(engine.toScriptValue(QVariant()).isUndefined())
    timer = QTimer()
    timer.setObjectName('tick')
    wrapped = engine.toScriptValue(timer)
    self.assertTrue(wrapped.isQObject())
    self.assertIs(wrapped.toQObject(), timer)
    self.assertEqual(wrapped.property('objectName').toString(), 'tick')
    again = engine.toScriptValue(engine.evaluate('40 + 2'))
    self.assertEqual(again.toInt(), 42)
    boxed = QVariant('kept')
    self.assertEqual(engine.toScriptValue(boxed).toString(), 'kept')
    self.assertTrue(boxed.uglySide.isOwned())
    self.assertEqual(boxed.value(), 'kept')
    with self.assertRaises(TypeError):
      engine.toScriptValue(None)
    with self.assertRaises(TypeError):
      engine.toScriptValue(object())

  def test_managed_values(self) -> None:
    """A value the engine manages, by Qt's 'createManaged'."""
    from cutienator.QtCore import QTimer, QUrl, QVariant
    from cutienator.QtQml import QJSEngine, QJSManagedValue
    engine = QJSEngine()
    whole = engine.toManagedValue(5)
    self.assertIsInstance(whole, QJSManagedValue)
    self.assertTrue(whole.isInteger())
    self.assertEqual(whole.toInteger(), 5)
    self.assertEqual(engine.toManagedValue(2.5).toNumber(), 2.5)
    self.assertTrue(engine.toManagedValue(True).isBoolean())
    text = engine.toManagedValue('x')
    self.assertTrue(text.isString())
    self.assertEqual(text.toString(), 'x')
    self.assertEqual(engine.toManagedValue(QVariant('v')).toString(), 'v')
    self.assertTrue(engine.toManagedValue(QUrl('http://a.b/c')).isUrl())
    timer = QTimer()
    self.assertIs(engine.toManagedValue(timer).toQObject(), timer)
    with self.assertRaises(TypeError):
      engine.toManagedValue(None)

  def test_primitive_values(self) -> None:
    """The four types a QJSPrimitiveValue is made of itself, and
    another one by Qt's 'createPrimitive'."""
    from cutienator.cute import quint32
    from cutienator.QtCore import QUrl, QVariant
    from cutienator.QtQml import QJSEngine, QJSPrimitiveValue
    engine = QJSEngine()
    kinds = QJSPrimitiveValue.Type
    whole = engine.toPrimitiveValue(5)
    self.assertEqual(whole.type(), kinds.Integer)
    self.assertEqual(whole.toInteger(), 5)
    truth = engine.toPrimitiveValue(True)
    self.assertEqual(truth.type(), kinds.Boolean)
    self.assertTrue(truth.toBoolean())
    real = engine.toPrimitiveValue(2.0)
    self.assertEqual(real.type(), kinds.Double)
    self.assertEqual(engine.toPrimitiveValue(2.5).toDouble(), 2.5)
    text = engine.toPrimitiveValue('s')
    self.assertEqual(text.type(), kinds.String)
    self.assertEqual(text.toString(), 's')
    large = engine.toPrimitiveValue(2 ** 40)
    self.assertEqual(large.type(), kinds.Double)
    self.assertEqual(large.toDouble(), 2.0 ** 40)
    self.assertEqual(engine.toPrimitiveValue(quint32(7)).toInteger(), 7)
    boxed = engine.toPrimitiveValue(QVariant(9))
    self.assertEqual(boxed.type(), kinds.Integer)
    self.assertEqual(boxed.toInteger(), 9)
    url = engine.toPrimitiveValue(QUrl('http://a.b/c'))
    self.assertEqual(url.type(), kinds.String)
    with self.assertRaises(TypeError):
      engine.toPrimitiveValue(None)

  def test_coerced_through_javascript(self) -> None:
    """To and from the three JavaScript values and QVariant, and a
    value that is of the class already."""
    from cutienator.QtCore import QDate, QStringList, QTimer, QVariant
    from cutienator.QtQml import (QJSEngine, QJSManagedValue,
                                  QJSPrimitiveValue, QJSValue)
    engine = QJSEngine()
    self.assertEqual(engine.coerceValue('a', str), 'a')
    day = QDate(2024, 5, 6)
    copied = engine.coerceValue(day, QDate)
    self.assertIsNot(copied, day)
    self.assertEqual(copied.toString(), day.toString())
    self.assertEqual(engine.coerceValue([1, 2], list), [1, 2])
    self.assertEqual(engine.coerceValue((1, 2), list), [1, 2])
    self.assertEqual(engine.coerceValue(bytearray(b'ab'), bytes), b'ab')
    names = QStringList(['a', 'b'])
    twins = engine.coerceValue(names, QStringList)
    self.assertIsNot(twins, names)
    self.assertEqual(list(twins), ['a', 'b'])
    self.assertEqual(engine.coerceValue(5, QJSValue).toInt(), 5)
    joined = engine.evaluate('"a" + "b"')
    self.assertEqual(engine.coerceValue(joined, str), 'ab')
    managed = engine.coerceValue('m', QJSManagedValue)
    self.assertEqual(managed.toString(), 'm')
    self.assertEqual(engine.coerceValue(engine.toManagedValue(11), int), 11)
    primitive = engine.coerceValue(1.5, QJSPrimitiveValue)
    self.assertEqual(primitive.toDouble(), 1.5)
    self.assertEqual(engine.coerceValue(QJSPrimitiveValue(2.9), int), 2)
    self.assertEqual(engine.coerceValue(QVariant(3.7), int), 3)
    boxed = engine.coerceValue(5, QVariant)
    self.assertEqual(boxed.typeName(), 'int')
    self.assertEqual(boxed.value(), 5)
    with self.assertRaises(OverflowError):
      engine.coerceValue(2 ** 70, QVariant)
    with self.assertRaises(OverflowError):
      engine.coerceValue([2 ** 70], QVariant)
    again = QVariant('x')
    self.assertEqual(engine.coerceValue(again, QJSValue).toString(), 'x')
    self.assertEqual(engine.fromVariant(again, QJSValue).toString(), 'x')
    self.assertTrue(again.uglySide.isOwned())
    timer = QTimer()
    timer.setObjectName('tick')
    self.assertTrue(engine.coerceValue(timer, str).startswith('QTimer('))

  def test_coerced_dates(self) -> None:
    """A QDateTime, a QDate and a QTime to one another, to text and
    to a number, as JavaScript has dates."""
    from cutienator.QtCore import QDate, QDateTime, QTime
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    day, time = QDate(2024, 5, 6), QTime(1, 2, 3)
    stamp = QDateTime(day, time)
    self.assertEqual(
        engine.coerceValue(stamp, QDate).toString(), day.toString())
    self.assertEqual(
        engine.coerceValue(stamp, QTime).toString(), time.toString())
    self.assertIn('01:02:03 2024', engine.coerceValue(stamp, str))
    self.assertEqual(
        engine.coerceValue(stamp, float), float(stamp.toMSecsSinceEpoch()))
    start = engine.coerceValue(day, QDateTime)
    self.assertEqual(start.toString(), 'Mon May 6 00:00:00 2024 GMT')
    self.assertEqual(engine.coerceValue(day, float), 1714953600000.0)
    self.assertEqual(
        engine.coerceValue(day, QTime).toString(),
        start.toLocalTime().time().toString())
    self.assertIn('2024', engine.coerceValue(day, str))
    self.assertEqual(
        engine.coerceValue(time, QDate).toString(),
        QDate(1971, 4, 1).toString())
    self.assertFalse(engine.coerceValue(QTime(), QDate).isValid())
    self.assertEqual(
        engine.coerceValue(time, QDateTime).toString(),
        'Thu Apr 1 01:02:03 1971')
    self.assertIn('01:02:03 1971', engine.coerceValue(time, str))
    self.assertIsInstance(engine.coerceValue(time, float), float)

  def test_coerced_numbers_and_text(self) -> None:
    """A number of one type to the other as JavaScript makes it, the
    rest by Qt's converters, and what nothing converts refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QObject, QPoint, QTimer, QUrl
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    real = engine.coerceValue(3, float)
    self.assertIsInstance(real, float)
    self.assertEqual(real, 3.0)
    self.assertEqual(engine.coerceValue(3.9, int), 3)
    self.assertEqual(engine.coerceValue(-3.9, int), -3)
    self.assertEqual(engine.coerceValue(2.0 ** 32 + 5, int), 5)
    self.assertEqual(engine.coerceValue(7, str), '7')
    self.assertEqual(engine.coerceValue('12', int), 12)
    self.assertEqual(engine.coerceValue('1.5', float), 1.5)
    one = engine.coerceValue(True, int)
    self.assertIs(type(one), int)
    self.assertEqual(one, 1)
    self.assertIs(engine.coerceValue(0, bool), False)
    self.assertIs(engine.coerceValue(5, bool), True)
    url = engine.coerceValue('http://a.b/c', QUrl)
    self.assertEqual(url.toString(), 'http://a.b/c')
    self.assertEqual(engine.coerceValue(url, str), 'http://a.b/c')
    timer = QTimer()
    self.assertIs(engine.coerceValue(timer, QObject), timer)
    self.assertIs(engine.coerceValue(timer, QTimer), timer)
    with self.assertRaises(TypeError):
      engine.coerceValue('nope', QPoint)
    with self.assertRaises(TypeError):
      engine.coerceValue(5, object)
    with self.assertRaises(TypeError):
      engine.coerceValue(None, int)
    with self.assertRaises(DispatchException):
      engine.coerceValue(5, 7)

  def test_debug_text_of_plain_values(self) -> None:
    """The types Qt's own instances of 'toString' and 'toBytes' are
    there for: a number, a truth value, text and bytes."""
    from cutienator.QtCore import QByteArray, QDebug
    self.assertEqual(QDebug.toString(5), '5')
    self.assertEqual(QDebug.toString(-2 ** 31), '-2147483648')
    self.assertEqual(QDebug.toString(1.5), '1.5')
    self.assertEqual(QDebug.toString(True), 'true')
    self.assertEqual(QDebug.toString(False), 'false')
    self.assertEqual(QDebug.toString('a"b'), '"a\\"b"')
    self.assertEqual(QDebug.toString(''), '""')
    self.assertEqual(QDebug.toString(b'xy'), '"xy"')
    written = QDebug.toBytes(7)
    self.assertIsInstance(written, QByteArray)
    self.assertEqual(bytes(written), b'7')
    self.assertEqual(bytes(QDebug.toBytes(0.25)), b'0.25')
    self.assertEqual(bytes(QDebug.toBytes(True)), b'true')
    self.assertEqual(bytes(QDebug.toBytes('æ')), '"æ"'.encode())
    self.assertEqual(bytes(QDebug.toBytes(b'xy')), b'"xy"')
    with self.assertRaises(TypeError):
      QDebug.toString(None)
    with self.assertRaises(TypeError):
      QDebug.toBytes(object())
    with self.assertRaises(OverflowError):
      QDebug.toString(2 ** 70)
    with self.assertRaises(OverflowError):
      QDebug.toBytes({'a': [2 ** 70]})

  def test_debug_text_by_the_type(self) -> None:
    """Any other type, by the operator its QMetaType has; a QObject
    by Qt's operator for it; a type with no operator refused."""
    from cutienator.cute import qint64, quint8
    from cutienator.QtCore import (QDate, QDebug, QObject, QPoint, QTimer,
                                   QUrl, QVariant)
    from cutienator.QtQml import QJSEngine
    url = self._orSkip(lambda: QDebug.toString(QUrl('http://a.b/c')))
    self.assertEqual(url, 'QUrl("http://a.b/c")')
    self.assertEqual(QDebug.toString(2 ** 40), '1099511627776')
    self.assertEqual(QDebug.toString(quint8(200)), '200')
    self.assertEqual(QDebug.toString(qint64(-2 ** 40)), '-1099511627776')
    self.assertEqual(QDebug.toString(QPoint(1, 2)), 'QPoint(1,2)')
    day = QDate(2024, 5, 6)
    self.assertEqual(QDebug.toString(day), 'QDate("2024-05-06")')
    self.assertEqual(QDebug.toString(QVariant(5)), 'QVariant(int, 5)')
    self.assertEqual(QDebug.toString(QVariant()), 'QVariant(Invalid)')
    self.assertEqual(QDebug.toString(['a', 'b']), 'QList("a", "b")')
    timer = QTimer()
    timer.setObjectName('tick')
    written = QDebug.toString(timer)
    self.assertTrue(written.startswith('QTimer(0x'))
    self.assertTrue(written.endswith(', name = "tick")'))
    self.assertTrue(QDebug.toString(QObject()).startswith('QObject(0x'))
    self.assertEqual(bytes(QDebug.toBytes(QUrl('a:b'))), b'QUrl("a:b")')
    self.assertTrue(bytes(QDebug.toBytes(timer)).startswith(b'QTimer(0x'))
    script = QJSEngine().evaluate('1')
    with self.assertRaises(TypeError):
      QDebug.toString(script)
    with self.assertRaises(TypeError):
      QDebug.toBytes(script)

  def test_role_data(self) -> None:
    """What a QModelRoleData holds, of the type of the value given."""
    from cutienator.cute import quint8
    from cutienator.QtCore import (QModelRoleData, QObject, QTimer, QUrl,
                                   QVariant)
    held = QModelRoleData(3)
    for value, name in ((5, 'int'), (2 ** 40, 'qlonglong'),
                        (1.5, 'double'), (False, 'bool'),
                        ('hej', 'QString'), (b'ab', 'QByteArray'),
                        (quint8(9), 'uchar'), ([1, 2], 'QVariantList')):
      held.setData(value)
      self.assertEqual(held.data().typeName(), name)
      self.assertEqual(held.data().value(), value)
    self.assertEqual(held.role(), 3)
    held.setData(QVariant('v'))
    self.assertEqual(held.data().typeName(), 'QString')
    held.setData(QUrl('http://a.b'))
    self.assertEqual(held.data().typeName(), 'QUrl')
    self.assertEqual(held.data().value(QUrl).toString(), 'http://a.b')
    timer = QTimer()
    held.setData(timer)
    self.assertIs(held.data().value(QObject), timer)
    held.clearData()
    self.assertFalse(held.data().isValid())
    held.setData(2.5)
    self.assertEqual(held.data().value(), 2.5)
    with self.assertRaises(TypeError):
      held.setData(None)
    with self.assertRaises(TypeError):
      held.setData(object())
    with self.assertRaises(OverflowError):
      held.setData(-2 ** 63 - 1)
    with self.assertRaises(OverflowError):
      held.setData([1, [2 ** 63]])
    self.assertEqual(held.data().value(), 2.5)
    boxed = QVariant('kept')
    held.setData(boxed)
    self.assertEqual(held.data().value(), 'kept')
    self.assertTrue(boxed.uglySide.isOwned())
    self.assertEqual(boxed.value(), 'kept')

  def test_moved_results(self) -> None:
    """A result of each type in a store, refused where one is there
    already, read back and cleared by the class of the value."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QtPrivate, QUrl, QVariant
    store = QtPrivate.ResultStoreBase()
    self.assertEqual(store.moveResult(0, 41), 0)
    self.assertEqual(store.moveResult(0, 42), -1)
    self.assertEqual(store.moveResult(-1, 43), 1)
    self.assertEqual(store.count(), 2)
    self.assertTrue(store.containsValidResultItem(0))
    with self.assertRaises(TypeError):
      store.moveResult(0, None)
    with self.assertRaises(OverflowError):
      store.moveResult(0, 2 ** 63)
    with self.assertRaises(DispatchException):
      store.moveResult('a', 5)
    first = self._orSkip(lambda: store.resultAt(0).value(int))
    self.assertEqual(first, 41)
    self.assertEqual(store.resultAt(1).value(int), 43)
    store.clear(int)
    self.assertEqual(store.count(), 0)
    self.assertTrue(store.uglySide.isOwned())
    for value, cls in ((-2 ** 31, int), (2 ** 31 - 1, int), (2.5, float),
                       (True, bool), ('text', str), ('', str),
                       (b'ab', bytes), (['a', 'b'], list),
                       ([1, 'a', 2.5], list), ({'a': 1}, dict)):
      self.assertEqual(store.moveResult(0, value), 0)
      self.assertEqual(store.resultAt(0).value(cls), value)
      store.clear(cls)
    url = QUrl('http://kept')
    store.moveResult(0, url)
    url.setHost('changed')
    self.assertEqual(store.resultAt(0).value(QUrl).toString(), 'http://kept')
    store.clear(QUrl)
    boxed = QVariant('kept')
    store.moveResult(0, boxed)
    self.assertEqual(store.resultAt(0).value(QVariant).value(), 'kept')
    self.assertEqual(boxed.value(), 'kept')
    store.clear(QVariant)
    self.assertEqual(store.count(), 0)

  def test_moved_objects_and_refusals(self) -> None:
    """A QObject in a store by its address, and what the store's readers
    have no name for refused before anything is added."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QObject, QtPrivate, QTimer
    store = QtPrivate.ResultStoreBase()
    for wrong in (2 ** 31, -2 ** 31 - 1, [2 ** 70]):
      with self.assertRaises(OverflowError):
        store.moveResult(0, wrong)
    for wrong in ((1, 2), quint8(200), bytearray(b'a'), object()):
      with self.assertRaises(TypeError):
        store.moveResult(0, wrong)
    self.assertEqual(store.count(), 0)
    self.assertFalse(store.contains(0))
    timer = QTimer()
    self.assertEqual(store.moveResult(0, timer), 0)
    found = self._orSkip(lambda: store.resultAt(0).value(QTimer))
    self.assertIs(found, timer)
    self.assertIs(store.resultAt(0).value(QObject), timer)
    store.clear(QTimer)
    self.assertEqual(store.count(), 0)
    self.assertEqual(timer.interval(), 0)

  def test_values_qt_cannot_copy(self) -> None:
    """A QJSManagedValue, which Qt cannot copy: read where it is by the
    engine, and refused where a copy is what is kept."""
    from cutienator.QtCore import QDebug, QModelRoleData, QtPrivate, QUrl
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    managed = engine.toManagedValue(11)
    #  A conversion Qt refuses has it look at the type, which tells Qt
    #  its name.
    with self.assertRaises(TypeError):
      engine.coerceValue(5, QUrl)
    held = QModelRoleData(0)
    held.setData(7)
    with self.assertRaises(TypeError):
      self._orSkip(lambda: held.setData(managed))
    self.assertEqual(held.data().value(), 7)
    store = QtPrivate.ResultStoreBase()
    with self.assertRaises(TypeError):
      store.moveResult(0, managed)
    self.assertEqual(store.count(), 0)
    with self.assertRaises(TypeError):
      QDebug.toString(managed)
    self.assertEqual(engine.coerceValue(managed, int), 11)
    self.assertEqual(managed.toInteger(), 11)

  def test_capture_session_objects(self) -> None:
    """An object set by its class, as Qt's own setter of that class
    sets it; an object of another class and None refused."""
    from cutienator.QtCore import QTimer
    from cutienator.QtMultimedia import (QImageCapture, QMediaCaptureSession,
                                         QMediaRecorder)
    session = self._orSkip(QMediaCaptureSession)
    recorder, capture = QMediaRecorder(), QImageCapture()
    self._orSkip(lambda: session.setObject(recorder))
    self.assertIs(session.recorder(), recorder)
    self.assertIs(recorder.captureSession(), session)
    session.setObject(capture)
    self.assertIs(session.imageCapture(), capture)

    class Recorder(QMediaRecorder):
      """A recorder of Python, taken as a QMediaRecorder."""

    mine = Recorder()
    session.setObject(mine)
    self.assertIs(session.recorder(), mine)
    self.assertIsNone(recorder.captureSession())
    other = QMediaCaptureSession()
    other.setObject(mine)
    self.assertIs(other.recorder(), mine)
    self.assertIsNone(session.recorder())
    with self.assertRaises(TypeError):
      session.setObject(QTimer())
    with self.assertRaises(TypeError):
      session.setObject(None)
    self.assertIsNone(session.recorder())
