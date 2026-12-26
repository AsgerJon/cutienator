"""
TestQBitArray asks each function of QBitArray what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBitArray, QBitRef, QByteArray, QSysInfo

from tests.charon_test import CharonTest


class TestQBitArray(CharonTest):
  """The functions of QBitArray."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBitArray.fromBits(b'\x35\x02', 10)
    self.other = QBitArray.fromBits(b'\xc6\x01', 9)
    self.empty = QBitArray()

  def test_from_bits(self) -> None:
    """What 'fromBits' answers."""
    #  QBitArray QBitArray::fromBits(const char *data, qsizetype len)
    self.assertAnswer(
        QBitArray.fromBits('Hello World', 2), QBitArray.fromBits(b'\x00', 2))
    self.assertAnswer(
        QBitArray.fromBits('abcdefgh', 3), QBitArray.fromBits(b'\x01', 3))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QBitArray::size() const
    self.assertAnswer(one.size(), 10)
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(empty.size(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QBitArray::count() const
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(empty.count(), 0)
    #  qsizetype QBitArray::count(bool on) const
    self.assertAnswer(one.count(True), 5)
    self.assertAnswer(other.count(False), 4)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QBitArray::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QBitArray::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QBitArray::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), False)

  def test_test_bit(self) -> None:
    """What 'testBit' answers."""
    one, other = self.one, self.other
    #  bool QBitArray::testBit(qsizetype i) const
    self.assertAnswer(one.testBit(2), True)
    self.assertAnswer(other.testBit(3), False)
    self.assertAnswer(one.testBit(5), True)
    self.assertAnswer(other.testBit(7), True)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  bool QBitArray::at(qsizetype i) const
    self.assertAnswer(one.at(2), True)
    self.assertAnswer(other.at(3), False)
    self.assertAnswer(one.at(5), True)
    self.assertAnswer(other.at(7), True)

  def test_bits(self) -> None:
    """What 'bits' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QBitArray::bits() const
    self.assertAnswer(one.bits(), b'5\x02')
    self.assertAnswer(other.bits(), b'\xc6\x01')
    empty.bits()

  def test_to_uint32(self) -> None:
    """What 'toUInt32' answers."""
    one, other = self.one, self.other
    #  quint32 QBitArray::toUInt32(QSysInfo::Endian endianness, bool *ok)
    #      const
    self.assertAnswer(
        one.toUInt32(QSysInfo.Endian.LittleEndian), (565, True))
    self.assertAnswer(other.toUInt32(QSysInfo.Endian.ByteOrder), (454, True))

  def test_set_bit(self) -> None:
    """What 'setBit' answers."""
    one, other = self.one, self.other
    #  void QBitArray::setBit(qsizetype i)
    one.setBit(2)
    self.assertAnswer(one, QBitArray.fromBits(b'5\x02', 10))
    other.setBit(3)
    self.assertAnswer(other, QBitArray.fromBits(b'\xce\x01', 9))
    #  void QBitArray::setBit(qsizetype i, bool val)
    one.setBit(2, True)
    self.assertAnswer(one, QBitArray.fromBits(b'5\x02', 10))
    other.setBit(3, False)
    self.assertAnswer(other, QBitArray.fromBits(b'\xc6\x01', 9))

  def test_and(self) -> None:
    """What 'operator&' answers."""
    one, other = self.one, self.other
    #  QBitArray operator&(const QBitArray &a1, const QBitArray &a2)
    self.assertAnswer(one & other, QBitArray.fromBits(b'\x04\x00', 10))
    self.assertAnswer(other & one, QBitArray.fromBits(b'\x04\x00', 10))

  def test_or(self) -> None:
    """What 'operator|' answers."""
    one, other = self.one, self.other
    #  QBitArray operator|(const QBitArray &a1, const QBitArray &a2)
    self.assertAnswer(one | other, QBitArray.fromBits(b'\xf7\x03', 10))
    self.assertAnswer(other | one, QBitArray.fromBits(b'\xf7\x03', 10))

  def test_xor(self) -> None:
    """What 'operator^' answers."""
    one, other = self.one, self.other
    #  QBitArray operator^(const QBitArray &a1, const QBitArray &a2)
    self.assertAnswer(one ^ other, QBitArray.fromBits(b'\xf3\x03', 10))
    self.assertAnswer(other ^ one, QBitArray.fromBits(b'\xf3\x03', 10))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QBitArray &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(b'\x00\x00\x00\x00\x00\x00\x00\n5\x02'))
    self.assertAnswer(
        self.written(other),
        QByteArray(b'\x00\x00\x00\x00\x00\x00\x00\t\xc6\x01'))

  def test_invert(self) -> None:
    """What 'operator~' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QBitArray operator~(QBitArray a)
    self.assertAnswer(~one, QBitArray.fromBits(b'\xca\x01', 10))
    self.assertAnswer(~other, QBitArray.fromBits(b'9\x00', 9))
    self.assertAnswer(~empty, QBitArray())

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  QBitRef QBitArray::operator[](qsizetype i)
    given = one[2]
    self.assertIs(type(given), QBitRef)
    self.assertAnswer(one, QBitArray.fromBits(b'5\x02', 10))
    given = other[3]
    self.assertIs(type(given), QBitRef)
    self.assertAnswer(other, QBitArray.fromBits(b'\xc6\x01', 9))

  def test_iand(self) -> None:
    """What 'operator&=' answers."""
    one, other = self.one, self.other
    #  QBitArray &QBitArray::operator&=(const QBitArray &a0)
    one &= other
    self.assertAnswer(one, QBitArray.fromBits(b'\x04\x00', 10))
    other &= one
    self.assertAnswer(other, QBitArray.fromBits(b'\x04\x00', 10))

  def test_ior(self) -> None:
    """What 'operator|=' answers."""
    one, other = self.one, self.other
    #  QBitArray &QBitArray::operator|=(const QBitArray &a0)
    one |= other
    self.assertAnswer(one, QBitArray.fromBits(b'\xf7\x03', 10))
    other |= one
    self.assertAnswer(other, QBitArray.fromBits(b'\xf7\x03', 10))

  def test_ixor(self) -> None:
    """What 'operator^=' answers."""
    one, other = self.one, self.other
    #  QBitArray &QBitArray::operator^=(const QBitArray &a0)
    one ^= other
    self.assertAnswer(one, QBitArray.fromBits(b'\xf3\x03', 10))
    other ^= one
    self.assertAnswer(other, QBitArray.fromBits(b'5\x02', 10))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QBitArray &lhs, const QBitArray &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QBitArray.fromBits(b'\x35\x02', 10), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QBitArray &lhs, const QBitArray &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QBitArray.fromBits(b'\x35\x02', 10), True)

  def test_made(self) -> None:
    """What a new QBitArray answers."""
    #  QBitArray::QBitArray()
    self.assertAnswer(QBitArray(), QBitArray())
    #  QBitArray::QBitArray(qsizetype size, bool val)
    self.assertAnswer(QBitArray(2, True), QBitArray.fromBits(b'\x03', 2))
    self.assertAnswer(QBitArray(3, False), QBitArray.fromBits(b'\x00', 3))
    self.assertAnswer(QBitArray(2), QBitArray.fromBits(b'\x00', 2))
    #  QBitArray::QBitArray(const QBitArray &other)
    self.assertAnswer(
        QBitArray(QBitArray.fromBits(b'\xc6\x01', 9)),
        QBitArray.fromBits(b'\xc6\x01', 9))
    self.assertAnswer(
        QBitArray(QBitArray.fromBits(b'\x35\x02', 10)),
        QBitArray.fromBits(b'5\x02', 10))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QBitArray::swap(QBitArray &other)
    given = QBitArray.fromBits(b'\x35\x02', 10)
    one.swap(given)
    self.assertAnswer(one, QBitArray.fromBits(b'5\x02', 10))
    self.assertAnswer(given, QBitArray.fromBits(b'5\x02', 10))
    given = QBitArray.fromBits(b'\xc6\x01', 9)
    other.swap(given)
    self.assertAnswer(other, QBitArray.fromBits(b'\xc6\x01', 9))
    self.assertAnswer(given, QBitArray.fromBits(b'\xc6\x01', 9))

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QBitArray::resize(qsizetype size)
    one.resize(2)
    self.assertAnswer(one, QBitArray.fromBits(b'\x01', 2))
    other.resize(3)
    self.assertAnswer(other, QBitArray.fromBits(b'\x06', 3))

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QBitArray::detach()
    one.detach()
    self.assertAnswer(one, QBitArray.fromBits(b'5\x02', 10))
    other.detach()
    self.assertAnswer(other, QBitArray.fromBits(b'\xc6\x01', 9))
    empty.detach()
    self.assertAnswer(empty, QBitArray())

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QBitArray::clear()
    one.clear()
    self.assertAnswer(one, QBitArray())
    other.clear()
    self.assertAnswer(other, QBitArray())
    empty.clear()
    self.assertAnswer(empty, QBitArray())

  def test_clear_bit(self) -> None:
    """What 'clearBit' answers."""
    one, other = self.one, self.other
    #  void QBitArray::clearBit(qsizetype i)
    one.clearBit(2)
    self.assertAnswer(one, QBitArray.fromBits(b'1\x02', 10))
    other.clearBit(3)
    self.assertAnswer(other, QBitArray.fromBits(b'\xc6\x01', 9))

  def test_toggle_bit(self) -> None:
    """What 'toggleBit' answers."""
    one, other = self.one, self.other
    #  bool QBitArray::toggleBit(qsizetype i)
    self.assertAnswer(one.toggleBit(2), True)
    self.assertAnswer(one, QBitArray.fromBits(b'1\x02', 10))
    self.assertAnswer(other.toggleBit(3), False)
    self.assertAnswer(other, QBitArray.fromBits(b'\xce\x01', 9))
    self.assertAnswer(one.toggleBit(5), True)
    self.assertAnswer(one, QBitArray.fromBits(b'\x11\x02', 10))
    self.assertAnswer(other.toggleBit(7), True)
    self.assertAnswer(other, QBitArray.fromBits(b'N\x01', 9))

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  bool QBitArray::fill(bool aval, qsizetype asize)
    self.assertAnswer(one.fill(True, 2), True)
    self.assertAnswer(one, QBitArray.fromBits(b'\x03', 2))
    self.assertAnswer(other.fill(False, 3), True)
    self.assertAnswer(other, QBitArray.fromBits(b'\x00', 3))
    self.assertAnswer(one.fill(True, 5), True)
    self.assertAnswer(one, QBitArray.fromBits(b'\x1f', 5))
    self.assertAnswer(other.fill(False, 7), True)
    self.assertAnswer(other, QBitArray.fromBits(b'\x00', 7))
    self.assertAnswer(one.fill(True), True)
    self.assertAnswer(one, QBitArray.fromBits(b'\x1f', 5))
    #  void QBitArray::fill(bool val, qsizetype first, qsizetype last)
    one.fill(True, 2, 3)
    self.assertAnswer(one, QBitArray.fromBits(b'\x1f', 5))
    other.fill(False, 3, 5)
    self.assertAnswer(other, QBitArray.fromBits(b'\x00', 7))

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QBitArray::truncate(qsizetype pos)
    one.truncate(2)
    self.assertAnswer(one, QBitArray.fromBits(b'\x01', 2))
    other.truncate(3)
    self.assertAnswer(other, QBitArray.fromBits(b'\x06', 3))
