"""
TestQByteArray asks each function of QByteArray what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QChar, QList, Qt

from tests.charon_test import CharonTest


class TestQByteArray(CharonTest):
  """The functions of QByteArray."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QByteArray(b'Hello World')
    self.other = QByteArray(b'abcdefgh')
    self.empty = QByteArray()

  def test_number(self) -> None:
    """What 'number' answers."""
    #  QByteArray QByteArray::number(qlonglong a0, int base)
    self.assertAnswer(QByteArray.number(2, 2), QByteArray(b'10'))
    self.assertAnswer(QByteArray.number(3, 3), QByteArray(b'10'))
    self.assertAnswer(QByteArray.number(2), QByteArray(b'2'))
    #  QByteArray QByteArray::number(double a0, char format, int precision)
    self.assertAnswer(QByteArray.number(1.5, 'l', 2), QByteArray(b'1.50'))
    self.assertAnswer(QByteArray.number(0.25, 'b', 3), QByteArray(b'0.250'))
    self.assertAnswer(QByteArray.number(1.5), QByteArray(b'1.5'))
    self.assertAnswer(QByteArray.number(1.5, 'l'), QByteArray(b'1.500000'))

  def test_from_base64(self) -> None:
    """What 'fromBase64' answers."""
    #  QByteArray QByteArray::fromBase64(const QByteArray &base64,
    #      Base64Options options)
    self.assertAnswer(
        QByteArray.fromBase64(
            QByteArray(b'abcdefgh'),
            QByteArray.Base64Options.Base64UrlEncoding),
        QByteArray(b'i\xb7\x1dy\xf8!'))
    self.assertAnswer(
        QByteArray.fromBase64(
            QByteArray(b'x=1; y=2'),
            QByteArray.Base64Options.AbortOnBase64DecodingErrors),
        QByteArray(b''))
    self.assertAnswer(
        QByteArray.fromBase64(QByteArray(b'abcdefgh')),
        QByteArray(b'i\xb7\x1dy\xf8!'))

  def test_from_hex(self) -> None:
    """What 'fromHex' answers."""
    #  QByteArray QByteArray::fromHex(const QByteArray &hexEncoded)
    self.assertAnswer(
        QByteArray.fromHex(QByteArray(b'abcdefgh')),
        QByteArray(b'\xab\xcd\xef'))
    self.assertAnswer(
        QByteArray.fromHex(QByteArray(b'x=1; y=2')), QByteArray(b'\x12'))

  def test_from_percent_encoding(self) -> None:
    """What 'fromPercentEncoding' answers."""
    #  QByteArray QByteArray::fromPercentEncoding(const QByteArray
    #      &pctEncoded, char percent)
    self.assertAnswer(
        QByteArray.fromPercentEncoding(QByteArray(b'abcdefgh'), 'l'),
        QByteArray(b'abcdefgh'))
    self.assertAnswer(
        QByteArray.fromPercentEncoding(QByteArray(b'x=1; y=2'), 'b'),
        QByteArray(b'x=1; y=2'))
    self.assertAnswer(
        QByteArray.fromPercentEncoding(QByteArray(b'abcdefgh')),
        QByteArray(b'abcdefgh'))

  def test_max_size(self) -> None:
    """What 'maxSize' answers."""
    #  qsizetype QByteArray::maxSize()
    self.assertAnswer(QByteArray.maxSize(), 9223372036854775789)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArray::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_capacity(self) -> None:
    """What 'capacity' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArray::capacity() const
    self.assertAnswer(one.capacity(), 11)
    self.assertAnswer(other.capacity(), 8)
    self.assertAnswer(empty.capacity(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QByteArray::data() const
    self.assertAnswer(one.data(), b'Hello World')
    self.assertAnswer(other.data(), b'abcdefgh')
    self.assertAnswer(empty.data(), b'')

  def test_const_data(self) -> None:
    """What 'constData' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QByteArray::constData() const
    self.assertAnswer(one.constData(), b'Hello World')
    self.assertAnswer(other.constData(), b'abcdefgh')
    self.assertAnswer(empty.constData(), b'')

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArray::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), False)

  def test_is_shared_with(self) -> None:
    """What 'isSharedWith' answers."""
    one, other = self.one, self.other
    #  bool QByteArray::isSharedWith(const QByteArray &other) const
    self.assertAnswer(one.isSharedWith(other), False)
    self.assertAnswer(other.isSharedWith(one), False)
    self.assertAnswer(one.isSharedWith(one), True)
    self.assertAnswer(other.isSharedWith(QByteArray(b'abcdefgh')), False)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  char QByteArray::at(qsizetype i) const
    self.assertAnswer(one.at(2), 'l')
    self.assertAnswer(other.at(3), 'd')

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  char QByteArray::front() const
    self.assertAnswer(one.front(), 'H')
    self.assertAnswer(other.front(), 'a')

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  char QByteArray::back() const
    self.assertAnswer(one.back(), 'd')
    self.assertAnswer(other.back(), 'h')

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QByteArray::indexOf(char c, qsizetype from) const
    self.assertAnswer(one.indexOf('l', 2), 2)
    self.assertAnswer(other.indexOf('b', 3), -1)
    self.assertAnswer(one.indexOf('l'), 2)
    #  qsizetype QByteArray::indexOf(QByteArrayView bv, qsizetype from) const
    self.assertAnswer(one.indexOf(QByteArrayView(b'Hello World'), 2), -1)
    self.assertAnswer(other.indexOf(QByteArrayView(b'abcdefgh'), 3), -1)
    self.assertAnswer(one.indexOf(QByteArrayView(b'Hello World')), 0)

  def test_last_index_of(self) -> None:
    """What 'lastIndexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QByteArray::lastIndexOf(char c, qsizetype from) const
    self.assertAnswer(one.lastIndexOf('l', 2), 2)
    self.assertAnswer(other.lastIndexOf('b', 3), 1)
    self.assertAnswer(one.lastIndexOf('l'), 9)
    #  qsizetype QByteArray::lastIndexOf(QByteArrayView bv) const
    self.assertAnswer(one.lastIndexOf(QByteArrayView(b'Hello World')), 0)
    self.assertAnswer(other.lastIndexOf(QByteArrayView(b'abcdefgh')), 0)
    #  qsizetype QByteArray::lastIndexOf(QByteArrayView bv, qsizetype from)
    #      const
    self.assertAnswer(one.lastIndexOf(QByteArrayView(b'Hello World'), 2), 0)
    self.assertAnswer(other.lastIndexOf(QByteArrayView(b'abcdefgh'), 3), 0)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QByteArray::contains(char c) const
    self.assertAnswer(one.contains('l'), True)
    self.assertAnswer(other.contains('b'), True)
    self.assertAnswer(one.contains('='), False)
    self.assertAnswer(other.contains('l'), False)
    #  bool QByteArray::contains(QByteArrayView bv) const
    self.assertAnswer(one.contains(QByteArrayView(b'Hello World')), True)
    self.assertAnswer(other.contains(QByteArrayView(b'abcdefgh')), True)
    self.assertAnswer(one.contains(QByteArrayView(b'x=1; y=2')), False)
    self.assertAnswer(other.contains(QByteArrayView(b'Hello World')), False)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArray::count(char c) const
    self.assertAnswer(one.count('l'), 3)
    self.assertAnswer(other.count('b'), 1)
    #  qsizetype QByteArray::count(QByteArrayView bv) const
    self.assertAnswer(one.count(QByteArrayView(b'Hello World')), 1)
    self.assertAnswer(other.count(QByteArrayView(b'abcdefgh')), 1)
    #  qsizetype QByteArray::count() const
    self.assertAnswer(one.count(), 11)
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(empty.count(), 0)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QByteArray::compare(QByteArrayView a) const
    self.assertAnswer(
        self.sign(one.compare(QByteArrayView(b'Hello World'))), 0)
    self.assertAnswer(
        self.sign(other.compare(QByteArrayView(b'abcdefgh'))), 0)
    #  int QByteArray::compare(QByteArrayView a, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        self.sign(
            one.compare(
                QByteArrayView(b'Hello World'),
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(
            other.compare(
                QByteArrayView(b'abcdefgh'),
                Qt.CaseSensitivity.CaseSensitive)),
        0)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::left(qsizetype n) const
    self.assertAnswer(one.left(2), QByteArray(b'He'))
    self.assertAnswer(other.left(3), QByteArray(b'abc'))

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::right(qsizetype n) const
    self.assertAnswer(one.right(2), QByteArray(b'ld'))
    self.assertAnswer(other.right(3), QByteArray(b'fgh'))

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::mid(qsizetype index, qsizetype len) const
    self.assertAnswer(one.mid(2, 3), QByteArray(b'llo'))
    self.assertAnswer(other.mid(3, 5), QByteArray(b'defgh'))
    self.assertAnswer(one.mid(2), QByteArray(b'llo World'))

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::first(qsizetype n) const
    self.assertAnswer(one.first(2), QByteArray(b'He'))
    self.assertAnswer(other.first(3), QByteArray(b'abc'))

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::last(qsizetype n) const
    self.assertAnswer(one.last(2), QByteArray(b'ld'))
    self.assertAnswer(other.last(3), QByteArray(b'fgh'))

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::sliced(qsizetype pos) const
    self.assertAnswer(one.sliced(2), QByteArray(b'llo World'))
    self.assertAnswer(other.sliced(3), QByteArray(b'defgh'))
    #  QByteArray QByteArray::sliced(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.sliced(2, 3), QByteArray(b'llo'))
    self.assertAnswer(other.sliced(3, 5), QByteArray(b'defgh'))

  def test_chopped(self) -> None:
    """What 'chopped' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::chopped(qsizetype len) const
    self.assertAnswer(one.chopped(2), QByteArray(b'Hello Wor'))
    self.assertAnswer(other.chopped(3), QByteArray(b'abcde'))

  def test_starts_with(self) -> None:
    """What 'startsWith' answers."""
    one, other = self.one, self.other
    #  bool QByteArray::startsWith(QByteArrayView bv) const
    self.assertAnswer(one.startsWith(QByteArrayView(b'Hello World')), True)
    self.assertAnswer(other.startsWith(QByteArrayView(b'abcdefgh')), True)
    self.assertAnswer(one.startsWith(QByteArrayView(b'x=1; y=2')), False)
    self.assertAnswer(
        other.startsWith(QByteArrayView(b'Hello World')), False)
    #  bool QByteArray::startsWith(char c) const
    self.assertAnswer(one.startsWith('l'), False)
    self.assertAnswer(other.startsWith('b'), False)
    self.assertAnswer(one.startsWith('='), False)
    self.assertAnswer(other.startsWith('l'), False)

  def test_ends_with(self) -> None:
    """What 'endsWith' answers."""
    one, other = self.one, self.other
    #  bool QByteArray::endsWith(char c) const
    self.assertAnswer(one.endsWith('l'), False)
    self.assertAnswer(other.endsWith('b'), False)
    self.assertAnswer(one.endsWith('='), False)
    self.assertAnswer(other.endsWith('l'), False)
    #  bool QByteArray::endsWith(QByteArrayView bv) const
    self.assertAnswer(one.endsWith(QByteArrayView(b'Hello World')), True)
    self.assertAnswer(other.endsWith(QByteArrayView(b'abcdefgh')), True)
    self.assertAnswer(one.endsWith(QByteArrayView(b'x=1; y=2')), False)
    self.assertAnswer(other.endsWith(QByteArrayView(b'Hello World')), False)

  def test_is_upper(self) -> None:
    """What 'isUpper' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArray::isUpper() const
    self.assertAnswer(one.isUpper(), False)
    self.assertAnswer(other.isUpper(), False)
    self.assertAnswer(empty.isUpper(), True)

  def test_is_lower(self) -> None:
    """What 'isLower' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArray::isLower() const
    self.assertAnswer(one.isLower(), False)
    self.assertAnswer(other.isLower(), True)
    self.assertAnswer(empty.isLower(), True)

  def test_is_valid_utf8(self) -> None:
    """What 'isValidUtf8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArray::isValidUtf8() const
    self.assertAnswer(one.isValidUtf8(), True)
    self.assertAnswer(other.isValidUtf8(), True)
    self.assertAnswer(empty.isValidUtf8(), True)

  def test_to_lower(self) -> None:
    """What 'toLower' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QByteArray::toLower() const
    self.assertAnswer(one.toLower(), QByteArray(b'hello world'))
    self.assertAnswer(other.toLower(), QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.toLower(), QByteArray(b''))

  def test_to_upper(self) -> None:
    """What 'toUpper' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QByteArray::toUpper() const
    self.assertAnswer(one.toUpper(), QByteArray(b'HELLO WORLD'))
    self.assertAnswer(other.toUpper(), QByteArray(b'ABCDEFGH'))
    self.assertAnswer(empty.toUpper(), QByteArray(b''))

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QByteArray::trimmed() const
    self.assertAnswer(one.trimmed(), QByteArray(b'Hello World'))
    self.assertAnswer(other.trimmed(), QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.trimmed(), QByteArray(b''))

  def test_simplified(self) -> None:
    """What 'simplified' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QByteArray::simplified() const
    self.assertAnswer(one.simplified(), QByteArray(b'Hello World'))
    self.assertAnswer(other.simplified(), QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.simplified(), QByteArray(b''))

  def test_left_justified(self) -> None:
    """What 'leftJustified' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::leftJustified(qsizetype width, char fill, bool
    #      truncate) const
    self.assertAnswer(one.leftJustified(2, 'l', True), QByteArray(b'He'))
    self.assertAnswer(
        other.leftJustified(3, 'b', False), QByteArray(b'abcdefgh'))
    self.assertAnswer(one.leftJustified(2), QByteArray(b'Hello World'))
    self.assertAnswer(one.leftJustified(2, 'l'), QByteArray(b'Hello World'))

  def test_right_justified(self) -> None:
    """What 'rightJustified' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::rightJustified(qsizetype width, char fill, bool
    #      truncate) const
    self.assertAnswer(one.rightJustified(2, 'l', True), QByteArray(b'He'))
    self.assertAnswer(
        other.rightJustified(3, 'b', False), QByteArray(b'abcdefgh'))
    self.assertAnswer(one.rightJustified(2), QByteArray(b'Hello World'))
    self.assertAnswer(one.rightJustified(2, 'l'), QByteArray(b'Hello World'))

  def test_split(self) -> None:
    """What 'split' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QByteArray::split(char sep) const
    self.assertAnswer(
        one.split('l'),
        QList[QByteArray](
            [
                QByteArray(b'He'),
                QByteArray(b''),
                QByteArray(b'o Wor'),
                QByteArray(b'd')]))
    self.assertAnswer(
        other.split('b'),
        QList[QByteArray]([QByteArray(b'a'), QByteArray(b'cdefgh')]))

  def test_repeated(self) -> None:
    """What 'repeated' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::repeated(qsizetype times) const
    self.assertAnswer(one.repeated(2), QByteArray(b'Hello WorldHello World'))
    self.assertAnswer(
        other.repeated(3), QByteArray(b'abcdefghabcdefghabcdefgh'))

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QByteArray::toShort(bool *ok, int base) const
    self.assertAnswer(one.toShort(2), (0, False))
    self.assertAnswer(other.toShort(3), (0, False))
    self.assertAnswer(one.toShort(), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QByteArray::toUShort(bool *ok, int base) const
    self.assertAnswer(one.toUShort(2), (0, False))
    self.assertAnswer(other.toUShort(3), (0, False))
    self.assertAnswer(one.toUShort(), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QByteArray::toInt(bool *ok, int base) const
    self.assertAnswer(one.toInt(2), (0, False))
    self.assertAnswer(other.toInt(3), (0, False))
    self.assertAnswer(one.toInt(), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QByteArray::toUInt(bool *ok, int base) const
    self.assertAnswer(one.toUInt(2), (0, False))
    self.assertAnswer(other.toUInt(3), (0, False))
    self.assertAnswer(one.toUInt(), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QByteArray::toLong(bool *ok, int base) const
    self.assertAnswer(one.toLong(2), (0, False))
    self.assertAnswer(other.toLong(3), (0, False))
    self.assertAnswer(one.toLong(), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QByteArray::toULong(bool *ok, int base) const
    self.assertAnswer(one.toULong(2), (0, False))
    self.assertAnswer(other.toULong(3), (0, False))
    self.assertAnswer(one.toULong(), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QByteArray::toLongLong(bool *ok, int base) const
    self.assertAnswer(one.toLongLong(2), (0, False))
    self.assertAnswer(other.toLongLong(3), (0, False))
    self.assertAnswer(one.toLongLong(), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QByteArray::toULongLong(bool *ok, int base) const
    self.assertAnswer(one.toULongLong(2), (0, False))
    self.assertAnswer(other.toULongLong(3), (0, False))
    self.assertAnswer(one.toULongLong(), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QByteArray::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (0.0, False))
    self.assertAnswer(other.toFloat(), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QByteArray::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (0.0, False))
    self.assertAnswer(other.toDouble(), (0.0, False))

  def test_to_base64(self) -> None:
    """What 'toBase64' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::toBase64(Base64Options options) const
    self.assertAnswer(
        one.toBase64(QByteArray.Base64Options.Base64UrlEncoding),
        QByteArray(b'SGVsbG8gV29ybGQ='))
    self.assertAnswer(
        other.toBase64(QByteArray.Base64Options.AbortOnBase64DecodingErrors),
        QByteArray(b'YWJjZGVmZ2g='))
    self.assertAnswer(one.toBase64(), QByteArray(b'SGVsbG8gV29ybGQ='))

  def test_to_hex(self) -> None:
    """What 'toHex' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::toHex(char separator) const
    self.assertAnswer(
        one.toHex('l'), QByteArray(b'48l65l6cl6cl6fl20l57l6fl72l6cl64'))
    self.assertAnswer(
        other.toHex('b'), QByteArray(b'61b62b63b64b65b66b67b68'))
    self.assertAnswer(one.toHex(), QByteArray(b'48656c6c6f20576f726c64'))

  def test_to_percent_encoding(self) -> None:
    """What 'toPercentEncoding' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::toPercentEncoding(const QByteArray &exclude,
    #      const QByteArray &include, char percent) const
    self.assertAnswer(
        one.toPercentEncoding(other, QByteArray(b'x=1; y=2'), 'l'),
        QByteArray(b'Hel6Cl6Col20Worl6Cd'))
    self.assertAnswer(
        other.toPercentEncoding(one, QByteArray(b'Hello World'), 'b'),
        QByteArray(b'ab62cb64b65fgh'))
    self.assertAnswer(one.toPercentEncoding(), QByteArray(b'Hello%20World'))
    self.assertAnswer(
        one.toPercentEncoding(other), QByteArray(b'Hello%20World'))
    self.assertAnswer(
        one.toPercentEncoding(other, QByteArray(b'x=1; y=2')),
        QByteArray(b'Hello%20World'))

  def test_percent_decoded(self) -> None:
    """What 'percentDecoded' answers."""
    one, other = self.one, self.other
    #  QByteArray QByteArray::percentDecoded(char percent) const
    self.assertAnswer(one.percentDecoded('l'), QByteArray(b'He\xff World'))
    self.assertAnswer(other.percentDecoded('b'), QByteArray(b'a\xcdefgh'))
    self.assertAnswer(one.percentDecoded(), QByteArray(b'Hello World'))

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QByteArray::begin() const
    self.assertAnswer(one.begin(), b'Hello World')
    self.assertAnswer(other.begin(), b'abcdefgh')
    empty.begin()

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QByteArray::cbegin() const
    self.assertAnswer(one.cbegin(), b'Hello World')
    self.assertAnswer(other.cbegin(), b'abcdefgh')
    empty.cbegin()

  def test_const_begin(self) -> None:
    """What 'constBegin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QByteArray::constBegin() const
    self.assertAnswer(one.constBegin(), b'Hello World')
    self.assertAnswer(other.constBegin(), b'abcdefgh')
    empty.constBegin()

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QByteArray::end() const
    self.assertAnswer(one.end(), b'')
    self.assertAnswer(other.end(), b'')
    empty.end()

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QByteArray::cend() const
    self.assertAnswer(one.cend(), b'')
    self.assertAnswer(other.cend(), b'')
    empty.cend()

  def test_const_end(self) -> None:
    """What 'constEnd' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QByteArray::constEnd() const
    self.assertAnswer(one.constEnd(), b'')
    self.assertAnswer(other.constEnd(), b'')
    empty.constEnd()

  def test_max_size(self) -> None:
    """What 'max_size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArray::max_size() const
    self.assertAnswer(one.max_size(), 9223372036854775789)
    self.assertAnswer(other.max_size(), 9223372036854775789)
    self.assertAnswer(empty.max_size(), 9223372036854775789)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArray::size() const
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(empty.size(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QByteArray::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 8)
    self.assertAnswer(empty.length(), 0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QByteArray::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_null_terminated(self) -> None:
    """What 'nullTerminated' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QByteArray::nullTerminated() const
    self.assertAnswer(one.nullTerminated(), QByteArray(b'Hello World'))
    self.assertAnswer(other.nullTerminated(), QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.nullTerminated(), QByteArray(b''))

  def test_set_num(self) -> None:
    """What 'setNum' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::setNum(qlonglong a0, int base)
    self.assertAnswer(one.setNum(2, 2), QByteArray(b'10'))
    self.assertAnswer(one, QByteArray(b'10'))
    self.assertAnswer(other.setNum(3, 3), QByteArray(b'10'))
    self.assertAnswer(other, QByteArray(b'10'))
    self.assertAnswer(one.setNum(2), QByteArray(b'2'))
    self.assertAnswer(one, QByteArray(b'2'))
    #  QByteArray &QByteArray::setNum(double a0, char format, int precision)
    self.assertAnswer(one.setNum(1.5, 'l', 2), QByteArray(b'1.50'))
    self.assertAnswer(one, QByteArray(b'1.50'))
    self.assertAnswer(other.setNum(0.25, 'b', 3), QByteArray(b'0.250'))
    self.assertAnswer(other, QByteArray(b'0.250'))
    self.assertAnswer(one.setNum(1.5), QByteArray(b'1.5'))
    self.assertAnswer(one, QByteArray(b'1.5'))
    self.assertAnswer(one.setNum(1.5, 'l'), QByteArray(b'1.500000'))
    self.assertAnswer(one, QByteArray(b'1.500000'))

  def test_set_raw_data(self) -> None:
    """What 'setRawData' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::setRawData(const char *a, qsizetype n)
    self.assertAnswer(one.setRawData('Hello World', 2), QByteArray(b'He'))
    self.assertAnswer(one, QByteArray(b'He'))
    self.assertAnswer(other.setRawData('abcdefgh', 3), QByteArray(b'abc'))
    self.assertAnswer(other, QByteArray(b'abc'))

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  char QByteArray::operator[](qsizetype i) const
    self.assertAnswer(one[2], 'l')
    self.assertAnswer(other[3], 'd')

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::operator+=(char c)
    one += 'l'
    self.assertAnswer(one, QByteArray(b'Hello Worldl'))
    other += 'b'
    self.assertAnswer(other, QByteArray(b'abcdefghb'))
    #  QByteArray &QByteArray::operator+=(const char *s)
    one += 'Hello World'
    self.assertAnswer(one, QByteArray(b'Hello WorldlHello World'))
    other += 'abcdefgh'
    self.assertAnswer(other, QByteArray(b'abcdefghbabcdefgh'))
    #  QByteArray &QByteArray::operator+=(const QByteArray &a)
    one += other
    self.assertAnswer(
        one, QByteArray(b'Hello WorldlHello Worldabcdefghbabcdefgh'))
    other += one
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbabcdefghHello WorldlHello Worldabcdefghbabcdefgh'))
    #  QByteArray &QByteArray::operator+=(QByteArrayView a)
    one += QByteArrayView(b'Hello World')
    self.assertAnswer(
        one,
        QByteArray(b'Hello WorldlHello WorldabcdefghbabcdefghHello World'))
    other += QByteArrayView(b'abcdefgh')
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbabcdefghHello WorldlHello Worldabcdefghbabcdefghabc'
            b'defgh'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QByteArray &lhs, const QByteArray &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QByteArray(b'abcdefgh'), True)
    #  bool operator==(const QByteArray &lhs, const QChar &rhs)
    self.assertAnswer(one == QChar('l'), False)
    self.assertAnswer(other == QChar('b'), False)
    self.assertAnswer(one == QChar('='), False)
    self.assertAnswer(other == QChar('l'), False)
    #  bool operator==(const QByteArray &lhs, const char16_t &rhs)
    self.assertAnswer(one == ord('l'), False)
    self.assertAnswer(other == ord('b'), False)
    self.assertAnswer(one == ord('='), False)
    self.assertAnswer(other == ord('l'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QByteArray &lhs, const QByteArray &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QByteArray(b'abcdefgh'), False)
    #  bool operator!=(const QByteArray &lhs, const QChar &rhs)
    self.assertAnswer(one != QChar('l'), True)
    self.assertAnswer(other != QChar('b'), True)
    self.assertAnswer(one != QChar('='), True)
    self.assertAnswer(other != QChar('l'), True)
    #  bool operator!=(const QByteArray &lhs, const char16_t &rhs)
    self.assertAnswer(one != ord('l'), True)
    self.assertAnswer(other != ord('b'), True)
    self.assertAnswer(one != ord('='), True)
    self.assertAnswer(other != ord('l'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QByteArray &lhs, const QByteArray &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QByteArray(b'abcdefgh'), False)
    #  bool operator<(const QByteArray &lhs, const QChar &rhs)
    self.assertAnswer(one < QChar('l'), True)
    self.assertAnswer(other < QChar('b'), True)
    self.assertAnswer(one < QChar('='), False)
    self.assertAnswer(other < QChar('l'), True)
    #  bool operator<(const QByteArray &lhs, const char16_t &rhs)
    self.assertAnswer(one < ord('l'), True)
    self.assertAnswer(other < ord('b'), True)
    self.assertAnswer(one < ord('='), False)
    self.assertAnswer(other < ord('l'), True)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QByteArray &lhs, const QByteArray &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QByteArray(b'abcdefgh'), False)
    #  bool operator>(const QByteArray &lhs, const QChar &rhs)
    self.assertAnswer(one > QChar('l'), False)
    self.assertAnswer(other > QChar('b'), False)
    self.assertAnswer(one > QChar('='), True)
    self.assertAnswer(other > QChar('l'), False)
    #  bool operator>(const QByteArray &lhs, const char16_t &rhs)
    self.assertAnswer(one > ord('l'), False)
    self.assertAnswer(other > ord('b'), False)
    self.assertAnswer(one > ord('='), True)
    self.assertAnswer(other > ord('l'), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QByteArray &lhs, const QByteArray &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QByteArray(b'abcdefgh'), True)
    #  bool operator<=(const QByteArray &lhs, const QChar &rhs)
    self.assertAnswer(one <= QChar('l'), True)
    self.assertAnswer(other <= QChar('b'), True)
    self.assertAnswer(one <= QChar('='), False)
    self.assertAnswer(other <= QChar('l'), True)
    #  bool operator<=(const QByteArray &lhs, const char16_t &rhs)
    self.assertAnswer(one <= ord('l'), True)
    self.assertAnswer(other <= ord('b'), True)
    self.assertAnswer(one <= ord('='), False)
    self.assertAnswer(other <= ord('l'), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QByteArray &lhs, const QByteArray &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QByteArray(b'abcdefgh'), True)
    #  bool operator>=(const QByteArray &lhs, const QChar &rhs)
    self.assertAnswer(one >= QChar('l'), False)
    self.assertAnswer(other >= QChar('b'), False)
    self.assertAnswer(one >= QChar('='), True)
    self.assertAnswer(other >= QChar('l'), False)
    #  bool operator>=(const QByteArray &lhs, const char16_t &rhs)
    self.assertAnswer(one >= ord('l'), False)
    self.assertAnswer(other >= ord('b'), False)
    self.assertAnswer(one >= ord('='), True)
    self.assertAnswer(other >= ord('l'), False)

  def test_made(self) -> None:
    """What a new QByteArray answers."""
    #  QByteArray::QByteArray()
    self.assertAnswer(QByteArray(), QByteArray(b''))
    #  QByteArray::QByteArray(qsizetype size, char c)
    self.assertAnswer(QByteArray(2, 'l'), QByteArray(b'll'))
    self.assertAnswer(QByteArray(3, 'b'), QByteArray(b'bbb'))
    #  QByteArray::QByteArray(QByteArrayView v)
    self.assertAnswer(
        QByteArray(QByteArrayView(b'Hello World')),
        QByteArray(b'Hello World'))
    self.assertAnswer(
        QByteArray(QByteArrayView(b'abcdefgh')), QByteArray(b'abcdefgh'))
    #  QByteArray::QByteArray(const QByteArray &a0)
    self.assertAnswer(
        QByteArray(QByteArray(b'abcdefgh')), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        QByteArray(QByteArray(b'x=1; y=2')), QByteArray(b'x=1; y=2'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QByteArray::swap(QByteArray &other)
    given = QByteArray(b'Hello World')
    one.swap(given)
    self.assertAnswer(one, QByteArray(b'Hello World'))
    self.assertAnswer(given, QByteArray(b'Hello World'))
    given = QByteArray(b'abcdefgh')
    other.swap(given)
    self.assertAnswer(other, QByteArray(b'abcdefgh'))
    self.assertAnswer(given, QByteArray(b'abcdefgh'))

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QByteArray::resize(qsizetype size)
    one.resize(2)
    self.assertAnswer(one, QByteArray(b'He'))
    other.resize(3)
    self.assertAnswer(other, QByteArray(b'abc'))
    #  void QByteArray::resize(qsizetype size, char c)
    one.resize(2, 'l')
    self.assertAnswer(one, QByteArray(b'He'))
    other.resize(3, 'b')
    self.assertAnswer(other, QByteArray(b'abc'))

  def test_resize_for_overwrite(self) -> None:
    """What 'resizeForOverwrite' answers."""
    one, other = self.one, self.other
    #  void QByteArray::resizeForOverwrite(qsizetype size)
    one.resizeForOverwrite(2)
    self.assertAnswer(one, QByteArray(b'He'))
    other.resizeForOverwrite(3)
    self.assertAnswer(other, QByteArray(b'abc'))

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::fill(char c, qsizetype size)
    self.assertAnswer(one.fill('l', 2), QByteArray(b'll'))
    self.assertAnswer(one, QByteArray(b'll'))
    self.assertAnswer(other.fill('b', 3), QByteArray(b'bbb'))
    self.assertAnswer(other, QByteArray(b'bbb'))
    self.assertAnswer(one.fill('l'), QByteArray(b'll'))
    self.assertAnswer(one, QByteArray(b'll'))

  def test_reserve(self) -> None:
    """What 'reserve' answers."""
    one, other = self.one, self.other
    #  void QByteArray::reserve(qsizetype size)
    one.reserve(2)
    self.assertAnswer(one, QByteArray(b'Hello World'))
    other.reserve(3)
    self.assertAnswer(other, QByteArray(b'abcdefgh'))

  def test_squeeze(self) -> None:
    """What 'squeeze' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QByteArray::squeeze()
    one.squeeze()
    self.assertAnswer(one, QByteArray(b'Hello World'))
    other.squeeze()
    self.assertAnswer(other, QByteArray(b'abcdefgh'))
    empty.squeeze()
    self.assertAnswer(empty, QByteArray(b''))

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QByteArray::detach()
    one.detach()
    self.assertAnswer(one, QByteArray(b'Hello World'))
    other.detach()
    self.assertAnswer(other, QByteArray(b'abcdefgh'))
    empty.detach()
    self.assertAnswer(empty, QByteArray(b''))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QByteArray::clear()
    one.clear()
    self.assertAnswer(one, QByteArray(b''))
    other.clear()
    self.assertAnswer(other, QByteArray(b''))
    empty.clear()
    self.assertAnswer(empty, QByteArray(b''))

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QByteArray::truncate(qsizetype pos)
    one.truncate(2)
    self.assertAnswer(one, QByteArray(b'He'))
    other.truncate(3)
    self.assertAnswer(other, QByteArray(b'abc'))

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QByteArray::chop(qsizetype n)
    one.chop(2)
    self.assertAnswer(one, QByteArray(b'Hello Wor'))
    other.chop(3)
    self.assertAnswer(other, QByteArray(b'abcde'))

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), QByteArray(b'llo World'))
    self.assertAnswer(one, QByteArray(b'llo World'))
    self.assertAnswer(other.slice(3), QByteArray(b'defgh'))
    self.assertAnswer(other, QByteArray(b'defgh'))
    #  QByteArray &QByteArray::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), QByteArray(b'o W'))
    self.assertAnswer(one, QByteArray(b'o W'))

  def test_prepend(self) -> None:
    """What 'prepend' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::prepend(char c)
    self.assertAnswer(one.prepend('l'), QByteArray(b'lHello World'))
    self.assertAnswer(one, QByteArray(b'lHello World'))
    self.assertAnswer(other.prepend('b'), QByteArray(b'babcdefgh'))
    self.assertAnswer(other, QByteArray(b'babcdefgh'))
    #  QByteArray &QByteArray::prepend(qsizetype count, char c)
    self.assertAnswer(one.prepend(2, 'l'), QByteArray(b'lllHello World'))
    self.assertAnswer(one, QByteArray(b'lllHello World'))
    self.assertAnswer(other.prepend(3, 'b'), QByteArray(b'bbbbabcdefgh'))
    self.assertAnswer(other, QByteArray(b'bbbbabcdefgh'))
    #  QByteArray &QByteArray::prepend(const char *s)
    self.assertAnswer(
        one.prepend('Hello World'), QByteArray(b'Hello WorldlllHello World'))
    self.assertAnswer(one, QByteArray(b'Hello WorldlllHello World'))
    self.assertAnswer(
        other.prepend('abcdefgh'), QByteArray(b'abcdefghbbbbabcdefgh'))
    self.assertAnswer(other, QByteArray(b'abcdefghbbbbabcdefgh'))
    #  QByteArray &QByteArray::prepend(const QByteArray &a)
    self.assertAnswer(
        one.prepend(other),
        QByteArray(b'abcdefghbbbbabcdefghHello WorldlllHello World'))
    self.assertAnswer(
        one, QByteArray(b'abcdefghbbbbabcdefghHello WorldlllHello World'))
    self.assertAnswer(
        other.prepend(one),
        QByteArray(
            b'abcdefghbbbbabcdefghHello WorldlllHello Worldabcdefghbbbbabc'
            b'defgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbbbbabcdefghHello WorldlllHello Worldabcdefghbbbbabc'
            b'defgh'))
    #  QByteArray &QByteArray::prepend(QByteArrayView a)
    self.assertAnswer(
        one.prepend(QByteArrayView(b'Hello World')),
        QByteArray(
            b'Hello WorldabcdefghbbbbabcdefghHello WorldlllHello World'))
    self.assertAnswer(
        one,
        QByteArray(
            b'Hello WorldabcdefghbbbbabcdefghHello WorldlllHello World'))
    self.assertAnswer(
        other.prepend(QByteArrayView(b'abcdefgh')),
        QByteArray(
            b'abcdefghabcdefghbbbbabcdefghHello WorldlllHello Worldabcdefg'
            b'hbbbbabcdefgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghabcdefghbbbbabcdefghHello WorldlllHello Worldabcdefg'
            b'hbbbbabcdefgh'))

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::append(char c)
    self.assertAnswer(one.append('l'), QByteArray(b'Hello Worldl'))
    self.assertAnswer(one, QByteArray(b'Hello Worldl'))
    self.assertAnswer(other.append('b'), QByteArray(b'abcdefghb'))
    self.assertAnswer(other, QByteArray(b'abcdefghb'))
    #  QByteArray &QByteArray::append(qsizetype count, char c)
    self.assertAnswer(one.append(2, 'l'), QByteArray(b'Hello Worldlll'))
    self.assertAnswer(one, QByteArray(b'Hello Worldlll'))
    self.assertAnswer(other.append(3, 'b'), QByteArray(b'abcdefghbbbb'))
    self.assertAnswer(other, QByteArray(b'abcdefghbbbb'))
    #  QByteArray &QByteArray::append(const char *s)
    self.assertAnswer(
        one.append('Hello World'), QByteArray(b'Hello WorldlllHello World'))
    self.assertAnswer(one, QByteArray(b'Hello WorldlllHello World'))
    self.assertAnswer(
        other.append('abcdefgh'), QByteArray(b'abcdefghbbbbabcdefgh'))
    self.assertAnswer(other, QByteArray(b'abcdefghbbbbabcdefgh'))
    #  QByteArray &QByteArray::append(const QByteArray &a)
    self.assertAnswer(
        one.append(other),
        QByteArray(b'Hello WorldlllHello Worldabcdefghbbbbabcdefgh'))
    self.assertAnswer(
        one, QByteArray(b'Hello WorldlllHello Worldabcdefghbbbbabcdefgh'))
    self.assertAnswer(
        other.append(one),
        QByteArray(
            b'abcdefghbbbbabcdefghHello WorldlllHello Worldabcdefghbbbbabc'
            b'defgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbbbbabcdefghHello WorldlllHello Worldabcdefghbbbbabc'
            b'defgh'))
    #  QByteArray &QByteArray::append(QByteArrayView a)
    self.assertAnswer(
        one.append(QByteArrayView(b'Hello World')),
        QByteArray(
            b'Hello WorldlllHello WorldabcdefghbbbbabcdefghHello World'))
    self.assertAnswer(
        one,
        QByteArray(
            b'Hello WorldlllHello WorldabcdefghbbbbabcdefghHello World'))
    self.assertAnswer(
        other.append(QByteArrayView(b'abcdefgh')),
        QByteArray(
            b'abcdefghbbbbabcdefghHello WorldlllHello Worldabcdefghbbbbabc'
            b'defghabcdefgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbbbbabcdefghHello WorldlllHello Worldabcdefghbbbbabc'
            b'defghabcdefgh'))

  def test_assign(self) -> None:
    """What 'assign' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::assign(QByteArrayView v)
    self.assertAnswer(
        one.assign(QByteArrayView(b'Hello World')),
        QByteArray(b'Hello World'))
    self.assertAnswer(one, QByteArray(b'Hello World'))
    self.assertAnswer(
        other.assign(QByteArrayView(b'abcdefgh')), QByteArray(b'abcdefgh'))
    self.assertAnswer(other, QByteArray(b'abcdefgh'))
    #  QByteArray &QByteArray::assign(qsizetype n, char c)
    self.assertAnswer(one.assign(2, 'l'), QByteArray(b'll'))
    self.assertAnswer(one, QByteArray(b'll'))
    self.assertAnswer(other.assign(3, 'b'), QByteArray(b'bbb'))
    self.assertAnswer(other, QByteArray(b'bbb'))

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::insert(qsizetype i, QByteArrayView data)
    self.assertAnswer(
        one.insert(2, QByteArrayView(b'Hello World')),
        QByteArray(b'HeHello Worldllo World'))
    self.assertAnswer(one, QByteArray(b'HeHello Worldllo World'))
    self.assertAnswer(
        other.insert(3, QByteArrayView(b'abcdefgh')),
        QByteArray(b'abcabcdefghdefgh'))
    self.assertAnswer(other, QByteArray(b'abcabcdefghdefgh'))
    #  QByteArray &QByteArray::insert(qsizetype i, const char *s)
    self.assertAnswer(
        one.insert(2, 'Hello World'),
        QByteArray(b'HeHello WorldHello Worldllo World'))
    self.assertAnswer(one, QByteArray(b'HeHello WorldHello Worldllo World'))
    self.assertAnswer(
        other.insert(3, 'abcdefgh'), QByteArray(b'abcabcdefghabcdefghdefgh'))
    self.assertAnswer(other, QByteArray(b'abcabcdefghabcdefghdefgh'))
    #  QByteArray &QByteArray::insert(qsizetype i, char c)
    self.assertAnswer(
        one.insert(2, 'l'),
        QByteArray(b'HelHello WorldHello Worldllo World'))
    self.assertAnswer(one, QByteArray(b'HelHello WorldHello Worldllo World'))
    self.assertAnswer(
        other.insert(3, 'b'), QByteArray(b'abcbabcdefghabcdefghdefgh'))
    self.assertAnswer(other, QByteArray(b'abcbabcdefghabcdefghdefgh'))
    #  QByteArray &QByteArray::insert(qsizetype i, const QByteArray &data)
    self.assertAnswer(
        one.insert(2, other),
        QByteArray(
            b'HeabcbabcdefghabcdefghdefghlHello WorldHello Worldllo World'))
    self.assertAnswer(
        one,
        QByteArray(
            b'HeabcbabcdefghabcdefghdefghlHello WorldHello Worldllo World'))
    self.assertAnswer(
        other.insert(3, one),
        QByteArray(
            b'abcHeabcbabcdefghabcdefghdefghlHello WorldHello Worldllo Wor'
            b'ldbabcdefghabcdefghdefgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcHeabcbabcdefghabcdefghdefghlHello WorldHello Worldllo Wor'
            b'ldbabcdefghabcdefghdefgh'))
    #  QByteArray &QByteArray::insert(qsizetype i, qsizetype count, char c)
    self.assertAnswer(
        one.insert(2, 3, 'l'),
        QByteArray(
            b'HelllabcbabcdefghabcdefghdefghlHello WorldHello Worldllo Wor'
            b'ld'))
    self.assertAnswer(
        one,
        QByteArray(
            b'HelllabcbabcdefghabcdefghdefghlHello WorldHello Worldllo Wor'
            b'ld'))
    self.assertAnswer(
        other.insert(3, 5, 'b'),
        QByteArray(
            b'abcbbbbbHeabcbabcdefghabcdefghdefghlHello WorldHello Worldll'
            b'o Worldbabcdefghabcdefghdefgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcbbbbbHeabcbabcdefghabcdefghdefghlHello WorldHello Worldll'
            b'o Worldbabcdefghabcdefghdefgh'))

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::remove(qsizetype index, qsizetype len)
    self.assertAnswer(one.remove(2, 3), QByteArray(b'He World'))
    self.assertAnswer(one, QByteArray(b'He World'))
    self.assertAnswer(other.remove(3, 5), QByteArray(b'abc'))
    self.assertAnswer(other, QByteArray(b'abc'))

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::removeAt(qsizetype pos)
    self.assertAnswer(one.removeAt(2), QByteArray(b'Helo World'))
    self.assertAnswer(one, QByteArray(b'Helo World'))
    self.assertAnswer(other.removeAt(3), QByteArray(b'abcefgh'))
    self.assertAnswer(other, QByteArray(b'abcefgh'))

  def test_remove_first(self) -> None:
    """What 'removeFirst' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray &QByteArray::removeFirst()
    self.assertAnswer(one.removeFirst(), QByteArray(b'ello World'))
    self.assertAnswer(one, QByteArray(b'ello World'))
    self.assertAnswer(other.removeFirst(), QByteArray(b'bcdefgh'))
    self.assertAnswer(other, QByteArray(b'bcdefgh'))
    self.assertAnswer(empty.removeFirst(), QByteArray(b''))
    self.assertAnswer(empty, QByteArray(b''))

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray &QByteArray::removeLast()
    self.assertAnswer(one.removeLast(), QByteArray(b'Hello Worl'))
    self.assertAnswer(one, QByteArray(b'Hello Worl'))
    self.assertAnswer(other.removeLast(), QByteArray(b'abcdefg'))
    self.assertAnswer(other, QByteArray(b'abcdefg'))
    self.assertAnswer(empty.removeLast(), QByteArray(b''))
    self.assertAnswer(empty, QByteArray(b''))

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  QByteArray &QByteArray::replace(qsizetype index, qsizetype len, const
    #      char *s, qsizetype alen)
    self.assertAnswer(
        one.replace(2, 3, 'Hello World', 5), QByteArray(b'HeHello World'))
    self.assertAnswer(one, QByteArray(b'HeHello World'))
    self.assertAnswer(
        other.replace(3, 5, 'abcdefgh', 7), QByteArray(b'abcabcdefg'))
    self.assertAnswer(other, QByteArray(b'abcabcdefg'))
    #  QByteArray &QByteArray::replace(qsizetype index, qsizetype len,
    #      QByteArrayView s)
    self.assertAnswer(
        one.replace(2, 3, QByteArrayView(b'Hello World')),
        QByteArray(b'HeHello Worldlo World'))
    self.assertAnswer(one, QByteArray(b'HeHello Worldlo World'))
    self.assertAnswer(
        other.replace(3, 5, QByteArrayView(b'abcdefgh')),
        QByteArray(b'abcabcdefghfg'))
    self.assertAnswer(other, QByteArray(b'abcabcdefghfg'))
    #  QByteArray &QByteArray::replace(char before, QByteArrayView after)
    self.assertAnswer(
        one.replace('l', QByteArrayView(b'Hello World')),
        QByteArray(
            b'HeHeHello WorldHello Worldo WorHello WorlddHello Worldo WorH'
            b'ello Worldd'))
    self.assertAnswer(
        one,
        QByteArray(
            b'HeHeHello WorldHello Worldo WorHello WorlddHello Worldo WorH'
            b'ello Worldd'))
    self.assertAnswer(
        other.replace('b', QByteArrayView(b'abcdefgh')),
        QByteArray(b'aabcdefghcaabcdefghcdefghfg'))
    self.assertAnswer(other, QByteArray(b'aabcdefghcaabcdefghcdefghfg'))
    #  QByteArray &QByteArray::replace(const char *before, qsizetype bsize,
    #      const char *after, qsizetype asize)
    self.assertAnswer(
        one.replace('Hello World', 2, 'abcdefgh', 3),
        QByteArray(
            b'abcabcabcllo Worldabcllo Worldo Worabcllo Worlddabcllo World'
            b'o Worabcllo Worldd'))
    self.assertAnswer(
        one,
        QByteArray(
            b'abcabcabcllo Worldabcllo Worldo Worabcllo Worlddabcllo World'
            b'o Worabcllo Worldd'))
    self.assertAnswer(
        other.replace('abcdefgh', 3, 'x=1; y=2', 5),
        QByteArray(b'ax=1; defghcax=1; defghcdefghfg'))
    self.assertAnswer(other, QByteArray(b'ax=1; defghcax=1; defghcdefghfg'))
    #  QByteArray &QByteArray::replace(QByteArrayView before, QByteArrayView
    #      after)
    self.assertAnswer(
        one.replace(
            QByteArrayView(b'Hello World'), QByteArrayView(b'abcdefgh')),
        QByteArray(
            b'abcabcabcllo Worldabcllo Worldo Worabcllo Worlddabcllo World'
            b'o Worabcllo Worldd'))
    self.assertAnswer(
        one,
        QByteArray(
            b'abcabcabcllo Worldabcllo Worldo Worabcllo Worlddabcllo World'
            b'o Worabcllo Worldd'))
    self.assertAnswer(
        other.replace(
            QByteArrayView(b'abcdefgh'), QByteArrayView(b'x=1; y=2')),
        QByteArray(b'ax=1; defghcax=1; defghcdefghfg'))
    self.assertAnswer(other, QByteArray(b'ax=1; defghcax=1; defghcdefghfg'))
    #  QByteArray &QByteArray::replace(char before, char after)
    self.assertAnswer(
        one.replace('l', 'b'),
        QByteArray(
            b'abcabcabcbbo Worbdabcbbo Worbdo Worabcbbo Worbddabcbbo Worbd'
            b'o Worabcbbo Worbdd'))
    self.assertAnswer(
        one,
        QByteArray(
            b'abcabcabcbbo Worbdabcbbo Worbdo Worabcbbo Worbddabcbbo Worbd'
            b'o Worabcbbo Worbdd'))
    self.assertAnswer(
        other.replace('b', '='),
        QByteArray(b'ax=1; defghcax=1; defghcdefghfg'))
    self.assertAnswer(other, QByteArray(b'ax=1; defghcax=1; defghcdefghfg'))

  def test_push_back(self) -> None:
    """What 'push_back' answers."""
    one, other = self.one, self.other
    #  void QByteArray::push_back(char c)
    one.push_back('l')
    self.assertAnswer(one, QByteArray(b'Hello Worldl'))
    other.push_back('b')
    self.assertAnswer(other, QByteArray(b'abcdefghb'))
    #  void QByteArray::push_back(const char *s)
    one.push_back('Hello World')
    self.assertAnswer(one, QByteArray(b'Hello WorldlHello World'))
    other.push_back('abcdefgh')
    self.assertAnswer(other, QByteArray(b'abcdefghbabcdefgh'))
    #  void QByteArray::push_back(const QByteArray &a)
    one.push_back(other)
    self.assertAnswer(
        one, QByteArray(b'Hello WorldlHello Worldabcdefghbabcdefgh'))
    other.push_back(one)
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbabcdefghHello WorldlHello Worldabcdefghbabcdefgh'))
    #  void QByteArray::push_back(QByteArrayView a)
    one.push_back(QByteArrayView(b'Hello World'))
    self.assertAnswer(
        one,
        QByteArray(b'Hello WorldlHello WorldabcdefghbabcdefghHello World'))
    other.push_back(QByteArrayView(b'abcdefgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbabcdefghHello WorldlHello Worldabcdefghbabcdefghabc'
            b'defgh'))

  def test_push_front(self) -> None:
    """What 'push_front' answers."""
    one, other = self.one, self.other
    #  void QByteArray::push_front(char c)
    one.push_front('l')
    self.assertAnswer(one, QByteArray(b'lHello World'))
    other.push_front('b')
    self.assertAnswer(other, QByteArray(b'babcdefgh'))
    #  void QByteArray::push_front(const char *c)
    one.push_front('Hello World')
    self.assertAnswer(one, QByteArray(b'Hello WorldlHello World'))
    other.push_front('abcdefgh')
    self.assertAnswer(other, QByteArray(b'abcdefghbabcdefgh'))
    #  void QByteArray::push_front(const QByteArray &a)
    one.push_front(other)
    self.assertAnswer(
        one, QByteArray(b'abcdefghbabcdefghHello WorldlHello World'))
    other.push_front(one)
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghbabcdefghHello WorldlHello Worldabcdefghbabcdefgh'))
    #  void QByteArray::push_front(QByteArrayView a)
    one.push_front(QByteArrayView(b'Hello World'))
    self.assertAnswer(
        one,
        QByteArray(b'Hello WorldabcdefghbabcdefghHello WorldlHello World'))
    other.push_front(QByteArrayView(b'abcdefgh'))
    self.assertAnswer(
        other,
        QByteArray(
            b'abcdefghabcdefghbabcdefghHello WorldlHello Worldabcdefghbabc'
            b'defgh'))

  def test_shrink_to_fit(self) -> None:
    """What 'shrink_to_fit' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QByteArray::shrink_to_fit()
    one.shrink_to_fit()
    self.assertAnswer(one, QByteArray(b'Hello World'))
    other.shrink_to_fit()
    self.assertAnswer(other, QByteArray(b'abcdefgh'))
    empty.shrink_to_fit()
    self.assertAnswer(empty, QByteArray(b''))

  def test_null_terminate(self) -> None:
    """What 'nullTerminate' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray &QByteArray::nullTerminate()
    self.assertAnswer(one.nullTerminate(), QByteArray(b'Hello World'))
    self.assertAnswer(one, QByteArray(b'Hello World'))
    self.assertAnswer(other.nullTerminate(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other, QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.nullTerminate(), QByteArray(b''))
    self.assertAnswer(empty, QByteArray(b''))
