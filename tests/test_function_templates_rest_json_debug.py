"""
TestFunctionTemplatesRestJsonDebug tests templates of Qt written by hand
on 2026-12-06 in QJsonObject, QDebug and QCborStreamReader: the inner
steps of QJsonObject's functions, which take the type of the key from
the key, as 'valueImpl<QStringView>(key)' is 'valueImpl('key')'; QDebug's
'streamTypeErased', whose type is an argument after the value, with
'putTupleLike' and 'putTupleLikeImpl', whose tuple-like is a tuple; and
QCborStreamReader's '_toFloatingPoint', whose type is the argument. They
run against the real target files. What Python refuses before C++ is
checked everywhere. Where a check stands on a ritual written by hand on
2026-12-06 that the target files here do not have yet, it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import math
import struct
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesRestJsonDebug(BaseTest):
  """The templates of QJsonObject, QDebug and QCborStreamReader."""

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
  def _texts(jsonObject: Any) -> List[Tuple[str, Any]]:
    """Gives the keys of a QJsonObject with their values, in Qt's order."""
    return [(key, jsonObject.value(key).toVariant().value())
            for key in jsonObject.keys()]

  @staticmethod
  def _written(call: Callable) -> str:
    """Gives the text a QDebug wrote while 'call' had it. Qt hands the
    text over as the QDebug goes, so it is let go before the text is
    read. A class brought in on the way holds the frames of the call,
    and the QDebug with them, until Python's collector has run, so it
    is run."""
    from cutienator.QtCore import QByteArray, QDebug
    buffer = QByteArray()
    debug = QDebug(buffer)
    try:
      call(debug)
    finally:
      del debug
    gc.collect()
    return bytes(buffer).decode()

  @staticmethod
  def _reader(lead: int, packed: bytes) -> Any:
    """Gives a QCborStreamReader at one element: the byte CBOR begins it
    with, and the bytes after it."""
    from cutienator.QtCore import QCborStreamReader
    return QCborStreamReader(bytes([lead]) + packed)

  def test_json_value_and_contains(self) -> None:
    """The value of a key and whether it is there, by a str and by a
    QLatin1String."""
    from cutienator.QtCore import QByteArray, QJsonObject, QJsonValue
    from cutienator.QtCore import QLatin1String
    made = QJsonObject()
    self.assertTrue(made.valueImpl('a').isUndefined())
    self.assertFalse(made.containsImpl('a'))
    self.assertFalse(made.containsImpl(QLatin1String(b'a')))
    made.insert('a', QJsonValue(1))
    made.insert('æ', QJsonValue('text'))
    made.insert('', QJsonValue(True))
    self.assertEqual(made.valueImpl('a').toInt(), 1)
    self.assertEqual(made.valueImpl(QLatin1String(b'a')).toInt(), 1)
    self.assertEqual(made.valueImpl('æ').toString(), 'text')
    oneByte = QByteArray('æ'.encode('latin-1'))
    latin = QLatin1String(oneByte)
    self.assertEqual(made.valueImpl(latin).toString(), 'text')
    self.assertTrue(made.valueImpl('').toBool())
    self.assertTrue(made.valueImpl('A').isUndefined())
    self.assertTrue(made.valueImpl(QLatin1String(b'b')).isUndefined())
    self.assertTrue(made.containsImpl('a'))
    self.assertTrue(made.containsImpl('æ'))
    self.assertTrue(made.containsImpl(latin))
    self.assertTrue(made.containsImpl(''))
    self.assertFalse(made.containsImpl('A'))
    self.assertFalse(made.containsImpl(QLatin1String(b'b')))
    for key in ('a', 'æ', '', 'none'):
      self.assertTrue(made.valueImpl(key) == made.value(key))
      self.assertEqual(made.containsImpl(key), made.contains(key))

  def test_json_at(self) -> None:
    """A reference to the value of a key, which puts a key that is not
    there in with a null value."""
    from cutienator.QtCore import QJsonObject, QJsonValue, QJsonValueRef
    from cutienator.QtCore import QLatin1String
    made = QJsonObject()
    made.insert('b', QJsonValue(2))
    there = made.atImpl('b')
    self.assertIsInstance(there, QJsonValueRef)
    self.assertEqual(there.toInt(), 2)
    self.assertEqual(made.size(), 1)
    new = made.atImpl('c')
    self.assertTrue(new.isNull())
    self.assertEqual([*made.keys()], ['b', 'c'])
    self.assertTrue(made.value('c').isNull())
    made.insert('c', QJsonValue('now'))
    self.assertEqual(new.toString(), 'now')
    first = made.atImpl(QLatin1String(b'a'))
    self.assertTrue(first.isNull())
    self.assertEqual([*made.keys()], ['a', 'b', 'c'])
    self.assertEqual(made.atImpl(QLatin1String(b'b')).toInt(), 2)
    self.assertEqual(made.size(), 3)
    empty = QJsonObject()
    self.assertTrue(empty.atImpl('k').isNull())
    self.assertEqual([*empty.keys()], ['k'])

  def test_json_insert(self) -> None:
    """A key and its value put in, as Qt's own 'insert' puts them."""
    from cutienator.QtCore import QJsonObject, QJsonValue, QLatin1String
    made = QJsonObject()
    first = made.insertImpl('b', QJsonValue(2))
    self.assertEqual(first.key(), 'b')
    self.assertEqual(first.value().toInt(), 2)
    made.insertImpl(QLatin1String(b'a'), QJsonValue('x'))
    made.insertImpl('c', QJsonValue(True))
    self.assertEqual(self._texts(made), [('a', 'x'), ('b', 2), ('c', True)])
    again = made.insertImpl('b', QJsonValue('new'))
    self.assertEqual(again.key(), 'b')
    self.assertEqual(made.size(), 3)
    made.insertImpl(QLatin1String(b'c'), QJsonValue(1.5))
    self.assertEqual(
        self._texts(made), [('a', 'x'), ('b', 'new'), ('c', 1.5)])
    byQt = QJsonObject()
    for key, value in (('a', 'x'), ('b', 'new'), ('c', 1.5)):
      byQt.insert(key, QJsonValue(value))
    self.assertTrue(made == byQt)
    undefined = QJsonValue(QJsonValue.Type.Undefined)
    gone = made.insertImpl('b', undefined)
    self.assertTrue(gone == made.end())
    self.assertEqual([*made.keys()], ['a', 'c'])
    self.assertTrue(made.insertImpl('none', undefined) == made.end())
    self.assertEqual(made.size(), 2)
    inner = QJsonObject()
    inner.insertImpl('k', QJsonValue('v' * 300))
    made.insertImpl('obj', QJsonValue(inner))
    self.assertEqual(
        made.valueImpl('obj').toObject().valueImpl('k').toString(),
        'v' * 300)

  def test_json_remove_and_take(self) -> None:
    """A key removed, and removed with its value given."""
    from cutienator.QtCore import QJsonObject, QJsonValue, QLatin1String
    made = QJsonObject()
    for key, value in (('a', 1), ('b', 'two'), ('c', 3.5), ('d', False)):
      made.insert(key, QJsonValue(value))
    copy = QJsonObject(made)
    copy.size()  # the C++ copy is made at the first use
    made.removeImpl('a')
    made.removeImpl('none')
    made.removeImpl(QLatin1String(b'd'))
    made.removeImpl(QLatin1String(b'none'))
    self.assertEqual(self._texts(made), [('b', 'two'), ('c', 3.5)])
    taken = made.takeImpl('b')
    self.assertEqual(taken.toString(), 'two')
    self.assertTrue(made.takeImpl('b').isUndefined())
    self.assertEqual(made.takeImpl(QLatin1String(b'c')).toDouble(), 3.5)
    self.assertTrue(made.takeImpl(QLatin1String(b'c')).isUndefined())
    self.assertEqual(made.size(), 0)
    self.assertTrue(made.takeImpl('a').isUndefined())
    made.removeImpl('a')
    self.assertEqual(
        self._texts(copy),
        [('a', 1), ('b', 'two'), ('c', 3.5), ('d', False)])
    self.assertTrue(QJsonObject().takeImpl('a').isUndefined())
    QJsonObject().removeImpl('a')

  def test_json_find(self) -> None:
    """An iterator at a key, or the end where it is not there."""
    from cutienator.QtCore import QJsonObject, QJsonValue, QLatin1String
    made = QJsonObject()
    for key, value in (('a', 1), ('b', 'two'), ('c', 3.5)):
      made.insert(key, QJsonValue(value))
    found = made.findImpl('b')
    self.assertIsInstance(found, QJsonObject.iterator)
    self.assertEqual(found.key(), 'b')
    self.assertEqual(found.value().toString(), 'two')
    self.assertTrue(found == made.find('b'))
    self.assertEqual(made.findImpl(QLatin1String(b'c')).key(), 'c')
    self.assertTrue(made.findImpl('none') == made.end())
    self.assertTrue(made.findImpl(QLatin1String(b'B')) == made.end())
    const = made.constFindImpl('a')
    self.assertIsInstance(const, QJsonObject.const_iterator)
    self.assertEqual(const.key(), 'a')
    self.assertEqual(const.value().toInt(), 1)
    self.assertTrue(const == made.constFind('a'))
    self.assertEqual(made.constFindImpl(QLatin1String(b'b')).key(), 'b')
    self.assertTrue(made.constFindImpl('none') == made.constEnd())
    self.assertTrue(
        made.constFindImpl(QLatin1String(b'')) == made.constEnd())
    empty = QJsonObject()
    self.assertTrue(empty.findImpl('a') == empty.end())
    self.assertTrue(empty.constFindImpl('a') == empty.constEnd())

  def test_json_holds_its_object(self) -> None:
    """What points into the object keeps it alive."""
    from cutienator.QtCore import QJsonObject, QJsonValue
    reference = QJsonObject().atImpl('k')
    put = QJsonObject().insertImpl('k', QJsonValue(4))
    source = QJsonObject()
    source.insert('k', QJsonValue('kept'))
    found = source.findImpl('k')
    const = source.constFindImpl('k')
    del source
    gc.collect()
    self.assertTrue(reference.isNull())
    self.assertEqual(put.key(), 'k')
    self.assertEqual(put.value().toInt(), 4)
    self.assertEqual(found.value().toString(), 'kept')
    self.assertEqual(const.value().toString(), 'kept')

  def test_json_refused(self) -> None:
    """A key of another type is refused before C++, as Qt writes the
    templates for two types only."""
    from cutienator.QtCore import QJsonObject, QJsonValue
    made = QJsonObject()
    made.insert('a', QJsonValue(1))
    for name in ('valueImpl', 'atImpl', 'removeImpl', 'takeImpl',
                 'containsImpl', 'findImpl', 'constFindImpl'):
      for key in (5, None, 1.5, ['a'], QJsonValue('a')):
        with self.assertRaises(DispatchException):
          getattr(made, name)(key)
      with self.assertRaises(DispatchException):
        getattr(made, name)()
    for args in ((5, QJsonValue(0)), ('k',), ('k', object()),
                 (None, QJsonValue(0)), ()):
      with self.assertRaises(DispatchException):
        made.insertImpl(*args)
    self.assertEqual(self._texts(made), [('a', 1)])

  def test_stream_type_erased_of_python(self) -> None:
    """A value of a type Python has as its own, by Qt's own instances
    of the template."""
    from cutienator.QtCore import QDebug

    def write(value: Any, cls: type) -> str:
      """Gives what one value writes."""
      return self._written(
          lambda debug: QDebug.streamTypeErased(debug, value, cls))

    self.assertEqual(write(5, int), '5 ')
    self.assertEqual(write(-2 ** 31, int), '-2147483648 ')
    self.assertEqual(write(2 ** 31 - 1, int), '2147483647 ')
    self.assertEqual(write(1.5, float), '1.5 ')
    self.assertEqual(write(-0.25, float), '-0.25 ')
    self.assertEqual(write(True, bool), 'true ')
    self.assertEqual(write(False, bool), 'false ')
    self.assertEqual(write('a"b', str), '"a\\"b" ')
    self.assertEqual(write('', str), '"" ')
    self.assertEqual(write(b'xy', bytes), '"xy" ')
    several = self._written(lambda debug: [
        QDebug.streamTypeErased(debug, each, type(each))
        for each in (1, 2.5, 'three', False)])
    self.assertEqual(several, '1 2.5 "three" false ')

  def test_stream_type_erased_keeps_the_debug(self) -> None:
    """The QDebug stays Python's own, and is written to as it is set."""
    from cutienator.QtCore import QByteArray, QDebug
    buffer = QByteArray()
    debug = QDebug(buffer)
    debug.nospace()
    self.assertIsNone(QDebug.streamTypeErased(debug, 7, int))
    QDebug.streamTypeErased(debug, 'x', str)
    self.assertTrue(debug.uglySide.isOwned())
    del debug
    gc.collect()
    self.assertEqual(bytes(buffer), b'7"x"')

  def test_stream_type_erased_of_qt(self) -> None:
    """A sized number, a value and an object of Qt, a QVariant, a list
    and a dict, by the ritual written by hand."""
    from cutienator.cute import qint16, qint64, quint8, quint64
    from cutienator.QtCore import (QDate, QDebug, QList, QObject, QPoint,
                                   QStringList, QTimer, QUrl, QVariant)

    def write(value: Any, cls: type) -> str:
      """Gives what one value writes."""
      return self._written(
          lambda debug: QDebug.streamTypeErased(debug, value, cls))

    self.assertEqual(self._orSkip(lambda: write(200, quint8)), '200 ')
    self.assertEqual(write(quint8(7), quint8), '7 ')
    self.assertEqual(write(quint8(7), int), '7 ')
    self.assertEqual(write(-3, qint16), '-3 ')
    self.assertEqual(write(2 ** 40, qint64), '1099511627776 ')
    self.assertEqual(
        write(2 ** 64 - 1, quint64), '18446744073709551615 ')
    self.assertEqual(write(QUrl('http://a.b/c'), QUrl),
                     'QUrl("http://a.b/c") ')
    self.assertEqual(write(QPoint(1, 2), QPoint), 'QPoint(1,2) ')
    self.assertEqual(
        write(QDate(2024, 5, 6), QDate), 'QDate("2024-05-06") ')
    self.assertEqual(write(QVariant(5), QVariant), 'QVariant(int, 5) ')
    self.assertEqual(write(QVariant(), QVariant), 'QVariant(Invalid) ')
    self.assertEqual(write(['a', 'b'], QStringList), 'QList("a", "b") ')
    self.assertEqual(write(QList[int]([1, 2, 3]), QList[int]),
                     'QList(1, 2, 3) ')
    self.assertEqual(
        write([1.5, 'a'], list),
        'QList(QVariant(double, 1.5), QVariant(QString, "a")) ')
    self.assertEqual(
        write({'k': 'v'}, dict), 'QMap(("k", QVariant(QString, "v"))) ')
    self.assertEqual(
        write(['a', 'b'], list),
        'QList(QVariant(QString, "a"), QVariant(QString, "b")) ')
    self.assertEqual(write([], QStringList), 'QList() ')
    self.assertEqual(write(('a',), QStringList), 'QList("a") ')
    timer = QTimer()
    timer.setObjectName('tick')
    asTimer = write(timer, QTimer)
    self.assertTrue(asTimer.startswith('QTimer(0x'))
    self.assertTrue(asTimer.endswith(', name = "tick") '))
    self.assertEqual(write(timer, QObject), asTimer)
    self.assertEqual(write(None, QTimer), 'QObject(0x0) ')
    self.assertEqual(write(None, QObject), 'QObject(0x0) ')

  def test_stream_type_erased_refused(self) -> None:
    """A value that is none of the type, a type Qt has no QMetaType of
    and a number the type cannot hold are refused before C++."""
    from cutienator.cute import quint8, quint64
    from cutienator.QtCore import QByteArray, QDebug, QStringList, QTimer
    from cutienator.QtCore import QUrl, QVariant
    buffer = QByteArray()
    debug = QDebug(buffer)
    timer = QTimer()
    for value, cls in (
        (True, int), (5, bool), (5, float), (5.0, int), ('5', int),
        (b'x', str), ('x', bytes), ('ab', list), ([1], QStringList),
        ((1, 2), tuple), ('u', QUrl), (5, QVariant), ({'k': 1}, list),
        ([('k', 1)], dict), ({1: 2}, dict), (None, list),
        (None, int), (None, QUrl), (timer, QUrl),
        (QUrl('a:b'), QTimer), (5, object), (5.5, quint8), (True, quint8),
        (object(), object)):
      with self.assertRaises(TypeError):
        QDebug.streamTypeErased(debug, value, cls)
    for value, cls in ((2 ** 31, int), (-2 ** 31 - 1, int), (256, quint8),
                       (-1, quint64), (2 ** 64, quint64)):
      with self.assertRaises(OverflowError):
        QDebug.streamTypeErased(debug, value, cls)
    for args in ((5, 5, int), (None, 5, int), (debug, 5, 'int'),
                 (debug, 5), (debug,)):
      with self.assertRaises(DispatchException):
        QDebug.streamTypeErased(*args)
    self.assertTrue(debug.uglySide.isOwned())
    del debug
    gc.collect()
    self.assertEqual(bytes(buffer), b'')

  def test_put_tuple_like(self) -> None:
    """A tuple written as C++ writes a tuple-like, each element of its
    own type."""
    from cutienator.cute import qint64, quint8
    from cutienator.QtCore import QPoint, QTimer, QUrl, QVariant

    def write(ns: Any, what: Any, t: tuple) -> str:
      """Gives what one tuple writes."""
      return self._written(lambda debug: debug.putTupleLike(ns, what, t))

    self.assertEqual(
        self._orSkip(lambda: write('std', 'pair', (1, 'a'))),
        'std::pair(1, "a") ')
    self.assertEqual(write('std', 'tuple', ()), 'std::tuple() ')
    self.assertEqual(write(None, 'thing', (1.5,)), 'thing(1.5) ')
    self.assertEqual(write('', 'thing', (True, b'x')), 'thing(true, "x") ')
    self.assertEqual(write('ns', None, (1,)), 'ns::(1) ')
    self.assertEqual(write(None, None, (2,)), '(2) ')
    self.assertEqual(
        write('std', 'tuple', (quint8(200), qint64(-2 ** 40), 2 ** 40)),
        'std::tuple(200, -1099511627776, 1099511627776) ')
    self.assertEqual(
        write('std', 'tuple', (QUrl('a:b'), QPoint(1, 2), QVariant('v'))),
        'std::tuple(QUrl("a:b"), QPoint(1,2), QVariant(QString, "v")) ')
    self.assertEqual(
        write('std', 'tuple', (['a'], [1.5], {'k': 'v'}, (2.5, 'b'), 'æ')),
        'std::tuple(QList("a"), QList(QVariant(double, 1.5)), '
        'QMap(("k", QVariant(QString, "v"))), '
        'QList(QVariant(double, 2.5), QVariant(QString, "b")), "æ") ')
    timer = QTimer()
    timer.setObjectName('tick')
    withTimer = write('a', 'b', (timer, 1))
    self.assertTrue(withTimer.startswith('a::b(QTimer(0x'))
    self.assertTrue(withTimer.endswith(', name = "tick"), 1) '))
    long = write('n', 'long', tuple(range(300)))
    self.assertEqual(
        long, 'n::long(%s) ' % ', '.join(str(i) for i in range(300)))

  def test_put_tuple_like_gives_the_debug(self) -> None:
    """The QDebug comes back, set as it was, and stays Python's own."""
    from cutienator.QtCore import QByteArray, QDebug
    buffer = QByteArray()
    debug = QDebug(buffer)
    got = self._orSkip(lambda: debug.putTupleLike('std', 'pair', (1, 2)))
    self.assertIs(got, debug)
    got << 7
    debug.nospace()
    self.assertIs(
        debug.putTupleLikeImpl('p', 'q', ('a', 2.5), range(2)), debug)
    debug.putTupleLike(None, 'r', ()) << 8 << 9
    self.assertTrue(debug.uglySide.isOwned())
    del got, debug
    gc.collect()
    self.assertEqual(
        bytes(buffer), b'std::pair(1, 2) 7 p::q("a", 2.5)r()89')

  def test_put_tuple_like_impl(self) -> None:
    """The places of the elements, as C++'s index sequence has them."""

    def write(t: tuple, indexes: Any) -> str:
      """Gives what the elements at some places of a tuple write."""
      return self._written(
          lambda debug: debug.putTupleLikeImpl('std', 'tuple', t, indexes))

    three = (1, 'a', 2.5)
    self.assertEqual(self._orSkip(lambda: write(three, range(3))),
                     'std::tuple(1, "a", 2.5) ')
    self.assertEqual(write(three, (2, 0)), 'std::tuple(2.5, 1) ')
    self.assertEqual(write(three, [1, 1, 1]), 'std::tuple("a", "a", "a") ')
    self.assertEqual(write(three, range(0)), 'std::tuple() ')
    self.assertEqual(write(three, ()), 'std::tuple() ')
    self.assertEqual(write((), []), 'std::tuple() ')
    self.assertEqual(write((1, None, object()), (0,)), 'std::tuple(1) ')

  def test_put_tuple_like_refused(self) -> None:
    """What is no tuple, an element Qt cannot write, and a place outside
    the tuple are refused before C++, and nothing is written."""
    from cutienator.QtCore import QByteArray, QDebug, Qt
    buffer = QByteArray()
    debug = QDebug(buffer)
    for t in ((1, None), (object(),), (1, Qt.AlignmentFlag.AlignLeft)):
      with self.assertRaises(TypeError):
        debug.putTupleLike('std', 'tuple', t)
    for t in ((2 ** 70,), (1, [2 ** 70]), ({'k': 2 ** 64},)):
      with self.assertRaises(OverflowError):
        debug.putTupleLike('std', 'tuple', t)
    for args in (('std', 'pair', [1, 2]), ('std', 'pair', 5),
                 ('std', 'pair', None), (5, 'pair', (1,)), ('std', 'pair'),
                 ('std', 5, (1,))):
      with self.assertRaises(DispatchException):
        debug.putTupleLike(*args)
    for indexes in ((1,), (-1,), (0, 5), [2 ** 70]):
      with self.assertRaises(IndexError):
        debug.putTupleLikeImpl('std', 'tuple', (1,), indexes)
    for indexes in ((True,), ('0',), (0.0,), [None]):
      with self.assertRaises(TypeError):
        debug.putTupleLikeImpl('std', 'tuple', (1,), indexes)
    for indexes in (0, None, 'ab', {0}, iter((0,))):
      with self.assertRaises(TypeException):
        debug.putTupleLikeImpl('std', 'tuple', (1,), indexes)
    for args in (('std', 'tuple', [1], (0,)), ('std', 'tuple', (1,)),
                 (5, 'tuple', (1,), (0,))):
      with self.assertRaises(DispatchException):
        debug.putTupleLikeImpl(*args)
    for ns, what in (('st\x00d', 'pair'), (None, 'pa\x00ir'), ('\x00', '')):
      with self.assertRaises(ValueError):
        debug.putTupleLike(ns, what, (1,))
    self.assertTrue(debug.uglySide.isOwned())
    del debug
    gc.collect()
    self.assertEqual(bytes(buffer), b'')

  def test_to_floating_point(self) -> None:
    """The number of an element of each floating-point type of CBOR, by
    the type asked for."""
    from cutienator.QtCore import qfloat16
    double, single, half = 0xfb, 0xfa, 0xf9
    for value in (1.5, -0.1, 0.0, 5e-324, 1.7976931348623157e308,
                  math.inf, -math.inf):
      reader = self._reader(double, struct.pack('>d', value))
      self.assertTrue(reader.isDouble())
      self.assertEqual(reader._toFloatingPoint(float), value)
      self.assertEqual(reader._toFloatingPoint(float), reader.toDouble())
    negativeZero = self._reader(double, struct.pack('>d', -0.0))
    self.assertEqual(
        math.copysign(1.0, negativeZero._toFloatingPoint(float)), -1.0)
    notNumber = self._reader(double, struct.pack('>d', math.nan))
    self.assertTrue(math.isnan(notNumber._toFloatingPoint(float)))
    for value in (0.1, -2.5, 3.4028234663852886e38, 1e-45, math.inf):
      packed = struct.pack('>f', value)
      reader = self._reader(single, packed)
      self.assertTrue(reader.isFloat())
      asFloat = reader._toFloatingPoint('float')
      self.assertIsInstance(asFloat, float)
      self.assertEqual(asFloat, struct.unpack('>f', packed)[0])
      self.assertEqual(asFloat, reader.toFloat())
    for value in (-2.5, 0.5, 65504.0, 5.960464477539063e-08, math.inf):
      reader = self._reader(half, struct.pack('>e', value))
      self.assertTrue(reader.isFloat16())
      asHalf = reader._toFloatingPoint(qfloat16)
      self.assertIsInstance(asHalf, qfloat16)
      self.assertTrue(asHalf == value)
      self.assertTrue(asHalf == reader.toFloat16())
    notHalf = self._reader(half, struct.pack('>e', math.nan))
    self.assertTrue(notHalf._toFloatingPoint(qfloat16).isNaN())

  def test_to_floating_point_of_other_bits(self) -> None:
    """As Qt's template, nothing asks what the element is: its bits are
    given as a number of the type asked for."""
    from cutienator.QtCore import qfloat16

    def asType(bits: int, whole: str, fraction: str) -> float:
      """Gives the lowest bits of a number as a floating-point number
      of their size."""
      size = struct.calcsize(whole)
      low = bits & ((1 << (8 * size)) - 1)
      return struct.unpack(fraction, struct.pack(whole, low))[0]

    five = self._reader(0x05, b'')
    self.assertTrue(five.isUnsignedInteger())
    self.assertEqual(five._toFloatingPoint(float), asType(5, '<Q', '<d'))
    self.assertEqual(
        five._toFloatingPoint('float'), asType(5, '<I', '<f'))
    self.assertTrue(
        five._toFloatingPoint(qfloat16) == asType(5, '<H', '<e'))
    bits = struct.unpack('>Q', struct.pack('>d', 0.1))[0]
    tenth = self._reader(0xfb, struct.pack('>d', 0.1))
    self.assertEqual(tenth.value64, bits)
    self.assertEqual(
        tenth._toFloatingPoint('float'), asType(bits, '<I', '<f'))
    self.assertTrue(
        tenth._toFloatingPoint(qfloat16) == asType(bits, '<H', '<e'))
    single = self._reader(0xfa, struct.pack('>f', 1.0))
    self.assertEqual(
        single._toFloatingPoint(float), asType(0x3f800000, '<Q', '<d'))

  def test_to_floating_point_of_whole_numbers(self) -> None:
    """A type of whole numbers, which C++ takes too: the lowest bits of
    'value64', with a sign or without, as C++ reads them."""
    from cutienator.cute import (qint16, qint32, qint64, quint8, quint16,
                                 quint32, quint64)
    five = self._reader(0x05, b'')
    for cls in (quint8, qint16, quint16, qint32, quint32, qint64, quint64):
      got = five._toFloatingPoint(cls)
      self.assertIs(type(got), cls)
      self.assertEqual(got, 5)
    self.assertIs(type(five._toFloatingPoint(int)), int)
    self.assertEqual(five._toFloatingPoint(int), 5)
    bits = struct.unpack('>Q', struct.pack('>d', -2.5))[0]
    negative = self._reader(0xfb, struct.pack('>d', -2.5))
    self.assertEqual(negative.value64, bits)
    self.assertEqual(negative._toFloatingPoint(quint64), bits)
    self.assertEqual(
        negative._toFloatingPoint(qint64), bits - 2 ** 64)
    self.assertEqual(negative._toFloatingPoint(int), 0)
    self.assertEqual(negative._toFloatingPoint(quint32), 0)
    self.assertEqual(negative._toFloatingPoint(quint8), 0)
    full = self._reader(0x1b, b'\xff' * 8)
    self.assertEqual(full.value64, 2 ** 64 - 1)
    for cls, want in ((quint8, 255), (qint16, -1), (quint16, 65535),
                      (qint32, -1), (int, -1), (quint32, 2 ** 32 - 1),
                      (qint64, -1), (quint64, 2 ** 64 - 1)):
      self.assertEqual(full._toFloatingPoint(cls), want)
    high = self._reader(0x1b, struct.pack('>Q', 0x8000000080008080))
    for cls, want in ((quint8, 0x80), (qint16, -0x7f80),
                      (int, 0x8080 - 2 ** 31),
                      (qint64, 0x8000000080008080 - 2 ** 64)):
      self.assertEqual(high._toFloatingPoint(cls), want)

  def test_to_floating_point_refused(self) -> None:
    """A type the template has no form of in Python, bool among them, is
    refused before C++."""
    from cutienator.cute import CuteNumber
    from cutienator.QtCore import QPoint
    reader = self._reader(0xfb, struct.pack('>d', 1.5))
    for cls in (bool, complex, str, CuteNumber, object, None, 'qreal',
                'double', 'long double', 'qfloat16', 'int', '', 8, 1.5,
                type(reader), QPoint):
      with self.assertRaises(TypeError):
        reader._toFloatingPoint(cls)
    with self.assertRaises(TypeError):
      reader._toFloatingPoint()
    self.assertEqual(reader._toFloatingPoint(float), 1.5)
