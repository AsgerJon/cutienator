"""
TestQCborValue asks each function of QCborValue what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QCborSimpleType, QCborValue, QDate
from cutienator.QtCore import QDateTime, QJsonValue, QLatin1String
from cutienator.QtCore import QRegularExpression, QTime, QTimeZone, QUrl
from cutienator.QtCore import QUuid, QVariant

from tests.charon_test import CharonTest


class TestQCborValue(CharonTest):
  """The functions of QCborValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborValue('abc')
    self.other = QCborValue(2.5)
    self.empty = QCborValue()

  def test_from_variant(self) -> None:
    """What 'fromVariant' answers."""
    #  QCborValue QCborValue::fromVariant(const QVariant &variant)
    self.assertAnswer(
        QCborValue.fromVariant(QVariant(5)),
        QCborValue.fromCbor(QByteArray(b'\x05')))
    self.assertAnswer(
        QCborValue.fromVariant(QVariant('12')),
        QCborValue.fromCbor(QByteArray(b'b12')))

  def test_from_json_value(self) -> None:
    """What 'fromJsonValue' answers."""
    #  QCborValue QCborValue::fromJsonValue(const QJsonValue &v)
    self.assertAnswer(
        QCborValue.fromJsonValue(QJsonValue('abc')),
        QCborValue.fromCbor(QByteArray(b'cabc')))
    self.assertAnswer(
        QCborValue.fromJsonValue(QJsonValue(2.5)),
        QCborValue.fromCbor(
            QByteArray(b'\xfb@\x04\x00\x00\x00\x00\x00\x00')))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Type QCborValue::type() const
    self.assertAnswer(one.type(), QCborValue.Type.String)
    self.assertAnswer(other.type(), QCborValue.Type.Double)
    self.assertAnswer(empty.type(), QCborValue.Type.Undefined)

  def test_is_integer(self) -> None:
    """What 'isInteger' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isInteger() const
    self.assertAnswer(one.isInteger(), False)
    self.assertAnswer(other.isInteger(), False)
    self.assertAnswer(empty.isInteger(), False)

  def test_is_byte_array(self) -> None:
    """What 'isByteArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isByteArray() const
    self.assertAnswer(one.isByteArray(), False)
    self.assertAnswer(other.isByteArray(), False)
    self.assertAnswer(empty.isByteArray(), False)

  def test_is_string(self) -> None:
    """What 'isString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isString() const
    self.assertAnswer(one.isString(), True)
    self.assertAnswer(other.isString(), False)
    self.assertAnswer(empty.isString(), False)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), False)
    self.assertAnswer(empty.isArray(), False)

  def test_is_map(self) -> None:
    """What 'isMap' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isMap() const
    self.assertAnswer(one.isMap(), False)
    self.assertAnswer(other.isMap(), False)
    self.assertAnswer(empty.isMap(), False)

  def test_is_tag(self) -> None:
    """What 'isTag' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isTag() const
    self.assertAnswer(one.isTag(), False)
    self.assertAnswer(other.isTag(), False)
    self.assertAnswer(empty.isTag(), False)

  def test_is_false(self) -> None:
    """What 'isFalse' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isFalse() const
    self.assertAnswer(one.isFalse(), False)
    self.assertAnswer(other.isFalse(), False)
    self.assertAnswer(empty.isFalse(), False)

  def test_is_true(self) -> None:
    """What 'isTrue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isTrue() const
    self.assertAnswer(one.isTrue(), False)
    self.assertAnswer(other.isTrue(), False)
    self.assertAnswer(empty.isTrue(), False)

  def test_is_bool(self) -> None:
    """What 'isBool' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isBool() const
    self.assertAnswer(one.isBool(), False)
    self.assertAnswer(other.isBool(), False)
    self.assertAnswer(empty.isBool(), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), False)

  def test_is_undefined(self) -> None:
    """What 'isUndefined' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isUndefined() const
    self.assertAnswer(one.isUndefined(), False)
    self.assertAnswer(other.isUndefined(), False)
    self.assertAnswer(empty.isUndefined(), True)

  def test_is_double(self) -> None:
    """What 'isDouble' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isDouble() const
    self.assertAnswer(one.isDouble(), False)
    self.assertAnswer(other.isDouble(), True)
    self.assertAnswer(empty.isDouble(), False)

  def test_is_date_time(self) -> None:
    """What 'isDateTime' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isDateTime() const
    self.assertAnswer(one.isDateTime(), False)
    self.assertAnswer(other.isDateTime(), False)
    self.assertAnswer(empty.isDateTime(), False)

  def test_is_url(self) -> None:
    """What 'isUrl' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isUrl() const
    self.assertAnswer(one.isUrl(), False)
    self.assertAnswer(other.isUrl(), False)
    self.assertAnswer(empty.isUrl(), False)

  def test_is_regular_expression(self) -> None:
    """What 'isRegularExpression' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isRegularExpression() const
    self.assertAnswer(one.isRegularExpression(), False)
    self.assertAnswer(other.isRegularExpression(), False)
    self.assertAnswer(empty.isRegularExpression(), False)

  def test_is_uuid(self) -> None:
    """What 'isUuid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isUuid() const
    self.assertAnswer(one.isUuid(), False)
    self.assertAnswer(other.isUuid(), False)
    self.assertAnswer(empty.isUuid(), False)

  def test_is_invalid(self) -> None:
    """What 'isInvalid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isInvalid() const
    self.assertAnswer(one.isInvalid(), False)
    self.assertAnswer(other.isInvalid(), False)
    self.assertAnswer(empty.isInvalid(), False)

  def test_is_container(self) -> None:
    """What 'isContainer' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isContainer() const
    self.assertAnswer(one.isContainer(), False)
    self.assertAnswer(other.isContainer(), False)
    self.assertAnswer(empty.isContainer(), False)

  def test_is_simple_type(self) -> None:
    """What 'isSimpleType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborValue::isSimpleType() const
    self.assertAnswer(one.isSimpleType(), False)
    self.assertAnswer(other.isSimpleType(), False)
    self.assertAnswer(empty.isSimpleType(), True)

  def test_to_simple_type(self) -> None:
    """What 'toSimpleType' answers."""
    one = self.one
    #  QCborSimpleType QCborValue::toSimpleType(QCborSimpleType defaultValue)
    #      const
    self.assertAnswer(one.toSimpleType(), QCborSimpleType.Undefined)

  def test_to_integer(self) -> None:
    """What 'toInteger' answers."""
    one, other = self.one, self.other
    #  qint64 QCborValue::toInteger(qint64 defaultValue) const
    self.assertAnswer(one.toInteger(2), 2)
    self.assertAnswer(other.toInteger(3), 2)
    self.assertAnswer(one.toInteger(), 0)

  def test_to_bool(self) -> None:
    """What 'toBool' answers."""
    one, other = self.one, self.other
    #  bool QCborValue::toBool(bool defaultValue) const
    self.assertAnswer(one.toBool(True), True)
    self.assertAnswer(other.toBool(False), False)
    self.assertAnswer(one.toBool(True), True)
    self.assertAnswer(other.toBool(False), False)
    self.assertAnswer(one.toBool(), False)

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QCborValue::toDouble(double defaultValue) const
    self.assertAnswer(one.toDouble(1.5), 1.5)
    self.assertAnswer(other.toDouble(0.25), 2.5)
    self.assertAnswer(one.toDouble(), 0.0)

  def test_tagged_value(self) -> None:
    """What 'taggedValue' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborValue::taggedValue(const QCborValue &defaultValue)
    #      const
    self.assertAnswer(
        one.taggedValue(other),
        QCborValue.fromCbor(
            QByteArray(b'\xfb@\x04\x00\x00\x00\x00\x00\x00')))
    self.assertAnswer(
        other.taggedValue(one), QCborValue.fromCbor(QByteArray(b'cabc')))
    self.assertAnswer(
        one.taggedValue(), QCborValue.fromCbor(QByteArray(b'\xf7')))

  def test_to_byte_array(self) -> None:
    """What 'toByteArray' answers."""
    one, other = self.one, self.other
    #  QByteArray QCborValue::toByteArray(const QByteArray &defaultValue)
    #      const
    self.assertAnswer(
        one.toByteArray(QByteArray(b'Hello World')),
        QByteArray(b'Hello World'))
    self.assertAnswer(
        other.toByteArray(QByteArray(b'abcdefgh')), QByteArray(b'abcdefgh'))
    self.assertAnswer(one.toByteArray(), QByteArray(b''))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QCborValue::toString(const QString &defaultValue) const
    self.assertAnswer(one.toString('Hello World'), 'abc')
    self.assertAnswer(other.toString('abcdefgh'), 'abcdefgh')
    self.assertAnswer(one.toString(), 'abc')

  def test_to_string_view(self) -> None:
    """What 'toStringView' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QCborValue::toStringView(QAnyStringView defaultValue)
    #      const
    self.assertAnswer(one.toStringView('Hello World'), 'abc')
    self.assertAnswer(other.toStringView('abcdefgh'), 'abcdefgh')
    self.assertAnswer(one.toStringView(), 'abc')

  def test_to_date_time(self) -> None:
    """What 'toDateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QCborValue::toDateTime(const QDateTime &defaultValue) const
    self.assertAnswer(
        one.toDateTime(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.toDateTime(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(one.toDateTime(), QDateTime())

  def test_to_url(self) -> None:
    """What 'toUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QCborValue::toUrl(const QUrl &defaultValue) const
    self.assertAnswer(
        one.toUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other.toUrl(QUrl('file:///home/me/notes.txt')),
        QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(one.toUrl(), QUrl())

  def test_to_regular_expression(self) -> None:
    """What 'toRegularExpression' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QCborValue::toRegularExpression(const
    #      QRegularExpression &defaultValue) const
    self.assertAnswer(
        one.toRegularExpression(QRegularExpression('l+(o)')),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.toRegularExpression(QRegularExpression('[a-e]+')),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        one.toRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_to_uuid(self) -> None:
    """What 'toUuid' answers."""
    one, other = self.one, self.other
    #  QUuid QCborValue::toUuid(const QUuid &defaultValue) const
    self.assertAnswer(
        one.toUuid(QUuid('{12345678-90ab-4def-8123-456789abcdef}')),
        QUuid('{12345678-90ab-4def-8123-456789abcdef}'))
    self.assertAnswer(
        other.toUuid(QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}')),
        QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'))
    self.assertAnswer(one.toUuid(), QUuid())

  def test_to_array(self) -> None:
    """What 'toArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QCborArray QCborValue::toArray() const
    self.assertAnswer(
        one.toArray(), QCborValue.fromCbor(QByteArray(b'\x80')).toArray())
    self.assertAnswer(
        other.toArray(), QCborValue.fromCbor(QByteArray(b'\x80')).toArray())
    self.assertAnswer(
        empty.toArray(), QCborValue.fromCbor(QByteArray(b'\x80')).toArray())
    #  QCborArray QCborValue::toArray(const QCborArray &defaultValue) const
    self.assertAnswer(
        one.toArray(
            QCborValue.fromCbor(
                QByteArray(
                    b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    self.assertAnswer(
        other.toArray(
            QCborValue.fromCbor(
                QByteArray(
                    b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray())

  def test_to_map(self) -> None:
    """What 'toMap' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QCborMap QCborValue::toMap() const
    self.assertAnswer(
        one.toMap(), QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
    self.assertAnswer(
        other.toMap(), QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
    self.assertAnswer(
        empty.toMap(), QCborValue.fromCbor(QByteArray(b'\xa0')).toMap())
    #  QCborMap QCborValue::toMap(const QCborMap &defaultValue) const
    self.assertAnswer(
        one.toMap(
            QCborValue.fromCbor(
                QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap()),
        QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')).toMap())
    self.assertAnswer(
        other.toMap(
            QCborValue.fromCbor(
                QByteArray(b'\xa2\x02\x61b\x63abc\x01')).toMap()),
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')).toMap())

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QCborValue::compare(const QCborValue &other) const
    self.assertAnswer(self.sign(one.compare(other)), -1)
    self.assertAnswer(self.sign(other.compare(one)), 1)

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVariant QCborValue::toVariant() const
    self.assertAnswer(one.toVariant(), QVariant('abc'))
    self.assertAnswer(other.toVariant(), QVariant(2.5))
    self.assertAnswer(empty.toVariant(), QVariant())

  def test_to_json_value(self) -> None:
    """What 'toJsonValue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonValue QCborValue::toJsonValue() const
    self.assertAnswer(one.toJsonValue(), QJsonValue('abc'))
    self.assertAnswer(other.toJsonValue(), QJsonValue(2.5))
    self.assertAnswer(empty.toJsonValue(), QJsonValue())

  def test_to_cbor(self) -> None:
    """What 'toCbor' answers."""
    one, other = self.one, self.other
    #  QByteArray QCborValue::toCbor(EncodingOptions opt) const
    self.assertAnswer(
        one.toCbor(QCborValue.EncodingOptions.SortKeysInMaps),
        QByteArray(b'cabc'))
    self.assertAnswer(
        other.toCbor(QCborValue.EncodingOptions.UseIntegers),
        QByteArray(b'\xfb@\x04\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(one.toCbor(), QByteArray(b'cabc'))

  def test_to_diagnostic_notation(self) -> None:
    """What 'toDiagnosticNotation' answers."""
    one, other = self.one, self.other
    #  QString QCborValue::toDiagnosticNotation(DiagnosticNotationOptions
    #      opts) const
    self.assertAnswer(
        one.toDiagnosticNotation(
            QCborValue.DiagnosticNotationOptions.LineWrapped),
        '"abc"')
    self.assertAnswer(
        other.toDiagnosticNotation(
            QCborValue.DiagnosticNotationOptions.ExtendedFormat),
        '2.5')
    self.assertAnswer(one.toDiagnosticNotation(), '"abc"')

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  const QCborValue QCborValue::operator[](const QString &key) const
    self.assertAnswer(
        one['Hello World'], QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other['abcdefgh'], QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  const QCborValue QCborValue::operator[](QLatin1StringView key) const
    self.assertAnswer(
        one[QLatin1String('Hello World')],
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(
        other[QLatin1String('abcdefgh')],
        QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  const QCborValue QCborValue::operator[](qint64 key) const
    self.assertAnswer(one[2], QCborValue.fromCbor(QByteArray(b'\xf7')))
    self.assertAnswer(other[3], QCborValue.fromCbor(QByteArray(b'\xf7')))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCborValue &lhs, const QCborValue &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCborValue(2.5), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCborValue &lhs, const QCborValue &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCborValue(2.5), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QCborValue &lhs, const QCborValue &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QCborValue(2.5), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QCborValue &lhs, const QCborValue &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QCborValue(2.5), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QCborValue &lhs, const QCborValue &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QCborValue(2.5), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QCborValue &lhs, const QCborValue &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QCborValue(2.5), True)

  def test_made(self) -> None:
    """What a new QCborValue answers."""
    #  QCborValue::QCborValue()
    self.assertAnswer(QCborValue(), QCborValue.fromCbor(QByteArray(b'\xf7')))
    #  QCborValue::QCborValue(Type t_)
    self.assertAnswer(
        QCborValue(QCborValue.Type.ByteArray),
        QCborValue.fromCbor(QByteArray(b'@')))
    self.assertAnswer(
        QCborValue(QCborValue.Type.Invalid),
        QCborValue.fromCbor(QByteArray(b'')))
    #  QCborValue::QCborValue(bool b_)
    self.assertAnswer(
        QCborValue(True), QCborValue.fromCbor(QByteArray(b'\xf5')))
    self.assertAnswer(
        QCborValue(False), QCborValue.fromCbor(QByteArray(b'\xf4')))
    #  QCborValue::QCborValue(qint64 i)
    self.assertAnswer(
        QCborValue(2), QCborValue.fromCbor(QByteArray(b'\x02')))
    self.assertAnswer(
        QCborValue(3), QCborValue.fromCbor(QByteArray(b'\x03')))
    #  QCborValue::QCborValue(double v)
    self.assertAnswer(
        QCborValue(1.5),
        QCborValue.fromCbor(
            QByteArray(b'\xfb?\xf8\x00\x00\x00\x00\x00\x00')))
    self.assertAnswer(
        QCborValue(0.25),
        QCborValue.fromCbor(
            QByteArray(b'\xfb?\xd0\x00\x00\x00\x00\x00\x00')))
    #  QCborValue::QCborValue(const QByteArray &ba)
    self.assertAnswer(
        QCborValue(QByteArray(b'Hello World')),
        QCborValue.fromCbor(QByteArray(b'KHello World')))
    self.assertAnswer(
        QCborValue(QByteArray(b'abcdefgh')),
        QCborValue.fromCbor(QByteArray(b'Habcdefgh')))
    #  QCborValue::QCborValue(const QString &s)
    self.assertAnswer(
        QCborValue('Hello World'),
        QCborValue.fromCbor(QByteArray(b'kHello World')))
    self.assertAnswer(
        QCborValue('abcdefgh'),
        QCborValue.fromCbor(QByteArray(b'habcdefgh')))
    #  QCborValue::QCborValue(QLatin1StringView s)
    self.assertAnswer(
        QCborValue(QLatin1String('Hello World')),
        QCborValue.fromCbor(QByteArray(b'kHello World')))
    self.assertAnswer(
        QCborValue(QLatin1String('abcdefgh')),
        QCborValue.fromCbor(QByteArray(b'habcdefgh')))
    #  QCborValue::QCborValue(const QCborArray &a)
    self.assertAnswer(
        QCborValue(
            QCborValue.fromCbor(
                QByteArray(
                    b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')))
    self.assertAnswer(
        QCborValue(
            QCborValue.fromCbor(
                QByteArray(
                    b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')))
    #  QCborValue::QCborValue(const QCborMap &m)
    self.assertAnswer(
        QCborValue(
            QCborValue.fromCbor(
                QByteArray(b'\xa2\x03\x05\x61a\x07')).toMap()),
        QCborValue.fromCbor(QByteArray(b'\xa2\x03\x05aa\x07')))
    self.assertAnswer(
        QCborValue(
            QCborValue.fromCbor(
                QByteArray(b'\xa2\x02\x61b\x63abc\x01')).toMap()),
        QCborValue.fromCbor(QByteArray(b'\xa2\x02abcabc\x01')))
    #  QCborValue::QCborValue(const QDateTime &dt)
    self.assertAnswer(
        QCborValue(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        QCborValue.fromCbor(
            QByteArray(b'\xc0x\x182024-02-29T13:45:30.250Z')))
    self.assertAnswer(
        QCborValue(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        QCborValue.fromCbor(
            QByteArray(b'\xc0x\x1d1999-12-31T06:05:04.003+01:00')))
    #  QCborValue::QCborValue(const QUrl &url)
    self.assertAnswer(
        QCborValue(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QCborValue.fromCbor(
            QByteArray(
                b'\xd8 x2https://me:pw@example.org:8080/a/b.txt?x=1&y=2#t'
                b'op')))
    self.assertAnswer(
        QCborValue(QUrl('file:///home/me/notes.txt')),
        QCborValue.fromCbor(
            QByteArray(b'\xd8 x\x19file:///home/me/notes.txt')))
    #  QCborValue::QCborValue(const QRegularExpression &rx)
    self.assertAnswer(
        QCborValue(QRegularExpression('l+(o)')),
        QCborValue.fromCbor(QByteArray(b'\xd8#el+(o)')))
    self.assertAnswer(
        QCborValue(QRegularExpression('[a-e]+')),
        QCborValue.fromCbor(QByteArray(b'\xd8#f[a-e]+')))
    #  QCborValue::QCborValue(const QUuid &uuid)
    self.assertAnswer(
        QCborValue(QUuid('{12345678-90ab-4def-8123-456789abcdef}')),
        QCborValue.fromCbor(
            QByteArray(
                b'\xd8%P\x124Vx\x90\xabM\xef\x81#Eg\x89\xab\xcd\xef')))
    self.assertAnswer(
        QCborValue(QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}')),
        QCborValue.fromCbor(
            QByteArray(
                b'\xd8%P\xfe\xdc\xba\x98vTC!\xa0\xb1\xc2\xd3\xe4\xf5\x06'
                b'\x17')))
    #  QCborValue::QCborValue(const QCborValue &other)
    self.assertAnswer(
        QCborValue(QCborValue(2.5)),
        QCborValue.fromCbor(
            QByteArray(b'\xfb@\x04\x00\x00\x00\x00\x00\x00')))
    self.assertAnswer(
        QCborValue(QCborValue(True)),
        QCborValue.fromCbor(QByteArray(b'\xf5')))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCborValue::swap(QCborValue &other)
    given = QCborValue('abc')
    one.swap(given)
    self.assertAnswer(one, QCborValue.fromCbor(QByteArray(b'cabc')))
    self.assertAnswer(given, QCborValue.fromCbor(QByteArray(b'cabc')))
    given = QCborValue(2.5)
    other.swap(given)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\xfb@\x04\x00\x00\x00\x00\x00\x00')))
    self.assertAnswer(
        given,
        QCborValue.fromCbor(
            QByteArray(b'\xfb@\x04\x00\x00\x00\x00\x00\x00')))
