"""
TestValuesInPlace asks the values that stand in an array or a map of CBOR and
of JSON what a value apart from them says. By hand: such a value is of use
only where it stands, and Charon makes none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Iterator, List, Tuple

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QCborArray, QCborMap
from cutienator.QtCore import QCborSimpleType, QCborValue, QDate, QDateTime
from cutienator.QtCore import QJsonArray, QJsonObject, QJsonValue
from cutienator.QtCore import QRegularExpression, QTime, QTimeZone, QUrl
from cutienator.QtCore import QUuid

ASKED = (
    'type', 'isInteger', 'isByteArray', 'isString', 'isArray', 'isMap',
    'isTag', 'isFalse', 'isTrue', 'isBool', 'isNull', 'isUndefined',
    'isDouble', 'isDateTime', 'isUrl', 'isRegularExpression', 'isUuid',
    'isInvalid', 'isContainer', 'isSimpleType', 'toSimpleType',
    'toInteger', 'toBool', 'toDouble', 'toByteArray', 'toString',
    'toStringView', 'toDateTime', 'toUrl', 'toRegularExpression', 'toUuid',
    'toArray', 'toMap', 'toVariant', 'toJsonValue', 'toCbor',
    'toDiagnosticNotation')
OF_JSON = (
    'type', 'isNull', 'isBool', 'isDouble', 'isString', 'isArray',
    'isObject', 'isUndefined', 'toBool', 'toInt', 'toInteger', 'toDouble',
    'toString', 'toArray', 'toObject', 'toVariant')


class TestValuesInPlace(BaseTest):
  """QCborValueRef, QCborValueConstRef, QJsonValueRef and
  QJsonValueConstRef."""

  @staticmethod
  def values() -> List[QCborValue]:
    """Gives one of every type."""
    time = QDateTime(QDate(2026, 12, 25), QTime(13, 45, 6), QTimeZone.utc())
    return [
        QCborValue(5), QCborValue(-7), QCborValue(2.5), QCborValue('hay'),
        QCborValue(QByteArray(b'\0\xff')), QCborValue(True),
        QCborValue(False), QCborValue(QCborSimpleType.Null),
        QCborValue(QCborSimpleType.Undefined), QCborValue(time),
        QCborValue(QUrl('https://example.org/a')),
        QCborValue(QRegularExpression('a+')),
        QCborValue(QUuid('{12345678-1234-1234-1234-123456789abc}')),
        QCborValue(QCborArray([QCborValue(1), QCborValue('b')])),
        QCborValue(QCborMap({'k': QCborValue(3)}))]

  def places(self) -> Iterator[Tuple[QCborValue, Any, str]]:
    """Gives each value with one in each place that holds the same."""
    values, array, table = self.values(), QCborArray(), QCborMap()
    for at, value in enumerate(values):
      array.append(value)
      table.insert(at, value)
    for at, value in enumerate(values):
      yield value, array.begin()[at], 'array'
      yield value, array.constBegin()[at], 'array read only'
      yield value, table.find(at).value(), 'map'
      yield value, table.constFind(at).value(), 'map read only'

  def test_cbor(self) -> None:
    """Every question, of every type, in every place."""
    count = 0
    for value, place, where in self.places():
      for name in ASKED:
        given, wanted = (getattr(each, name)() for each in (place, value))
        self.assertEqual(given, wanted, '%s of %s, %s' % (
            name, value, where))
        self.assertIs(type(given), type(wanted), name)
        count += 1
      self.assertTrue(place == value, where)
      self.assertEqual(place.compare(value), 0)
      self.assertEqual(place.taggedValue(), value.taggedValue())
      self.assertEqual(place.tag(), value.tag())
    self.assertEqual(count, 15 * 4 * len(ASKED))

  def test_cbor_defaults(self) -> None:
    """What a program gives for a value of another type."""
    array = QCborArray([QCborValue('text')])
    for place in (array.begin()[0], array.constBegin()[0]):
      self.assertEqual(place.toInteger(9), 9)
      self.assertTrue(place.toBool(True))
      self.assertEqual(place.toDouble(1.5), 1.5)
      self.assertEqual(
          place.toUrl(QUrl('https://example.org')).host(), 'example.org')
      self.assertEqual(bytes(place.toByteArray(QByteArray(b'x'))), b'x')
      self.assertEqual(place.toSimpleType(QCborSimpleType.Null),
                       QCborSimpleType.Null)
      self.assertFalse(place.isSimpleType(QCborSimpleType.Null))
    array = QCborArray([QCborValue(5)])
    for place in (array.begin()[0], array.constBegin()[0]):
      self.assertEqual(place.toString('none'), 'none')

  def test_cbor_written(self) -> None:
    """What is written there the container holds."""
    array = QCborArray([QCborValue(1), QCborValue(2)])
    first = array.begin()[0]
    array[0] = QCborValue('new')
    self.assertEqual(array.at(0).toString(), 'new')
    self.assertEqual(first.toString(), 'new')
    self.assertLess(array.begin()[1].compare(array.at(0)), 0)

  def test_json(self) -> None:
    """The same for JSON."""
    values = [
        QJsonValue(True), QJsonValue(False), QJsonValue(5), QJsonValue(2.5),
        QJsonValue('hay'), QJsonValue(), QJsonValue(QJsonArray([1, 'b'])),
        QJsonValue(QJsonObject({'k': 3}))]
    array, table = QJsonArray(), QJsonObject()
    for at, value in enumerate(values):
      array.append(value)
      table.insert('k%d' % at, value)
    for at, value in enumerate(values):
      for where, place in (
          ('array', array.begin()[at]),
          ('array, read only', array.constBegin()[at]),
          ('object', table.find('k%d' % at).value()),
          ('object, read only', table.constFind('k%d' % at).value())):
        for name in OF_JSON:
          given, wanted = (getattr(each, name)() for each in (place, value))
          self.assertEqual(given, wanted, '%s of %s, %s' % (
              name, value, where))
          self.assertIs(type(given), type(wanted), name)
        self.assertTrue(place == value, where)
    self.assertEqual(array.begin()[4].toInt(9), 9)
    self.assertEqual(array.begin()[2].toString('none'), 'none')
    array[2] = QJsonValue('new')
    self.assertEqual(array.at(2).toString(), 'new')
