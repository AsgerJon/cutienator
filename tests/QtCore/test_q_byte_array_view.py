"""
TestQByteArrayView asks each function of QByteArrayView what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QChar, Qt

from tests.charon_test import CharonTest


class TestQByteArrayView(CharonTest):
  """The functions of QByteArrayView."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QByteArrayView(b'Hello World')
    self.other = QByteArrayView(b'abcdefgh')
    self.empty = QByteArrayView()

  def test_max_size(self) -> None:
    """What 'maxSize' answers."""
    #  qsizetype QByteArrayView::maxSize()
    self.assertAnswer(QByteArrayView.maxSize(), 9223372036854775806)

  def test_to_byte_array(self) -> None:
    """What 'toByteArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QByteArrayView::toByteArray() const
    self.assertAnswer(one.toByteArray(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toByteArray(), QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.toByteArray(), QByteArray(b''))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArrayView::size() const
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(empty.size(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    empty = self.empty
    #  const_pointer QByteArrayView::data() const
    empty.data()

  def test_const_data(self) -> None:
    """What 'constData' answers."""
    empty = self.empty
    #  const_pointer QByteArrayView::constData() const
    empty.constData()

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  char QByteArrayView::at(qsizetype n) const
    self.assertAnswer(one.at(2), 'l')
    self.assertAnswer(other.at(3), 'd')

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::first(qsizetype n) const
    self.assertAnswer(one.first(2), QByteArrayView(b'He'))
    self.assertAnswer(other.first(3), QByteArrayView(b'abc'))
    #  char QByteArrayView::first() const
    self.assertAnswer(one.first(), 'H')
    self.assertAnswer(other.first(), 'a')

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::last(qsizetype n) const
    self.assertAnswer(one.last(2), QByteArrayView(b'ld'))
    self.assertAnswer(other.last(3), QByteArrayView(b'fgh'))
    #  char QByteArrayView::last() const
    self.assertAnswer(one.last(), 'd')
    self.assertAnswer(other.last(), 'h')

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::sliced(qsizetype pos) const
    self.assertAnswer(one.sliced(2), QByteArrayView(b'llo World'))
    self.assertAnswer(other.sliced(3), QByteArrayView(b'defgh'))
    #  QByteArrayView QByteArrayView::sliced(qsizetype pos, qsizetype n)
    #      const
    self.assertAnswer(one.sliced(2, 3), QByteArrayView(b'llo'))
    self.assertAnswer(other.sliced(3, 5), QByteArrayView(b'defgh'))

  def test_chopped(self) -> None:
    """What 'chopped' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::chopped(qsizetype len) const
    self.assertAnswer(one.chopped(2), QByteArrayView(b'Hello Wor'))
    self.assertAnswer(other.chopped(3), QByteArrayView(b'abcde'))

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::left(qsizetype n) const
    self.assertAnswer(one.left(2), QByteArrayView(b'He'))
    self.assertAnswer(other.left(3), QByteArrayView(b'abc'))

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::right(qsizetype n) const
    self.assertAnswer(one.right(2), QByteArrayView(b'ld'))
    self.assertAnswer(other.right(3), QByteArrayView(b'fgh'))

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QByteArrayView::mid(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.mid(2, 3), QByteArrayView(b'llo'))
    self.assertAnswer(other.mid(3, 5), QByteArrayView(b'defgh'))
    self.assertAnswer(one.mid(2), QByteArrayView(b'llo World'))

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArrayView QByteArrayView::trimmed() const
    self.assertAnswer(one.trimmed(), QByteArrayView(b'Hello World'))
    self.assertAnswer(other.trimmed(), QByteArrayView(b'abcdefgh'))
    self.assertAnswer(empty.trimmed(), QByteArrayView(b''))

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QByteArrayView::toShort(bool *ok, int base) const
    self.assertAnswer(one.toShort(2), (0, False))
    self.assertAnswer(other.toShort(3), (0, False))
    self.assertAnswer(one.toShort(), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QByteArrayView::toUShort(bool *ok, int base) const
    self.assertAnswer(one.toUShort(2), (0, False))
    self.assertAnswer(other.toUShort(3), (0, False))
    self.assertAnswer(one.toUShort(), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QByteArrayView::toInt(bool *ok, int base) const
    self.assertAnswer(one.toInt(2), (0, False))
    self.assertAnswer(other.toInt(3), (0, False))
    self.assertAnswer(one.toInt(), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QByteArrayView::toUInt(bool *ok, int base) const
    self.assertAnswer(one.toUInt(2), (0, False))
    self.assertAnswer(other.toUInt(3), (0, False))
    self.assertAnswer(one.toUInt(), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QByteArrayView::toLong(bool *ok, int base) const
    self.assertAnswer(one.toLong(2), (0, False))
    self.assertAnswer(other.toLong(3), (0, False))
    self.assertAnswer(one.toLong(), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QByteArrayView::toULong(bool *ok, int base) const
    self.assertAnswer(one.toULong(2), (0, False))
    self.assertAnswer(other.toULong(3), (0, False))
    self.assertAnswer(one.toULong(), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QByteArrayView::toLongLong(bool *ok, int base) const
    self.assertAnswer(one.toLongLong(2), (0, False))
    self.assertAnswer(other.toLongLong(3), (0, False))
    self.assertAnswer(one.toLongLong(), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QByteArrayView::toULongLong(bool *ok, int base) const
    self.assertAnswer(one.toULongLong(2), (0, False))
    self.assertAnswer(other.toULongLong(3), (0, False))
    self.assertAnswer(one.toULongLong(), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QByteArrayView::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (0.0, False))
    self.assertAnswer(other.toFloat(), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QByteArrayView::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (0.0, False))
    self.assertAnswer(other.toDouble(), (0.0, False))

  def test_starts_with(self) -> None:
    """What 'startsWith' answers."""
    one, other = self.one, self.other
    #  bool QByteArrayView::startsWith(QByteArrayView other) const
    self.assertAnswer(one.startsWith(other), False)
    self.assertAnswer(other.startsWith(one), False)
    self.assertAnswer(one.startsWith(one), True)
    self.assertAnswer(other.startsWith(QByteArrayView(b'abcdefgh')), True)
    #  bool QByteArrayView::startsWith(char c) const
    self.assertAnswer(one.startsWith('l'), False)
    self.assertAnswer(other.startsWith('b'), False)
    self.assertAnswer(one.startsWith('='), False)
    self.assertAnswer(other.startsWith('l'), False)

  def test_ends_with(self) -> None:
    """What 'endsWith' answers."""
    one, other = self.one, self.other
    #  bool QByteArrayView::endsWith(QByteArrayView other) const
    self.assertAnswer(one.endsWith(other), False)
    self.assertAnswer(other.endsWith(one), False)
    self.assertAnswer(one.endsWith(one), True)
    self.assertAnswer(other.endsWith(QByteArrayView(b'abcdefgh')), True)
    #  bool QByteArrayView::endsWith(char c) const
    self.assertAnswer(one.endsWith('l'), False)
    self.assertAnswer(other.endsWith('b'), False)
    self.assertAnswer(one.endsWith('='), False)
    self.assertAnswer(other.endsWith('l'), False)

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QByteArrayView::indexOf(QByteArrayView a, qsizetype from)
    #      const
    self.assertAnswer(one.indexOf(other, 2), -1)
    self.assertAnswer(other.indexOf(one, 3), -1)
    self.assertAnswer(one.indexOf(other), -1)
    #  qsizetype QByteArrayView::indexOf(char ch, qsizetype from) const
    self.assertAnswer(one.indexOf('l', 2), 2)
    self.assertAnswer(other.indexOf('b', 3), -1)
    self.assertAnswer(one.indexOf('l'), 2)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QByteArrayView::contains(QByteArrayView a) const
    self.assertAnswer(one.contains(other), False)
    self.assertAnswer(other.contains(one), False)
    self.assertAnswer(one.contains(one), True)
    self.assertAnswer(other.contains(QByteArrayView(b'abcdefgh')), True)
    #  bool QByteArrayView::contains(char c) const
    self.assertAnswer(one.contains('l'), True)
    self.assertAnswer(other.contains('b'), True)
    self.assertAnswer(one.contains('='), False)
    self.assertAnswer(other.contains('l'), False)

  def test_last_index_of(self) -> None:
    """What 'lastIndexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QByteArrayView::lastIndexOf(QByteArrayView a) const
    self.assertAnswer(one.lastIndexOf(other), -1)
    self.assertAnswer(other.lastIndexOf(one), -1)
    #  qsizetype QByteArrayView::lastIndexOf(QByteArrayView a, qsizetype
    #      from) const
    self.assertAnswer(one.lastIndexOf(other, 2), -1)
    self.assertAnswer(other.lastIndexOf(one, 3), -1)
    #  qsizetype QByteArrayView::lastIndexOf(char ch, qsizetype from) const
    self.assertAnswer(one.lastIndexOf('l', 2), 2)
    self.assertAnswer(other.lastIndexOf('b', 3), 1)
    self.assertAnswer(one.lastIndexOf('l'), 9)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QByteArrayView::count(QByteArrayView a) const
    self.assertAnswer(one.count(other), 0)
    self.assertAnswer(other.count(one), 0)
    #  qsizetype QByteArrayView::count(char ch) const
    self.assertAnswer(one.count('l'), 3)
    self.assertAnswer(other.count('b'), 1)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QByteArrayView::compare(QByteArrayView a) const
    self.assertAnswer(self.sign(one.compare(other)), -1)
    self.assertAnswer(self.sign(other.compare(one)), 1)
    #  int QByteArrayView::compare(QByteArrayView a, Qt::CaseSensitivity a1)
    #      const
    self.assertAnswer(
        self.sign(one.compare(other, Qt.CaseSensitivity.CaseSensitive)), -1)
    self.assertAnswer(
        self.sign(other.compare(one, Qt.CaseSensitivity.CaseSensitive)), 1)

  def test_is_valid_utf8(self) -> None:
    """What 'isValidUtf8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArrayView::isValidUtf8() const
    self.assertAnswer(one.isValidUtf8(), True)
    self.assertAnswer(other.isValidUtf8(), True)
    self.assertAnswer(empty.isValidUtf8(), True)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    empty = self.empty
    #  const_iterator QByteArrayView::begin() const
    empty.begin()

  def test_end(self) -> None:
    """What 'end' answers."""
    empty = self.empty
    #  const_iterator QByteArrayView::end() const
    empty.end()

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    empty = self.empty
    #  const_iterator QByteArrayView::cbegin() const
    empty.cbegin()

  def test_cend(self) -> None:
    """What 'cend' answers."""
    empty = self.empty
    #  const_iterator QByteArrayView::cend() const
    empty.cend()

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArrayView::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)
    self.assertAnswer(empty.empty(), True)

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  char QByteArrayView::front() const
    self.assertAnswer(one.front(), 'H')
    self.assertAnswer(other.front(), 'a')

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  char QByteArrayView::back() const
    self.assertAnswer(one.back(), 'd')
    self.assertAnswer(other.back(), 'h')

  def test_max_size(self) -> None:
    """What 'max_size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArrayView::max_size() const
    self.assertAnswer(one.max_size(), 9223372036854775806)
    self.assertAnswer(other.max_size(), 9223372036854775806)
    self.assertAnswer(empty.max_size(), 9223372036854775806)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArrayView::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArrayView::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArrayView::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 8)
    self.assertAnswer(empty.length(), 0)

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  char QByteArrayView::operator[](qsizetype n) const
    self.assertAnswer(one[2], 'l')
    self.assertAnswer(other[3], 'd')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QByteArrayView &lhs, const QByteArrayView &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QByteArrayView(b'abcdefgh'), True)
    #  bool operator==(const QByteArrayView &lhs, const QChar &rhs)
    self.assertAnswer(one == QChar('l'), False)
    self.assertAnswer(other == QChar('b'), False)
    self.assertAnswer(one == QChar('='), False)
    self.assertAnswer(other == QChar('l'), False)
    #  bool operator==(const QByteArrayView &lhs, const char16_t &rhs)
    self.assertAnswer(one == ord('l'), False)
    self.assertAnswer(other == ord('b'), False)
    self.assertAnswer(one == ord('='), False)
    self.assertAnswer(other == ord('l'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QByteArrayView(b'abcdefgh'), False)
    #  bool operator!=(const QByteArrayView &lhs, const QChar &rhs)
    self.assertAnswer(one != QChar('l'), True)
    self.assertAnswer(other != QChar('b'), True)
    self.assertAnswer(one != QChar('='), True)
    self.assertAnswer(other != QChar('l'), True)
    #  bool operator!=(const QByteArrayView &lhs, const char16_t &rhs)
    self.assertAnswer(one != ord('l'), True)
    self.assertAnswer(other != ord('b'), True)
    self.assertAnswer(one != ord('='), True)
    self.assertAnswer(other != ord('l'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QByteArrayView &lhs, const QByteArrayView &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QByteArrayView(b'abcdefgh'), False)
    #  bool operator<(const QByteArrayView &lhs, const QChar &rhs)
    self.assertAnswer(one < QChar('l'), True)
    self.assertAnswer(other < QChar('b'), True)
    self.assertAnswer(one < QChar('='), False)
    self.assertAnswer(other < QChar('l'), True)
    #  bool operator<(const QByteArrayView &lhs, const char16_t &rhs)
    self.assertAnswer(one < ord('l'), True)
    self.assertAnswer(other < ord('b'), True)
    self.assertAnswer(one < ord('='), False)
    self.assertAnswer(other < ord('l'), True)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QByteArrayView &lhs, const QByteArrayView &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QByteArrayView(b'abcdefgh'), False)
    #  bool operator>(const QByteArrayView &lhs, const QChar &rhs)
    self.assertAnswer(one > QChar('l'), False)
    self.assertAnswer(other > QChar('b'), False)
    self.assertAnswer(one > QChar('='), True)
    self.assertAnswer(other > QChar('l'), False)
    #  bool operator>(const QByteArrayView &lhs, const char16_t &rhs)
    self.assertAnswer(one > ord('l'), False)
    self.assertAnswer(other > ord('b'), False)
    self.assertAnswer(one > ord('='), True)
    self.assertAnswer(other > ord('l'), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QByteArrayView(b'abcdefgh'), True)
    #  bool operator<=(const QByteArrayView &lhs, const QChar &rhs)
    self.assertAnswer(one <= QChar('l'), True)
    self.assertAnswer(other <= QChar('b'), True)
    self.assertAnswer(one <= QChar('='), False)
    self.assertAnswer(other <= QChar('l'), True)
    #  bool operator<=(const QByteArrayView &lhs, const char16_t &rhs)
    self.assertAnswer(one <= ord('l'), True)
    self.assertAnswer(other <= ord('b'), True)
    self.assertAnswer(one <= ord('='), False)
    self.assertAnswer(other <= ord('l'), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QByteArrayView &lhs, const QByteArrayView &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QByteArrayView(b'abcdefgh'), True)
    #  bool operator>=(const QByteArrayView &lhs, const QChar &rhs)
    self.assertAnswer(one >= QChar('l'), False)
    self.assertAnswer(other >= QChar('b'), False)
    self.assertAnswer(one >= QChar('='), True)
    self.assertAnswer(other >= QChar('l'), False)
    #  bool operator>=(const QByteArrayView &lhs, const char16_t &rhs)
    self.assertAnswer(one >= ord('l'), False)
    self.assertAnswer(other >= ord('b'), False)
    self.assertAnswer(one >= ord('='), True)
    self.assertAnswer(other >= ord('l'), False)

  def test_made(self) -> None:
    """What a new QByteArrayView answers."""
    #  QByteArrayView::QByteArrayView()
    self.assertAnswer(QByteArrayView(), QByteArrayView(b''))
    #  QByteArrayView::QByteArrayView(const QByteArrayView &other)
    self.assertAnswer(
        QByteArrayView(QByteArrayView(b'abcdefgh')),
        QByteArrayView(b'abcdefgh'))
    self.assertAnswer(
        QByteArrayView(QByteArrayView(b'x=1; y=2')),
        QByteArrayView(b'x=1; y=2'))

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QByteArrayView &QByteArrayView::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), QByteArrayView(b'llo World'))
    self.assertAnswer(one, QByteArrayView(b'llo World'))
    self.assertAnswer(other.slice(3), QByteArrayView(b'defgh'))
    self.assertAnswer(other, QByteArrayView(b'defgh'))
    #  QByteArrayView &QByteArrayView::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), QByteArrayView(b'o W'))
    self.assertAnswer(one, QByteArrayView(b'o W'))

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QByteArrayView::truncate(qsizetype n)
    one.truncate(2)
    self.assertAnswer(one, QByteArrayView(b'He'))
    other.truncate(3)
    self.assertAnswer(other, QByteArrayView(b'abc'))

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QByteArrayView::chop(qsizetype n)
    one.chop(2)
    self.assertAnswer(one, QByteArrayView(b'Hello Wor'))
    other.chop(3)
    self.assertAnswer(other, QByteArrayView(b'abcde'))
