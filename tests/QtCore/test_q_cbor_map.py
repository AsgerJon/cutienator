"""
TestQCborMap asks each function of QCborMap what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QCborMap, QCborValue, QHash
from cutienator.QtCore import QJsonDocument, QLatin1String, QList, QMap
from cutienator.QtCore import QVariant

from tests.charon_test import CharonTest


class TestQCborMap(CharonTest):
  """The functions of QCborMap."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborValue.fromCbor(
        QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap()
    self.other = QCborValue.fromCbor(
        QByteArray(b'\xa2\x02\x61b\x63abc\x01')).toMap()
    self.empty = QCborMap()

  def test_from_variant_map(self) -> None:
    """What 'fromVariantMap' answers."""
    #  QCborMap QCborMap::fromVariantMap(const QVariantMap &map)
    self.assertAnswer(
        QCborMap.fromVariantMap(
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        QCborValue.fromCbor(
            QByteArray(b'\xa2kHello World\x05habcdefghb12')).toMap())
    self.assertAnswer(
        QCborMap.fromVariantMap(
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        QCborValue.fromCbor(
            QByteArray(
                b'\xa2kHello Worldb12habcdefgh\xfb@\x04\x00\x00'
                b'\x00\x00\x00\x00')).toMap())

  def test_from_json_object(self) -> None:
    """What 'fromJsonObject' answers."""
    #  QCborMap QCborMap::fromJsonObject(const QJsonObject &o)
    self.assertAnswer(
        QCborMap.fromJsonObject(
            QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()),
        QCborValue.fromCbor(QByteArray(b'\xa2habcdefgh\x01abac')).toMap())
    self.assertAnswer(
        QCborMap.fromJsonObject(
            QJsonDocument.fromJson(
                b'{"Hello World": [1], "d": 2.5}').object()),
        QCborValue.fromCbor(
            QByteArray(
                b'\xa2kHello World\x81\x01ad\xfb@\x04\x00\x00\x00'
                b'\x00\x00\x00')).toMap())

  def test_to_cbor_value(self) -> None:
    """What 'toCborValue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QCborValue QCborMap::toCborValue() const
    self.assertAnswer(
        one.toCborValue(),
        QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')))
    self.assertAnswer(
        other.toCborValue(),
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')))
    self.assertAnswer(
        empty.toCborValue(), QCborValue.fromCbor(QByteArray(b'\xa0')))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QCborMap::size() const
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(empty.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborMap::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QList<QCborValue> QCborMap::keys() const
    self.assertAnswer(
        one.keys(),
        QList[QCborValue](
            [
                QCborValue.fromCbor(QByteArray(b'\x03')),
                QCborValue.fromCbor(QByteArray(b'aa'))]))
    self.assertAnswer(
        other.keys(),
        QList[QCborValue](
            [
                QCborValue.fromCbor(QByteArray(b'\x02')),
                QCborValue.fromCbor(QByteArray(b'cabc'))]))
    self.assertAnswer(empty.keys(), QList[QCborValue]([]))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborMap::value(qint64 key) const
    self.assertAnswer(one.value(2), QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other.value(3), QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  QCborValue QCborMap::value(QLatin1StringView key) const
    self.assertAnswer(
        one.value(QLatin1String('Hello World')),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other.value(QLatin1String('abcdefgh')),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  QCborValue QCborMap::value(const QString &key) const
    self.assertAnswer(
        one.value('Hello World'), QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other.value('abcdefgh'), QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  QCborValue QCborMap::value(const QCborValue &key) const
    self.assertAnswer(
        one.value(QCborValue('abc')),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other.value(QCborValue(2.5)),
        QCborValue.fromCbor(QByteArray(b'\xf7')))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QCborMap::contains(qint64 key) const
    self.assertAnswer(one.contains(2), False)
    self.assertAnswer(other.contains(3), False)
    self.assertAnswer(one.contains(5), False)
    self.assertAnswer(other.contains(7), False)
    #  bool QCborMap::contains(QLatin1StringView key) const
    self.assertAnswer(one.contains(QLatin1String('Hello World')), False)
    self.assertAnswer(other.contains(QLatin1String('abcdefgh')), False)
    self.assertAnswer(one.contains(QLatin1String('x=1; y=2')), False)
    self.assertAnswer(other.contains(QLatin1String('Hello World')), False)
    #  bool QCborMap::contains(const QString &key) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), False)
    #  bool QCborMap::contains(const QCborValue &key) const
    self.assertAnswer(one.contains(QCborValue('abc')), False)
    self.assertAnswer(other.contains(QCborValue(2.5)), False)
    self.assertAnswer(one.contains(QCborValue(True)), False)
    self.assertAnswer(other.contains(QCborValue('abc')), True)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QCborMap::compare(const QCborMap &other) const
    self.assertAnswer(self.sign(one.compare(other)), 1)
    self.assertAnswer(self.sign(other.compare(one)), -1)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborMap::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)
    self.assertAnswer(empty.empty(), True)

  def test_to_variant_map(self) -> None:
    """What 'toVariantMap' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVariantMap QCborMap::toVariantMap() const
    self.assertAnswer(
        one.toVariantMap(),
        QMap[str, QVariant]({'3': QVariant(5), 'a': QVariant(7)}))
    self.assertAnswer(
        other.toVariantMap(),
        QMap[str, QVariant]({'2': QVariant('b'), 'abc': QVariant(1)}))
    self.assertAnswer(empty.toVariantMap(), QMap[str, QVariant]({}))

  def test_to_variant_hash(self) -> None:
    """What 'toVariantHash' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVariantHash QCborMap::toVariantHash() const
    self.assertAnswer(
        one.toVariantHash(),
        QHash[str, QVariant]({'3': QVariant(5), 'a': QVariant(7)}))
    self.assertAnswer(
        other.toVariantHash(),
        QHash[str, QVariant]({'2': QVariant('b'), 'abc': QVariant(1)}))
    self.assertAnswer(empty.toVariantHash(), QHash[str, QVariant]({}))

  def test_to_json_object(self) -> None:
    """What 'toJsonObject' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonObject QCborMap::toJsonObject() const
    self.assertAnswer(
        one.toJsonObject(),
        QJsonDocument.fromJson(b'{"3":5,"a":7}').object())
    self.assertAnswer(
        other.toJsonObject(),
        QJsonDocument.fromJson(b'{"2":"b","abc":1}').object())
    self.assertAnswer(
        empty.toJsonObject(), QJsonDocument.fromJson(b'{}').object())

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  const QCborValue QCborMap::operator[](qint64 key) const
    self.assertAnswer(one[2], QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(other[3], QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  const QCborValue QCborMap::operator[](QLatin1StringView key) const
    self.assertAnswer(
        one[QLatin1String('Hello World')],
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other[QLatin1String('abcdefgh')],
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  const QCborValue QCborMap::operator[](const QString &key) const
    self.assertAnswer(
        one['Hello World'], QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other['abcdefgh'], QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  const QCborValue QCborMap::operator[](const QCborValue &key) const
    self.assertAnswer(
        one[QCborValue('abc')], QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other[QCborValue(2.5)], QCborValue.fromCbor(QByteArray(b'\xf7')))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCborMap &lhs, const QCborMap &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QCborValue.fromCbor(
            QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap(),
        False)
    #  bool operator==(const QCborMap &lhs, const QCborValue &rhs)
    self.assertAnswer(one == QCborValue('abc'), False)
    self.assertAnswer(other == QCborValue(2.5), False)
    self.assertAnswer(one == QCborValue(True), False)
    self.assertAnswer(other == QCborValue('abc'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCborMap &lhs, const QCborMap &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QCborValue.fromCbor(
            QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap(),
        True)
    #  bool operator!=(const QCborMap &lhs, const QCborValue &rhs)
    self.assertAnswer(one != QCborValue('abc'), True)
    self.assertAnswer(other != QCborValue(2.5), True)
    self.assertAnswer(one != QCborValue(True), True)
    self.assertAnswer(other != QCborValue('abc'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QCborMap &lhs, const QCborMap &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QCborValue.fromCbor(
            QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap(),
        True)
    #  bool operator<(const QCborMap &lhs, const QCborValue &rhs)
    self.assertAnswer(one < QCborValue('abc'), False)
    self.assertAnswer(other < QCborValue(2.5), True)
    self.assertAnswer(one < QCborValue(True), True)
    self.assertAnswer(other < QCborValue('abc'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QCborMap &lhs, const QCborMap &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(
        other > QCborValue.fromCbor(
            QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap(),
        False)
    #  bool operator>(const QCborMap &lhs, const QCborValue &rhs)
    self.assertAnswer(one > QCborValue('abc'), True)
    self.assertAnswer(other > QCborValue(2.5), False)
    self.assertAnswer(one > QCborValue(True), False)
    self.assertAnswer(other > QCborValue('abc'), True)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QCborMap &lhs, const QCborMap &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(
        other <= QCborValue.fromCbor(
            QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap(),
        True)
    #  bool operator<=(const QCborMap &lhs, const QCborValue &rhs)
    self.assertAnswer(one <= QCborValue('abc'), False)
    self.assertAnswer(other <= QCborValue(2.5), True)
    self.assertAnswer(one <= QCborValue(True), True)
    self.assertAnswer(other <= QCborValue('abc'), False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QCborMap &lhs, const QCborMap &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(
        other >= QCborValue.fromCbor(
            QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap(),
        False)
    #  bool operator>=(const QCborMap &lhs, const QCborValue &rhs)
    self.assertAnswer(one >= QCborValue('abc'), True)
    self.assertAnswer(other >= QCborValue(2.5), False)
    self.assertAnswer(one >= QCborValue(True), False)
    self.assertAnswer(other >= QCborValue('abc'), True)

  def test_made(self) -> None:
    """What a new QCborMap answers."""
    #  QCborMap::QCborMap()
    self.assertAnswer(
        QCborMap(), QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
    #  QCborMap::QCborMap(const QCborMap &other)
    self.assertAnswer(
        QCborMap(
            QCborValue.fromCbor(
                QByteArray(b'\xa2\x02\x61b\x63abc\x01')).toMap()),
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    self.assertAnswer(
        QCborMap(
            QCborValue.fromCbor(
                QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap()),
        QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCborMap::swap(QCborMap &other)
    given = QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap()
    one.swap(given)
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    self.assertAnswer(
        given,
        QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    given = QCborValue.fromCbor(
        QByteArray(b'\xa2\x02\x61b\x63abc\x01')).toMap()
    other.swap(given)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    self.assertAnswer(
        given,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QCborMap::clear()
    one.clear()
    self.assertAnswer(one, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
    other.clear()
    self.assertAnswer(
        other, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
    empty.clear()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborMap::take(qint64 key)
    self.assertAnswer(one.take(2), QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    self.assertAnswer(
        other.take(3), QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  QCborValue QCborMap::take(QLatin1StringView key)
    self.assertAnswer(
        one.take(QLatin1String('Hello World')),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    self.assertAnswer(
        other.take(QLatin1String('abcdefgh')),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  QCborValue QCborMap::take(const QString &key)
    self.assertAnswer(
        one.take('Hello World'), QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    self.assertAnswer(
        other.take('abcdefgh'), QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  QCborValue QCborMap::take(const QCborValue &key)
    self.assertAnswer(
        one.take(QCborValue('abc')),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    self.assertAnswer(
        other.take(QCborValue(2.5)),
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QCborMap::remove(qint64 key)
    one.remove(2)
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.remove(3)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  void QCborMap::remove(QLatin1StringView key)
    one.remove(QLatin1String('Hello World'))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.remove(QLatin1String('abcdefgh'))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  void QCborMap::remove(const QString &key)
    one.remove('Hello World')
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.remove('abcdefgh')
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  void QCborMap::remove(const QCborValue &key)
    one.remove(QCborValue('abc'))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.remove(QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QCborMap::begin()
    one.begin()
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.begin()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    empty.begin()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QCborMap::end()
    one.end()
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.end()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    empty.end()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  iterator QCborMap::find(qint64 key)
    one.find(2)
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.find(3)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  iterator QCborMap::find(QLatin1StringView key)
    one.find(QLatin1String('Hello World'))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.find(QLatin1String('abcdefgh'))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  iterator QCborMap::find(const QString &key)
    one.find('Hello World')
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.find('abcdefgh')
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    #  iterator QCborMap::find(const QCborValue &key)
    one.find(QCborValue('abc'))
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.find(QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  iterator QCborMap::insert(qint64 key, const QCborValue &value_)
    one.insert(2, QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\xa3\x03\x05aa\x07\x02cabc')).toMap())
    other.insert(3, QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa3\x02abcabc\x01\x03\xfb@\x04\x00\x00\x00\x00'
                b'\x00\x00')).toMap())
    #  iterator QCborMap::insert(QLatin1StringView key, const QCborValue
    #      &value_)
    one.insert(QLatin1String('Hello World'), QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa4\x03\x05aa\x07\x02cabckHello Worldcabc')).toMap())
    other.insert(QLatin1String('abcdefgh'), QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa4\x02abcabc\x01\x03\xfb@\x04\x00\x00\x00\x00'
                b'\x00\x00habcdefgh\xfb@\x04\x00\x00\x00\x00\x00'
                b'\x00')).toMap())
    #  iterator QCborMap::insert(const QString &key, const QCborValue
    #      &value_)
    one.insert('Hello World', QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa4\x03\x05aa\x07\x02cabckHello Worldcabc')).toMap())
    other.insert('abcdefgh', QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa4\x02abcabc\x01\x03\xfb@\x04\x00\x00\x00\x00'
                b'\x00\x00habcdefgh\xfb@\x04\x00\x00\x00\x00\x00'
                b'\x00')).toMap())
    #  iterator QCborMap::insert(const QCborValue &key, const QCborValue
    #      &value_)
    one.insert(QCborValue('abc'), QCborValue(2.5))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa5\x03\x05aa\x07\x02cabckHello Worldcabccabc'
                b'\xfb@\x04\x00\x00\x00\x00\x00\x00')).toMap())
    other.insert(QCborValue(2.5), QCborValue(True))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\xa5\x02abcabc\x01\x03\xfb@\x04\x00\x00\x00\x00'
                b'\x00\x00habcdefgh\xfb@\x04\x00\x00\x00\x00\x00'
                b'\x00\xfb@\x04\x00\x00\x00\x00\x00\x00\xf5')).toMap())

  def test_key_value_begin(self) -> None:
    """What 'keyValueBegin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  key_value_iterator QCborMap::keyValueBegin()
    one.keyValueBegin()
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.keyValueBegin()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    empty.keyValueBegin()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())

  def test_key_value_end(self) -> None:
    """What 'keyValueEnd' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  key_value_iterator QCborMap::keyValueEnd()
    one.keyValueEnd()
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    other.keyValueEnd()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())
    empty.keyValueEnd()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
