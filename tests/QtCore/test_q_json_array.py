"""
TestQJsonArray asks each function of QJsonArray what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QJsonArray, QJsonDocument, QJsonValue
from cutienator.QtCore import QJsonValueRef, QList, QStringList, QVariant

from tests.charon_test import CharonTest


class TestQJsonArray(CharonTest):
  """The functions of QJsonArray."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJsonDocument.fromJson(
        b'[1, "b", true, 4, 5, 6, 7, 8]').array()
    self.other = QJsonDocument.fromJson(
        b'[8, 7, 6, 5, "d", 3, 2, 1]').array()
    self.empty = QJsonArray()

  def test_from_string_list(self) -> None:
    """What 'fromStringList' answers."""
    #  QJsonArray QJsonArray::fromStringList(const QStringList &list)
    self.assertAnswer(
        QJsonArray.fromStringList(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        QJsonDocument.fromJson(
            b'["a","bc","def","gh","i","jk","lmn","op"]').array())
    self.assertAnswer(
        QJsonArray.fromStringList(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        QJsonDocument.fromJson(
            b'["x","gh","yz","a","bb","ccc","d","e"]').array())

  def test_from_variant_list(self) -> None:
    """What 'fromVariantList' answers."""
    #  QJsonArray QJsonArray::fromVariantList(const QVariantList &list)
    self.assertAnswer(
        QJsonArray.fromVariantList(
            QList[QVariant](
                [
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12')])),
        QJsonDocument.fromJson(b'[5,"12",2.5,5,"12",2.5,5,"12"]').array())
    self.assertAnswer(
        QJsonArray.fromVariantList(
            QList[QVariant](
                [
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5)])),
        QJsonDocument.fromJson(b'["12",2.5,5,"12",2.5,5,"12",2.5]').array())

  def test_to_variant_list(self) -> None:
    """What 'toVariantList' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVariantList QJsonArray::toVariantList() const
    self.assertAnswer(
        one.toVariantList(),
        QList[QVariant](
            [
                QVariant(1),
                QVariant('b'),
                QVariant(True),
                QVariant(4),
                QVariant(5),
                QVariant(6),
                QVariant(7),
                QVariant(8)]))
    self.assertAnswer(
        other.toVariantList(),
        QList[QVariant](
            [
                QVariant(8),
                QVariant(7),
                QVariant(6),
                QVariant(5),
                QVariant('d'),
                QVariant(3),
                QVariant(2),
                QVariant(1)]))
    self.assertAnswer(empty.toVariantList(), QList[QVariant]([]))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QJsonArray::size() const
    self.assertAnswer(one.size(), 8)
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(empty.size(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QJsonArray::count() const
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(empty.count(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonArray::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QJsonValue QJsonArray::at(qsizetype i) const
    self.assertAnswer(one.at(2), QJsonValue(True))
    self.assertAnswer(other.at(3), QJsonValue(5.0))

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonValue QJsonArray::first() const
    self.assertAnswer(one.first(), QJsonValue(1.0))
    self.assertAnswer(other.first(), QJsonValue(8.0))
    self.assertAnswer(empty.first(), QJsonValue(QJsonValue.Type.Undefined))

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonValue QJsonArray::last() const
    self.assertAnswer(one.last(), QJsonValue(8.0))
    self.assertAnswer(other.last(), QJsonValue(1.0))
    self.assertAnswer(empty.last(), QJsonValue(QJsonValue.Type.Undefined))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QJsonArray::contains(const QJsonValue &element) const
    self.assertAnswer(one.contains(QJsonValue('abc')), False)
    self.assertAnswer(other.contains(QJsonValue(2.5)), False)
    self.assertAnswer(one.contains(QJsonValue(True)), True)
    self.assertAnswer(other.contains(QJsonValue('abc')), False)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QJsonArray::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)
    self.assertAnswer(empty.empty(), True)

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  QJsonValueRef QJsonArray::operator[](qsizetype i)
    given = one[2]
    self.assertIs(type(given), QJsonValueRef)
    self.assertAnswer(given.toVariant(), QVariant(True))
    self.assertAnswer(given.type(), QJsonValue.Type.Bool)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.isBool(), True)
    self.assertAnswer(given.isDouble(), False)
    self.assertAnswer(given.isString(), False)
    self.assertAnswer(given.isArray(), False)
    self.assertAnswer(given.isObject(), False)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.toArray(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(
        given.toObject(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    given = other[3]
    self.assertIs(type(given), QJsonValueRef)
    self.assertAnswer(given.toVariant(), QVariant(5))
    self.assertAnswer(given.type(), QJsonValue.Type.Double)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.isBool(), False)
    self.assertAnswer(given.isDouble(), True)
    self.assertAnswer(given.isString(), False)
    self.assertAnswer(given.isArray(), False)
    self.assertAnswer(given.isObject(), False)
    self.assertAnswer(given.isUndefined(), False)
    self.assertAnswer(given.toArray(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(
        given.toObject(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QJsonArray QJsonArray::operator+(const QJsonValue &v) const
    self.assertAnswer(
        one + QJsonValue('abc'),
        QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8,"abc"]').array())
    self.assertAnswer(
        other + QJsonValue(2.5),
        QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1,2.5]').array())

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QJsonArray &QJsonArray::operator+=(const QJsonValue &v)
    one += QJsonValue('abc')
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8,"abc"]').array())
    other += QJsonValue(2.5)
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1,2.5]').array())

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QJsonArray &QJsonArray::operator<<(const QJsonValue &v)
    self.assertAnswer(
        one << QJsonValue('abc'),
        QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8,"abc"]').array())
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8,"abc"]').array())
    self.assertAnswer(
        other << QJsonValue(2.5),
        QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1,2.5]').array())
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1,2.5]').array())

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QJsonArray &a1)
    self.assertAnswer(
        self.debugged(one), 'QJsonArray([1,"b",true,4,5,6,7,8]) ')
    self.assertAnswer(
        self.debugged(other), 'QJsonArray([8,7,6,5,"d",3,2,1]) ')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QJsonArray &lhs, const QJsonArray &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QJsonDocument.fromJson(
            b'[1, "b", true, 4, 5, 6, 7, 8]').array(),
        False)
    #  bool operator==(const QJsonArray &lhs, const QJsonValue &rhs)
    self.assertAnswer(one == QJsonValue('abc'), False)
    self.assertAnswer(other == QJsonValue(2.5), False)
    self.assertAnswer(one == QJsonValue(True), False)
    self.assertAnswer(other == QJsonValue('abc'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QJsonArray &lhs, const QJsonArray &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QJsonDocument.fromJson(
            b'[1, "b", true, 4, 5, 6, 7, 8]').array(),
        True)
    #  bool operator!=(const QJsonArray &lhs, const QJsonValue &rhs)
    self.assertAnswer(one != QJsonValue('abc'), True)
    self.assertAnswer(other != QJsonValue(2.5), True)
    self.assertAnswer(one != QJsonValue(True), True)
    self.assertAnswer(other != QJsonValue('abc'), True)

  def test_made(self) -> None:
    """What a new QJsonArray answers."""
    #  QJsonArray::QJsonArray()
    self.assertAnswer(QJsonArray(), QJsonDocument.fromJson(b'[]').array())
    #  QJsonArray::QJsonArray(const QJsonArray &other)
    self.assertAnswer(
        QJsonArray(
            QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array()),
        QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())
    self.assertAnswer(
        QJsonArray(
            QJsonDocument.fromJson(
                b'[1, "b", true, 4, 5, 6, 7, 8]').array()),
        QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())

  def test_prepend(self) -> None:
    """What 'prepend' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::prepend(const QJsonValue &value)
    one.prepend(QJsonValue('abc'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'["abc",1,"b",true,4,5,6,7,8]').array())
    other.prepend(QJsonValue(2.5))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[2.5,8,7,6,5,"d",3,2,1]').array())

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::append(const QJsonValue &value)
    one.append(QJsonValue('abc'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8,"abc"]').array())
    other.append(QJsonValue(2.5))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1,2.5]').array())

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::removeAt(qsizetype i)
    one.removeAt(2)
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",4,5,6,7,8]').array())
    other.removeAt(3)
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,"d",3,2,1]').array())

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QJsonValue QJsonArray::takeAt(qsizetype i)
    self.assertAnswer(one.takeAt(2), QJsonValue(True))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",4,5,6,7,8]').array())
    self.assertAnswer(other.takeAt(3), QJsonValue(5.0))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,"d",3,2,1]').array())

  def test_remove_first(self) -> None:
    """What 'removeFirst' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QJsonArray::removeFirst()
    one.removeFirst()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'["b",true,4,5,6,7,8]').array())
    other.removeFirst()
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[7,6,5,"d",3,2,1]').array())
    empty.removeFirst()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'[]').array())

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QJsonArray::removeLast()
    one.removeLast()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7]').array())
    other.removeLast()
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2]').array())
    empty.removeLast()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'[]').array())

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::insert(qsizetype i, const QJsonValue &value)
    one.insert(2, QJsonValue('abc'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b","abc",true,4,5,6,7,8]').array())
    other.insert(3, QJsonValue(2.5))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,2.5,5,"d",3,2,1]').array())

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::replace(qsizetype i, const QJsonValue &value)
    one.replace(2, QJsonValue('abc'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b","abc",4,5,6,7,8]').array())
    other.replace(3, QJsonValue(2.5))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,2.5,"d",3,2,1]').array())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::swap(QJsonArray &other)
    given = QJsonDocument.fromJson(b'[1, "b", true, 4, 5, 6, 7, 8]').array()
    one.swap(given)
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    self.assertAnswer(
        given, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    given = QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array()
    other.swap(given)
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())
    self.assertAnswer(
        given, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QJsonArray::begin()
    one.begin()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    other.begin()
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())
    empty.begin()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'[]').array())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QJsonArray::end()
    one.end()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    other.end()
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())
    empty.end()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'[]').array())

  def test_push_back(self) -> None:
    """What 'push_back' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::push_back(const QJsonValue &t)
    one.push_back(QJsonValue('abc'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8,"abc"]').array())
    other.push_back(QJsonValue(2.5))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1,2.5]').array())

  def test_push_front(self) -> None:
    """What 'push_front' answers."""
    one, other = self.one, self.other
    #  void QJsonArray::push_front(const QJsonValue &t)
    one.push_front(QJsonValue('abc'))
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'["abc",1,"b",true,4,5,6,7,8]').array())
    other.push_front(QJsonValue(2.5))
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[2.5,8,7,6,5,"d",3,2,1]').array())

  def test_pop_front(self) -> None:
    """What 'pop_front' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QJsonArray::pop_front()
    one.pop_front()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'["b",true,4,5,6,7,8]').array())
    other.pop_front()
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[7,6,5,"d",3,2,1]').array())
    empty.pop_front()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'[]').array())

  def test_pop_back(self) -> None:
    """What 'pop_back' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QJsonArray::pop_back()
    one.pop_back()
    self.assertAnswer(
        one, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7]').array())
    other.pop_back()
    self.assertAnswer(
        other, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2]').array())
    empty.pop_back()
    self.assertAnswer(empty, QJsonDocument.fromJson(b'[]').array())
