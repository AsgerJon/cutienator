"""
TestQJsonValue asks each function of QJsonValue what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QJsonDocument, QJsonValue
from cutienator.QtCore import QLatin1String, QVariant

from tests.charon_test import CharonTest


class TestQJsonValue(CharonTest):
  """The functions of QJsonValue."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJsonValue('abc')
    self.other = QJsonValue(2.5)
    self.empty = QJsonValue()

  def test_from_variant(self) -> None:
    """What 'fromVariant' answers."""
    #  QJsonValue QJsonValue::fromVariant(const QVariant &variant)
    self.assertAnswer(QJsonValue.fromVariant(QVariant(5)), QJsonValue(5.0))
    self.assertAnswer(
        QJsonValue.fromVariant(QVariant('12')), QJsonValue('12'))

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    one, other = self.one, self.other
    #  QVariant QJsonValue::toVariant() const
    self.assertAnswer(one.toVariant(), QVariant('abc'))
    self.assertAnswer(other.toVariant(), QVariant(2.5))

  def test_to_json(self) -> None:
    """What 'toJson' answers."""
    one, other = self.one, self.other
    #  QByteArray QJsonValue::toJson(JsonFormat format) const
    self.assertAnswer(
        one.toJson(QJsonDocument.JsonFormat.Compact), QByteArray(b'"abc"'))
    self.assertAnswer(
        other.toJson(QJsonDocument.JsonFormat.Compact), QByteArray(b'2.5'))
    self.assertAnswer(one.toJson(), QByteArray(b'"abc"'))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Type QJsonValue::type() const
    self.assertAnswer(one.type(), QJsonValue.Type.String)
    self.assertAnswer(other.type(), QJsonValue.Type.Double)
    self.assertAnswer(empty.type(), QJsonValue.Type.Null)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_bool(self) -> None:
    """What 'isBool' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isBool() const
    self.assertAnswer(one.isBool(), False)
    self.assertAnswer(other.isBool(), False)
    self.assertAnswer(empty.isBool(), False)

  def test_is_double(self) -> None:
    """What 'isDouble' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isDouble() const
    self.assertAnswer(one.isDouble(), False)
    self.assertAnswer(other.isDouble(), True)
    self.assertAnswer(empty.isDouble(), False)

  def test_is_string(self) -> None:
    """What 'isString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isString() const
    self.assertAnswer(one.isString(), True)
    self.assertAnswer(other.isString(), False)
    self.assertAnswer(empty.isString(), False)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), False)
    self.assertAnswer(empty.isArray(), False)

  def test_is_object(self) -> None:
    """What 'isObject' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isObject() const
    self.assertAnswer(one.isObject(), False)
    self.assertAnswer(other.isObject(), False)
    self.assertAnswer(empty.isObject(), False)

  def test_is_undefined(self) -> None:
    """What 'isUndefined' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonValue::isUndefined() const
    self.assertAnswer(one.isUndefined(), False)
    self.assertAnswer(other.isUndefined(), False)
    self.assertAnswer(empty.isUndefined(), False)

  def test_to_bool(self) -> None:
    """What 'toBool' answers."""
    one, other = self.one, self.other
    #  bool QJsonValue::toBool(bool defaultValue) const
    self.assertAnswer(one.toBool(True), True)
    self.assertAnswer(other.toBool(False), False)
    self.assertAnswer(one.toBool(True), True)
    self.assertAnswer(other.toBool(False), False)
    self.assertAnswer(one.toBool(), False)

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QJsonValue::toInt(int defaultValue) const
    self.assertAnswer(one.toInt(2), 2)
    self.assertAnswer(other.toInt(3), 3)
    self.assertAnswer(one.toInt(), 0)

  def test_to_integer(self) -> None:
    """What 'toInteger' answers."""
    one, other = self.one, self.other
    #  qint64 QJsonValue::toInteger(qint64 defaultValue) const
    self.assertAnswer(one.toInteger(2), 2)
    self.assertAnswer(other.toInteger(3), 3)
    self.assertAnswer(one.toInteger(), 0)

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QJsonValue::toDouble(double defaultValue) const
    self.assertAnswer(one.toDouble(1.5), 1.5)
    self.assertAnswer(other.toDouble(0.25), 2.5)
    self.assertAnswer(one.toDouble(), 0.0)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QJsonValue::toString() const
    self.assertAnswer(one.toString(), 'abc')
    self.assertAnswer(other.toString(), '')
    self.assertAnswer(empty.toString(), '')
    #  QString QJsonValue::toString(const QString &defaultValue) const
    self.assertAnswer(one.toString('Hello World'), 'abc')
    self.assertAnswer(other.toString('abcdefgh'), 'abcdefgh')

  def test_to_string_view(self) -> None:
    """What 'toStringView' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QJsonValue::toStringView(QAnyStringView defaultValue)
    #      const
    self.assertAnswer(one.toStringView('Hello World'), 'abc')
    self.assertAnswer(other.toStringView('abcdefgh'), 'abcdefgh')
    self.assertAnswer(one.toStringView(), 'abc')

  def test_to_array(self) -> None:
    """What 'toArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonArray QJsonValue::toArray() const
    self.assertAnswer(one.toArray(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(other.toArray(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(empty.toArray(), QJsonDocument.fromJson(b'[]').array())
    #  QJsonArray QJsonValue::toArray(const QJsonArray &defaultValue) const
    self.assertAnswer(
        one.toArray(
            QJsonDocument.fromJson(
                b'[1, "b", true, 4, 5, 6, 7, 8]').array()),
        QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    self.assertAnswer(
        other.toArray(
            QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array()),
        QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())

  def test_to_object(self) -> None:
    """What 'toObject' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonObject QJsonValue::toObject() const
    self.assertAnswer(one.toObject(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(
        other.toObject(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(
        empty.toObject(), QJsonDocument.fromJson(b'{}').object())
    #  QJsonObject QJsonValue::toObject(const QJsonObject &defaultValue)
    #      const
    self.assertAnswer(
        one.toObject(
            QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()),
        QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    self.assertAnswer(
        other.toObject(
            QJsonDocument.fromJson(
                b'{"Hello World": [1], "d": 2.5}').object()),
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  const QJsonValue QJsonValue::operator[](const QString &key) const
    self.assertAnswer(
        one['Hello World'], QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other['abcdefgh'], QJsonValue(QJsonValue.Type.Undefined))
    #  const QJsonValue QJsonValue::operator[](QLatin1StringView key) const
    self.assertAnswer(
        one[QLatin1String('Hello World')],
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other[QLatin1String('abcdefgh')],
        QJsonValue(QJsonValue.Type.Undefined))
    #  const QJsonValue QJsonValue::operator[](qsizetype i) const
    self.assertAnswer(one[2], QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(other[3], QJsonValue(QJsonValue.Type.Undefined))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QJsonValue &lhs, const QJsonValue &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QJsonValue(2.5), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QJsonValue &lhs, const QJsonValue &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QJsonValue(2.5), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QJsonValue &a1)
    self.assertAnswer(self.debugged(one), 'QJsonValue(string, "abc") ')
    self.assertAnswer(self.debugged(other), 'QJsonValue(double, 2.5) ')
    #  QDataStream &operator<<(QDataStream &a0, const QJsonValue &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(b'\x03\x00\x00\x00\x06\x00a\x00b\x00c'))
    self.assertAnswer(
        self.written(other),
        QByteArray(b'\x02@\x04\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QJsonValue answers."""
    #  QJsonValue::QJsonValue(Type a0)
    self.assertAnswer(QJsonValue(QJsonValue.Type.Bool), QJsonValue(False))
    self.assertAnswer(
        QJsonValue(QJsonValue.Type.Undefined),
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(QJsonValue(), QJsonValue())
    #  QJsonValue::QJsonValue(bool b)
    self.assertAnswer(QJsonValue(True), QJsonValue(True))
    self.assertAnswer(QJsonValue(False), QJsonValue(False))
    #  QJsonValue::QJsonValue(double n)
    self.assertAnswer(QJsonValue(1.5), QJsonValue(1.5))
    self.assertAnswer(QJsonValue(0.25), QJsonValue(0.25))
    #  QJsonValue::QJsonValue(qint64 v)
    self.assertAnswer(QJsonValue(2), QJsonValue(2.0))
    self.assertAnswer(QJsonValue(3), QJsonValue(3.0))
    #  QJsonValue::QJsonValue(const QString &s)
    self.assertAnswer(QJsonValue('Hello World'), QJsonValue('Hello World'))
    self.assertAnswer(QJsonValue('abcdefgh'), QJsonValue('abcdefgh'))
    #  QJsonValue::QJsonValue(QLatin1StringView s)
    self.assertAnswer(
        QJsonValue(QLatin1String('Hello World')), QJsonValue('Hello World'))
    self.assertAnswer(
        QJsonValue(QLatin1String('abcdefgh')), QJsonValue('abcdefgh'))
    #  QJsonValue::QJsonValue(const QJsonValue &other)
    self.assertAnswer(QJsonValue(QJsonValue(2.5)), QJsonValue(2.5))
    self.assertAnswer(QJsonValue(QJsonValue(True)), QJsonValue(True))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QJsonValue::swap(QJsonValue &other)
    given = QJsonValue('abc')
    one.swap(given)
    self.assertAnswer(one, QJsonValue('abc'))
    self.assertAnswer(given, QJsonValue('abc'))
    given = QJsonValue(2.5)
    other.swap(given)
    self.assertAnswer(other, QJsonValue(2.5))
    self.assertAnswer(given, QJsonValue(2.5))
