"""
TestQCborArray asks each function of QCborArray what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QCborArray, QCborValue
from cutienator.QtCore import QJsonDocument, QList, QStringList, QVariant

from tests.charon_test import CharonTest


class TestQCborArray(CharonTest):
  """The functions of QCborArray."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCborValue.fromCbor(
        QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray()
    self.other = QCborValue.fromCbor(
        QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray()
    self.empty = QCborArray()

  def test_from_string_list(self) -> None:
    """What 'fromStringList' answers."""
    #  QCborArray QCborArray::fromStringList(const QStringList &list)
    self.assertAnswer(
        QCborArray.fromStringList(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        QCborValue.fromCbor(
            QByteArray(b'\x88aabbccdefbghaibjkclmnbop')).toArray())
    self.assertAnswer(
        QCborArray.fromStringList(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        QCborValue.fromCbor(
            QByteArray(b'\x88axbghbyzaabbbccccadae')).toArray())

  def test_from_variant_list(self) -> None:
    """What 'fromVariantList' answers."""
    #  QCborArray QCborArray::fromVariantList(const QVariantList &list)
    self.assertAnswer(
        QCborArray.fromVariantList(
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
        QCborValue.fromCbor(
            QByteArray(
                b'\x88\x05b12\xfb@\x04\x00\x00\x00\x00\x00\x00'
                b'\x05b12\xfb@\x04\x00\x00\x00\x00\x00\x00\x05b'
                b'12')).toArray())
    self.assertAnswer(
        QCborArray.fromVariantList(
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
        QCborValue.fromCbor(
            QByteArray(
                b'\x88b12\xfb@\x04\x00\x00\x00\x00\x00\x00\x05b'
                b'12\xfb@\x04\x00\x00\x00\x00\x00\x00\x05b12'
                b'\xfb@\x04\x00\x00\x00\x00\x00\x00')).toArray())

  def test_from_json_array(self) -> None:
    """What 'fromJsonArray' answers."""
    #  QCborArray QCborArray::fromJsonArray(const QJsonArray &array)
    self.assertAnswer(
        QCborArray.fromJsonArray(
            QJsonDocument.fromJson(
                b'[1, "b", true, 4, 5, 6, 7, 8]').array()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01ab\xf5\x04\x05\x06\x07\x08')).toArray())
    self.assertAnswer(
        QCborArray.fromJsonArray(
            QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05ad\x03\x02\x01')).toArray())

  def test_to_cbor_value(self) -> None:
    """What 'toCborValue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QCborValue QCborArray::toCborValue() const
    self.assertAnswer(
        one.toCborValue(),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')))
    self.assertAnswer(
        other.toCborValue(),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')))
    self.assertAnswer(
        empty.toCborValue(), QCborValue.fromCbor(QByteArray(b'\x80')))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QCborArray::size() const
    self.assertAnswer(one.size(), 8)
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(empty.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborArray::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborArray::at(qsizetype i) const
    self.assertAnswer(one.at(2), QCborValue.fromCbor(QByteArray(b'\x03')))
    self.assertAnswer(other.at(3), QCborValue.fromCbor(QByteArray(b'\x05')))

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QCborValue QCborArray::first() const
    self.assertAnswer(one.first(), QCborValue.fromCbor(QByteArray(b'\x01')))
    self.assertAnswer(
        other.first(), QCborValue.fromCbor(QByteArray(b'\x08')))
    self.assertAnswer(
        empty.first(), QCborValue.fromCbor(QByteArray(b'\xf7')))

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QCborValue QCborArray::last() const
    self.assertAnswer(one.last(), QCborValue.fromCbor(QByteArray(b'\x08')))
    self.assertAnswer(other.last(), QCborValue.fromCbor(QByteArray(b'\x01')))
    self.assertAnswer(empty.last(), QCborValue.fromCbor(QByteArray(b'\xf7')))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QCborArray::contains(const QCborValue &value) const
    self.assertAnswer(one.contains(QCborValue('abc')), False)
    self.assertAnswer(other.contains(QCborValue(2.5)), False)
    self.assertAnswer(one.contains(QCborValue(True)), False)
    self.assertAnswer(other.contains(QCborValue('abc')), False)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QCborArray::compare(const QCborArray &other) const
    self.assertAnswer(self.sign(one.compare(other)), -1)
    self.assertAnswer(self.sign(other.compare(one)), 1)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QCborArray::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)
    self.assertAnswer(empty.empty(), True)

  def test_to_variant_list(self) -> None:
    """What 'toVariantList' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QVariantList QCborArray::toVariantList() const
    self.assertAnswer(
        one.toVariantList(),
        QList[QVariant](
            [
                QVariant(1),
                QVariant(2),
                QVariant(3),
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
                QVariant(4),
                QVariant(3),
                QVariant(2),
                QVariant(1)]))
    self.assertAnswer(empty.toVariantList(), QList[QVariant]([]))

  def test_to_json_array(self) -> None:
    """What 'toJsonArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonArray QCborArray::toJsonArray() const
    self.assertAnswer(
        one.toJsonArray(),
        QJsonDocument.fromJson(b'[1,2,3,4,5,6,7,8]').array())
    self.assertAnswer(
        other.toJsonArray(),
        QJsonDocument.fromJson(b'[8,7,6,5,4,3,2,1]').array())
    self.assertAnswer(
        empty.toJsonArray(), QJsonDocument.fromJson(b'[]').array())

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  const QCborValue QCborArray::operator[](qsizetype i) const
    self.assertAnswer(one[2], QCborValue.fromCbor(QByteArray(b'\x03')))
    self.assertAnswer(other[3], QCborValue.fromCbor(QByteArray(b'\x05')))

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QCborArray QCborArray::operator+(const QCborValue &v) const
    self.assertAnswer(
        one + QCborValue('abc'),
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02\x03\x04\x05\x06\x07\x08cabc')).toArray())
    self.assertAnswer(
        other + QCborValue(2.5),
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\x05\x04\x03\x02\x01\xfb@\x04'
                b'\x00\x00\x00\x00\x00\x00')).toArray())

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QCborArray &QCborArray::operator+=(const QCborValue &v)
    one += QCborValue('abc')
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02\x03\x04\x05\x06\x07\x08cabc')).toArray())
    other += QCborValue(2.5)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\x05\x04\x03\x02\x01\xfb@\x04'
                b'\x00\x00\x00\x00\x00\x00')).toArray())

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QCborArray &QCborArray::operator<<(const QCborValue &v)
    self.assertAnswer(
        one << QCborValue('abc'),
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02\x03\x04\x05\x06\x07\x08cabc')).toArray())
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02\x03\x04\x05\x06\x07\x08cabc')).toArray())
    self.assertAnswer(
        other << QCborValue(2.5),
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\x05\x04\x03\x02\x01\xfb@\x04'
                b'\x00\x00\x00\x00\x00\x00')).toArray())
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\x05\x04\x03\x02\x01\xfb@\x04'
                b'\x00\x00\x00\x00\x00\x00')).toArray())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCborArray &lhs, const QCborArray &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray(),
        False)
    #  bool operator==(const QCborArray &lhs, const QCborValue &rhs)
    self.assertAnswer(one == QCborValue('abc'), False)
    self.assertAnswer(other == QCborValue(2.5), False)
    self.assertAnswer(one == QCborValue(True), False)
    self.assertAnswer(other == QCborValue('abc'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCborArray &lhs, const QCborArray &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray(),
        True)
    #  bool operator!=(const QCborArray &lhs, const QCborValue &rhs)
    self.assertAnswer(one != QCborValue('abc'), True)
    self.assertAnswer(other != QCborValue(2.5), True)
    self.assertAnswer(one != QCborValue(True), True)
    self.assertAnswer(other != QCborValue('abc'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QCborArray &lhs, const QCborArray &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray(),
        False)
    #  bool operator<(const QCborArray &lhs, const QCborValue &rhs)
    self.assertAnswer(one < QCborValue('abc'), False)
    self.assertAnswer(other < QCborValue(2.5), True)
    self.assertAnswer(one < QCborValue(True), True)
    self.assertAnswer(other < QCborValue('abc'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QCborArray &lhs, const QCborArray &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(
        other > QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray(),
        True)
    #  bool operator>(const QCborArray &lhs, const QCborValue &rhs)
    self.assertAnswer(one > QCborValue('abc'), True)
    self.assertAnswer(other > QCborValue(2.5), False)
    self.assertAnswer(one > QCborValue(True), False)
    self.assertAnswer(other > QCborValue('abc'), True)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QCborArray &lhs, const QCborArray &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(
        other <= QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray(),
        False)
    #  bool operator<=(const QCborArray &lhs, const QCborValue &rhs)
    self.assertAnswer(one <= QCborValue('abc'), False)
    self.assertAnswer(other <= QCborValue(2.5), True)
    self.assertAnswer(one <= QCborValue(True), True)
    self.assertAnswer(other <= QCborValue('abc'), False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QCborArray &lhs, const QCborArray &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(
        other >= QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray(),
        True)
    #  bool operator>=(const QCborArray &lhs, const QCborValue &rhs)
    self.assertAnswer(one >= QCborValue('abc'), True)
    self.assertAnswer(other >= QCborValue(2.5), False)
    self.assertAnswer(one >= QCborValue(True), False)
    self.assertAnswer(other >= QCborValue('abc'), True)

  def test_made(self) -> None:
    """What a new QCborArray answers."""
    #  QCborArray::QCborArray()
    self.assertAnswer(
        QCborArray(), QCborValue.fromCbor(QByteArray(b'\x80')).toArray())
    #  QCborArray::QCborArray(const QCborArray &other)
    self.assertAnswer(
        QCborArray(
            QCborValue.fromCbor(
                QByteArray(
                    b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray())
    self.assertAnswer(
        QCborArray(
            QCborValue.fromCbor(
                QByteArray(
                    b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray()),
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCborArray::swap(QCborArray &other)
    given = QCborValue.fromCbor(
        QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray()
    one.swap(given)
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    self.assertAnswer(
        given,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    given = QCborValue.fromCbor(
        QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray()
    other.swap(given)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray())
    self.assertAnswer(
        given,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray())

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QCborArray::clear()
    one.clear()
    self.assertAnswer(
        one, QCborValue.fromCbor(QByteArray(b'\x80')).toArray())
    other.clear()
    self.assertAnswer(
        other, QCborValue.fromCbor(QByteArray(b'\x80')).toArray())
    empty.clear()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\x80')).toArray())

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QCborArray::insert(qsizetype i, const QCborValue &value)
    one.insert(2, QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02cabc\x03\x04\x05\x06\x07\x08')).toArray())
    other.insert(3, QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\xfb@\x04\x00\x00\x00\x00\x00'
                b'\x00\x05\x04\x03\x02\x01')).toArray())

  def test_prepend(self) -> None:
    """What 'prepend' answers."""
    one, other = self.one, self.other
    #  void QCborArray::prepend(const QCborValue &value)
    one.prepend(QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89cabc\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    other.prepend(QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\xfb@\x04\x00\x00\x00\x00\x00\x00\x08\x07'
                b'\x06\x05\x04\x03\x02\x01')).toArray())

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QCborArray::append(const QCborValue &value)
    one.append(QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02\x03\x04\x05\x06\x07\x08cabc')).toArray())
    other.append(QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\x05\x04\x03\x02\x01\xfb@\x04'
                b'\x00\x00\x00\x00\x00\x00')).toArray())

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  void QCborArray::removeAt(qsizetype i)
    one.removeAt(2)
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x01\x02\x04\x05\x06\x07\x08')).toArray())
    other.removeAt(3)
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x08\x07\x06\x04\x03\x02\x01')).toArray())

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborArray::takeAt(qsizetype i)
    self.assertAnswer(
        one.takeAt(2), QCborValue.fromCbor(QByteArray(b'\x03')))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x01\x02\x04\x05\x06\x07\x08')).toArray())
    self.assertAnswer(
        other.takeAt(3), QCborValue.fromCbor(QByteArray(b'\x05')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x08\x07\x06\x04\x03\x02\x01')).toArray())

  def test_remove_first(self) -> None:
    """What 'removeFirst' answers."""
    one, other = self.one, self.other
    #  void QCborArray::removeFirst()
    one.removeFirst()
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x02\x03\x04\x05\x06\x07\x08')).toArray())
    other.removeFirst()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x07\x06\x05\x04\x03\x02\x01')).toArray())

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other = self.one, self.other
    #  void QCborArray::removeLast()
    one.removeLast()
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x01\x02\x03\x04\x05\x06\x07')).toArray())
    other.removeLast()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x08\x07\x06\x05\x04\x03\x02')).toArray())

  def test_take_first(self) -> None:
    """What 'takeFirst' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborArray::takeFirst()
    self.assertAnswer(
        one.takeFirst(), QCborValue.fromCbor(QByteArray(b'\x01')))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x02\x03\x04\x05\x06\x07\x08')).toArray())
    self.assertAnswer(
        other.takeFirst(), QCborValue.fromCbor(QByteArray(b'\x08')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x07\x06\x05\x04\x03\x02\x01')).toArray())

  def test_take_last(self) -> None:
    """What 'takeLast' answers."""
    one, other = self.one, self.other
    #  QCborValue QCborArray::takeLast()
    self.assertAnswer(
        one.takeLast(), QCborValue.fromCbor(QByteArray(b'\x08')))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x01\x02\x03\x04\x05\x06\x07')).toArray())
    self.assertAnswer(
        other.takeLast(), QCborValue.fromCbor(QByteArray(b'\x01')))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x08\x07\x06\x05\x04\x03\x02')).toArray())

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QCborArray::begin()
    one.begin()
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    other.begin()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray())
    empty.begin()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\x80')).toArray())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  iterator QCborArray::end()
    one.end()
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    other.end()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x88\x08\x07\x06\x05\x04\x03\x02\x01')).toArray())
    empty.end()
    self.assertAnswer(
        empty, QCborValue.fromCbor(QByteArray(b'\x80')).toArray())

  def test_push_back(self) -> None:
    """What 'push_back' answers."""
    one, other = self.one, self.other
    #  void QCborArray::push_back(const QCborValue &t)
    one.push_back(QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x01\x02\x03\x04\x05\x06\x07\x08cabc')).toArray())
    other.push_back(QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\x08\x07\x06\x05\x04\x03\x02\x01\xfb@\x04'
                b'\x00\x00\x00\x00\x00\x00')).toArray())

  def test_push_front(self) -> None:
    """What 'push_front' answers."""
    one, other = self.one, self.other
    #  void QCborArray::push_front(const QCborValue &t)
    one.push_front(QCborValue('abc'))
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89cabc\x01\x02\x03\x04\x05\x06\x07\x08')).toArray())
    other.push_front(QCborValue(2.5))
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(
                b'\x89\xfb@\x04\x00\x00\x00\x00\x00\x00\x08\x07'
                b'\x06\x05\x04\x03\x02\x01')).toArray())

  def test_pop_front(self) -> None:
    """What 'pop_front' answers."""
    one, other = self.one, self.other
    #  void QCborArray::pop_front()
    one.pop_front()
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x02\x03\x04\x05\x06\x07\x08')).toArray())
    other.pop_front()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x07\x06\x05\x04\x03\x02\x01')).toArray())

  def test_pop_back(self) -> None:
    """What 'pop_back' answers."""
    one, other = self.one, self.other
    #  void QCborArray::pop_back()
    one.pop_back()
    self.assertAnswer(
        one,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x01\x02\x03\x04\x05\x06\x07')).toArray())
    other.pop_back()
    self.assertAnswer(
        other,
        QCborValue.fromCbor(
            QByteArray(b'\x87\x08\x07\x06\x05\x04\x03\x02')).toArray())
