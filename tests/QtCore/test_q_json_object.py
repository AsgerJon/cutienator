"""
TestQJsonObject asks each function of QJsonObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHash
from cutienator.QtCore import QJsonDocument
from cutienator.QtCore import QJsonObject
from cutienator.QtCore import QJsonValue
from cutienator.QtCore import QLatin1String
from cutienator.QtCore import QMap
from cutienator.QtCore import QStringList
from cutienator.QtCore import QVariant

from tests.charon_test import CharonTest


class TestQJsonObject(CharonTest):
  """The functions of QJsonObject."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()
    self.other = QJsonDocument.fromJson(
        b'{"Hello World": [1], "d": 2.5}').object()
    self.empty = QJsonObject()

  def test_to_variant_map(self) -> None:
    """What 'toVariantMap' answers."""
    one, empty = self.one, self.empty
    #  QVariantMap QJsonObject::toVariantMap() const
    self.assertAnswer(
        one.toVariantMap(),
        QMap[str, QVariant]({'abcdefgh': QVariant(1), 'b': QVariant('c')}))
    self.assertAnswer(empty.toVariantMap(), QMap[str, QVariant]({}))

  def test_to_variant_hash(self) -> None:
    """What 'toVariantHash' answers."""
    one, empty = self.one, self.empty
    #  QVariantHash QJsonObject::toVariantHash() const
    self.assertAnswer(
        one.toVariantHash(),
        QHash[str, QVariant]({'abcdefgh': QVariant(1), 'b': QVariant('c')}))
    self.assertAnswer(empty.toVariantHash(), QHash[str, QVariant]({}))

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QStringList QJsonObject::keys() const
    self.assertAnswer(one.keys(), QStringList(['abcdefgh', 'b']))
    self.assertAnswer(other.keys(), QStringList(['Hello World', 'd']))
    self.assertAnswer(empty.keys(), QStringList([]))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QJsonObject::size() const
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(empty.size(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QJsonObject::count() const
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(empty.count(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QJsonObject::length() const
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(other.length(), 2)
    self.assertAnswer(empty.length(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonObject::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QJsonValue QJsonObject::value(const QString &key) const
    self.assertAnswer(
        one.value('Hello World'), QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other.value('abcdefgh'), QJsonValue(QJsonValue.Type.Undefined))
    #  QJsonValue QJsonObject::value(QLatin1StringView key) const
    self.assertAnswer(
        one.value(QLatin1String('Hello World')),
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other.value(QLatin1String('abcdefgh')),
        QJsonValue(QJsonValue.Type.Undefined))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QJsonObject::contains(const QString &key) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), True)
    #  bool QJsonObject::contains(QLatin1StringView key) const
    self.assertAnswer(one.contains(QLatin1String('Hello World')), False)
    self.assertAnswer(other.contains(QLatin1String('abcdefgh')), False)
    self.assertAnswer(one.contains(QLatin1String('x=1; y=2')), False)
    self.assertAnswer(other.contains(QLatin1String('Hello World')), True)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonObject::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)
    self.assertAnswer(empty.empty(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QJsonObject &lhs, const QJsonObject &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QJsonDocument.fromJson(
            b'{"abcdefgh": 1, "b": "c"}').object(),
        False)
    #  bool operator==(const QJsonObject &lhs, const QJsonValue &rhs)
    self.assertAnswer(one == QJsonValue('abc'), False)
    self.assertAnswer(other == QJsonValue(2.5), False)
    self.assertAnswer(one == QJsonValue(True), False)
    self.assertAnswer(other == QJsonValue('abc'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QJsonObject &lhs, const QJsonObject &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QJsonDocument.fromJson(
            b'{"abcdefgh": 1, "b": "c"}').object(),
        True)
    #  bool operator!=(const QJsonObject &lhs, const QJsonValue &rhs)
    self.assertAnswer(one != QJsonValue('abc'), True)
    self.assertAnswer(other != QJsonValue(2.5), True)
    self.assertAnswer(one != QJsonValue(True), True)
    self.assertAnswer(other != QJsonValue('abc'), True)

  def test_made(self) -> None:
    """What a new QJsonObject answers."""
    #  QJsonObject::QJsonObject()
    self.assertAnswer(QJsonObject(), QJsonDocument.fromJson(b'{}').object())
    #  QJsonObject::QJsonObject(const QJsonObject &other)
    self.assertAnswer(
        QJsonObject(
            QJsonDocument.fromJson(
                b'{"Hello World": [1], "d": 2.5}').object()),
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    self.assertAnswer(
        QJsonObject(
            QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()),
        QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QJsonObject::swap(QJsonObject &other)
    other = QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()
    one.swap(other)
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other = QJsonDocument.fromJson(
        b'{"Hello World": [1], "d": 2.5}').object()
    other.swap(other)
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QJsonObject::remove(const QString &key)
    one.remove('Hello World')
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other.remove('abcdefgh')
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    #  void QJsonObject::remove(QLatin1StringView key)
    one.remove(QLatin1String('Hello World'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other.remove(QLatin1String('abcdefgh'))
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  QJsonValue QJsonObject::take(const QString &key)
    self.assertAnswer(
        one.take('Hello World'), QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    self.assertAnswer(
        other.take('abcdefgh'), QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    #  QJsonValue QJsonObject::take(QLatin1StringView key)
    self.assertAnswer(
        one.take(QLatin1String('Hello World')),
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    self.assertAnswer(
        other.take(QLatin1String('abcdefgh')),
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
