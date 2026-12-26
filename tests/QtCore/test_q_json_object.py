"""
TestQJsonObject asks each function of QJsonObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHash, QJsonDocument, QJsonObject, QJsonValue
from cutienator.QtCore import QLatin1String, QMap, QStringList, QVariant

from tests.charon_test import CharonTest


class TestQJsonObject(CharonTest):
  """The functions of QJsonObject."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()
    self.other = QJsonDocument.fromJson(
        b'{"Hello World": [1], "d": 2.5}').object()
    self.empty = QJsonObject()

  def test_from_variant_map(self) -> None:
    """What 'fromVariantMap' answers."""
    #  QJsonObject QJsonObject::fromVariantMap(const QVariantMap &map)
    self.assertAnswer(
        QJsonObject.fromVariantMap(
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        QJsonDocument.fromJson(
            b'{"Hello World":5,"abcdefgh":"12"}').object())
    self.assertAnswer(
        QJsonObject.fromVariantMap(
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        QJsonDocument.fromJson(
            b'{"Hello World":"12","abcdefgh":2.5}').object())

  def test_from_variant_hash(self) -> None:
    """What 'fromVariantHash' answers."""
    #  QJsonObject QJsonObject::fromVariantHash(const QVariantHash &map)
    self.assertAnswer(
        QJsonObject.fromVariantHash(
            QHash[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        QJsonDocument.fromJson(
            b'{"Hello World":5,"abcdefgh":"12"}').object())
    self.assertAnswer(
        QJsonObject.fromVariantHash(
            QHash[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        QJsonDocument.fromJson(
            b'{"Hello World":"12","abcdefgh":2.5}').object())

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

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  QJsonValue QJsonObject::operator[](const QString &key) const
    self.assertAnswer(
        one['Hello World'], QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other['abcdefgh'], QJsonValue(QJsonValue.Type.Undefined))
    #  QJsonValue QJsonObject::operator[](QLatin1StringView key) const
    self.assertAnswer(
        one[QLatin1String('Hello World')],
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other[QLatin1String('abcdefgh')],
        QJsonValue(QJsonValue.Type.Undefined))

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

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QJsonObject &a1)
    self.assertAnswer(
        self.debugged(one), 'QJsonObject({"abcdefgh":1,"b":"c"}) ')
    self.assertAnswer(
        self.debugged(other), 'QJsonObject({"Hello World":[1],"d":2.5}) ')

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
    given = QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()
    one.swap(given)
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    self.assertAnswer(
        given, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    given = QJsonDocument.fromJson(
        b'{"Hello World": [1], "d": 2.5}').object()
    other.swap(given)
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    self.assertAnswer(
        given,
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

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QJsonObject::begin()
    one.begin()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other.begin()
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    empty.begin()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'{}').object())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QJsonObject::end()
    one.end()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other.end()
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    empty.end()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'{}').object())

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  iterator QJsonObject::find(const QString &key)
    one.find('Hello World')
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other.find('abcdefgh')
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())
    #  iterator QJsonObject::find(QLatin1StringView key)
    one.find(QLatin1String('Hello World'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}').object())
    other.find(QLatin1String('abcdefgh'))
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}').object())

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  iterator QJsonObject::insert(const QString &key, const QJsonValue
    #      &value)
    one.insert('Hello World', QJsonValue('abc'))
    self.assertAnswer(
        one,
        QJsonDocument.fromJson(
            b'{"Hello World":"abc","abcdefgh":1,"b":"c"}').object())
    other.insert('abcdefgh', QJsonValue(2.5))
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(
            b'{"Hello World":[1],"abcdefgh":2.5,"d":2.5}').object())
    #  iterator QJsonObject::insert(QLatin1StringView key, const QJsonValue
    #      &value)
    one.insert(QLatin1String('Hello World'), QJsonValue('abc'))
    self.assertAnswer(
        one,
        QJsonDocument.fromJson(
            b'{"Hello World":"abc","abcdefgh":1,"b":"c"}').object())
    other.insert(QLatin1String('abcdefgh'), QJsonValue(2.5))
    self.assertAnswer(
        other,
        QJsonDocument.fromJson(
            b'{"Hello World":[1],"abcdefgh":2.5,"d":2.5}').object())
