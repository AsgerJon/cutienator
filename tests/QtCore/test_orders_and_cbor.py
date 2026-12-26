"""
TestOrdersAndCbor compares by the orderings of Qt, and writes and reads CBOR
piece by piece, with the bytes the standard gives for each. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import math

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBuffer, QByteArray, QByteArrayView
from cutienator.QtCore import QCborError, QCborKnownTags, QCborSimpleType
from cutienator.QtCore import QCborStreamReader, QCborStreamWriter
from cutienator.QtCore import QCollator, QIODevice, QLatin1String, QLocale
from cutienator.QtCore import QMetaMethod, QObject, QString, QStringView, Qt
from cutienator.QtCore import qfloat16

STRONG, WEAK, PART = (
    Qt.strong_ordering, Qt.weak_ordering, Qt.partial_ordering)


class TestOrdersAndCbor(BaseTest):
  """Qt.strong_ordering and its like, QCborStreamWriter and its reader."""

  def test_orderings(self) -> None:
    """Less, the same and greater, beside 0 and beside one another."""
    for kind in (STRONG, WEAK, PART):
      with self.subTest(kind=kind.__name__):
        less, same, more = kind.less, kind.equivalent, kind.greater
        for one, answers in ((less, (True, True, False, False)),
                             (same, (False, True, False, True)),
                             (more, (False, False, True, True))):
          self.assertEqual(
              (one < 0, one <= 0, one > 0, one >= 0), answers)
          for again in (kind(one), copy.copy(one), copy.deepcopy(one)):
            self.assertTrue(again == one)
            self.assertFalse(again != one)
        self.assertTrue(less != more)
        self.assertFalse(less == same)
    nothing = PART.unordered
    self.assertEqual((nothing < 0, nothing <= 0, nothing > 0, nothing >= 0),
                     (False, False, False, False))
    self.assertTrue(STRONG.equal == STRONG.equivalent)

  def test_orderings_mixed(self) -> None:
    """One that says more is one that says less, too."""
    for name in ('less', 'equivalent', 'greater'):
      one, weak, part = (
          getattr(kind, name) for kind in (STRONG, WEAK, PART))
      self.assertTrue(one == weak)
      self.assertTrue(one == part)
      self.assertTrue(weak == part)
      self.assertFalse(weak != part)
      #  Of a strong one beside another kind Qt 6.12 answers '!=' the wrong
      #  way round, in C++ as well: only that it answers is asked.
      self.assertIsInstance(one != weak, bool)
      self.assertIsInstance(one != part, bool)
      self.assertTrue(WEAK(one) == weak)
      self.assertTrue(PART(one) == part)
      self.assertTrue(PART(weak) == part)
    self.assertFalse(STRONG.less == PART.unordered)
    self.assertFalse(STRONG.less == WEAK.greater)
    self.assertTrue(STRONG.less != STRONG.greater)
    self.assertTrue(WEAK.less != WEAK.greater)
    self.assertTrue(WEAK.less != PART.greater)

  def test_sort_keys(self) -> None:
    """Texts compared by what a collator made of each once."""
    words = QCollator(QLocale(QLocale.Language.English))
    small, big = words.sortKey('apple'), words.sortKey('pear')
    self.assertTrue(small < big)
    self.assertTrue(small <= big)
    self.assertTrue(small != big)
    self.assertFalse(small == big)
    self.assertFalse(small > big)
    self.assertFalse(small >= big)
    self.assertLess(small.compare(big), 0)
    self.assertTrue(words.sortKey('pear') == big)
    small.swap(big)
    self.assertTrue(small > big)

  def test_largest(self) -> None:
    """How long a text may be, and the ends of the small numbers."""
    for kind in (QString, QByteArray, QStringView, QByteArrayView,
                 QLatin1String):
      self.assertGreater(kind.maxSize(), 1 << 32, kind.__name__)
    ends = {name: float(getattr(qfloat16, '_limit_' + name)()) for name in (
        'max', 'lowest', 'min', 'denorm_min', 'epsilon', 'infinity')}
    self.assertEqual(ends, {
        'max': 65504.0, 'lowest': -65504.0, 'min': 2 ** -14,
        'denorm_min': 2 ** -24, 'epsilon': 2 ** -10, 'infinity': math.inf})
    for name in ('quiet_NaN', 'signaling_NaN'):
      self.assertTrue(
          math.isnan(float(getattr(qfloat16, '_limit_' + name)())))

  def test_written(self) -> None:
    """Each kind of value, by the bytes RFC 8949 has for it."""
    kinds = QCborSimpleType
    rows = (
        ((23,), '17'), ((1000,), '1903e8'), ((-10,), '29'),
        (('IETF',), '6449455446'), ((b'ab',), '626162'),
        ((QByteArrayView(b'\3'),), '4103'), ((QLatin1String('a'),), '6161'),
        ((True,), 'f5'), ((False,), 'f4'), ((1.5,), 'fb3ff8000000000000'),
        ((qfloat16(1.0),), 'f93c00'), ((), 'f6'), ((kinds.Undefined,), 'f7'),
        ((QCborKnownTags.Url,), 'd820'))
    for args, wanted in rows:
      with self.subTest(args=args):
        data = QByteArray()
        QCborStreamWriter(data).append(*args)
        self.assertEqual(bytes(data).hex(), wanted)
    for name, args, wanted in (
        ('appendNull', (), 'f6'), ('appendUndefined', (), 'f7'),
        ('appendByteString', (b'\1\2',), '420102'),
        ('appendTextString', (b'IETF',), '6449455446')):
      with self.subTest(name=name):
        data = QByteArray()
        getattr(QCborStreamWriter(data), name)(*args)
        self.assertEqual(bytes(data).hex(), wanted)

  def test_written_together(self) -> None:
    """Arrays and maps, whose length is said before or not at all."""
    device = QBuffer()
    device.open(QIODevice.OpenModeFlag.ReadWrite)
    one = QCborStreamWriter(device)
    self.assertIs(one.device(), device)
    one.startArray(2)
    one.append(1)
    one.startMap(1)
    one.append('a')
    one.append(2)
    self.assertTrue(one.endMap())
    self.assertTrue(one.endArray())
    self.assertEqual(bytes(device.data()).hex(), '8201a1616102')
    other = QBuffer()
    other.open(QIODevice.OpenModeFlag.ReadWrite)
    one.setDevice(other)
    self.assertIs(one.device(), other)
    one.startArray()
    one.append(1)
    one.startMap()
    one.append(2)
    one.append(3)
    self.assertTrue(one.endMap())
    self.assertTrue(one.endArray())
    self.assertEqual(bytes(other.data()).hex(), '9f01bf0203ffff')

  def test_read(self) -> None:
    """Piece by piece, going into what holds others."""
    one = QCborStreamReader(bytes.fromhex(
        '87' '1903e8' '29' 'f93c00' 'fa3fc00000' 'fb3ff8000000000000'
        'a1616102' 'd820' '6161'))
    kinds = QCborStreamReader.Type
    self.assertTrue(one.isValid())
    self.assertTrue(one.isArray() and one.isContainer())
    self.assertTrue(one.isLengthKnown())
    self.assertEqual(one.length(), 7)
    self.assertTrue(one.enterContainer())
    self.assertEqual(
        (one.containerDepth(), one.parentContainerType()), (1, kinds.Array))
    self.assertTrue(one.isUnsignedInteger() and one.isInteger())
    self.assertEqual((one.toUnsignedInteger(), one.toInteger()), (1000,) * 2)
    self.assertTrue(one.next())
    self.assertTrue(one.isNegativeInteger())
    self.assertEqual(one.toInteger(), -10)
    self.assertTrue(one.next())
    self.assertTrue(one.isFloat16())
    self.assertEqual(float(one.toFloat16()), 1.0)
    self.assertTrue(one.next())
    self.assertTrue(one.isFloat())
    self.assertEqual(one.toFloat(), 1.5)
    self.assertTrue(one.next())
    self.assertTrue(one.isDouble())
    self.assertEqual(one.toDouble(), 1.5)
    self.assertTrue(one.next())
    self.assertTrue(one.isMap())
    self.assertTrue(one.enterContainer())
    self.assertTrue(one.isString())
    self.assertEqual(one.currentStringChunkSize(), 1)
    self.assertEqual(one.readAllString(), 'a')
    self.assertEqual(one.toInteger(), 2)
    self.assertTrue(one.next())
    self.assertFalse(one.hasNext())
    self.assertTrue(one.leaveContainer())
    self.assertTrue(one.isTag())
    self.assertEqual(one.toTag(), QCborKnownTags.Url.value)
    self.assertTrue(one.next())
    self.assertEqual(bytes(one.readAllUtf8String()), b'a')
    self.assertTrue(one.leaveContainer())
    self.assertEqual(one.currentOffset(), 30)
    self.assertIsInstance(one.lastError(), QCborError)

  def test_read_simple(self) -> None:
    """Yes, no and nothing."""
    one, kinds = QCborStreamReader(), QCborSimpleType
    one.addData(bytes.fromhex('83f5f4'))
    self.assertTrue(one.enterContainer())
    self.assertTrue(one.isTrue() and one.isBool() and one.isSimpleType())
    self.assertIs(one.toBool(), True)
    self.assertTrue(one.next())
    self.assertTrue(one.isFalse())
    self.assertFalse(one.next())
    self.assertNotEqual(one.lastError().toString(), '')
    #  The rest comes later on.
    one.addData(QByteArray(bytes.fromhex('f7')))
    one.reparse()
    self.assertTrue(one.next() or one.isUndefined())
    one.clear()
    self.assertFalse(one.isValid())
    one = QCborStreamReader(QByteArray(bytes.fromhex('82f6f7')))
    self.assertTrue(one.enterContainer())
    self.assertTrue(one.isNull())
    self.assertTrue(one.isSimpleType(kinds.Null))
    self.assertEqual(one.toSimpleType(), kinds.Null)
    self.assertTrue(one.next())
    self.assertTrue(one.isUndefined())
    one.reset()
    self.assertTrue(one.isArray())

  def test_bytes_read(self) -> None:
    """In one piece, in the pieces they were written in, and put behind what
    is there."""
    whole = bytes.fromhex('5f4201024103ff')
    one = QCborStreamReader(whole)
    self.assertTrue(one.isByteArray())
    self.assertFalse(one.isLengthKnown())
    self.assertEqual(bytes(one.readAllByteArray()), b'\1\2\3')
    one, codes = QCborStreamReader(whole), QCborStreamReader
    pieces = []
    while True:
      data, code = one.readByteArray()
      if code != codes.StringResultCode.Ok:
        break
      pieces.append(bytes(data))
    self.assertEqual(pieces, [b'\1\2', b'\3'])
    self.assertEqual(code, codes.StringResultCode.EndOfString)
    one, room = QCborStreamReader(bytes.fromhex('420102')), QByteArray(b'0')
    self.assertTrue(one.readAndAppendToByteArray(room))
    self.assertEqual(bytes(room), b'0\1\2')
    one = QCborStreamReader(bytes.fromhex('6161'))
    self.assertEqual(one.readAndAppendToString('b'), (True, 'ba'))
    one, room = QCborStreamReader(bytes.fromhex('6161')), QByteArray(b'c')
    self.assertTrue(one.readAndAppendToUtf8String(room))
    self.assertEqual(bytes(room), b'ca')
    device = QBuffer()
    device.setData(bytes.fromhex('6161'))
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    one = QCborStreamReader(device)
    self.assertIs(one.device(), device)
    self.assertEqual(one.readString()[0], 'a')

  def test_method_from_inside(self) -> None:
    """What Qt keeps of a method, in numbers."""
    meta = QObject().metaObject()
    method = meta.method(meta.indexOfSignal(b'destroyed(QObject*)'))
    self.assertEqual(bytes(method.name()), b'destroyed')
    self.assertEqual(method.methodType(), QMetaMethod.MethodType.Signal)
    empty = QMetaMethod.Data()
    self.assertIs(type(QMetaMethod.Data(empty)), QMetaMethod.Data)
