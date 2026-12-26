"""
TestQJsonDocument asks each function of QJsonDocument what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QJsonDocument, QJsonValue
from cutienator.QtCore import QLatin1String, QVariant

from tests.charon_test import CharonTest


class TestQJsonDocument(CharonTest):
  """The functions of QJsonDocument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJsonDocument.fromJson(b'{"a": 1, "b": [2, 3]}')
    self.other = QJsonDocument.fromJson(b'[1, 2, 3, 4, 5, 6, 7, 8]')
    self.empty = QJsonDocument()

  def test_from_variant(self) -> None:
    """What 'fromVariant' answers."""
    #  QJsonDocument QJsonDocument::fromVariant(const QVariant &variant)
    self.assertAnswer(
        QJsonDocument.fromVariant(QVariant(5)), QJsonDocument.fromJson(b''))
    self.assertAnswer(
        QJsonDocument.fromVariant(QVariant('12')),
        QJsonDocument.fromJson(b''))

  def test_to_variant(self) -> None:
    """What 'toVariant' answers."""
    empty = self.empty
    #  QVariant QJsonDocument::toVariant() const
    self.assertAnswer(empty.toVariant(), QVariant())

  def test_to_json(self) -> None:
    """What 'toJson' answers."""
    one, other = self.one, self.other
    #  QByteArray QJsonDocument::toJson(JsonFormat format) const
    self.assertAnswer(
        one.toJson(QJsonDocument.JsonFormat.Compact),
        QByteArray(b'{"a":1,"b":[2,3]}'))
    self.assertAnswer(
        other.toJson(QJsonDocument.JsonFormat.Compact),
        QByteArray(b'[1,2,3,4,5,6,7,8]'))
    self.assertAnswer(
        one.toJson(),
        QByteArray(
            b'{\n    "a": 1,\n    "b": [\n        2,\n        3\n    ]\n}'
            b'\n'))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonDocument::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_array(self) -> None:
    """What 'isArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonDocument::isArray() const
    self.assertAnswer(one.isArray(), False)
    self.assertAnswer(other.isArray(), True)
    self.assertAnswer(empty.isArray(), False)

  def test_is_object(self) -> None:
    """What 'isObject' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonDocument::isObject() const
    self.assertAnswer(one.isObject(), True)
    self.assertAnswer(other.isObject(), False)
    self.assertAnswer(empty.isObject(), False)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonObject QJsonDocument::object() const
    self.assertAnswer(
        one.object(), QJsonDocument.fromJson(b'{"a":1,"b":[2,3]}').object())
    self.assertAnswer(other.object(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(empty.object(), QJsonDocument.fromJson(b'{}').object())

  def test_array(self) -> None:
    """What 'array' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonArray QJsonDocument::array() const
    self.assertAnswer(one.array(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(
        other.array(), QJsonDocument.fromJson(b'[1,2,3,4,5,6,7,8]').array())
    self.assertAnswer(empty.array(), QJsonDocument.fromJson(b'[]').array())

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonDocument::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_set_object(self) -> None:
    """What 'setObject' answers."""
    one, other = self.one, self.other
    #  void QJsonDocument::setObject(const QJsonObject &object)
    one.setObject(
        QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object())
    self.assertAnswer(one, QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}'))
    other.setObject(
        QJsonDocument.fromJson(b'{"Hello World": [1], "d": 2.5}').object())
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}'))

  def test_set_array(self) -> None:
    """What 'setArray' answers."""
    one, other = self.one, self.other
    #  void QJsonDocument::setArray(const QJsonArray &array)
    one.setArray(
        QJsonDocument.fromJson(b'[1, "b", true, 4, 5, 6, 7, 8]').array())
    self.assertAnswer(one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]'))
    other.setArray(
        QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array())
    self.assertAnswer(other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]'))

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  const QJsonValue QJsonDocument::operator[](const QString &key) const
    self.assertAnswer(
        one['Hello World'], QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other['abcdefgh'], QJsonValue(QJsonValue.Type.Undefined))
    #  const QJsonValue QJsonDocument::operator[](QLatin1StringView key)
    #      const
    self.assertAnswer(
        one[QLatin1String('Hello World')],
        QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(
        other[QLatin1String('abcdefgh')],
        QJsonValue(QJsonValue.Type.Undefined))
    #  const QJsonValue QJsonDocument::operator[](qsizetype i) const
    self.assertAnswer(one[2], QJsonValue(QJsonValue.Type.Undefined))
    self.assertAnswer(other[3], QJsonValue(4.0))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QJsonDocument &a1)
    self.assertAnswer(
        self.debugged(one), 'QJsonDocument({"a":1,"b":[2,3]}) ')
    self.assertAnswer(
        self.debugged(other), 'QJsonDocument([1,2,3,4,5,6,7,8]) ')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QJsonDocument &lhs, const QJsonDocument &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QJsonDocument.fromJson(b'{"a": 1, "b": [2, 3]}'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QJsonDocument &lhs, const QJsonDocument &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QJsonDocument.fromJson(b'{"a": 1, "b": [2, 3]}'), True)

  def test_made(self) -> None:
    """What a new QJsonDocument answers."""
    #  QJsonDocument::QJsonDocument()
    self.assertAnswer(QJsonDocument(), QJsonDocument.fromJson(b''))
    #  QJsonDocument::QJsonDocument(const QJsonObject &object)
    self.assertAnswer(
        QJsonDocument(
            QJsonDocument.fromJson(b'{"abcdefgh": 1, "b": "c"}').object()),
        QJsonDocument.fromJson(b'{"abcdefgh":1,"b":"c"}'))
    self.assertAnswer(
        QJsonDocument(
            QJsonDocument.fromJson(
                b'{"Hello World": [1], "d": 2.5}').object()),
        QJsonDocument.fromJson(b'{"Hello World":[1],"d":2.5}'))
    #  QJsonDocument::QJsonDocument(const QJsonArray &array)
    self.assertAnswer(
        QJsonDocument(
            QJsonDocument.fromJson(
                b'[1, "b", true, 4, 5, 6, 7, 8]').array()),
        QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]'))
    self.assertAnswer(
        QJsonDocument(
            QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array()),
        QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]'))
    #  QJsonDocument::QJsonDocument(const QJsonDocument &other)
    self.assertAnswer(
        QJsonDocument(QJsonDocument.fromJson(b'[1, 2, 3, 4, 5, 6, 7, 8]')),
        QJsonDocument.fromJson(b'[1,2,3,4,5,6,7,8]'))
    self.assertAnswer(
        QJsonDocument(QJsonDocument.fromJson(b'{"a": 1, "b": [2, 3]}')),
        QJsonDocument.fromJson(b'{"a":1,"b":[2,3]}'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QJsonDocument::swap(QJsonDocument &other)
    given = QJsonDocument.fromJson(b'{"a": 1, "b": [2, 3]}')
    one.swap(given)
    self.assertAnswer(one, QJsonDocument.fromJson(b'{"a":1,"b":[2,3]}'))
    self.assertAnswer(given, QJsonDocument.fromJson(b'{"a":1,"b":[2,3]}'))
    given = QJsonDocument.fromJson(b'[1, 2, 3, 4, 5, 6, 7, 8]')
    other.swap(given)
    self.assertAnswer(other, QJsonDocument.fromJson(b'[1,2,3,4,5,6,7,8]'))
    self.assertAnswer(given, QJsonDocument.fromJson(b'[1,2,3,4,5,6,7,8]'))
