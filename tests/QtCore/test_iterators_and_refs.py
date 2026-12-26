"""
TestIteratorsAndRefs walks through arrays and maps of JSON and of CBOR by
their iterators, and asks the references they give. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
from typing import Any, Callable

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QCborArray, QCborMap
from cutienator.QtCore import QCborSimpleType, QCborValue, QDateTime
from cutienator.QtCore import QJsonArray, QJsonObject, QJsonValue
from cutienator.QtCore import QJsonValueConstRef, QLatin1String
from cutienator.QtCore import QRegularExpression, QUrl, QUuid

NUMBERS = [10, 11, 12, 13, 14, 15]
NAMES = ['a', 'b', 'c', 'd', 'e', 'f']


class TestIteratorsAndRefs(BaseTest):
  """The iterators of QJsonArray, QJsonObject, QCborArray and QCborMap."""

  def walk(self, first: Any, last: Any, read: Callable) -> None:
    """
    Walks about between two iterators of six items, and compares each place
    with the others.

    Parameters
    ----------

    first : Any
      Where the first item is.

    last : Any
      Behind the last item.

    read : Callable
      Gives the number at an iterator: 10 is the first, 15 the last.
    """
    make = type(first)
    self.assertEqual(last - first, 6)
    self.assertEqual(read(first), 10)
    self.assertEqual(read(first + 3), 13)
    self.assertEqual(read(last - 1), 15)
    here = make(first)
    self.assertTrue(here == first)
    self.assertFalse(here != first)
    kept = here
    here += 4
    self.assertIs(here, kept)
    self.assertEqual(read(here), 14)
    here -= 3
    self.assertEqual(read(here), 11)
    self.assertEqual(here - first, 1)
    self.assertEqual(first - here, -1)
    self.assertTrue(here != first)
    self.assertFalse(here == first)
    for one, other, isLess in (
        (first, here, True), (here, first, False), (here, here, False)):
      isSame = one is other
      self.assertIs(one < other, isLess)
      self.assertIs(one <= other, isLess or isSame)
      self.assertIs(one > other, not isLess and not isSame)
      self.assertIs(one >= other, not isLess)
    for again in (copy.copy(here), copy.deepcopy(here)):
      self.assertIs(type(again), make)
      self.assertTrue(again == here)
      again += 1
      self.assertEqual(read(again), 12)
      self.assertEqual(read(here), 11)
    self.assertIs(type(make()), make)

  def test_json_array(self) -> None:
    """Both iterators of a QJsonArray, one that writes among them."""
    array = QJsonArray(NUMBERS)

    def read(place: Any) -> int:
      """Gives the number there."""
      return place[0].toInt()

    self.walk(array.begin(), array.end(), read)
    self.walk(array.constBegin(), array.constEnd(), read)
    self.walk(array.cbegin(), array.cend(), read)
    self.assertEqual(array.begin()[2].toInt(), 12)
    self.assertEqual(array.constBegin()[2].toInt(), 12)
    made = QJsonArray.const_iterator(array, 2)
    self.assertEqual(read(made), 12)
    self.assertEqual(read(QJsonArray.iterator(array, 4)), 14)
    place = array.insert(array.begin() + 1, QJsonValue(99))
    self.assertEqual(read(place), 99)
    self.assertEqual([each.toInt() for each in array],
                     [10, 99, 11, 12, 13, 14, 15])
    place = array.erase(array.begin() + 1)
    self.assertEqual(read(place), 11)
    self.assertEqual([each.toInt() for each in array], NUMBERS)

  def test_json_object(self) -> None:
    """Those of a QJsonObject have a key too."""
    one = QJsonObject(dict(zip(NAMES, NUMBERS)))

    def read(place: Any) -> int:
      """Gives the number there."""
      return place.value().toInt()

    self.walk(one.begin(), one.end(), read)
    self.walk(one.constBegin(), one.constEnd(), read)
    self.walk(one.cbegin(), one.cend(), read)
    for first in (one.begin(), one.constBegin()):
      self.assertEqual(first.key(), 'a')
      self.assertEqual((first + 2).key(), 'c')
      self.assertEqual((first + 2).keyView(), 'c')
      self.assertEqual(first[4].toInt(), 14)
    self.assertEqual(QJsonObject.iterator(one, 3).key(), 'd')
    self.assertEqual(QJsonObject.const_iterator(one, 5).key(), 'f')
    self.assertEqual(one.find('c').key(), 'c')
    self.assertEqual(one.constFind(QLatin1String('d')).key(), 'd')
    self.assertTrue(one.constFind('nothing') == one.constEnd())
    self.assertEqual(one.erase(one.find('b')).key(), 'c')
    self.assertEqual([*one.keys()], ['a', 'c', 'd', 'e', 'f'])

  def test_cbor_array(self) -> None:
    """Both of a QCborArray."""
    array = QCborArray(NUMBERS)

    def read(place: Any) -> int:
      """Gives the number there."""
      return place[0].toInteger()

    self.walk(array.begin(), array.end(), read)
    self.walk(array.constBegin(), array.constEnd(), read)
    self.walk(array.cbegin(), array.cend(), read)
    self.assertEqual(array.begin()[2].toInteger(), 12)
    place = array.insert(array.constBegin() + 1, QCborValue(98))
    self.assertEqual(read(place), 98)
    place = array.insert(array.begin() + 1, QCborValue(99))
    self.assertEqual(read(place), 99)
    self.assertEqual(read(array.erase(array.begin() + 1)), 98)
    self.assertEqual(read(array.erase(array.constBegin() + 1)), 11)
    self.assertEqual(array.extract(array.begin()).toInteger(), 10)
    self.assertEqual(array.extract(array.constBegin()).toInteger(), 11)
    self.assertEqual([each.toInteger() for each in array], NUMBERS[2:])

  def test_cbor_map(self) -> None:
    """Those of a QCborMap, and pairs of a key and what it stands for."""
    one = QCborMap(dict(zip(NAMES, NUMBERS)))

    def read(place: Any) -> int:
      """Gives the number there."""
      return place.value().toInteger()

    self.walk(one.begin(), one.end(), read)
    self.walk(one.constBegin(), one.constEnd(), read)
    self.walk(one.cbegin(), one.cend(), read)
    for first in (one.begin(), one.constBegin()):
      self.assertEqual((first + 2).key().toString(), 'c')
      self.assertEqual((first + 2).keyRef().toString(), 'c')
    for make, begin, end in (
        (QCborMap.key_value_iterator, one.keyValueBegin(),
         one.keyValueEnd()),
        (QCborMap.const_key_value_iterator, one.constKeyValueBegin(),
         one.constKeyValueEnd())):
      self.assertIs(type(begin), make)
      self.assertTrue(begin != end)
      self.assertFalse(begin == end)
      self.assertEqual(begin.base().key().toString(), 'a')
      self.assertEqual(end.base() - begin.base(), 6)
    self.assertEqual(
        [(key.toString(), value.toInteger())
         for key, value in one.asKeyValueRange()], [*zip(NAMES, NUMBERS)])
    for key in ('b', QLatin1String('b'), QCborValue('b')):
      self.assertEqual(read(one.find(key)), 11)
      self.assertEqual(read(one.constFind(key)), 11)
    one.insert(7, QCborValue('seven'))
    self.assertEqual(one.find(7).value().toString(), 'seven')
    self.assertEqual(one.constFind(7).value().toString(), 'seven')
    self.assertEqual(one.extract(one.find(7)).toString(), 'seven')
    self.assertEqual(one.extract(one.constFind('a')).toInteger(), 10)
    self.assertEqual(one.erase(one.find('b')).key().toString(), 'c')
    self.assertEqual(one.erase(one.constFind('c')).key().toString(), 'd')
    self.assertEqual(one.size(), 3)

  def test_references_of_json(self) -> None:
    """What stands in an array, asked in its place."""
    inner, kind = QJsonObject({'k': 'v'}), QJsonValue.Type
    array = QJsonArray([2.5, 'text', True, None, [1, 2], inner, 7])
    for first in (array.begin(), array.constBegin()):
      with self.subTest(kind=type(first).__qualname__):
        self.assertEqual(
            [first[at].type() for at in range(7)],
            [kind.Double, kind.String, kind.Bool, kind.Null, kind.Array,
             kind.Object, kind.Double])
        for at, name in enumerate((
            'isDouble', 'isString', 'isBool', 'isNull', 'isArray',
            'isObject', 'isDouble')):
          self.assertTrue(getattr(first[at], name)(), name)
          self.assertFalse(getattr(first[(at + 1) % 6], name)(), name)
          self.assertFalse(first[at].isUndefined())
        self.assertEqual(first[0].toDouble(), 2.5)
        self.assertEqual(first[1].toDouble(1.25), 1.25)
        self.assertEqual(first[1].toString(), 'text')
        self.assertEqual(first[1].toStringView(), 'text')
        self.assertEqual(first[0].toString('other'), 'other')
        self.assertEqual(first[0].toStringView('other'), 'other')
        self.assertIs(first[2].toBool(), True)
        self.assertIs(first[0].toBool(True), True)
        self.assertEqual(first[6].toInt(), 7)
        self.assertEqual(first[6].toInteger(), 7)
        self.assertEqual(first[0].toInt(3), 3)
        self.assertEqual(first[0].toInteger(4), 4)
        self.assertEqual(first[4].toArray(), QJsonArray([1, 2]))
        self.assertEqual(first[5].toObject(), inner)
        self.assertEqual(first[6].toVariant().value(), 7)
        self.assertEqual(first[4][1].toInt(), 2)
        self.assertEqual(first[5]['k'].toString(), 'v')
        self.assertEqual(first[5][QLatin1String('k')].toString(), 'v')
        self.assertEqual([each.toInt() for each in first[4]], [1, 2])
        again = QJsonArray([2.5]).begin()
        self.assertTrue(first[0] == again[0])
        self.assertFalse(first[1] == again[0])
        self.assertTrue(first[1] != again[0])
        self.assertFalse(first[0] != again[0])
        self.assertTrue(first[5] == QJsonValue(inner))

  def test_references_by_their_place(self) -> None:
    """One made of an array or an object and a number."""
    array, one = QJsonArray([5, 'b']), QJsonObject({'x': 1, 'y': 'z'})
    first, second = (QJsonValueConstRef(array, 1),
                     QJsonValueConstRef(one, 1))
    self.assertEqual(first.toString(), 'b')
    self.assertEqual(second.toString(), 'z')
    self.assertEqual(QJsonValueConstRef(second).toString(), 'z')
    self.assertEqual(second.objectKey(), 'y')
    self.assertEqual(second.objectKeyView(), 'y')
    self.assertEqual(QJsonValueConstRef.objectKey(second), 'y')
    self.assertEqual(QJsonValueConstRef.objectKeyView(second), 'y')
    self.assertTrue(one == QJsonArray([one]).constBegin()[0])
    self.assertFalse(one != QJsonArray([one]).constBegin()[0])
    self.assertTrue(one != first)
    ask = QJsonValueConstRef
    self.assertEqual(ask.concrete(second), QJsonValue('z'))
    self.assertEqual(ask.concreteType(second), QJsonValue.Type.String)
    self.assertEqual(ask.concreteString(second, 'no'), 'z')
    self.assertEqual(ask.concreteStringView(second, 'no'), 'z')
    number = QJsonValueConstRef(array, 0)
    self.assertEqual(ask.concreteInt(number, 1, True), 5)
    self.assertEqual(ask.concreteDouble(number, 1.0), 5.0)
    self.assertIs(ask.concreteBool(number, True), True)
    self.assertEqual(ask.concreteString(number, 'no'), 'no')

  def test_references_of_cbor(self) -> None:
    """CBOR knows more kinds of values than JSON."""
    moment = QDateTime.fromMSecsSinceEpoch(1700000000000).toUTC()
    mark = QUuid('{12345678-90ab-4def-8123-456789abcdef}')
    kind, plain = QCborValue.Type, QCborSimpleType
    items = [
        (7, kind.Integer, 'isInteger', 'toInteger', 7),
        (2.5, kind.Double, 'isDouble', 'toDouble', 2.5),
        ('text', kind.String, 'isString', 'toString', 'text'),
        (QByteArray(b'raw'), kind.ByteArray, 'isByteArray', 'toByteArray',
         QByteArray(b'raw')),
        (True, kind.TRUE, 'isTrue', 'toBool', True),
        (False, kind.FALSE, 'isFalse', 'toBool', False),
        (moment, kind.DateTime, 'isDateTime', 'toDateTime', moment),
        (QUrl('https://example.org/a'), kind.Url, 'isUrl', 'toUrl',
         QUrl('https://example.org/a')),
        (QRegularExpression('a+'), kind.RegularExpression,
         'isRegularExpression', 'toRegularExpression',
         QRegularExpression('a+')),
        (mark, kind.Uuid, 'isUuid', 'toUuid', mark),
        (QCborArray([1, 2]), kind.Array, 'isArray', 'toArray',
         QCborArray([1, 2])),
        (QCborMap({'k': 'v'}), kind.Map, 'isMap', 'toMap',
         QCborMap({'k': 'v'}))]
    array = QCborArray([])
    for each in items:
      array.append(QCborValue(each[0]))
    for first in (array.begin(), array.constBegin()):
      for at, (_, name, asks, gives, wanted) in enumerate(items):
        with self.subTest(kind=type(first).__qualname__, asks=asks):
          here, next_ = first[at], first[(at + 1) % len(items)]
          self.assertEqual(here.type(), name)
          self.assertTrue(getattr(here, asks)())
          self.assertFalse(getattr(next_, asks)())
          self.assertEqual(getattr(here, gives)(), wanted)
          self.assertFalse(here.isInvalid())
          self.assertFalse(here.isUndefined())
          self.assertFalse(here.isNull())
          self.assertEqual(here.isBool(), wanted in (True, False))
          self.assertEqual(here.isContainer(), at > 9)
          self.assertEqual(here.isTag(), 5 < at < 10)
          self.assertEqual(here.compare(QCborValue(items[at][0])), 0)
          self.assertEqual(
              QCborValue.fromCbor(here.toCbor()), QCborValue(items[at][0]))
      self.assertEqual(first[1].toInteger(3), 2)
      self.assertEqual(first[2].toInteger(3), 3)
      self.assertEqual(first[2].toDouble(1.5), 1.5)
      self.assertIs(first[2].toBool(True), True)
      self.assertEqual(first[0].toString('no'), 'no')
      self.assertEqual(first[0].toByteArray(QByteArray(b'no')),
                       QByteArray(b'no'))
      self.assertEqual(first[0].toArray(QCborArray([9])), QCborArray([9]))
      self.assertEqual(first[0].toMap(QCborMap({'q': 1})),
                       QCborMap({'q': 1}))
      self.assertEqual(first[4].toSimpleType(), plain.TRUE)
      self.assertEqual(first[0].toSimpleType(plain.Null), plain.Null)
      self.assertTrue(first[5].isSimpleType())
      self.assertTrue(first[5].isSimpleType(plain.FALSE))
      self.assertFalse(first[5].isSimpleType(plain.TRUE))
      self.assertFalse(first[0].isSimpleType())
      self.assertEqual(first[7].tag(), 32)
      self.assertEqual(first[0].tag(5), 5)
      self.assertEqual(first[7].taggedValue().toString(),
                       'https://example.org/a')
      self.assertEqual(first[0].taggedValue(QCborValue(8)).toInteger(), 8)
      self.assertEqual(first[10][1].toInteger(), 2)
      self.assertEqual(first[11]['k'].toString(), 'v')
      self.assertEqual(first[11][QLatin1String('k')].toString(), 'v')
      self.assertEqual(first[0].toJsonValue(), QJsonValue(7))
      self.assertEqual(first[2].toVariant().value(), 'text')
      self.assertEqual(first[10].toDiagnosticNotation(), '[1, 2]')
      self.assertEqual(first[2].toDiagnosticNotation(), '"text"')
    self.assertEqual(array.constBegin()[2].toStringView(), 'text')
    self.assertEqual(array.constBegin()[0].toStringView('no'), 'no')

  def test_references_compared(self) -> None:
    """A reference beside another one, a value, an array and a map."""
    first = QCborArray([1, 2, QCborArray([1]), QCborMap({'a': 1})])
    here = first.constBegin()
    small, big = here[0], here[1]
    for other in (big, QCborValue(2)):
      self.assertTrue(small < other)
      self.assertTrue(small <= other)
      self.assertTrue(small != other)
      self.assertFalse(small == other)
      self.assertFalse(small > other)
      self.assertFalse(small >= other)
    for one, same in ((QCborArray([1]), here[2]),
                      (here[0], QCborArray([1]).constBegin()[0]),
                      (here[0], QCborValue(1))):
      self.assertTrue(one == same)
      self.assertFalse(one != same)
      self.assertTrue(one <= same)
      self.assertTrue(one >= same)
      self.assertFalse(one < same)
      self.assertFalse(one > same)
    self.assertTrue(QCborArray([]) < here[2])
    self.assertTrue(QCborMap({}) < here[3])
    #  Qt 6.12 has '==' say no of a map and the same one in an array, in C++
    #  too, though neither is the smaller one.
    self.assertTrue(QCborMap({'a': 1}) <= here[3])
    self.assertTrue(QCborMap({'a': 1}) >= here[3])
    self.assertFalse(QCborMap({'a': 1}) < here[3])
    self.assertFalse(QCborMap({'a': 1}) > here[3])
    self.assertTrue(QCborMap({}) != here[3])
    ask = type(small)
    self.assertEqual(ask.concrete(big), QCborValue(2))
    self.assertEqual(ask.concreteType(big), QCborValue.Type.Integer)
    self.assertEqual(ask.concreteIntegral(big, 9), 2)
    self.assertEqual(ask.concreteDouble(big, 9.0), 2.0)
    self.assertIs(ask.concreteBoolean(big, True), True)
    self.assertEqual(ask.concreteString(big, 'no'), 'no')
    self.assertEqual(ask.concreteStringView(big, 'no'), 'no')
    self.assertEqual(ask.concreteByteArray(big, QByteArray(b'no')),
                     QByteArray(b'no'))
    self.assertIs(ask.comparesEqual_helper(big, QCborValue(2)), True)
    self.assertIs(ask.comparesEqual_helper(big, small), False)
