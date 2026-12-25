"""
TestQUuid asks each function of QUuid what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QSysInfo, QUuid

from tests.charon_test import CharonTest


class TestQUuid(CharonTest):
  """The functions of QUuid."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUuid('{12345678-90ab-4def-8123-456789abcdef}')
    self.other = QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}')
    self.empty = QUuid()

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QUuid QUuid::fromString(QAnyStringView string)
    self.assertAnswer(QUuid.fromString('Hello World'), QUuid())
    self.assertAnswer(QUuid.fromString('abcdefgh'), QUuid())

  def test_from_rfc4122(self) -> None:
    """What 'fromRfc4122' answers."""
    #  QUuid QUuid::fromRfc4122(QByteArrayView a0)
    self.assertAnswer(
        QUuid.fromRfc4122(QByteArrayView(b'Hello World')), QUuid())
    self.assertAnswer(
        QUuid.fromRfc4122(QByteArrayView(b'abcdefgh')), QUuid())

  def test_create_uuid_v5(self) -> None:
    """What 'createUuidV5' answers."""
    #  QUuid QUuid::createUuidV5(QUuid ns, QByteArrayView baseData)
    self.assertAnswer(
        QUuid.createUuidV5(
            QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'),
            QByteArrayView(b'Hello World')),
        QUuid('{6c52b925-39c9-5b29-89cb-75cb40afc4f6}'))
    self.assertAnswer(
        QUuid.createUuidV5(
            QUuid('{00112233-4455-4677-8899-aabbccddeeff}'),
            QByteArrayView(b'abcdefgh')),
        QUuid('{ffd817ac-6c64-5cac-b861-0fe19f755276}'))

  def test_create_uuid_v3(self) -> None:
    """What 'createUuidV3' answers."""
    #  QUuid QUuid::createUuidV3(QUuid ns, QByteArrayView baseData)
    self.assertAnswer(
        QUuid.createUuidV3(
            QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'),
            QByteArrayView(b'Hello World')),
        QUuid('{37d092ab-6ea5-38a1-b14a-febdca34622e}'))
    self.assertAnswer(
        QUuid.createUuidV3(
            QUuid('{00112233-4455-4677-8899-aabbccddeeff}'),
            QByteArrayView(b'abcdefgh')),
        QUuid('{329078d2-f499-32ec-93d0-79df62df5f2a}'))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QUuid::toString(StringFormat mode) const
    self.assertAnswer(
        one.toString(QUuid.StringFormat.WithoutBraces),
        '12345678-90ab-4def-8123-456789abcdef')
    self.assertAnswer(
        other.toString(QUuid.StringFormat.Id128),
        'fedcba9876544321a0b1c2d3e4f50617')
    self.assertAnswer(
        one.toString(), '{12345678-90ab-4def-8123-456789abcdef}')

  def test_to_byte_array(self) -> None:
    """What 'toByteArray' answers."""
    one, other = self.one, self.other
    #  QByteArray QUuid::toByteArray(StringFormat mode) const
    self.assertAnswer(
        one.toByteArray(QUuid.StringFormat.WithoutBraces),
        QByteArray(b'12345678-90ab-4def-8123-456789abcdef'))
    self.assertAnswer(
        other.toByteArray(QUuid.StringFormat.Id128),
        QByteArray(b'fedcba9876544321a0b1c2d3e4f50617'))
    self.assertAnswer(
        one.toByteArray(),
        QByteArray(b'{12345678-90ab-4def-8123-456789abcdef}'))

  def test_to_rfc4122(self) -> None:
    """What 'toRfc4122' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QUuid::toRfc4122() const
    self.assertAnswer(
        one.toRfc4122(),
        QByteArray(b'\x124Vx\x90\xabM\xef\x81#Eg\x89\xab\xcd\xef'))
    self.assertAnswer(
        other.toRfc4122(),
        QByteArray(b'\xfe\xdc\xba\x98vTC!\xa0\xb1\xc2\xd3\xe4\xf5\x06\x17'))
    self.assertAnswer(
        empty.toRfc4122(),
        QByteArray(
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QUuid &lhs, const QUuid &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QUuid &lhs, const QUuid &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QUuid &lhs, const QUuid &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QUuid &lhs, const QUuid &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(
        other > QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QUuid &lhs, const QUuid &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(
        other <= QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QUuid &lhs, const QUuid &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(
        other >= QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'), True)

  def test_made(self) -> None:
    """What a new QUuid answers."""
    #  QUuid::QUuid()
    self.assertAnswer(QUuid(), QUuid())
    #  QUuid::QUuid(uint l, ushort w1, ushort w2, uchar b1, uchar b2, uchar
    #      b3, uchar b4, uchar b5, uchar b6, uchar b7, uchar b8)
    self.assertAnswer(
        QUuid(2, 2, 3, 2, 3, 5, 7, 2, 3, 5, 7),
        QUuid('{00000002-0002-0003-0203-050702030507}'))
    self.assertAnswer(
        QUuid(3, 3, 5, 3, 5, 7, 2, 3, 5, 7, 2),
        QUuid('{00000003-0003-0005-0305-070203050702}'))
    #  QUuid::QUuid(QAnyStringView string)
    self.assertAnswer(QUuid('Hello World'), QUuid())
    self.assertAnswer(QUuid('abcdefgh'), QUuid())
    #  QUuid::QUuid(const QUuid &other)
    self.assertAnswer(
        QUuid(QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}')),
        QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}'))
    self.assertAnswer(
        QUuid(QUuid('{00112233-4455-4677-8899-aabbccddeeff}')),
        QUuid('{00112233-4455-4677-8899-aabbccddeeff}'))

  def test_to_uint128(self) -> None:
    """What 'toUInt128' answers."""
    one, other = self.one, self.other
    #  quint128 QUuid::toUInt128(QSysInfo::Endian order) const
    self.assertAnswer(
        one.toUInt128(QSysInfo.Endian.LittleEndian),
        24197857200150648274053247213629066735)
    self.assertAnswer(
        other.toUInt128(QSysInfo.Endian.ByteOrder),
        338770000845734373121364374902181004823)
    self.assertAnswer(
        one.toUInt128(), 318753391026855561750567849073059443730)
