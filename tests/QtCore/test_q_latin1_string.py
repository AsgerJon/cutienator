"""
TestQLatin1String asks each function of QLatin1String what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QChar, QLatin1Char
from cutienator.QtCore import QLatin1String, Qt

from tests.charon_test import CharonTest


class TestQLatin1String(CharonTest):
  """The functions of QLatin1String."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLatin1String('Hello World')
    self.other = QLatin1String('abcdefgh')
    self.empty = QLatin1String()

  def test_max_size(self) -> None:
    """What 'maxSize' answers."""
    #  qsizetype QLatin1String::maxSize()
    self.assertAnswer(QLatin1String.maxSize(), 9223372036854775806)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QLatin1String::toString() const
    self.assertAnswer(one.toString(), 'Hello World')
    self.assertAnswer(other.toString(), 'abcdefgh')
    self.assertAnswer(empty.toString(), '')

  def test_to_utf8(self) -> None:
    """What 'toUtf8' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QLatin1String::toUtf8() const
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcdefgh'))
    self.assertAnswer(empty.toUtf8(), QByteArray(b''))

  def test_latin1(self) -> None:
    """What 'latin1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QLatin1String::latin1() const
    self.assertAnswer(one.latin1(), 'Hello World')
    self.assertAnswer(other.latin1(), 'abcdefgh')
    empty.latin1()

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QLatin1String::size() const
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(other.size(), 8)
    self.assertAnswer(empty.size(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QLatin1String::data() const
    self.assertAnswer(one.data(), 'Hello World')
    self.assertAnswer(other.data(), 'abcdefgh')
    empty.data()

  def test_const_data(self) -> None:
    """What 'constData' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QLatin1String::constData() const
    self.assertAnswer(one.constData(), 'Hello World')
    self.assertAnswer(other.constData(), 'abcdefgh')
    empty.constData()

  def test_const_begin(self) -> None:
    """What 'constBegin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QLatin1String::constBegin() const
    self.assertAnswer(one.constBegin(), 'Hello World')
    self.assertAnswer(other.constBegin(), 'abcdefgh')
    empty.constBegin()

  def test_const_end(self) -> None:
    """What 'constEnd' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QLatin1String::constEnd() const
    self.assertAnswer(one.constEnd(), '')
    self.assertAnswer(other.constEnd(), '')
    empty.constEnd()

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  QLatin1Char QLatin1String::first() const
    self.assertAnswer(one.first(), QLatin1Char('H'))
    self.assertAnswer(other.first(), QLatin1Char('a'))
    #  QLatin1StringView QLatin1String::first(qsizetype n) const
    self.assertAnswer(one.first(2), QLatin1String('He'))
    self.assertAnswer(other.first(3), QLatin1String('abc'))

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other = self.one, self.other
    #  QLatin1Char QLatin1String::last() const
    self.assertAnswer(one.last(), QLatin1Char('d'))
    self.assertAnswer(other.last(), QLatin1Char('h'))
    #  QLatin1StringView QLatin1String::last(qsizetype n) const
    self.assertAnswer(one.last(2), QLatin1String('ld'))
    self.assertAnswer(other.last(3), QLatin1String('fgh'))

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QLatin1String::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 8)
    self.assertAnswer(empty.length(), 0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QLatin1String::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QLatin1String::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QLatin1String::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)
    self.assertAnswer(empty.empty(), True)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QLatin1Char QLatin1String::at(qsizetype i) const
    self.assertAnswer(one.at(2), QLatin1Char('l'))
    self.assertAnswer(other.at(3), QLatin1Char('d'))

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  QLatin1Char QLatin1String::front() const
    self.assertAnswer(one.front(), QLatin1Char('H'))
    self.assertAnswer(other.front(), QLatin1Char('a'))

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  QLatin1Char QLatin1String::back() const
    self.assertAnswer(one.back(), QLatin1Char('d'))
    self.assertAnswer(other.back(), QLatin1Char('h'))

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QLatin1String::compare(QStringView other, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        self.sign(
            one.compare('Hello World', Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(
            other.compare('abcdefgh', Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(self.sign(one.compare('Hello World')), 0)
    #  int QLatin1String::compare(QLatin1StringView other,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        self.sign(
            one.compare(
                QLatin1String('Hello World'),
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(
            other.compare(
                QLatin1String('abcdefgh'),
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(one.compare(QLatin1String('Hello World'))), 0)
    #  int QLatin1String::compare(QChar c) const
    self.assertAnswer(self.sign(one.compare(QChar('l'))), -1)
    self.assertAnswer(self.sign(other.compare(QChar('b'))), -1)
    #  int QLatin1String::compare(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        self.sign(one.compare(QChar('l'), Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            other.compare(QChar('b'), Qt.CaseSensitivity.CaseSensitive)),
        -1)

  def test_starts_with(self) -> None:
    """What 'startsWith' answers."""
    one, other = self.one, self.other
    #  bool QLatin1String::startsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.startsWith('Hello World', Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        other.startsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.startsWith('x=1; y=2', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.startsWith('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.startsWith('Hello World'), True)
    #  bool QLatin1String::startsWith(QLatin1StringView s,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.startsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        other.startsWith(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        one.startsWith(
            QLatin1String('x=1; y=2'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.startsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.startsWith(QLatin1String('Hello World')), True)
    #  bool QLatin1String::startsWith(QChar c) const
    self.assertAnswer(one.startsWith(QChar('l')), False)
    self.assertAnswer(other.startsWith(QChar('b')), False)
    self.assertAnswer(one.startsWith(QChar('=')), False)
    self.assertAnswer(other.startsWith(QChar('l')), False)
    #  bool QLatin1String::startsWith(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.startsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.startsWith(QChar('b'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        one.startsWith(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.startsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive),
        False)

  def test_ends_with(self) -> None:
    """What 'endsWith' answers."""
    one, other = self.one, self.other
    #  bool QLatin1String::endsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.endsWith('Hello World', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.endsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.endsWith('x=1; y=2', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.endsWith('Hello World'), True)
    #  bool QLatin1String::endsWith(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.endsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        other.endsWith(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        one.endsWith(
            QLatin1String('x=1; y=2'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.endsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.endsWith(QLatin1String('Hello World')), True)
    #  bool QLatin1String::endsWith(QChar c) const
    self.assertAnswer(one.endsWith(QChar('l')), False)
    self.assertAnswer(other.endsWith(QChar('b')), False)
    self.assertAnswer(one.endsWith(QChar('=')), False)
    self.assertAnswer(other.endsWith(QChar('l')), False)
    #  bool QLatin1String::endsWith(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.endsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(QChar('b'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.endsWith(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QLatin1String::indexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf('Hello World', 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.indexOf('abcdefgh', 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf('Hello World'), 0)
    self.assertAnswer(one.indexOf('Hello World', 2), -1)
    #  qsizetype QLatin1String::indexOf(QLatin1StringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(
            QLatin1String('Hello World'),
            2,
            Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(
        other.indexOf(
            QLatin1String('abcdefgh'), 3, Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(one.indexOf(QLatin1String('Hello World')), 0)
    self.assertAnswer(one.indexOf(QLatin1String('Hello World'), 2), -1)
    #  qsizetype QLatin1String::indexOf(QChar c, qsizetype from) const
    self.assertAnswer(one.indexOf(QChar('l'), 2), 2)
    self.assertAnswer(other.indexOf(QChar('b'), 3), -1)
    self.assertAnswer(one.indexOf(QChar('l')), 2)
    #  qsizetype QLatin1String::indexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), 2)
    self.assertAnswer(
        other.indexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive), -1)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QLatin1String::contains(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.contains('Hello World', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.contains('x=1; y=2', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.contains('Hello World'), True)
    #  bool QLatin1String::contains(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.contains(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        other.contains(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(
        one.contains(
            QLatin1String('x=1; y=2'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.contains(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.contains(QLatin1String('Hello World')), True)
    #  bool QLatin1String::contains(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains(QChar('b'), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.contains(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(one.contains(QChar('l')), True)

  def test_last_index_of(self) -> None:
    """What 'lastIndexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QLatin1String::lastIndexOf(QStringView s,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf('Hello World', Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(
        other.lastIndexOf('abcdefgh', Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(one.lastIndexOf('Hello World'), 0)
    #  qsizetype QLatin1String::lastIndexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf('Hello World', 2, Qt.CaseSensitivity.CaseSensitive),
        0)
    self.assertAnswer(
        other.lastIndexOf('abcdefgh', 3, Qt.CaseSensitivity.CaseSensitive),
        0)
    self.assertAnswer(one.lastIndexOf('Hello World', 2), 0)
    #  qsizetype QLatin1String::lastIndexOf(QLatin1StringView s,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        0)
    self.assertAnswer(
        other.lastIndexOf(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        0)
    self.assertAnswer(one.lastIndexOf(QLatin1String('Hello World')), 0)
    #  qsizetype QLatin1String::lastIndexOf(QLatin1StringView s, qsizetype
    #      from, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(
            QLatin1String('Hello World'),
            2,
            Qt.CaseSensitivity.CaseSensitive),
        0)
    self.assertAnswer(
        other.lastIndexOf(
            QLatin1String('abcdefgh'), 3, Qt.CaseSensitivity.CaseSensitive),
        0)
    self.assertAnswer(one.lastIndexOf(QLatin1String('Hello World'), 2), 0)
    #  qsizetype QLatin1String::lastIndexOf(QChar c) const
    self.assertAnswer(one.lastIndexOf(QChar('l')), 9)
    self.assertAnswer(other.lastIndexOf(QChar('b')), 1)
    #  qsizetype QLatin1String::lastIndexOf(QChar c, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 9)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 1)
    #  qsizetype QLatin1String::lastIndexOf(QChar c, qsizetype from) const
    self.assertAnswer(one.lastIndexOf(QChar('l'), 2), 2)
    self.assertAnswer(other.lastIndexOf(QChar('b'), 3), 1)
    #  qsizetype QLatin1String::lastIndexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), 2)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive),
        1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QLatin1String::count(QStringView str, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.count('Hello World', Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(
        other.count('abcdefgh', Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.count('Hello World'), 1)
    #  qsizetype QLatin1String::count(QLatin1StringView str,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.count(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        1)
    self.assertAnswer(
        other.count(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        1)
    self.assertAnswer(one.count(QLatin1String('Hello World')), 1)
    #  qsizetype QLatin1String::count(QChar ch, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.count(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 3)
    self.assertAnswer(
        other.count(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.count(QChar('l')), 3)

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QLatin1String::toShort(bool *ok, int base) const
    self.assertAnswer(one.toShort(2), (0, False))
    self.assertAnswer(other.toShort(3), (0, False))
    self.assertAnswer(one.toShort(), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QLatin1String::toUShort(bool *ok, int base) const
    self.assertAnswer(one.toUShort(2), (0, False))
    self.assertAnswer(other.toUShort(3), (0, False))
    self.assertAnswer(one.toUShort(), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QLatin1String::toInt(bool *ok, int base) const
    self.assertAnswer(one.toInt(2), (0, False))
    self.assertAnswer(other.toInt(3), (0, False))
    self.assertAnswer(one.toInt(), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QLatin1String::toUInt(bool *ok, int base) const
    self.assertAnswer(one.toUInt(2), (0, False))
    self.assertAnswer(other.toUInt(3), (0, False))
    self.assertAnswer(one.toUInt(), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QLatin1String::toLong(bool *ok, int base) const
    self.assertAnswer(one.toLong(2), (0, False))
    self.assertAnswer(other.toLong(3), (0, False))
    self.assertAnswer(one.toLong(), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QLatin1String::toULong(bool *ok, int base) const
    self.assertAnswer(one.toULong(2), (0, False))
    self.assertAnswer(other.toULong(3), (0, False))
    self.assertAnswer(one.toULong(), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QLatin1String::toLongLong(bool *ok, int base) const
    self.assertAnswer(one.toLongLong(2), (0, False))
    self.assertAnswer(other.toLongLong(3), (0, False))
    self.assertAnswer(one.toLongLong(), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QLatin1String::toULongLong(bool *ok, int base) const
    self.assertAnswer(one.toULongLong(2), (0, False))
    self.assertAnswer(other.toULongLong(3), (0, False))
    self.assertAnswer(one.toULongLong(), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QLatin1String::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (0.0, False))
    self.assertAnswer(other.toFloat(), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QLatin1String::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (0.0, False))
    self.assertAnswer(other.toDouble(), (0.0, False))

  def test_begin(self) -> None:
    """What 'begin' answers."""
    empty = self.empty
    #  const_iterator QLatin1String::begin() const
    empty.begin()

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    empty = self.empty
    #  const_iterator QLatin1String::cbegin() const
    empty.cbegin()

  def test_end(self) -> None:
    """What 'end' answers."""
    empty = self.empty
    #  const_iterator QLatin1String::end() const
    empty.end()

  def test_cend(self) -> None:
    """What 'cend' answers."""
    empty = self.empty
    #  const_iterator QLatin1String::cend() const
    empty.cend()

  def test_max_size(self) -> None:
    """What 'max_size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qsizetype QLatin1String::max_size() const
    self.assertAnswer(one.max_size(), 9223372036854775806)
    self.assertAnswer(other.max_size(), 9223372036854775806)
    self.assertAnswer(empty.max_size(), 9223372036854775806)

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView QLatin1String::mid(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.mid(2, 3), QLatin1String('llo'))
    self.assertAnswer(other.mid(3, 5), QLatin1String('defgh'))
    self.assertAnswer(one.mid(2), QLatin1String('llo World'))

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView QLatin1String::left(qsizetype n) const
    self.assertAnswer(one.left(2), QLatin1String('He'))
    self.assertAnswer(other.left(3), QLatin1String('abc'))

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView QLatin1String::right(qsizetype n) const
    self.assertAnswer(one.right(2), QLatin1String('ld'))
    self.assertAnswer(other.right(3), QLatin1String('fgh'))

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView QLatin1String::sliced(qsizetype pos) const
    self.assertAnswer(one.sliced(2), QLatin1String('llo World'))
    self.assertAnswer(other.sliced(3), QLatin1String('defgh'))
    #  QLatin1StringView QLatin1String::sliced(qsizetype pos, qsizetype n)
    #      const
    self.assertAnswer(one.sliced(2, 3), QLatin1String('llo'))
    self.assertAnswer(other.sliced(3, 5), QLatin1String('defgh'))

  def test_chopped(self) -> None:
    """What 'chopped' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView QLatin1String::chopped(qsizetype n) const
    self.assertAnswer(one.chopped(2), QLatin1String('Hello Wor'))
    self.assertAnswer(other.chopped(3), QLatin1String('abcde'))

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLatin1StringView QLatin1String::trimmed() const
    self.assertAnswer(one.trimmed(), QLatin1String('Hello World'))
    self.assertAnswer(other.trimmed(), QLatin1String('abcdefgh'))
    self.assertAnswer(empty.trimmed(), QLatin1String(''))

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  QLatin1Char QLatin1String::operator[](qsizetype i) const
    self.assertAnswer(one[2], QLatin1Char('l'))
    self.assertAnswer(other[3], QLatin1Char('d'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    self.assertAnswer(one == QLatin1String('Hello World'), True)
    self.assertAnswer(other == QLatin1String('abcdefgh'), True)
    self.assertAnswer(one == QLatin1String('x=1; y=2'), False)
    self.assertAnswer(other == QLatin1String('Hello World'), False)
    #  bool operator==(const QLatin1StringView &lhs, const QChar &rhs)
    self.assertAnswer(one == QChar('l'), False)
    self.assertAnswer(other == QChar('b'), False)
    self.assertAnswer(one == QChar('='), False)
    self.assertAnswer(other == QChar('l'), False)
    #  bool operator==(const QLatin1StringView &lhs, const QStringView &rhs)
    self.assertAnswer(one == 'Hello World', True)
    self.assertAnswer(other == 'abcdefgh', True)
    self.assertAnswer(one == 'x=1; y=2', False)
    self.assertAnswer(other == 'Hello World', False)
    #  bool operator==(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    self.assertAnswer(one == QByteArrayView(b'Hello World'), True)
    self.assertAnswer(other == QByteArrayView(b'abcdefgh'), True)
    self.assertAnswer(one == QByteArrayView(b'x=1; y=2'), False)
    self.assertAnswer(other == QByteArrayView(b'Hello World'), False)
    #  bool operator==(const QLatin1StringView &lhs, const QByteArray &rhs)
    self.assertAnswer(one == QByteArray(b'Hello World'), True)
    self.assertAnswer(other == QByteArray(b'abcdefgh'), True)
    self.assertAnswer(one == QByteArray(b'x=1; y=2'), False)
    self.assertAnswer(other == QByteArray(b'Hello World'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    self.assertAnswer(one != QLatin1String('Hello World'), False)
    self.assertAnswer(other != QLatin1String('abcdefgh'), False)
    self.assertAnswer(one != QLatin1String('x=1; y=2'), True)
    self.assertAnswer(other != QLatin1String('Hello World'), True)
    #  bool operator!=(const QLatin1StringView &lhs, const QChar &rhs)
    self.assertAnswer(one != QChar('l'), True)
    self.assertAnswer(other != QChar('b'), True)
    self.assertAnswer(one != QChar('='), True)
    self.assertAnswer(other != QChar('l'), True)
    #  bool operator!=(const QLatin1StringView &lhs, const QStringView &rhs)
    self.assertAnswer(one != 'Hello World', False)
    self.assertAnswer(other != 'abcdefgh', False)
    self.assertAnswer(one != 'x=1; y=2', True)
    self.assertAnswer(other != 'Hello World', True)
    #  bool operator!=(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    self.assertAnswer(one != QByteArrayView(b'Hello World'), False)
    self.assertAnswer(other != QByteArrayView(b'abcdefgh'), False)
    self.assertAnswer(one != QByteArrayView(b'x=1; y=2'), True)
    self.assertAnswer(other != QByteArrayView(b'Hello World'), True)
    #  bool operator!=(const QLatin1StringView &lhs, const QByteArray &rhs)
    self.assertAnswer(one != QByteArray(b'Hello World'), False)
    self.assertAnswer(other != QByteArray(b'abcdefgh'), False)
    self.assertAnswer(one != QByteArray(b'x=1; y=2'), True)
    self.assertAnswer(other != QByteArray(b'Hello World'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    self.assertAnswer(one < QLatin1String('Hello World'), False)
    self.assertAnswer(other < QLatin1String('abcdefgh'), False)
    self.assertAnswer(one < QLatin1String('x=1; y=2'), True)
    self.assertAnswer(other < QLatin1String('Hello World'), False)
    #  bool operator<(const QLatin1StringView &lhs, const QChar &rhs)
    self.assertAnswer(one < QChar('l'), True)
    self.assertAnswer(other < QChar('b'), True)
    self.assertAnswer(one < QChar('='), False)
    self.assertAnswer(other < QChar('l'), True)
    #  bool operator<(const QLatin1StringView &lhs, const QStringView &rhs)
    self.assertAnswer(one < 'Hello World', False)
    self.assertAnswer(other < 'abcdefgh', False)
    self.assertAnswer(one < 'x=1; y=2', True)
    self.assertAnswer(other < 'Hello World', False)
    #  bool operator<(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    self.assertAnswer(one < QByteArrayView(b'Hello World'), False)
    self.assertAnswer(other < QByteArrayView(b'abcdefgh'), False)
    self.assertAnswer(one < QByteArrayView(b'x=1; y=2'), True)
    self.assertAnswer(other < QByteArrayView(b'Hello World'), False)
    #  bool operator<(const QLatin1StringView &lhs, const QByteArray &rhs)
    self.assertAnswer(one < QByteArray(b'Hello World'), False)
    self.assertAnswer(other < QByteArray(b'abcdefgh'), False)
    self.assertAnswer(one < QByteArray(b'x=1; y=2'), True)
    self.assertAnswer(other < QByteArray(b'Hello World'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    self.assertAnswer(one > QLatin1String('Hello World'), False)
    self.assertAnswer(other > QLatin1String('abcdefgh'), False)
    self.assertAnswer(one > QLatin1String('x=1; y=2'), False)
    self.assertAnswer(other > QLatin1String('Hello World'), True)
    #  bool operator>(const QLatin1StringView &lhs, const QChar &rhs)
    self.assertAnswer(one > QChar('l'), False)
    self.assertAnswer(other > QChar('b'), False)
    self.assertAnswer(one > QChar('='), True)
    self.assertAnswer(other > QChar('l'), False)
    #  bool operator>(const QLatin1StringView &lhs, const QStringView &rhs)
    self.assertAnswer(one > 'Hello World', False)
    self.assertAnswer(other > 'abcdefgh', False)
    self.assertAnswer(one > 'x=1; y=2', False)
    self.assertAnswer(other > 'Hello World', True)
    #  bool operator>(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    self.assertAnswer(one > QByteArrayView(b'Hello World'), False)
    self.assertAnswer(other > QByteArrayView(b'abcdefgh'), False)
    self.assertAnswer(one > QByteArrayView(b'x=1; y=2'), False)
    self.assertAnswer(other > QByteArrayView(b'Hello World'), True)
    #  bool operator>(const QLatin1StringView &lhs, const QByteArray &rhs)
    self.assertAnswer(one > QByteArray(b'Hello World'), False)
    self.assertAnswer(other > QByteArray(b'abcdefgh'), False)
    self.assertAnswer(one > QByteArray(b'x=1; y=2'), False)
    self.assertAnswer(other > QByteArray(b'Hello World'), True)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    self.assertAnswer(one <= QLatin1String('Hello World'), True)
    self.assertAnswer(other <= QLatin1String('abcdefgh'), True)
    self.assertAnswer(one <= QLatin1String('x=1; y=2'), True)
    self.assertAnswer(other <= QLatin1String('Hello World'), False)
    #  bool operator<=(const QLatin1StringView &lhs, const QChar &rhs)
    self.assertAnswer(one <= QChar('l'), True)
    self.assertAnswer(other <= QChar('b'), True)
    self.assertAnswer(one <= QChar('='), False)
    self.assertAnswer(other <= QChar('l'), True)
    #  bool operator<=(const QLatin1StringView &lhs, const QStringView &rhs)
    self.assertAnswer(one <= 'Hello World', True)
    self.assertAnswer(other <= 'abcdefgh', True)
    self.assertAnswer(one <= 'x=1; y=2', True)
    self.assertAnswer(other <= 'Hello World', False)
    #  bool operator<=(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    self.assertAnswer(one <= QByteArrayView(b'Hello World'), True)
    self.assertAnswer(other <= QByteArrayView(b'abcdefgh'), True)
    self.assertAnswer(one <= QByteArrayView(b'x=1; y=2'), True)
    self.assertAnswer(other <= QByteArrayView(b'Hello World'), False)
    #  bool operator<=(const QLatin1StringView &lhs, const QByteArray &rhs)
    self.assertAnswer(one <= QByteArray(b'Hello World'), True)
    self.assertAnswer(other <= QByteArray(b'abcdefgh'), True)
    self.assertAnswer(one <= QByteArray(b'x=1; y=2'), True)
    self.assertAnswer(other <= QByteArray(b'Hello World'), False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QLatin1StringView &lhs, const QLatin1StringView
    #      &rhs)
    self.assertAnswer(one >= QLatin1String('Hello World'), True)
    self.assertAnswer(other >= QLatin1String('abcdefgh'), True)
    self.assertAnswer(one >= QLatin1String('x=1; y=2'), False)
    self.assertAnswer(other >= QLatin1String('Hello World'), True)
    #  bool operator>=(const QLatin1StringView &lhs, const QChar &rhs)
    self.assertAnswer(one >= QChar('l'), False)
    self.assertAnswer(other >= QChar('b'), False)
    self.assertAnswer(one >= QChar('='), True)
    self.assertAnswer(other >= QChar('l'), False)
    #  bool operator>=(const QLatin1StringView &lhs, const QStringView &rhs)
    self.assertAnswer(one >= 'Hello World', True)
    self.assertAnswer(other >= 'abcdefgh', True)
    self.assertAnswer(one >= 'x=1; y=2', False)
    self.assertAnswer(other >= 'Hello World', True)
    #  bool operator>=(const QLatin1StringView &lhs, const QByteArrayView
    #      &rhs)
    self.assertAnswer(one >= QByteArrayView(b'Hello World'), True)
    self.assertAnswer(other >= QByteArrayView(b'abcdefgh'), True)
    self.assertAnswer(one >= QByteArrayView(b'x=1; y=2'), False)
    self.assertAnswer(other >= QByteArrayView(b'Hello World'), True)
    #  bool operator>=(const QLatin1StringView &lhs, const QByteArray &rhs)
    self.assertAnswer(one >= QByteArray(b'Hello World'), True)
    self.assertAnswer(other >= QByteArray(b'abcdefgh'), True)
    self.assertAnswer(one >= QByteArray(b'x=1; y=2'), False)
    self.assertAnswer(other >= QByteArray(b'Hello World'), True)

  def test_made(self) -> None:
    """What a new QLatin1String answers."""
    #  QLatin1String::QLatin1String()
    self.assertAnswer(QLatin1String(), QLatin1String(''))
    #  QLatin1String::QLatin1String(const char *s)
    self.assertAnswer(
        QLatin1String('Hello World'), QLatin1String('Hello World'))
    self.assertAnswer(QLatin1String('abcdefgh'), QLatin1String('abcdefgh'))
    #  QLatin1String::QLatin1String(const char *s, qsizetype sz)
    self.assertAnswer(QLatin1String('Hello World', 2), QLatin1String('He'))
    self.assertAnswer(QLatin1String('abcdefgh', 3), QLatin1String('abc'))
    #  QLatin1String::QLatin1String(const QByteArray &s)
    self.assertAnswer(
        QLatin1String(QByteArray(b'Hello World')),
        QLatin1String('Hello World'))
    self.assertAnswer(
        QLatin1String(QByteArray(b'abcdefgh')), QLatin1String('abcdefgh'))
    #  QLatin1String::QLatin1String(QByteArrayView s)
    self.assertAnswer(
        QLatin1String(QByteArrayView(b'Hello World')),
        QLatin1String('Hello World'))
    self.assertAnswer(
        QLatin1String(QByteArrayView(b'abcdefgh')),
        QLatin1String('abcdefgh'))
    #  QLatin1String::QLatin1String(const QLatin1String &other)
    self.assertAnswer(
        QLatin1String(QLatin1String('abcdefgh')), QLatin1String('abcdefgh'))
    self.assertAnswer(
        QLatin1String(QLatin1String('x=1; y=2')), QLatin1String('x=1; y=2'))

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QLatin1StringView &QLatin1String::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), QLatin1String('llo World'))
    self.assertAnswer(one, QLatin1String('llo World'))
    self.assertAnswer(other.slice(3), QLatin1String('defgh'))
    self.assertAnswer(other, QLatin1String('defgh'))
    #  QLatin1StringView &QLatin1String::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), QLatin1String('o W'))
    self.assertAnswer(one, QLatin1String('o W'))

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QLatin1String::chop(qsizetype n)
    one.chop(2)
    self.assertAnswer(one, QLatin1String('Hello Wor'))
    other.chop(3)
    self.assertAnswer(other, QLatin1String('abcde'))

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QLatin1String::truncate(qsizetype n)
    one.truncate(2)
    self.assertAnswer(one, QLatin1String('He'))
    other.truncate(3)
    self.assertAnswer(other, QLatin1String('abc'))
