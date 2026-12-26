"""
TestQStringView asks each function of QStringView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QChar, QLatin1String, QList
from cutienator.QtCore import QRegularExpression, QStringView, Qt

from tests.charon_test import CharonTest


class TestQStringView(CharonTest):
  """The functions of QStringView."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringView('Hello World')
    self.other = QStringView('abcdefgh')

  def test_max_size(self) -> None:
    """What 'maxSize' answers."""
    #  qsizetype QStringView::maxSize()
    self.assertAnswer(QStringView.maxSize(), 4611686018427387902)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QStringView::toString() const
    self.assertAnswer(one.toString(), 'Hello World')
    self.assertAnswer(other.toString(), 'abcdefgh')

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringView::size() const
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(other.size(), 8)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  const_pointer QStringView::data() const
    self.assertIsNotNone(one.data())
    self.assertIsNotNone(other.data())

  def test_const_data(self) -> None:
    """What 'constData' answers."""
    one, other = self.one, self.other
    #  const_pointer QStringView::constData() const
    self.assertIsNotNone(one.constData())
    self.assertIsNotNone(other.constData())

  def test_to_latin1(self) -> None:
    """What 'toLatin1' answers."""
    one, other = self.one, self.other
    #  QByteArray QStringView::toLatin1() const
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcdefgh'))

  def test_to_utf8(self) -> None:
    """What 'toUtf8' answers."""
    one, other = self.one, self.other
    #  QByteArray QStringView::toUtf8() const
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcdefgh'))

  def test_to_local8_bit(self) -> None:
    """What 'toLocal8Bit' answers."""
    one, other = self.one, self.other
    #  QByteArray QStringView::toLocal8Bit() const
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcdefgh'))

  def test_to_ucs4(self) -> None:
    """What 'toUcs4' answers."""
    one, other = self.one, self.other
    #  QList<uint> QStringView::toUcs4() const
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104]))

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QChar QStringView::at(qsizetype n) const
    self.assertAnswer(one.at(2), QChar('l'))
    self.assertAnswer(other.at(3), QChar('d'))

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::mid(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.mid(2, 3), 'llo')
    self.assertAnswer(other.mid(3, 5), 'defgh')
    self.assertAnswer(one.mid(2), 'llo World')

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::left(qsizetype n) const
    self.assertAnswer(one.left(2), 'He')
    self.assertAnswer(other.left(3), 'abc')

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::right(qsizetype n) const
    self.assertAnswer(one.right(2), 'ld')
    self.assertAnswer(other.right(3), 'fgh')

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::first(qsizetype n) const
    self.assertAnswer(one.first(2), 'He')
    self.assertAnswer(other.first(3), 'abc')
    #  QChar QStringView::first() const
    self.assertAnswer(one.first(), QChar('H'))
    self.assertAnswer(other.first(), QChar('a'))

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::last(qsizetype n) const
    self.assertAnswer(one.last(2), 'ld')
    self.assertAnswer(other.last(3), 'fgh')
    #  QChar QStringView::last() const
    self.assertAnswer(one.last(), QChar('d'))
    self.assertAnswer(other.last(), QChar('h'))

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::sliced(qsizetype pos) const
    self.assertAnswer(one.sliced(2), 'llo World')
    self.assertAnswer(other.sliced(3), 'defgh')
    #  QStringView QStringView::sliced(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.sliced(2, 3), 'llo')
    self.assertAnswer(other.sliced(3, 5), 'defgh')

  def test_chopped(self) -> None:
    """What 'chopped' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::chopped(qsizetype n) const
    self.assertAnswer(one.chopped(2), 'Hello Wor')
    self.assertAnswer(other.chopped(3), 'abcde')

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other = self.one, self.other
    #  QStringView QStringView::trimmed() const
    self.assertAnswer(one.trimmed(), 'Hello World')
    self.assertAnswer(other.trimmed(), 'abcdefgh')

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QStringView::compare(QStringView other, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        self.sign(one.compare(other, Qt.CaseSensitivity.CaseSensitive)), -1)
    self.assertAnswer(
        self.sign(other.compare(one, Qt.CaseSensitivity.CaseSensitive)), 1)
    self.assertAnswer(self.sign(one.compare(other)), -1)
    #  int QStringView::compare(QLatin1StringView other, Qt::CaseSensitivity
    #      cs) const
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
    #  int QStringView::compare(QChar c) const
    self.assertAnswer(self.sign(one.compare(QChar('l'))), -1)
    self.assertAnswer(self.sign(other.compare(QChar('b'))), -1)
    #  int QStringView::compare(QChar c, Qt::CaseSensitivity cs) const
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
    #  bool QStringView::startsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.startsWith(other, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.startsWith(one, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.startsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.startsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.startsWith(other), False)
    #  bool QStringView::startsWith(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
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
    #  bool QStringView::startsWith(QChar c) const
    self.assertAnswer(one.startsWith(QChar('l')), False)
    self.assertAnswer(other.startsWith(QChar('b')), False)
    self.assertAnswer(one.startsWith(QChar('=')), False)
    self.assertAnswer(other.startsWith(QChar('l')), False)
    #  bool QStringView::startsWith(QChar c, Qt::CaseSensitivity cs) const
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
    #  bool QStringView::endsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.endsWith(other, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(one, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.endsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.endsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.endsWith(other), False)
    #  bool QStringView::endsWith(QLatin1StringView s, Qt::CaseSensitivity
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
    #  bool QStringView::endsWith(QChar c) const
    self.assertAnswer(one.endsWith(QChar('l')), False)
    self.assertAnswer(other.endsWith(QChar('b')), False)
    self.assertAnswer(one.endsWith(QChar('=')), False)
    self.assertAnswer(other.endsWith(QChar('l')), False)
    #  bool QStringView::endsWith(QChar c, Qt::CaseSensitivity cs) const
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
    #  qsizetype QStringView::indexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), 2)
    self.assertAnswer(
        other.indexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf(QChar('l')), 2)
    self.assertAnswer(one.indexOf(QChar('l'), 2), 2)
    #  qsizetype QStringView::indexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(other, 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.indexOf(one, 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf(other), -1)
    self.assertAnswer(one.indexOf(other, 2), -1)
    #  qsizetype QStringView::indexOf(QLatin1StringView s, qsizetype from,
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
    #  qsizetype QStringView::indexOf(const QRegularExpression &re, qsizetype
    #      from, QRegularExpressionMatch *rmatch) const
    rmatch = QRegularExpression('l+(o)').match('Hello World')
    self.assertAnswer(one.indexOf(QRegularExpression('l+(o)'), 2, rmatch), 2)
    rmatch = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')
    self.assertAnswer(
        other.indexOf(QRegularExpression('[a-e]+'), 3, rmatch), 3)
    self.assertAnswer(one.indexOf(QRegularExpression('l+(o)')), 2)
    self.assertAnswer(one.indexOf(QRegularExpression('l+(o)'), 2), 2)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QStringView::contains(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains(QChar('b'), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.contains(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(one.contains(QChar('l')), True)
    #  bool QStringView::contains(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.contains(other, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(one, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.contains(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.contains(other), False)
    #  bool QStringView::contains(QLatin1StringView s, Qt::CaseSensitivity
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
    #  bool QStringView::contains(const QRegularExpression &re,
    #      QRegularExpressionMatch *rmatch) const
    rmatch = QRegularExpression('l+(o)').match('Hello World')
    self.assertAnswer(
        one.contains(QRegularExpression('l+(o)'), rmatch), True)
    rmatch = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')
    self.assertAnswer(
        other.contains(QRegularExpression('[a-e]+'), rmatch), True)
    rmatch = QRegularExpression('l+(o)').match('Hello World')
    self.assertAnswer(one.contains(QRegularExpression('y='), rmatch), False)
    rmatch = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')
    self.assertAnswer(
        other.contains(QRegularExpression('l+(o)'), rmatch), False)
    self.assertAnswer(one.contains(QRegularExpression('l+(o)')), True)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringView::count(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.count(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 3)
    self.assertAnswer(
        other.count(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.count(QChar('l')), 3)
    #  qsizetype QStringView::count(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(one.count(other, Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(other.count(one, Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(one.count(other), 0)
    #  qsizetype QStringView::count(QLatin1StringView s, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.count(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        1)
    self.assertAnswer(
        other.count(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        1)
    self.assertAnswer(one.count(QLatin1String('Hello World')), 1)
    #  qsizetype QStringView::count(const QRegularExpression &re) const
    self.assertAnswer(one.count(QRegularExpression('l+(o)')), 2)
    self.assertAnswer(other.count(QRegularExpression('[a-e]+')), 5)

  def test_last_index_of(self) -> None:
    """What 'lastIndexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringView::lastIndexOf(QChar c, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 9)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.lastIndexOf(QChar('l')), 9)
    #  qsizetype QStringView::lastIndexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), 2)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive),
        1)
    self.assertAnswer(one.lastIndexOf(QChar('l'), 2), 2)
    #  qsizetype QStringView::lastIndexOf(QStringView s, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.lastIndexOf(other, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.lastIndexOf(one, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.lastIndexOf(other), -1)
    #  qsizetype QStringView::lastIndexOf(QStringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(other, 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.lastIndexOf(one, 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.lastIndexOf(other, 2), -1)
    #  qsizetype QStringView::lastIndexOf(QLatin1StringView s,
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
    #  qsizetype QStringView::lastIndexOf(QLatin1StringView s, qsizetype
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
    #  qsizetype QStringView::lastIndexOf(const QRegularExpression &re,
    #      qsizetype from, QRegularExpressionMatch *rmatch) const
    rmatch = QRegularExpression('l+(o)').match('Hello World')
    self.assertAnswer(
        one.lastIndexOf(QRegularExpression('l+(o)'), 2, rmatch), 2)
    rmatch = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')
    self.assertAnswer(
        other.lastIndexOf(QRegularExpression('[a-e]+'), 3, rmatch), 0)
    self.assertAnswer(one.lastIndexOf(QRegularExpression('l+(o)'), 2), 2)

  def test_is_right_to_left(self) -> None:
    """What 'isRightToLeft' answers."""
    one, other = self.one, self.other
    #  bool QStringView::isRightToLeft() const
    self.assertAnswer(one.isRightToLeft(), False)
    self.assertAnswer(other.isRightToLeft(), False)

  def test_is_valid_utf16(self) -> None:
    """What 'isValidUtf16' answers."""
    one, other = self.one, self.other
    #  bool QStringView::isValidUtf16() const
    self.assertAnswer(one.isValidUtf16(), True)
    self.assertAnswer(other.isValidUtf16(), True)

  def test_is_upper(self) -> None:
    """What 'isUpper' answers."""
    one, other = self.one, self.other
    #  bool QStringView::isUpper() const
    self.assertAnswer(one.isUpper(), False)
    self.assertAnswer(other.isUpper(), False)

  def test_is_lower(self) -> None:
    """What 'isLower' answers."""
    one, other = self.one, self.other
    #  bool QStringView::isLower() const
    self.assertAnswer(one.isLower(), False)
    self.assertAnswer(other.isLower(), True)

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QStringView::toShort(bool *ok, int base) const
    self.assertAnswer(one.toShort(2), (0, False))
    self.assertAnswer(other.toShort(3), (0, False))
    self.assertAnswer(one.toShort(), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QStringView::toUShort(bool *ok, int base) const
    self.assertAnswer(one.toUShort(2), (0, False))
    self.assertAnswer(other.toUShort(3), (0, False))
    self.assertAnswer(one.toUShort(), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QStringView::toInt(bool *ok, int base) const
    self.assertAnswer(one.toInt(2), (0, False))
    self.assertAnswer(other.toInt(3), (0, False))
    self.assertAnswer(one.toInt(), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QStringView::toUInt(bool *ok, int base) const
    self.assertAnswer(one.toUInt(2), (0, False))
    self.assertAnswer(other.toUInt(3), (0, False))
    self.assertAnswer(one.toUInt(), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QStringView::toLong(bool *ok, int base) const
    self.assertAnswer(one.toLong(2), (0, False))
    self.assertAnswer(other.toLong(3), (0, False))
    self.assertAnswer(one.toLong(), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QStringView::toULong(bool *ok, int base) const
    self.assertAnswer(one.toULong(2), (0, False))
    self.assertAnswer(other.toULong(3), (0, False))
    self.assertAnswer(one.toULong(), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QStringView::toLongLong(bool *ok, int base) const
    self.assertAnswer(one.toLongLong(2), (0, False))
    self.assertAnswer(other.toLongLong(3), (0, False))
    self.assertAnswer(one.toLongLong(), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QStringView::toULongLong(bool *ok, int base) const
    self.assertAnswer(one.toULongLong(2), (0, False))
    self.assertAnswer(other.toULongLong(3), (0, False))
    self.assertAnswer(one.toULongLong(), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QStringView::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (0.0, False))
    self.assertAnswer(other.toFloat(), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QStringView::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (0.0, False))
    self.assertAnswer(other.toDouble(), (0.0, False))

  def test_split(self) -> None:
    """What 'split' answers."""
    one, other = self.one, self.other
    #  QList<QStringView> QStringView::split(QStringView sep,
    #      Qt::SplitBehavior behavior, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.split(
            other,
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QList[QStringView](['Hello World']))
    self.assertAnswer(
        other.split(
            one,
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QList[QStringView](['abcdefgh']))
    self.assertAnswer(one.split(other), QList[QStringView](['Hello World']))
    self.assertAnswer(
        one.split(other, Qt.SplitBehavior.SkipEmptyParts),
        QList[QStringView](['Hello World']))
    #  QList<QStringView> QStringView::split(QChar sep, Qt::SplitBehavior
    #      behavior, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.split(
            QChar('l'),
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QList[QStringView](['He', 'o Wor', 'd']))
    self.assertAnswer(
        other.split(
            QChar('b'),
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QList[QStringView](['a', 'cdefgh']))
    self.assertAnswer(
        one.split(QChar('l')), QList[QStringView](['He', '', 'o Wor', 'd']))
    self.assertAnswer(
        one.split(QChar('l'), Qt.SplitBehavior.SkipEmptyParts),
        QList[QStringView](['He', 'o Wor', 'd']))
    #  QList<QStringView> QStringView::split(const QRegularExpression &sep,
    #      Qt::SplitBehavior behavior) const
    self.assertAnswer(
        one.split(
            QRegularExpression('l+(o)'), Qt.SplitBehavior.SkipEmptyParts),
        QList[QStringView](['He', ' World']))
    self.assertAnswer(
        other.split(
            QRegularExpression('[a-e]+'), Qt.SplitBehavior.SkipEmptyParts),
        QList[QStringView](['fgh']))
    self.assertAnswer(
        one.split(QRegularExpression('l+(o)')),
        QList[QStringView](['He', ' World']))

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringView::begin() const
    self.assertIsNotNone(one.begin())
    self.assertIsNotNone(other.begin())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringView::end() const
    self.assertIsNotNone(one.end())
    self.assertIsNotNone(other.end())

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringView::cbegin() const
    self.assertIsNotNone(one.cbegin())
    self.assertIsNotNone(other.cbegin())

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringView::cend() const
    self.assertIsNotNone(one.cend())
    self.assertIsNotNone(other.cend())

  def test_empty(self) -> None:
    """What 'empty' answers."""
    one, other = self.one, self.other
    #  bool QStringView::empty() const
    self.assertAnswer(one.empty(), False)
    self.assertAnswer(other.empty(), False)

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  QChar QStringView::front() const
    self.assertAnswer(one.front(), QChar('H'))
    self.assertAnswer(other.front(), QChar('a'))

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  QChar QStringView::back() const
    self.assertAnswer(one.back(), QChar('d'))
    self.assertAnswer(other.back(), QChar('h'))

  def test_max_size(self) -> None:
    """What 'max_size' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringView::max_size() const
    self.assertAnswer(one.max_size(), 4611686018427387902)
    self.assertAnswer(other.max_size(), 4611686018427387902)

  def test_const_begin(self) -> None:
    """What 'constBegin' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringView::constBegin() const
    self.assertIsNotNone(one.constBegin())
    self.assertIsNotNone(other.constBegin())

  def test_const_end(self) -> None:
    """What 'constEnd' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringView::constEnd() const
    self.assertIsNotNone(one.constEnd())
    self.assertIsNotNone(other.constEnd())

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QStringView::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QStringView::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringView::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 8)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QStringView &lhs, const QStringView &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == 'abcdefgh', True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QStringView &lhs, const QStringView &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != 'abcdefgh', False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QStringView &lhs, const QStringView &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < 'abcdefgh', False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QStringView &lhs, const QStringView &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > 'abcdefgh', False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QStringView &lhs, const QStringView &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= 'abcdefgh', True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QStringView &lhs, const QStringView &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= 'abcdefgh', True)

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  QChar QStringView::operator[](qsizetype n) const
    self.assertAnswer(one[2], QChar('l'))
    self.assertAnswer(other[3], QChar('d'))

  def test_made(self) -> None:
    """What a new QStringView answers."""
    #  QStringView::QStringView()
    made = QStringView()
    self.assertAnswer(made.toString(), '')
    self.assertAnswer(made.size(), 0)
    self.assertAnswer(made.toLatin1(), QByteArray(b''))
    self.assertAnswer(made.toUtf8(), QByteArray(b''))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b''))
    self.assertAnswer(made.toUcs4(), QList['quint32']([]))
    self.assertAnswer(made.trimmed(), '')
    self.assertAnswer(made.isUpper(), True)
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.empty(), True)
    self.assertAnswer(made.isNull(), True)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.length(), 0)

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QStringView::truncate(qsizetype n)
    one.truncate(2)
    self.assertAnswer(one.toString(), 'He')
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.toLatin1(), QByteArray(b'He'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'He'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'He'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([72, 101]))
    self.assertAnswer(one.trimmed(), 'He')
    self.assertAnswer(one.back(), QChar('e'))
    self.assertAnswer(one.length(), 2)
    other.truncate(3)
    self.assertAnswer(other.toString(), 'abc')
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.toLatin1(), QByteArray(b'abc'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abc'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abc'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 98, 99]))
    self.assertAnswer(other.trimmed(), 'abc')
    self.assertAnswer(other.back(), QChar('c'))
    self.assertAnswer(other.length(), 3)

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QStringView::chop(qsizetype n)
    one.chop(2)
    self.assertAnswer(one.toString(), 'Hello Wor')
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Wor'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Wor'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Wor'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 108, 108, 111, 32, 87, 111, 114]))
    self.assertAnswer(one.trimmed(), 'Hello Wor')
    self.assertAnswer(one.back(), QChar('r'))
    self.assertAnswer(one.length(), 9)
    other.chop(3)
    self.assertAnswer(other.toString(), 'abcde')
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcde'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcde'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcde'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([97, 98, 99, 100, 101]))
    self.assertAnswer(other.trimmed(), 'abcde')
    self.assertAnswer(other.back(), QChar('e'))
    self.assertAnswer(other.length(), 5)

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QStringView &QStringView::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), QStringView('llo World'))
    self.assertAnswer(one.toString(), 'llo World')
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.toLatin1(), QByteArray(b'llo World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'llo World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'llo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(one.trimmed(), 'llo World')
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.length(), 9)
    self.assertAnswer(other.slice(3), QStringView('defgh'))
    self.assertAnswer(other.toString(), 'defgh')
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.toLatin1(), QByteArray(b'defgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'defgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'defgh'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([100, 101, 102, 103, 104]))
    self.assertAnswer(other.trimmed(), 'defgh')
    self.assertAnswer(other.front(), QChar('d'))
    self.assertAnswer(other.length(), 5)
    #  QStringView &QStringView::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), QStringView('o W'))
    self.assertAnswer(one.toString(), 'o W')
    self.assertAnswer(one.size(), 3)
    self.assertAnswer(one.toLatin1(), QByteArray(b'o W'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'o W'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'o W'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([111, 32, 87]))
    self.assertAnswer(one.trimmed(), 'o W')
    self.assertAnswer(one.front(), QChar('o'))
    self.assertAnswer(one.back(), QChar('W'))
    self.assertAnswer(one.length(), 3)
