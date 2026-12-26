"""
TestQString asks each function of QString what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QChar
from cutienator.QtCore import QLatin1String, QList, QRegularExpression
from cutienator.QtCore import QString, QStringList, Qt

from tests.charon_test import CharonTest


class TestQString(CharonTest):
  """The functions of QString."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QString('Hello World')
    self.other = QString('abcdefgh')

  def test_max_size(self) -> None:
    """What 'maxSize' answers."""
    #  qsizetype QString::maxSize()
    self.assertAnswer(QString.maxSize(), 4611686018427387894)

  def test_from_latin1(self) -> None:
    """What 'fromLatin1' answers."""
    #  QString QString::fromLatin1(QByteArrayView ba)
    self.assertAnswer(
        QString.fromLatin1(QByteArrayView(b'Hello World')), 'Hello World')
    self.assertAnswer(
        QString.fromLatin1(QByteArrayView(b'abcdefgh')), 'abcdefgh')

  def test_from_utf8(self) -> None:
    """What 'fromUtf8' answers."""
    #  QString QString::fromUtf8(QByteArrayView utf8)
    self.assertAnswer(
        QString.fromUtf8(QByteArrayView(b'Hello World')), 'Hello World')
    self.assertAnswer(
        QString.fromUtf8(QByteArrayView(b'abcdefgh')), 'abcdefgh')

  def test_from_local8_bit(self) -> None:
    """What 'fromLocal8Bit' answers."""
    #  QString QString::fromLocal8Bit(QByteArrayView ba)
    self.assertAnswer(
        QString.fromLocal8Bit(QByteArrayView(b'Hello World')), 'Hello World')
    self.assertAnswer(
        QString.fromLocal8Bit(QByteArrayView(b'abcdefgh')), 'abcdefgh')

  def test_number(self) -> None:
    """What 'number' answers."""
    #  QString QString::number(qlonglong a0, int base)
    self.assertAnswer(QString.number(2, 2), '10')
    self.assertAnswer(QString.number(3, 3), '10')
    self.assertAnswer(QString.number(2), '2')
    #  QString QString::number(double a0, char format, int precision)
    self.assertAnswer(QString.number(1.5, 'l', 2), '1.50')
    self.assertAnswer(QString.number(0.25, 'b', 3), '0.250')
    self.assertAnswer(QString.number(1.5), '1.5')
    self.assertAnswer(QString.number(1.5, 'l'), '1.500000')

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::size() const
    self.assertAnswer(one.size(), 11)
    self.assertAnswer(other.size(), 8)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::count() const
    self.assertAnswer(one.count(), 11)
    self.assertAnswer(other.count(), 8)
    #  qsizetype QString::count(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.count(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 3)
    self.assertAnswer(
        other.count(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.count(QChar('l')), 3)
    #  qsizetype QString::count(const QString &s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(one.count(other, Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(other.count(one, Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(one.count(other), 0)
    #  qsizetype QString::count(const QRegularExpression &re) const
    self.assertAnswer(one.count(QRegularExpression('l+(o)')), 2)
    self.assertAnswer(other.count(QRegularExpression('[a-e]+')), 5)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 8)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QString::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)

  def test_capacity(self) -> None:
    """What 'capacity' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::capacity() const
    self.assertAnswer(one.capacity(), 11)
    self.assertAnswer(other.capacity(), 8)

  def test_unicode(self) -> None:
    """What 'unicode' answers."""
    one, other = self.one, self.other
    #  const QChar *QString::unicode() const
    self.assertIsNotNone(one.unicode())
    self.assertIsNotNone(other.unicode())

  def test_const_data(self) -> None:
    """What 'constData' answers."""
    one, other = self.one, self.other
    #  const QChar *QString::constData() const
    self.assertIsNotNone(one.constData())
    self.assertIsNotNone(other.constData())

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other = self.one, self.other
    #  bool QString::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  const QChar QString::at(qsizetype i) const
    self.assertAnswer(one.at(2), QChar('l'))
    self.assertAnswer(other.at(3), QChar('d'))

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  QChar QString::front() const
    self.assertAnswer(one.front(), QChar('H'))
    self.assertAnswer(other.front(), QChar('a'))

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  QChar QString::back() const
    self.assertAnswer(one.back(), QChar('d'))
    self.assertAnswer(other.back(), QChar('h'))

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::indexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), 2)
    self.assertAnswer(
        other.indexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf(QChar('l')), 2)
    self.assertAnswer(one.indexOf(QChar('l'), 2), 2)
    #  qsizetype QString::indexOf(QLatin1StringView s, qsizetype from,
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
    #  qsizetype QString::indexOf(const QString &s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(other, 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.indexOf(one, 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf(other), -1)
    self.assertAnswer(one.indexOf(other, 2), -1)
    #  qsizetype QString::indexOf(const QRegularExpression &re, qsizetype
    #      from, QRegularExpressionMatch *rmatch) const
    rmatch = QRegularExpression('l+(o)').match('Hello World')
    self.assertAnswer(one.indexOf(QRegularExpression('l+(o)'), 2, rmatch), 2)
    rmatch = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')
    self.assertAnswer(
        other.indexOf(QRegularExpression('[a-e]+'), 3, rmatch), 3)
    self.assertAnswer(one.indexOf(QRegularExpression('l+(o)')), 2)
    self.assertAnswer(one.indexOf(QRegularExpression('l+(o)'), 2), 2)

  def test_last_index_of(self) -> None:
    """What 'lastIndexOf' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::lastIndexOf(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 9)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.lastIndexOf(QChar('l')), 9)
    #  qsizetype QString::lastIndexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), 2)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive),
        1)
    self.assertAnswer(one.lastIndexOf(QChar('l'), 2), 2)
    #  qsizetype QString::lastIndexOf(QLatin1StringView s,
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
    #  qsizetype QString::lastIndexOf(QLatin1StringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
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
    #  qsizetype QString::lastIndexOf(const QString &s, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.lastIndexOf(other, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.lastIndexOf(one, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.lastIndexOf(other), -1)
    #  qsizetype QString::lastIndexOf(const QString &s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(other, 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.lastIndexOf(one, 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.lastIndexOf(other, 2), -1)
    #  qsizetype QString::lastIndexOf(const QRegularExpression &re, qsizetype
    #      from, QRegularExpressionMatch *rmatch) const
    rmatch = QRegularExpression('l+(o)').match('Hello World')
    self.assertAnswer(
        one.lastIndexOf(QRegularExpression('l+(o)'), 2, rmatch), 2)
    rmatch = QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')
    self.assertAnswer(
        other.lastIndexOf(QRegularExpression('[a-e]+'), 3, rmatch), 0)
    self.assertAnswer(one.lastIndexOf(QRegularExpression('l+(o)'), 2), 2)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QString::contains(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains(QChar('b'), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.contains(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(one.contains(QChar('l')), True)
    #  bool QString::contains(const QString &s, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.contains(other, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(one, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.contains(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.contains(other), False)
    #  bool QString::contains(QLatin1StringView s, Qt::CaseSensitivity cs)
    #      const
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
    #  bool QString::contains(const QRegularExpression &re,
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

  def test_section(self) -> None:
    """What 'section' answers."""
    one, other = self.one, self.other
    #  QString QString::section(QChar sep, qsizetype start, qsizetype end,
    #      SectionFlags flags) const
    self.assertAnswer(
        one.section(QChar('l'), 2, 3, QString.SectionFlags.SectionSkipEmpty),
        'd')
    self.assertAnswer(
        other.section(
            QChar('b'),
            3,
            5,
            QString.SectionFlags.SectionCaseInsensitiveSeps),
        '')
    self.assertAnswer(one.section(QChar('l'), 2), 'o World')
    self.assertAnswer(one.section(QChar('l'), 2, 3), 'o World')
    #  QString QString::section(const QString &in_sep, qsizetype start,
    #      qsizetype end, SectionFlags flags) const
    self.assertAnswer(
        one.section(other, 2, 3, QString.SectionFlags.SectionSkipEmpty), '')
    self.assertAnswer(
        other.section(
            one, 3, 5, QString.SectionFlags.SectionCaseInsensitiveSeps),
        '')
    self.assertAnswer(one.section(other, 2), '')
    self.assertAnswer(one.section(other, 2, 3), '')
    #  QString QString::section(const QRegularExpression &re, qsizetype
    #      start, qsizetype end, SectionFlags flags) const
    self.assertAnswer(
        one.section(
            QRegularExpression('l+(o)'),
            2,
            3,
            QString.SectionFlags.SectionSkipEmpty),
        '')
    self.assertAnswer(
        other.section(
            QRegularExpression('[a-e]+'),
            3,
            5,
            QString.SectionFlags.SectionCaseInsensitiveSeps),
        '')
    self.assertAnswer(one.section(QRegularExpression('l+(o)'), 2), '')
    self.assertAnswer(one.section(QRegularExpression('l+(o)'), 2, 3), '')

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QString QString::left(qsizetype n) const
    self.assertAnswer(one.left(2), 'He')
    self.assertAnswer(other.left(3), 'abc')

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QString QString::right(qsizetype n) const
    self.assertAnswer(one.right(2), 'ld')
    self.assertAnswer(other.right(3), 'fgh')

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QString QString::mid(qsizetype position, qsizetype n) const
    self.assertAnswer(one.mid(2, 3), 'llo')
    self.assertAnswer(other.mid(3, 5), 'defgh')
    self.assertAnswer(one.mid(2), 'llo World')

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  QString QString::first(qsizetype n) const
    self.assertAnswer(one.first(2), 'He')
    self.assertAnswer(other.first(3), 'abc')

  def test_last(self) -> None:
    """What 'last' answers."""
    one, other = self.one, self.other
    #  QString QString::last(qsizetype n) const
    self.assertAnswer(one.last(2), 'ld')
    self.assertAnswer(other.last(3), 'fgh')

  def test_sliced(self) -> None:
    """What 'sliced' answers."""
    one, other = self.one, self.other
    #  QString QString::sliced(qsizetype pos) const
    self.assertAnswer(one.sliced(2), 'llo World')
    self.assertAnswer(other.sliced(3), 'defgh')
    #  QString QString::sliced(qsizetype pos, qsizetype n) const
    self.assertAnswer(one.sliced(2, 3), 'llo')
    self.assertAnswer(other.sliced(3, 5), 'defgh')

  def test_chopped(self) -> None:
    """What 'chopped' answers."""
    one, other = self.one, self.other
    #  QString QString::chopped(qsizetype n) const
    self.assertAnswer(one.chopped(2), 'Hello Wor')
    self.assertAnswer(other.chopped(3), 'abcde')

  def test_starts_with(self) -> None:
    """What 'startsWith' answers."""
    one, other = self.one, self.other
    #  bool QString::startsWith(const QString &s, Qt::CaseSensitivity cs)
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
    #  bool QString::startsWith(QLatin1StringView s, Qt::CaseSensitivity cs)
    #      const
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
    #  bool QString::startsWith(QChar c, Qt::CaseSensitivity cs) const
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
    self.assertAnswer(one.startsWith(QChar('l')), False)

  def test_ends_with(self) -> None:
    """What 'endsWith' answers."""
    one, other = self.one, self.other
    #  bool QString::endsWith(const QString &s, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.endsWith(other, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(one, Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.endsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.endsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.endsWith(other), False)
    #  bool QString::endsWith(QLatin1StringView s, Qt::CaseSensitivity cs)
    #      const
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
    #  bool QString::endsWith(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.endsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(QChar('b'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.endsWith(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(one.endsWith(QChar('l')), False)

  def test_is_upper(self) -> None:
    """What 'isUpper' answers."""
    one, other = self.one, self.other
    #  bool QString::isUpper() const
    self.assertAnswer(one.isUpper(), False)
    self.assertAnswer(other.isUpper(), False)

  def test_is_lower(self) -> None:
    """What 'isLower' answers."""
    one, other = self.one, self.other
    #  bool QString::isLower() const
    self.assertAnswer(one.isLower(), False)
    self.assertAnswer(other.isLower(), True)

  def test_left_justified(self) -> None:
    """What 'leftJustified' answers."""
    one, other = self.one, self.other
    #  QString QString::leftJustified(qsizetype width, QChar fill, bool
    #      trunc) const
    self.assertAnswer(one.leftJustified(2, QChar('l'), True), 'He')
    self.assertAnswer(other.leftJustified(3, QChar('b'), False), 'abcdefgh')
    self.assertAnswer(one.leftJustified(2), 'Hello World')
    self.assertAnswer(one.leftJustified(2, QChar('l')), 'Hello World')

  def test_right_justified(self) -> None:
    """What 'rightJustified' answers."""
    one, other = self.one, self.other
    #  QString QString::rightJustified(qsizetype width, QChar fill, bool
    #      trunc) const
    self.assertAnswer(one.rightJustified(2, QChar('l'), True), 'He')
    self.assertAnswer(other.rightJustified(3, QChar('b'), False), 'abcdefgh')
    self.assertAnswer(one.rightJustified(2), 'Hello World')
    self.assertAnswer(one.rightJustified(2, QChar('l')), 'Hello World')

  def test_to_lower(self) -> None:
    """What 'toLower' answers."""
    one, other = self.one, self.other
    #  QString QString::toLower() const
    self.assertAnswer(one.toLower(), 'hello world')
    self.assertAnswer(other.toLower(), 'abcdefgh')

  def test_to_upper(self) -> None:
    """What 'toUpper' answers."""
    one, other = self.one, self.other
    #  QString QString::toUpper() const
    self.assertAnswer(one.toUpper(), 'HELLO WORLD')
    self.assertAnswer(other.toUpper(), 'ABCDEFGH')

  def test_to_case_folded(self) -> None:
    """What 'toCaseFolded' answers."""
    one, other = self.one, self.other
    #  QString QString::toCaseFolded() const
    self.assertAnswer(one.toCaseFolded(), 'hello world')
    self.assertAnswer(other.toCaseFolded(), 'abcdefgh')

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other = self.one, self.other
    #  QString QString::trimmed() const
    self.assertAnswer(one.trimmed(), 'Hello World')
    self.assertAnswer(other.trimmed(), 'abcdefgh')

  def test_simplified(self) -> None:
    """What 'simplified' answers."""
    one, other = self.one, self.other
    #  QString QString::simplified() const
    self.assertAnswer(one.simplified(), 'Hello World')
    self.assertAnswer(other.simplified(), 'abcdefgh')

  def test_to_html_escaped(self) -> None:
    """What 'toHtmlEscaped' answers."""
    one, other = self.one, self.other
    #  QString QString::toHtmlEscaped() const
    self.assertAnswer(one.toHtmlEscaped(), 'Hello World')
    self.assertAnswer(other.toHtmlEscaped(), 'abcdefgh')

  def test_split(self) -> None:
    """What 'split' answers."""
    one, other = self.one, self.other
    #  QStringList QString::split(const QString &sep, Qt::SplitBehavior
    #      behavior, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.split(
            other,
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QStringList(['Hello World']))
    self.assertAnswer(
        other.split(
            one,
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QStringList(['abcdefgh']))
    self.assertAnswer(one.split(other), QStringList(['Hello World']))
    self.assertAnswer(
        one.split(other, Qt.SplitBehavior.SkipEmptyParts),
        QStringList(['Hello World']))
    #  QStringList QString::split(QChar sep, Qt::SplitBehavior behavior,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.split(
            QChar('l'),
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QStringList(['He', 'o Wor', 'd']))
    self.assertAnswer(
        other.split(
            QChar('b'),
            Qt.SplitBehavior.SkipEmptyParts,
            Qt.CaseSensitivity.CaseSensitive),
        QStringList(['a', 'cdefgh']))
    self.assertAnswer(
        one.split(QChar('l')), QStringList(['He', '', 'o Wor', 'd']))
    self.assertAnswer(
        one.split(QChar('l'), Qt.SplitBehavior.SkipEmptyParts),
        QStringList(['He', 'o Wor', 'd']))
    #  QStringList QString::split(const QRegularExpression &sep,
    #      Qt::SplitBehavior behavior) const
    self.assertAnswer(
        one.split(
            QRegularExpression('l+(o)'), Qt.SplitBehavior.SkipEmptyParts),
        QStringList(['He', ' World']))
    self.assertAnswer(
        other.split(
            QRegularExpression('[a-e]+'), Qt.SplitBehavior.SkipEmptyParts),
        QStringList(['fgh']))
    self.assertAnswer(
        one.split(QRegularExpression('l+(o)')),
        QStringList(['He', ' World']))

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other = self.one, self.other
    #  QString QString::normalized(NormalizationForm mode,
    #      QChar::UnicodeVersion version) const
    self.assertAnswer(
        one.normalized(
            QString.NormalizationForm.NormalizationForm_C,
            QChar.UnicodeVersion.Unicode_1_1),
        'Hello World')
    self.assertAnswer(
        other.normalized(
            QString.NormalizationForm.NormalizationForm_KC,
            QChar.UnicodeVersion.Unicode_17_0),
        'abcdefgh')
    self.assertAnswer(
        one.normalized(QString.NormalizationForm.NormalizationForm_C),
        'Hello World')

  def test_repeated(self) -> None:
    """What 'repeated' answers."""
    one, other = self.one, self.other
    #  QString QString::repeated(qsizetype times) const
    self.assertAnswer(one.repeated(2), 'Hello WorldHello World')
    self.assertAnswer(other.repeated(3), 'abcdefghabcdefghabcdefgh')

  def test_null_terminated(self) -> None:
    """What 'nullTerminated' answers."""
    one, other = self.one, self.other
    #  QString QString::nullTerminated() const
    self.assertAnswer(one.nullTerminated(), 'Hello World')
    self.assertAnswer(other.nullTerminated(), 'abcdefgh')

  def test_to_latin1(self) -> None:
    """What 'toLatin1' answers."""
    one, other = self.one, self.other
    #  QByteArray QString::toLatin1() const
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcdefgh'))

  def test_to_utf8(self) -> None:
    """What 'toUtf8' answers."""
    one, other = self.one, self.other
    #  QByteArray QString::toUtf8() const
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcdefgh'))

  def test_to_local8_bit(self) -> None:
    """What 'toLocal8Bit' answers."""
    one, other = self.one, self.other
    #  QByteArray QString::toLocal8Bit() const
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello World'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcdefgh'))

  def test_to_ucs4(self) -> None:
    """What 'toUcs4' answers."""
    one, other = self.one, self.other
    #  QList<uint> QString::toUcs4() const
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104]))

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QString::compare(const QString &s, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        self.sign(one.compare(other, Qt.CaseSensitivity.CaseSensitive)), -1)
    self.assertAnswer(
        self.sign(other.compare(one, Qt.CaseSensitivity.CaseSensitive)), 1)
    self.assertAnswer(self.sign(one.compare(other)), -1)
    #  int QString::compare(QLatin1StringView other, Qt::CaseSensitivity cs)
    #      const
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
    #  int QString::compare(QChar ch, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        self.sign(one.compare(QChar('l'), Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            other.compare(QChar('b'), Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(self.sign(one.compare(QChar('l'))), -1)
    #  int QString::compare(const QString &s1, const QString &s2,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        self.sign(
            QString.compare(other, other, Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(
            QString.compare(one, one, Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(self.sign(QString.compare(other, other)), 0)
    #  int QString::compare(const QString &s1, QLatin1StringView s2,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        self.sign(
            QString.compare(
                other,
                QLatin1String('Hello World'),
                Qt.CaseSensitivity.CaseSensitive)),
        1)
    self.assertAnswer(
        self.sign(
            QString.compare(
                one,
                QLatin1String('abcdefgh'),
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(QString.compare(other, QLatin1String('Hello World'))), 1)
    #  int QString::compare(QLatin1StringView s1, const QString &s2,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        self.sign(
            QString.compare(
                QLatin1String('Hello World'),
                other,
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            QString.compare(
                QLatin1String('abcdefgh'),
                one,
                Qt.CaseSensitivity.CaseSensitive)),
        1)
    self.assertAnswer(
        self.sign(QString.compare(QLatin1String('Hello World'), other)), -1)

  def test_locale_aware_compare(self) -> None:
    """What 'localeAwareCompare' answers."""
    one, other = self.one, self.other
    #  int QString::localeAwareCompare(const QString &s1, const QString &s2)
    self.assertAnswer(self.sign(QString.localeAwareCompare(other, other)), 0)
    self.assertAnswer(self.sign(QString.localeAwareCompare(one, one)), 0)

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QString::toShort(bool *ok, int base) const
    self.assertAnswer(one.toShort(2), (0, False))
    self.assertAnswer(other.toShort(3), (0, False))
    self.assertAnswer(one.toShort(), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QString::toUShort(bool *ok, int base) const
    self.assertAnswer(one.toUShort(2), (0, False))
    self.assertAnswer(other.toUShort(3), (0, False))
    self.assertAnswer(one.toUShort(), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QString::toInt(bool *ok, int base) const
    self.assertAnswer(one.toInt(2), (0, False))
    self.assertAnswer(other.toInt(3), (0, False))
    self.assertAnswer(one.toInt(), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QString::toUInt(bool *ok, int base) const
    self.assertAnswer(one.toUInt(2), (0, False))
    self.assertAnswer(other.toUInt(3), (0, False))
    self.assertAnswer(one.toUInt(), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QString::toLong(bool *ok, int base) const
    self.assertAnswer(one.toLong(2), (0, False))
    self.assertAnswer(other.toLong(3), (0, False))
    self.assertAnswer(one.toLong(), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QString::toULong(bool *ok, int base) const
    self.assertAnswer(one.toULong(2), (0, False))
    self.assertAnswer(other.toULong(3), (0, False))
    self.assertAnswer(one.toULong(), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QString::toLongLong(bool *ok, int base) const
    self.assertAnswer(one.toLongLong(2), (0, False))
    self.assertAnswer(other.toLongLong(3), (0, False))
    self.assertAnswer(one.toLongLong(), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QString::toULongLong(bool *ok, int base) const
    self.assertAnswer(one.toULongLong(2), (0, False))
    self.assertAnswer(other.toULongLong(3), (0, False))
    self.assertAnswer(one.toULongLong(), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QString::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (0.0, False))
    self.assertAnswer(other.toFloat(), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QString::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (0.0, False))
    self.assertAnswer(other.toDouble(), (0.0, False))

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other = self.one, self.other
    #  const_iterator QString::cbegin() const
    self.assertIsNotNone(one.cbegin())
    self.assertIsNotNone(other.cbegin())

  def test_const_begin(self) -> None:
    """What 'constBegin' answers."""
    one, other = self.one, self.other
    #  const_iterator QString::constBegin() const
    self.assertIsNotNone(one.constBegin())
    self.assertIsNotNone(other.constBegin())

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other = self.one, self.other
    #  const_iterator QString::cend() const
    self.assertIsNotNone(one.cend())
    self.assertIsNotNone(other.cend())

  def test_const_end(self) -> None:
    """What 'constEnd' answers."""
    one, other = self.one, self.other
    #  const_iterator QString::constEnd() const
    self.assertIsNotNone(one.constEnd())
    self.assertIsNotNone(other.constEnd())

  def test_max_size(self) -> None:
    """What 'max_size' answers."""
    one, other = self.one, self.other
    #  qsizetype QString::max_size() const
    self.assertAnswer(one.max_size(), 4611686018427387894)
    self.assertAnswer(other.max_size(), 4611686018427387894)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QString::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)

  def test_is_right_to_left(self) -> None:
    """What 'isRightToLeft' answers."""
    one, other = self.one, self.other
    #  bool QString::isRightToLeft() const
    self.assertAnswer(one.isRightToLeft(), False)
    self.assertAnswer(other.isRightToLeft(), False)

  def test_is_valid_utf16(self) -> None:
    """What 'isValidUtf16' answers."""
    one, other = self.one, self.other
    #  bool QString::isValidUtf16() const
    self.assertAnswer(one.isValidUtf16(), True)
    self.assertAnswer(other.isValidUtf16(), True)

  def test_set_num(self) -> None:
    """What 'setNum' answers."""
    one, other = self.one, self.other
    #  QString &QString::setNum(qlonglong a0, int base)
    self.assertAnswer(one.setNum(2, 2), '10')
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(one.capacity(), 2)
    self.assertAnswer(one.front(), QChar('1'))
    self.assertAnswer(one.back(), QChar('0'))
    self.assertAnswer(one.isUpper(), True)
    self.assertAnswer(one.isLower(), True)
    self.assertAnswer(one.toLower(), '10')
    self.assertAnswer(one.toUpper(), '10')
    self.assertAnswer(one.toCaseFolded(), '10')
    self.assertAnswer(one.trimmed(), '10')
    self.assertAnswer(one.simplified(), '10')
    self.assertAnswer(one.toHtmlEscaped(), '10')
    self.assertAnswer(one.nullTerminated(), '10')
    self.assertAnswer(one.toLatin1(), QByteArray(b'10'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'10'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'10'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([49, 48]))
    self.assertAnswer(other.setNum(3, 3), '10')
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.length(), 2)
    self.assertAnswer(other.capacity(), 2)
    self.assertAnswer(other.front(), QChar('1'))
    self.assertAnswer(other.back(), QChar('0'))
    self.assertAnswer(other.isUpper(), True)
    self.assertAnswer(other.toLower(), '10')
    self.assertAnswer(other.toUpper(), '10')
    self.assertAnswer(other.toCaseFolded(), '10')
    self.assertAnswer(other.trimmed(), '10')
    self.assertAnswer(other.simplified(), '10')
    self.assertAnswer(other.toHtmlEscaped(), '10')
    self.assertAnswer(other.nullTerminated(), '10')
    self.assertAnswer(other.toLatin1(), QByteArray(b'10'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'10'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'10'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([49, 48]))
    self.assertAnswer(one.setNum(2), '2')
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.length(), 1)
    self.assertAnswer(one.capacity(), 1)
    self.assertAnswer(one.front(), QChar('2'))
    self.assertAnswer(one.back(), QChar('2'))
    self.assertAnswer(one.toLower(), '2')
    self.assertAnswer(one.toUpper(), '2')
    self.assertAnswer(one.toCaseFolded(), '2')
    self.assertAnswer(one.trimmed(), '2')
    self.assertAnswer(one.simplified(), '2')
    self.assertAnswer(one.toHtmlEscaped(), '2')
    self.assertAnswer(one.nullTerminated(), '2')
    self.assertAnswer(one.toLatin1(), QByteArray(b'2'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'2'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'2'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([50]))
    #  QString &QString::setNum(double a0, char format, int precision)
    self.assertAnswer(one.setNum(1.5, 'l', 2), '1.50')
    self.assertAnswer(one.size(), 4)
    self.assertAnswer(one.count(), 4)
    self.assertAnswer(one.length(), 4)
    self.assertAnswer(one.capacity(), 4)
    self.assertAnswer(one.front(), QChar('1'))
    self.assertAnswer(one.back(), QChar('0'))
    self.assertAnswer(one.toLower(), '1.50')
    self.assertAnswer(one.toUpper(), '1.50')
    self.assertAnswer(one.toCaseFolded(), '1.50')
    self.assertAnswer(one.trimmed(), '1.50')
    self.assertAnswer(one.simplified(), '1.50')
    self.assertAnswer(one.toHtmlEscaped(), '1.50')
    self.assertAnswer(one.nullTerminated(), '1.50')
    self.assertAnswer(one.toLatin1(), QByteArray(b'1.50'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'1.50'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'1.50'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([49, 46, 53, 48]))
    self.assertAnswer(other.setNum(0.25, 'b', 3), '0.250')
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.count(), 5)
    self.assertAnswer(other.length(), 5)
    self.assertAnswer(other.capacity(), 5)
    self.assertAnswer(other.front(), QChar('0'))
    self.assertAnswer(other.toLower(), '0.250')
    self.assertAnswer(other.toUpper(), '0.250')
    self.assertAnswer(other.toCaseFolded(), '0.250')
    self.assertAnswer(other.trimmed(), '0.250')
    self.assertAnswer(other.simplified(), '0.250')
    self.assertAnswer(other.toHtmlEscaped(), '0.250')
    self.assertAnswer(other.nullTerminated(), '0.250')
    self.assertAnswer(other.toLatin1(), QByteArray(b'0.250'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'0.250'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'0.250'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([48, 46, 50, 53, 48]))
    self.assertAnswer(one.setNum(1.5), '1.5')
    self.assertAnswer(one.size(), 3)
    self.assertAnswer(one.count(), 3)
    self.assertAnswer(one.length(), 3)
    self.assertAnswer(one.capacity(), 3)
    self.assertAnswer(one.back(), QChar('5'))
    self.assertAnswer(one.toLower(), '1.5')
    self.assertAnswer(one.toUpper(), '1.5')
    self.assertAnswer(one.toCaseFolded(), '1.5')
    self.assertAnswer(one.trimmed(), '1.5')
    self.assertAnswer(one.simplified(), '1.5')
    self.assertAnswer(one.toHtmlEscaped(), '1.5')
    self.assertAnswer(one.nullTerminated(), '1.5')
    self.assertAnswer(one.toLatin1(), QByteArray(b'1.5'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'1.5'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'1.5'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([49, 46, 53]))
    self.assertAnswer(one.setNum(1.5, 'l'), '1.500000')
    self.assertAnswer(one.size(), 8)
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.length(), 8)
    self.assertAnswer(one.capacity(), 8)
    self.assertAnswer(one.back(), QChar('0'))
    self.assertAnswer(one.toLower(), '1.500000')
    self.assertAnswer(one.toUpper(), '1.500000')
    self.assertAnswer(one.toCaseFolded(), '1.500000')
    self.assertAnswer(one.trimmed(), '1.500000')
    self.assertAnswer(one.simplified(), '1.500000')
    self.assertAnswer(one.toHtmlEscaped(), '1.500000')
    self.assertAnswer(one.nullTerminated(), '1.500000')
    self.assertAnswer(one.toLatin1(), QByteArray(b'1.500000'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'1.500000'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'1.500000'))
    self.assertAnswer(
        one.toUcs4(), QList['quint32']([49, 46, 53, 48, 48, 48, 48, 48]))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QString &lhs, const QString &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == 'abcdefgh', True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QString &lhs, const QString &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != 'abcdefgh', False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QString &lhs, const QString &rhs)
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < 'abcdefgh', False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QString &lhs, const QString &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > 'abcdefgh', False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QString &lhs, const QString &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= 'abcdefgh', True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QString &lhs, const QString &rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= 'abcdefgh', True)

  def test_getitem(self) -> None:
    """What 'operator[]' answers."""
    one, other = self.one, self.other
    #  const QChar QString::operator[](qsizetype i) const
    self.assertAnswer(one[2], QChar('l'))
    self.assertAnswer(other[3], QChar('d'))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QString &QString::operator+=(const QString &s)
    one += other
    self.assertAnswer(one.size(), 19)
    self.assertAnswer(one.count(), 19)
    self.assertAnswer(one.length(), 19)
    self.assertAnswer(one.capacity(), 23)
    self.assertAnswer(one.back(), QChar('h'))
    self.assertAnswer(one.toLower(), 'hello worldabcdefgh')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDABCDEFGH')
    self.assertAnswer(one.toCaseFolded(), 'hello worldabcdefgh')
    self.assertAnswer(one.trimmed(), 'Hello Worldabcdefgh')
    self.assertAnswer(one.simplified(), 'Hello Worldabcdefgh')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worldabcdefgh')
    self.assertAnswer(one.nullTerminated(), 'Hello Worldabcdefgh')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worldabcdefgh'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worldabcdefgh'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Worldabcdefgh'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    other += one
    self.assertAnswer(other.size(), 27)
    self.assertAnswer(other.count(), 27)
    self.assertAnswer(other.length(), 27)
    self.assertAnswer(other.capacity(), 55)
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'abcdefghhello worldabcdefgh')
    self.assertAnswer(other.toUpper(), 'ABCDEFGHHELLO WORLDABCDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'abcdefghhello worldabcdefgh')
    self.assertAnswer(other.trimmed(), 'abcdefghHello Worldabcdefgh')
    self.assertAnswer(other.simplified(), 'abcdefghHello Worldabcdefgh')
    self.assertAnswer(other.toHtmlEscaped(), 'abcdefghHello Worldabcdefgh')
    self.assertAnswer(other.nullTerminated(), 'abcdefghHello Worldabcdefgh')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'abcdefghHello Worldabcdefgh'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'abcdefghHello Worldabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'abcdefghHello Worldabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::operator+=(QChar c)
    one += QChar('l')
    self.assertAnswer(one.size(), 20)
    self.assertAnswer(one.count(), 20)
    self.assertAnswer(one.length(), 20)
    self.assertAnswer(one.back(), QChar('l'))
    self.assertAnswer(one.toLower(), 'hello worldabcdefghl')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDABCDEFGHL')
    self.assertAnswer(one.toCaseFolded(), 'hello worldabcdefghl')
    self.assertAnswer(one.trimmed(), 'Hello Worldabcdefghl')
    self.assertAnswer(one.simplified(), 'Hello Worldabcdefghl')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worldabcdefghl')
    self.assertAnswer(one.nullTerminated(), 'Hello Worldabcdefghl')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worldabcdefghl'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worldabcdefghl'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Worldabcdefghl'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108]))
    other += QChar('b')
    self.assertAnswer(other.size(), 28)
    self.assertAnswer(other.count(), 28)
    self.assertAnswer(other.length(), 28)
    self.assertAnswer(other.back(), QChar('b'))
    self.assertAnswer(other.toLower(), 'abcdefghhello worldabcdefghb')
    self.assertAnswer(other.toUpper(), 'ABCDEFGHHELLO WORLDABCDEFGHB')
    self.assertAnswer(other.toCaseFolded(), 'abcdefghhello worldabcdefghb')
    self.assertAnswer(other.trimmed(), 'abcdefghHello Worldabcdefghb')
    self.assertAnswer(other.simplified(), 'abcdefghHello Worldabcdefghb')
    self.assertAnswer(other.toHtmlEscaped(), 'abcdefghHello Worldabcdefghb')
    self.assertAnswer(other.nullTerminated(), 'abcdefghHello Worldabcdefghb')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'abcdefghHello Worldabcdefghb'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'abcdefghHello Worldabcdefghb'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'abcdefghHello Worldabcdefghb'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))
    #  QString &QString::operator+=(const QString &s)
    one += other
    self.assertAnswer(one.size(), 48)
    self.assertAnswer(one.count(), 48)
    self.assertAnswer(one.length(), 48)
    self.assertAnswer(one.capacity(), 55)
    self.assertAnswer(one.back(), QChar('b'))
    self.assertAnswer(
        one.toLower(), 'hello worldabcdefghlabcdefghhello worldabcdefghb')
    self.assertAnswer(
        one.toUpper(), 'HELLO WORLDABCDEFGHLABCDEFGHHELLO WORLDABCDEFGHB')
    self.assertAnswer(
        one.toCaseFolded(),
        'hello worldabcdefghlabcdefghhello worldabcdefghb')
    self.assertAnswer(
        one.trimmed(), 'Hello WorldabcdefghlabcdefghHello Worldabcdefghb')
    self.assertAnswer(
        one.simplified(), 'Hello WorldabcdefghlabcdefghHello Worldabcdefghb')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'Hello WorldabcdefghlabcdefghHello Worldabcdefghb')
    self.assertAnswer(
        one.nullTerminated(),
        'Hello WorldabcdefghlabcdefghHello Worldabcdefghb')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(b'Hello WorldabcdefghlabcdefghHello Worldabcdefghb'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(b'Hello WorldabcdefghlabcdefghHello Worldabcdefghb'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(b'Hello WorldabcdefghlabcdefghHello Worldabcdefghb'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))
    other += one
    self.assertAnswer(other.size(), 76)
    self.assertAnswer(other.count(), 76)
    self.assertAnswer(other.length(), 76)
    self.assertAnswer(other.capacity(), 119)
    self.assertAnswer(
        other.toLower(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghb')
    self.assertAnswer(
        other.toUpper(),
        'ABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLDABCDEFGHLABCDEFGHHELLO WORL'
        'DABCDEFGHB')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghb')
    self.assertAnswer(
        other.trimmed(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghb')
    self.assertAnswer(
        other.simplified(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghb')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghb')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghb')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghb'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghb'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghb'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))
    #  QString &QString::operator+=(QLatin1StringView s)
    one += QLatin1String('Hello World')
    self.assertAnswer(one.size(), 59)
    self.assertAnswer(one.count(), 59)
    self.assertAnswer(one.length(), 59)
    self.assertAnswer(one.capacity(), 119)
    self.assertAnswer(one.back(), QChar('d'))
    self.assertAnswer(
        one.toLower(),
        'hello worldabcdefghlabcdefghhello worldabcdefghbhello world')
    self.assertAnswer(
        one.toUpper(),
        'HELLO WORLDABCDEFGHLABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(),
        'hello worldabcdefghlabcdefghhello worldabcdefghbhello world')
    self.assertAnswer(
        one.trimmed(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World')
    self.assertAnswer(
        one.simplified(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World')
    self.assertAnswer(
        one.nullTerminated(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    other += QLatin1String('abcdefgh')
    self.assertAnswer(other.size(), 84)
    self.assertAnswer(other.count(), 84)
    self.assertAnswer(other.length(), 84)
    self.assertAnswer(other.back(), QChar('h'))
    self.assertAnswer(
        other.toLower(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghbabcdefgh')
    self.assertAnswer(
        other.toUpper(),
        'ABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLDABCDEFGHLABCDEFGHHELLO WORL'
        'DABCDEFGHBABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghbabcdefgh')
    self.assertAnswer(
        other.trimmed(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefgh')
    self.assertAnswer(
        other.simplified(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::operator+=(const char *s)
    one += 'Hello World'
    self.assertAnswer(one.size(), 70)
    self.assertAnswer(one.count(), 70)
    self.assertAnswer(one.length(), 70)
    self.assertAnswer(
        one.toLower(),
        'hello worldabcdefghlabcdefghhello worldabcdefghbhello worldhello w'
        'orld')
    self.assertAnswer(
        one.toUpper(),
        'HELLO WORLDABCDEFGHLABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLDHELLO W'
        'ORLD')
    self.assertAnswer(
        one.toCaseFolded(),
        'hello worldabcdefghlabcdefghhello worldabcdefghbhello worldhello w'
        'orld')
    self.assertAnswer(
        one.trimmed(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orld')
    self.assertAnswer(
        one.simplified(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orld')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orld')
    self.assertAnswer(
        one.nullTerminated(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orld')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldH'
            b'ello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldH'
            b'ello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldH'
            b'ello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    other += 'abcdefgh'
    self.assertAnswer(other.size(), 92)
    self.assertAnswer(other.count(), 92)
    self.assertAnswer(other.length(), 92)
    self.assertAnswer(
        other.toLower(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.toUpper(),
        'ABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLDABCDEFGHLABCDEFGHHELLO WORL'
        'DABCDEFGHBABCDEFGHABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.trimmed(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.simplified(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefghabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::operator+=(const QByteArray &s)
    one += QByteArray(b'Hello World')
    self.assertAnswer(one.size(), 81)
    self.assertAnswer(one.count(), 81)
    self.assertAnswer(one.length(), 81)
    self.assertAnswer(
        one.toLower(),
        'hello worldabcdefghlabcdefghhello worldabcdefghbhello worldhello w'
        'orldhello world')
    self.assertAnswer(
        one.toUpper(),
        'HELLO WORLDABCDEFGHLABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLDHELLO W'
        'ORLDHELLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(),
        'hello worldabcdefghlabcdefghhello worldabcdefghbhello worldhello w'
        'orldhello world')
    self.assertAnswer(
        one.trimmed(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orldHello World')
    self.assertAnswer(
        one.simplified(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orldHello World')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orldHello World')
    self.assertAnswer(
        one.nullTerminated(),
        'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldHello W'
        'orldHello World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldH'
            b'ello WorldHello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldH'
            b'ello WorldHello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(
            b'Hello WorldabcdefghlabcdefghHello WorldabcdefghbHello WorldH'
            b'ello WorldHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    other += QByteArray(b'abcdefgh')
    self.assertAnswer(other.size(), 100)
    self.assertAnswer(other.count(), 100)
    self.assertAnswer(other.length(), 100)
    self.assertAnswer(
        other.toLower(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.toUpper(),
        'ABCDEFGHHELLO WORLDABCDEFGHBHELLO WORLDABCDEFGHLABCDEFGHHELLO WORL'
        'DABCDEFGHBABCDEFGHABCDEFGHABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghhello worldabcdefghbhello worldabcdefghlabcdefghhello worl'
        'dabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.trimmed(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.simplified(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHello Worl'
        'dabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefghabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefghabcdefghabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcdefghHello WorldabcdefghbHello WorldabcdefghlabcdefghHell'
            b'o Worldabcdefghbabcdefghabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))

  def test_made(self) -> None:
    """What a new QString answers."""
    #  QString::QString()
    made = QString()
    self.assertAnswer(made.size(), 0)
    self.assertAnswer(made.count(), 0)
    self.assertAnswer(made.length(), 0)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.capacity(), 0)
    self.assertAnswer(made.isDetached(), False)
    self.assertAnswer(made.isUpper(), True)
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), '')
    self.assertAnswer(made.toUpper(), '')
    self.assertAnswer(made.toCaseFolded(), '')
    self.assertAnswer(made.trimmed(), '')
    self.assertAnswer(made.simplified(), '')
    self.assertAnswer(made.toHtmlEscaped(), '')
    self.assertAnswer(made.nullTerminated(), '')
    self.assertAnswer(made.toLatin1(), QByteArray(b''))
    self.assertAnswer(made.toUtf8(), QByteArray(b''))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b''))
    self.assertAnswer(made.toUcs4(), QList['quint32']([]))
    self.assertAnswer(made.isNull(), True)
    #  QString::QString(QChar ch)
    made = QString(QChar('l'))
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.count(), 1)
    self.assertAnswer(made.length(), 1)
    self.assertAnswer(made.capacity(), 1)
    self.assertAnswer(made.front(), QChar('l'))
    self.assertAnswer(made.back(), QChar('l'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'l')
    self.assertAnswer(made.toUpper(), 'L')
    self.assertAnswer(made.toCaseFolded(), 'l')
    self.assertAnswer(made.trimmed(), 'l')
    self.assertAnswer(made.simplified(), 'l')
    self.assertAnswer(made.toHtmlEscaped(), 'l')
    self.assertAnswer(made.nullTerminated(), 'l')
    self.assertAnswer(made.toLatin1(), QByteArray(b'l'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'l'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'l'))
    self.assertAnswer(made.toUcs4(), QList['quint32']([108]))
    made = QString(QChar('b'))
    self.assertAnswer(made.size(), 1)
    self.assertAnswer(made.count(), 1)
    self.assertAnswer(made.length(), 1)
    self.assertAnswer(made.capacity(), 1)
    self.assertAnswer(made.front(), QChar('b'))
    self.assertAnswer(made.back(), QChar('b'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'b')
    self.assertAnswer(made.toUpper(), 'B')
    self.assertAnswer(made.toCaseFolded(), 'b')
    self.assertAnswer(made.trimmed(), 'b')
    self.assertAnswer(made.simplified(), 'b')
    self.assertAnswer(made.toHtmlEscaped(), 'b')
    self.assertAnswer(made.nullTerminated(), 'b')
    self.assertAnswer(made.toLatin1(), QByteArray(b'b'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'b'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'b'))
    self.assertAnswer(made.toUcs4(), QList['quint32']([98]))
    #  QString::QString(qsizetype size, QChar c)
    made = QString(2, QChar('l'))
    self.assertAnswer(made.size(), 2)
    self.assertAnswer(made.count(), 2)
    self.assertAnswer(made.length(), 2)
    self.assertAnswer(made.capacity(), 2)
    self.assertAnswer(made.front(), QChar('l'))
    self.assertAnswer(made.back(), QChar('l'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'll')
    self.assertAnswer(made.toUpper(), 'LL')
    self.assertAnswer(made.toCaseFolded(), 'll')
    self.assertAnswer(made.trimmed(), 'll')
    self.assertAnswer(made.simplified(), 'll')
    self.assertAnswer(made.toHtmlEscaped(), 'll')
    self.assertAnswer(made.nullTerminated(), 'll')
    self.assertAnswer(made.toLatin1(), QByteArray(b'll'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'll'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'll'))
    self.assertAnswer(made.toUcs4(), QList['quint32']([108, 108]))
    made = QString(3, QChar('b'))
    self.assertAnswer(made.size(), 3)
    self.assertAnswer(made.count(), 3)
    self.assertAnswer(made.length(), 3)
    self.assertAnswer(made.capacity(), 3)
    self.assertAnswer(made.front(), QChar('b'))
    self.assertAnswer(made.back(), QChar('b'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'bbb')
    self.assertAnswer(made.toUpper(), 'BBB')
    self.assertAnswer(made.toCaseFolded(), 'bbb')
    self.assertAnswer(made.trimmed(), 'bbb')
    self.assertAnswer(made.simplified(), 'bbb')
    self.assertAnswer(made.toHtmlEscaped(), 'bbb')
    self.assertAnswer(made.nullTerminated(), 'bbb')
    self.assertAnswer(made.toLatin1(), QByteArray(b'bbb'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'bbb'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'bbb'))
    self.assertAnswer(made.toUcs4(), QList['quint32']([98, 98, 98]))
    #  QString::QString(QLatin1StringView latin1)
    made = QString(QLatin1String('Hello World'))
    made = QString(QLatin1String('abcdefgh'))
    self.assertAnswer(made.size(), 8)
    self.assertAnswer(made.count(), 8)
    self.assertAnswer(made.length(), 8)
    self.assertAnswer(made.capacity(), 8)
    self.assertAnswer(made.front(), QChar('a'))
    self.assertAnswer(made.back(), QChar('h'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'abcdefgh')
    self.assertAnswer(made.toUpper(), 'ABCDEFGH')
    self.assertAnswer(made.toCaseFolded(), 'abcdefgh')
    self.assertAnswer(made.trimmed(), 'abcdefgh')
    self.assertAnswer(made.simplified(), 'abcdefgh')
    self.assertAnswer(made.toHtmlEscaped(), 'abcdefgh')
    self.assertAnswer(made.nullTerminated(), 'abcdefgh')
    self.assertAnswer(made.toLatin1(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        made.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104]))
    #  QString::QString(QStringView sv)
    made = QString('Hello World')
    made = QString('abcdefgh')
    self.assertAnswer(made.size(), 8)
    self.assertAnswer(made.count(), 8)
    self.assertAnswer(made.length(), 8)
    self.assertAnswer(made.capacity(), 8)
    self.assertAnswer(made.front(), QChar('a'))
    self.assertAnswer(made.back(), QChar('h'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'abcdefgh')
    self.assertAnswer(made.toUpper(), 'ABCDEFGH')
    self.assertAnswer(made.toCaseFolded(), 'abcdefgh')
    self.assertAnswer(made.trimmed(), 'abcdefgh')
    self.assertAnswer(made.simplified(), 'abcdefgh')
    self.assertAnswer(made.toHtmlEscaped(), 'abcdefgh')
    self.assertAnswer(made.nullTerminated(), 'abcdefgh')
    self.assertAnswer(made.toLatin1(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        made.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104]))
    #  QString::QString(const QByteArray &a)
    made = QString(QByteArray(b'Hello World'))
    made = QString(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.size(), 8)
    self.assertAnswer(made.count(), 8)
    self.assertAnswer(made.length(), 8)
    self.assertAnswer(made.capacity(), 8)
    self.assertAnswer(made.front(), QChar('a'))
    self.assertAnswer(made.back(), QChar('h'))
    self.assertAnswer(made.isLower(), True)
    self.assertAnswer(made.toLower(), 'abcdefgh')
    self.assertAnswer(made.toUpper(), 'ABCDEFGH')
    self.assertAnswer(made.toCaseFolded(), 'abcdefgh')
    self.assertAnswer(made.trimmed(), 'abcdefgh')
    self.assertAnswer(made.simplified(), 'abcdefgh')
    self.assertAnswer(made.toHtmlEscaped(), 'abcdefgh')
    self.assertAnswer(made.nullTerminated(), 'abcdefgh')
    self.assertAnswer(made.toLatin1(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toUtf8(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.toLocal8Bit(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        made.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104]))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QString::swap(QString &other)
    one.swap(other)
    self.assertAnswer(one.size(), 8)
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.length(), 8)
    self.assertAnswer(one.capacity(), 8)
    self.assertAnswer(one.front(), QChar('a'))
    self.assertAnswer(one.back(), QChar('h'))
    self.assertAnswer(one.isLower(), True)
    self.assertAnswer(one.toLower(), 'abcdefgh')
    self.assertAnswer(one.toUpper(), 'ABCDEFGH')
    self.assertAnswer(one.toCaseFolded(), 'abcdefgh')
    self.assertAnswer(one.trimmed(), 'abcdefgh')
    self.assertAnswer(one.simplified(), 'abcdefgh')
    self.assertAnswer(one.toHtmlEscaped(), 'abcdefgh')
    self.assertAnswer(one.nullTerminated(), 'abcdefgh')
    self.assertAnswer(one.toLatin1(), QByteArray(b'abcdefgh'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'abcdefgh'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104]))
    other.swap(one)

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QString::resize(qsizetype size)
    one.resize(2)
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(one.back(), QChar('e'))
    self.assertAnswer(one.toLower(), 'he')
    self.assertAnswer(one.toUpper(), 'HE')
    self.assertAnswer(one.toCaseFolded(), 'he')
    self.assertAnswer(one.trimmed(), 'He')
    self.assertAnswer(one.simplified(), 'He')
    self.assertAnswer(one.toHtmlEscaped(), 'He')
    self.assertAnswer(one.nullTerminated(), 'He')
    self.assertAnswer(one.toLatin1(), QByteArray(b'He'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'He'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'He'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([72, 101]))
    other.resize(3)
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.length(), 3)
    self.assertAnswer(other.back(), QChar('c'))
    self.assertAnswer(other.toLower(), 'abc')
    self.assertAnswer(other.toUpper(), 'ABC')
    self.assertAnswer(other.toCaseFolded(), 'abc')
    self.assertAnswer(other.trimmed(), 'abc')
    self.assertAnswer(other.simplified(), 'abc')
    self.assertAnswer(other.toHtmlEscaped(), 'abc')
    self.assertAnswer(other.nullTerminated(), 'abc')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abc'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abc'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abc'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 98, 99]))
    #  void QString::resize(qsizetype size, QChar fillChar)
    one.resize(2, QChar('l'))
    other.resize(3, QChar('b'))

  def test_resize_for_overwrite(self) -> None:
    """What 'resizeForOverwrite' answers."""
    one, other = self.one, self.other
    #  void QString::resizeForOverwrite(qsizetype size)
    one.resizeForOverwrite(2)
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(one.back(), QChar('e'))
    self.assertAnswer(one.toLower(), 'he')
    self.assertAnswer(one.toUpper(), 'HE')
    self.assertAnswer(one.toCaseFolded(), 'he')
    self.assertAnswer(one.trimmed(), 'He')
    self.assertAnswer(one.simplified(), 'He')
    self.assertAnswer(one.toHtmlEscaped(), 'He')
    self.assertAnswer(one.nullTerminated(), 'He')
    self.assertAnswer(one.toLatin1(), QByteArray(b'He'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'He'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'He'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([72, 101]))
    other.resizeForOverwrite(3)
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.length(), 3)
    self.assertAnswer(other.back(), QChar('c'))
    self.assertAnswer(other.toLower(), 'abc')
    self.assertAnswer(other.toUpper(), 'ABC')
    self.assertAnswer(other.toCaseFolded(), 'abc')
    self.assertAnswer(other.trimmed(), 'abc')
    self.assertAnswer(other.simplified(), 'abc')
    self.assertAnswer(other.toHtmlEscaped(), 'abc')
    self.assertAnswer(other.nullTerminated(), 'abc')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abc'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abc'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abc'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 98, 99]))

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  QString &QString::fill(QChar c, qsizetype size)
    self.assertAnswer(one.fill(QChar('l'), 2), 'll')
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.back(), QChar('l'))
    self.assertAnswer(one.isLower(), True)
    self.assertAnswer(one.toLower(), 'll')
    self.assertAnswer(one.toUpper(), 'LL')
    self.assertAnswer(one.toCaseFolded(), 'll')
    self.assertAnswer(one.trimmed(), 'll')
    self.assertAnswer(one.simplified(), 'll')
    self.assertAnswer(one.toHtmlEscaped(), 'll')
    self.assertAnswer(one.nullTerminated(), 'll')
    self.assertAnswer(one.toLatin1(), QByteArray(b'll'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'll'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'll'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([108, 108]))
    self.assertAnswer(other.fill(QChar('b'), 3), 'bbb')
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.length(), 3)
    self.assertAnswer(other.front(), QChar('b'))
    self.assertAnswer(other.back(), QChar('b'))
    self.assertAnswer(other.toLower(), 'bbb')
    self.assertAnswer(other.toUpper(), 'BBB')
    self.assertAnswer(other.toCaseFolded(), 'bbb')
    self.assertAnswer(other.trimmed(), 'bbb')
    self.assertAnswer(other.simplified(), 'bbb')
    self.assertAnswer(other.toHtmlEscaped(), 'bbb')
    self.assertAnswer(other.nullTerminated(), 'bbb')
    self.assertAnswer(other.toLatin1(), QByteArray(b'bbb'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'bbb'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'bbb'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([98, 98, 98]))
    self.assertAnswer(one.fill(QChar('l')), 'll')

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QString::truncate(qsizetype pos)
    one.truncate(2)
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(one.back(), QChar('e'))
    self.assertAnswer(one.toLower(), 'he')
    self.assertAnswer(one.toUpper(), 'HE')
    self.assertAnswer(one.toCaseFolded(), 'he')
    self.assertAnswer(one.trimmed(), 'He')
    self.assertAnswer(one.simplified(), 'He')
    self.assertAnswer(one.toHtmlEscaped(), 'He')
    self.assertAnswer(one.nullTerminated(), 'He')
    self.assertAnswer(one.toLatin1(), QByteArray(b'He'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'He'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'He'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([72, 101]))
    other.truncate(3)
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.length(), 3)
    self.assertAnswer(other.back(), QChar('c'))
    self.assertAnswer(other.toLower(), 'abc')
    self.assertAnswer(other.toUpper(), 'ABC')
    self.assertAnswer(other.toCaseFolded(), 'abc')
    self.assertAnswer(other.trimmed(), 'abc')
    self.assertAnswer(other.simplified(), 'abc')
    self.assertAnswer(other.toHtmlEscaped(), 'abc')
    self.assertAnswer(other.nullTerminated(), 'abc')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abc'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abc'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abc'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 98, 99]))

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QString::chop(qsizetype n)
    one.chop(2)
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.length(), 9)
    self.assertAnswer(one.back(), QChar('r'))
    self.assertAnswer(one.toLower(), 'hello wor')
    self.assertAnswer(one.toUpper(), 'HELLO WOR')
    self.assertAnswer(one.toCaseFolded(), 'hello wor')
    self.assertAnswer(one.trimmed(), 'Hello Wor')
    self.assertAnswer(one.simplified(), 'Hello Wor')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Wor')
    self.assertAnswer(one.nullTerminated(), 'Hello Wor')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Wor'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Wor'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Wor'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 108, 108, 111, 32, 87, 111, 114]))
    other.chop(3)
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.count(), 5)
    self.assertAnswer(other.length(), 5)
    self.assertAnswer(other.back(), QChar('e'))
    self.assertAnswer(other.toLower(), 'abcde')
    self.assertAnswer(other.toUpper(), 'ABCDE')
    self.assertAnswer(other.toCaseFolded(), 'abcde')
    self.assertAnswer(other.trimmed(), 'abcde')
    self.assertAnswer(other.simplified(), 'abcde')
    self.assertAnswer(other.toHtmlEscaped(), 'abcde')
    self.assertAnswer(other.nullTerminated(), 'abcde')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcde'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcde'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcde'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([97, 98, 99, 100, 101]))

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QString &QString::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), 'llo World')
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.length(), 9)
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.toLower(), 'llo world')
    self.assertAnswer(one.toUpper(), 'LLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'llo world')
    self.assertAnswer(one.trimmed(), 'llo World')
    self.assertAnswer(one.simplified(), 'llo World')
    self.assertAnswer(one.toHtmlEscaped(), 'llo World')
    self.assertAnswer(one.nullTerminated(), 'llo World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'llo World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'llo World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'llo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.slice(3), 'defgh')
    self.assertAnswer(other.size(), 5)
    self.assertAnswer(other.count(), 5)
    self.assertAnswer(other.length(), 5)
    self.assertAnswer(other.front(), QChar('d'))
    self.assertAnswer(other.toLower(), 'defgh')
    self.assertAnswer(other.toUpper(), 'DEFGH')
    self.assertAnswer(other.toCaseFolded(), 'defgh')
    self.assertAnswer(other.trimmed(), 'defgh')
    self.assertAnswer(other.simplified(), 'defgh')
    self.assertAnswer(other.toHtmlEscaped(), 'defgh')
    self.assertAnswer(other.nullTerminated(), 'defgh')
    self.assertAnswer(other.toLatin1(), QByteArray(b'defgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'defgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'defgh'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([100, 101, 102, 103, 104]))
    #  QString &QString::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), 'o W')
    self.assertAnswer(one.size(), 3)
    self.assertAnswer(one.count(), 3)
    self.assertAnswer(one.length(), 3)
    self.assertAnswer(one.front(), QChar('o'))
    self.assertAnswer(one.back(), QChar('W'))
    self.assertAnswer(one.toLower(), 'o w')
    self.assertAnswer(one.toUpper(), 'O W')
    self.assertAnswer(one.toCaseFolded(), 'o w')
    self.assertAnswer(one.trimmed(), 'o W')
    self.assertAnswer(one.simplified(), 'o W')
    self.assertAnswer(one.toHtmlEscaped(), 'o W')
    self.assertAnswer(one.nullTerminated(), 'o W')
    self.assertAnswer(one.toLatin1(), QByteArray(b'o W'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'o W'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'o W'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([111, 32, 87]))

  def test_reserve(self) -> None:
    """What 'reserve' answers."""
    one, other = self.one, self.other
    #  void QString::reserve(qsizetype size)
    one.reserve(2)
    other.reserve(3)

  def test_squeeze(self) -> None:
    """What 'squeeze' answers."""
    one, other = self.one, self.other
    #  void QString::squeeze()
    one.squeeze()
    other.squeeze()

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QChar *QString::data()
    self.assertIsNotNone(one.data())
    self.assertIsNotNone(other.data())

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QString::detach()
    one.detach()
    other.detach()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QString::clear()
    one.clear()
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(one.capacity(), 0)
    self.assertAnswer(one.isDetached(), False)
    self.assertAnswer(one.isUpper(), True)
    self.assertAnswer(one.isLower(), True)
    self.assertAnswer(one.toLower(), '')
    self.assertAnswer(one.toUpper(), '')
    self.assertAnswer(one.toCaseFolded(), '')
    self.assertAnswer(one.trimmed(), '')
    self.assertAnswer(one.simplified(), '')
    self.assertAnswer(one.toHtmlEscaped(), '')
    self.assertAnswer(one.nullTerminated(), '')
    self.assertAnswer(one.toLatin1(), QByteArray(b''))
    self.assertAnswer(one.toUtf8(), QByteArray(b''))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b''))
    self.assertAnswer(one.toUcs4(), QList['quint32']([]))
    self.assertAnswer(one.isNull(), True)
    other.clear()
    self.assertAnswer(other.size(), 0)
    self.assertAnswer(other.count(), 0)
    self.assertAnswer(other.length(), 0)
    self.assertAnswer(other.isEmpty(), True)
    self.assertAnswer(other.capacity(), 0)
    self.assertAnswer(other.isDetached(), False)
    self.assertAnswer(other.isUpper(), True)
    self.assertAnswer(other.toLower(), '')
    self.assertAnswer(other.toUpper(), '')
    self.assertAnswer(other.toCaseFolded(), '')
    self.assertAnswer(other.trimmed(), '')
    self.assertAnswer(other.simplified(), '')
    self.assertAnswer(other.toHtmlEscaped(), '')
    self.assertAnswer(other.nullTerminated(), '')
    self.assertAnswer(other.toLatin1(), QByteArray(b''))
    self.assertAnswer(other.toUtf8(), QByteArray(b''))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b''))
    self.assertAnswer(other.toUcs4(), QList['quint32']([]))
    self.assertAnswer(other.isNull(), True)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  QString &QString::insert(qsizetype i, QChar c)
    self.assertAnswer(one.insert(2, QChar('l')), 'Helllo World')
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(one.count(), 12)
    self.assertAnswer(one.length(), 12)
    self.assertAnswer(one.capacity(), 23)
    self.assertAnswer(one.toLower(), 'helllo world')
    self.assertAnswer(one.toUpper(), 'HELLLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'helllo world')
    self.assertAnswer(one.trimmed(), 'Helllo World')
    self.assertAnswer(one.simplified(), 'Helllo World')
    self.assertAnswer(one.toHtmlEscaped(), 'Helllo World')
    self.assertAnswer(one.nullTerminated(), 'Helllo World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Helllo World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Helllo World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Helllo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [72, 101, 108, 108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.insert(3, QChar('b')), 'abcbdefgh')
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.length(), 9)
    self.assertAnswer(other.capacity(), 23)
    self.assertAnswer(other.toLower(), 'abcbdefgh')
    self.assertAnswer(other.toUpper(), 'ABCBDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'abcbdefgh')
    self.assertAnswer(other.trimmed(), 'abcbdefgh')
    self.assertAnswer(other.simplified(), 'abcbdefgh')
    self.assertAnswer(other.toHtmlEscaped(), 'abcbdefgh')
    self.assertAnswer(other.nullTerminated(), 'abcbdefgh')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcbdefgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcbdefgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcbdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([97, 98, 99, 98, 100, 101, 102, 103, 104]))
    #  QString &QString::insert(qsizetype i, const QString &s)
    self.assertAnswer(one.insert(2, other), 'Heabcbdefghlllo World')
    self.assertAnswer(one.size(), 21)
    self.assertAnswer(one.count(), 21)
    self.assertAnswer(one.length(), 21)
    self.assertAnswer(one.toLower(), 'heabcbdefghlllo world')
    self.assertAnswer(one.toUpper(), 'HEABCBDEFGHLLLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'heabcbdefghlllo world')
    self.assertAnswer(one.trimmed(), 'Heabcbdefghlllo World')
    self.assertAnswer(one.simplified(), 'Heabcbdefghlllo World')
    self.assertAnswer(one.toHtmlEscaped(), 'Heabcbdefghlllo World')
    self.assertAnswer(one.nullTerminated(), 'Heabcbdefghlllo World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Heabcbdefghlllo World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Heabcbdefghlllo World'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'Heabcbdefghlllo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(other.insert(3, one), 'abcHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(other.size(), 30)
    self.assertAnswer(other.count(), 30)
    self.assertAnswer(other.length(), 30)
    self.assertAnswer(other.capacity(), 55)
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'abcheabcbdefghlllo worldbdefgh')
    self.assertAnswer(other.toUpper(), 'ABCHEABCBDEFGHLLLO WORLDBDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'abcheabcbdefghlllo worldbdefgh')
    self.assertAnswer(other.trimmed(), 'abcHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(other.simplified(), 'abcHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(), 'abcHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.nullTerminated(), 'abcHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'abcHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'abcHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'abcHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                72,
                101,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::insert(qsizetype i, QLatin1StringView s)
    self.assertAnswer(
        one.insert(2, QLatin1String('Hello World')),
        'HeHello Worldabcbdefghlllo World')
    self.assertAnswer(one.size(), 32)
    self.assertAnswer(one.count(), 32)
    self.assertAnswer(one.length(), 32)
    self.assertAnswer(one.capacity(), 55)
    self.assertAnswer(one.toLower(), 'hehello worldabcbdefghlllo world')
    self.assertAnswer(one.toUpper(), 'HEHELLO WORLDABCBDEFGHLLLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'hehello worldabcbdefghlllo world')
    self.assertAnswer(one.trimmed(), 'HeHello Worldabcbdefghlllo World')
    self.assertAnswer(one.simplified(), 'HeHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.toHtmlEscaped(), 'HeHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.nullTerminated(), 'HeHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.toLatin1(), QByteArray(b'HeHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toUtf8(), QByteArray(b'HeHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'HeHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.insert(3, QLatin1String('abcdefgh')),
        'abcabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(other.size(), 38)
    self.assertAnswer(other.count(), 38)
    self.assertAnswer(other.length(), 38)
    self.assertAnswer(
        other.toLower(), 'abcabcdefghheabcbdefghlllo worldbdefgh')
    self.assertAnswer(
        other.toUpper(), 'ABCABCDEFGHHEABCBDEFGHLLLO WORLDBDEFGH')
    self.assertAnswer(
        other.toCaseFolded(), 'abcabcdefghheabcbdefghlllo worldbdefgh')
    self.assertAnswer(
        other.trimmed(), 'abcabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.simplified(), 'abcabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(), 'abcabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.nullTerminated(), 'abcabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(b'abcabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(b'abcabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(b'abcabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::insert(qsizetype i, const char *s)
    self.assertAnswer(
        one.insert(2, 'Hello World'),
        'HeHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(one.size(), 43)
    self.assertAnswer(one.count(), 43)
    self.assertAnswer(one.length(), 43)
    self.assertAnswer(
        one.toLower(), 'hehello worldhello worldabcbdefghlllo world')
    self.assertAnswer(
        one.toUpper(), 'HEHELLO WORLDHELLO WORLDABCBDEFGHLLLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(), 'hehello worldhello worldabcbdefghlllo world')
    self.assertAnswer(
        one.trimmed(), 'HeHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.simplified(), 'HeHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.toHtmlEscaped(), 'HeHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.nullTerminated(), 'HeHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(b'HeHello WorldHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(b'HeHello WorldHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(b'HeHello WorldHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.insert(3, 'abcdefgh'),
        'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(other.size(), 46)
    self.assertAnswer(other.count(), 46)
    self.assertAnswer(other.length(), 46)
    self.assertAnswer(
        other.toLower(), 'abcabcdefghabcdefghheabcbdefghlllo worldbdefgh')
    self.assertAnswer(
        other.toUpper(), 'ABCABCDEFGHABCDEFGHHEABCBDEFGHLLLO WORLDBDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcabcdefghabcdefghheabcbdefghlllo worldbdefgh')
    self.assertAnswer(
        other.trimmed(), 'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.simplified(), 'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(b'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(b'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(b'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::insert(qsizetype i, const QByteArray &s)
    self.assertAnswer(
        one.insert(2, QByteArray(b'Hello World')),
        'HeHello WorldHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(one.size(), 54)
    self.assertAnswer(one.count(), 54)
    self.assertAnswer(one.length(), 54)
    self.assertAnswer(
        one.toLower(),
        'hehello worldhello worldhello worldabcbdefghlllo world')
    self.assertAnswer(
        one.toUpper(),
        'HEHELLO WORLDHELLO WORLDHELLO WORLDABCBDEFGHLLLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(),
        'hehello worldhello worldhello worldabcbdefghlllo world')
    self.assertAnswer(
        one.trimmed(),
        'HeHello WorldHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.simplified(),
        'HeHello WorldHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'HeHello WorldHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.nullTerminated(),
        'HeHello WorldHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(
            b'HeHello WorldHello WorldHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(
            b'HeHello WorldHello WorldHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(
            b'HeHello WorldHello WorldHello Worldabcbdefghlllo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.insert(3, QByteArray(b'abcdefgh')),
        'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(other.size(), 54)
    self.assertAnswer(other.count(), 54)
    self.assertAnswer(other.length(), 54)
    self.assertAnswer(
        other.toLower(),
        'abcabcdefghabcdefghabcdefghheabcbdefghlllo worldbdefgh')
    self.assertAnswer(
        other.toUpper(),
        'ABCABCDEFGHABCDEFGHABCDEFGHHEABCBDEFGHLLLO WORLDBDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcabcdefghabcdefghabcdefghheabcbdefghlllo worldbdefgh')
    self.assertAnswer(
        other.trimmed(),
        'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.simplified(),
        'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                72,
                101,
                97,
                98,
                99,
                98,
                100,
                101,
                102,
                103,
                104,
                108,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                100,
                101,
                102,
                103,
                104]))

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  QString &QString::append(QChar c)
    self.assertAnswer(one.append(QChar('l')), 'Hello Worldl')
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(one.count(), 12)
    self.assertAnswer(one.length(), 12)
    self.assertAnswer(one.capacity(), 23)
    self.assertAnswer(one.back(), QChar('l'))
    self.assertAnswer(one.toLower(), 'hello worldl')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDL')
    self.assertAnswer(one.toCaseFolded(), 'hello worldl')
    self.assertAnswer(one.trimmed(), 'Hello Worldl')
    self.assertAnswer(one.simplified(), 'Hello Worldl')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worldl')
    self.assertAnswer(one.nullTerminated(), 'Hello Worldl')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worldl'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worldl'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Worldl'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100, 108]))
    self.assertAnswer(other.append(QChar('b')), 'abcdefghb')
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.length(), 9)
    self.assertAnswer(other.capacity(), 23)
    self.assertAnswer(other.back(), QChar('b'))
    self.assertAnswer(other.toLower(), 'abcdefghb')
    self.assertAnswer(other.toUpper(), 'ABCDEFGHB')
    self.assertAnswer(other.toCaseFolded(), 'abcdefghb')
    self.assertAnswer(other.trimmed(), 'abcdefghb')
    self.assertAnswer(other.simplified(), 'abcdefghb')
    self.assertAnswer(other.toHtmlEscaped(), 'abcdefghb')
    self.assertAnswer(other.nullTerminated(), 'abcdefghb')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcdefghb'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcdefghb'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcdefghb'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104, 98]))
    #  QString &QString::append(const QString &s)
    self.assertAnswer(one.append(other), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.size(), 21)
    self.assertAnswer(one.count(), 21)
    self.assertAnswer(one.length(), 21)
    self.assertAnswer(one.back(), QChar('b'))
    self.assertAnswer(one.toLower(), 'hello worldlabcdefghb')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDLABCDEFGHB')
    self.assertAnswer(one.toCaseFolded(), 'hello worldlabcdefghb')
    self.assertAnswer(one.trimmed(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.simplified(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.nullTerminated(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worldlabcdefghb'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worldlabcdefghb'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'Hello Worldlabcdefghb'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))
    self.assertAnswer(other.append(one), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(other.size(), 30)
    self.assertAnswer(other.count(), 30)
    self.assertAnswer(other.length(), 30)
    self.assertAnswer(other.capacity(), 55)
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'abcdefghbhello worldlabcdefghb')
    self.assertAnswer(other.toUpper(), 'ABCDEFGHBHELLO WORLDLABCDEFGHB')
    self.assertAnswer(other.toCaseFolded(), 'abcdefghbhello worldlabcdefghb')
    self.assertAnswer(other.trimmed(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(other.simplified(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(
        other.toHtmlEscaped(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(
        other.nullTerminated(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'abcdefghbHello Worldlabcdefghb'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'abcdefghbHello Worldlabcdefghb'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'abcdefghbHello Worldlabcdefghb'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))
    #  QString &QString::append(QLatin1StringView s)
    self.assertAnswer(
        one.append(QLatin1String('Hello World')),
        'Hello WorldlabcdefghbHello World')
    self.assertAnswer(one.size(), 32)
    self.assertAnswer(one.count(), 32)
    self.assertAnswer(one.length(), 32)
    self.assertAnswer(one.capacity(), 55)
    self.assertAnswer(one.back(), QChar('d'))
    self.assertAnswer(one.toLower(), 'hello worldlabcdefghbhello world')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDLABCDEFGHBHELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'hello worldlabcdefghbhello world')
    self.assertAnswer(one.trimmed(), 'Hello WorldlabcdefghbHello World')
    self.assertAnswer(one.simplified(), 'Hello WorldlabcdefghbHello World')
    self.assertAnswer(
        one.toHtmlEscaped(), 'Hello WorldlabcdefghbHello World')
    self.assertAnswer(
        one.nullTerminated(), 'Hello WorldlabcdefghbHello World')
    self.assertAnswer(
        one.toLatin1(), QByteArray(b'Hello WorldlabcdefghbHello World'))
    self.assertAnswer(
        one.toUtf8(), QByteArray(b'Hello WorldlabcdefghbHello World'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'Hello WorldlabcdefghbHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.append(QLatin1String('abcdefgh')),
        'abcdefghbHello Worldlabcdefghbabcdefgh')
    self.assertAnswer(other.size(), 38)
    self.assertAnswer(other.count(), 38)
    self.assertAnswer(other.length(), 38)
    self.assertAnswer(other.back(), QChar('h'))
    self.assertAnswer(
        other.toLower(), 'abcdefghbhello worldlabcdefghbabcdefgh')
    self.assertAnswer(
        other.toUpper(), 'ABCDEFGHBHELLO WORLDLABCDEFGHBABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(), 'abcdefghbhello worldlabcdefghbabcdefgh')
    self.assertAnswer(
        other.trimmed(), 'abcdefghbHello Worldlabcdefghbabcdefgh')
    self.assertAnswer(
        other.simplified(), 'abcdefghbHello Worldlabcdefghbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(), 'abcdefghbHello Worldlabcdefghbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(), 'abcdefghbHello Worldlabcdefghbabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(b'abcdefghbHello Worldlabcdefghbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(b'abcdefghbHello Worldlabcdefghbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(b'abcdefghbHello Worldlabcdefghbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::append(const char *s)
    self.assertAnswer(
        one.append('Hello World'),
        'Hello WorldlabcdefghbHello WorldHello World')
    self.assertAnswer(one.size(), 43)
    self.assertAnswer(one.count(), 43)
    self.assertAnswer(one.length(), 43)
    self.assertAnswer(
        one.toLower(), 'hello worldlabcdefghbhello worldhello world')
    self.assertAnswer(
        one.toUpper(), 'HELLO WORLDLABCDEFGHBHELLO WORLDHELLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(), 'hello worldlabcdefghbhello worldhello world')
    self.assertAnswer(
        one.trimmed(), 'Hello WorldlabcdefghbHello WorldHello World')
    self.assertAnswer(
        one.simplified(), 'Hello WorldlabcdefghbHello WorldHello World')
    self.assertAnswer(
        one.toHtmlEscaped(), 'Hello WorldlabcdefghbHello WorldHello World')
    self.assertAnswer(
        one.nullTerminated(), 'Hello WorldlabcdefghbHello WorldHello World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(b'Hello WorldlabcdefghbHello WorldHello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(b'Hello WorldlabcdefghbHello WorldHello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(b'Hello WorldlabcdefghbHello WorldHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.append('abcdefgh'),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(other.size(), 46)
    self.assertAnswer(other.count(), 46)
    self.assertAnswer(other.length(), 46)
    self.assertAnswer(
        other.toLower(), 'abcdefghbhello worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.toUpper(), 'ABCDEFGHBHELLO WORLDLABCDEFGHBABCDEFGHABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghbhello worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.trimmed(), 'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.simplified(), 'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(b'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(b'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(b'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::append(const QByteArray &s)
    self.assertAnswer(
        one.append(QByteArray(b'Hello World')),
        'Hello WorldlabcdefghbHello WorldHello WorldHello World')
    self.assertAnswer(one.size(), 54)
    self.assertAnswer(one.count(), 54)
    self.assertAnswer(one.length(), 54)
    self.assertAnswer(
        one.toLower(),
        'hello worldlabcdefghbhello worldhello worldhello world')
    self.assertAnswer(
        one.toUpper(),
        'HELLO WORLDLABCDEFGHBHELLO WORLDHELLO WORLDHELLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(),
        'hello worldlabcdefghbhello worldhello worldhello world')
    self.assertAnswer(
        one.trimmed(),
        'Hello WorldlabcdefghbHello WorldHello WorldHello World')
    self.assertAnswer(
        one.simplified(),
        'Hello WorldlabcdefghbHello WorldHello WorldHello World')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'Hello WorldlabcdefghbHello WorldHello WorldHello World')
    self.assertAnswer(
        one.nullTerminated(),
        'Hello WorldlabcdefghbHello WorldHello WorldHello World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(
            b'Hello WorldlabcdefghbHello WorldHello WorldHello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(
            b'Hello WorldlabcdefghbHello WorldHello WorldHello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(
            b'Hello WorldlabcdefghbHello WorldHello WorldHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.append(QByteArray(b'abcdefgh')),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(other.size(), 54)
    self.assertAnswer(other.count(), 54)
    self.assertAnswer(other.length(), 54)
    self.assertAnswer(
        other.toLower(),
        'abcdefghbhello worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.toUpper(),
        'ABCDEFGHBHELLO WORLDLABCDEFGHBABCDEFGHABCDEFGHABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghbhello worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.trimmed(),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.simplified(),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))

  def test_prepend(self) -> None:
    """What 'prepend' answers."""
    one, other = self.one, self.other
    #  QString &QString::prepend(QChar c)
    self.assertAnswer(one.prepend(QChar('l')), 'lHello World')
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(one.count(), 12)
    self.assertAnswer(one.length(), 12)
    self.assertAnswer(one.capacity(), 23)
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.toLower(), 'lhello world')
    self.assertAnswer(one.toUpper(), 'LHELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'lhello world')
    self.assertAnswer(one.trimmed(), 'lHello World')
    self.assertAnswer(one.simplified(), 'lHello World')
    self.assertAnswer(one.toHtmlEscaped(), 'lHello World')
    self.assertAnswer(one.nullTerminated(), 'lHello World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'lHello World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'lHello World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'lHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [108, 72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.prepend(QChar('b')), 'babcdefgh')
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.length(), 9)
    self.assertAnswer(other.capacity(), 23)
    self.assertAnswer(other.front(), QChar('b'))
    self.assertAnswer(other.toLower(), 'babcdefgh')
    self.assertAnswer(other.toUpper(), 'BABCDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'babcdefgh')
    self.assertAnswer(other.trimmed(), 'babcdefgh')
    self.assertAnswer(other.simplified(), 'babcdefgh')
    self.assertAnswer(other.toHtmlEscaped(), 'babcdefgh')
    self.assertAnswer(other.nullTerminated(), 'babcdefgh')
    self.assertAnswer(other.toLatin1(), QByteArray(b'babcdefgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'babcdefgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'babcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([98, 97, 98, 99, 100, 101, 102, 103, 104]))
    #  QString &QString::prepend(const QString &s)
    self.assertAnswer(one.prepend(other), 'babcdefghlHello World')
    self.assertAnswer(one.size(), 21)
    self.assertAnswer(one.count(), 21)
    self.assertAnswer(one.length(), 21)
    self.assertAnswer(one.capacity(), 55)
    self.assertAnswer(one.front(), QChar('b'))
    self.assertAnswer(one.toLower(), 'babcdefghlhello world')
    self.assertAnswer(one.toUpper(), 'BABCDEFGHLHELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'babcdefghlhello world')
    self.assertAnswer(one.trimmed(), 'babcdefghlHello World')
    self.assertAnswer(one.simplified(), 'babcdefghlHello World')
    self.assertAnswer(one.toHtmlEscaped(), 'babcdefghlHello World')
    self.assertAnswer(one.nullTerminated(), 'babcdefghlHello World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'babcdefghlHello World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'babcdefghlHello World'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'babcdefghlHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(other.prepend(one), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(other.size(), 30)
    self.assertAnswer(other.count(), 30)
    self.assertAnswer(other.length(), 30)
    self.assertAnswer(other.capacity(), 55)
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'babcdefghlhello worldbabcdefgh')
    self.assertAnswer(other.toUpper(), 'BABCDEFGHLHELLO WORLDBABCDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'babcdefghlhello worldbabcdefgh')
    self.assertAnswer(other.trimmed(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(other.simplified(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'babcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'babcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'babcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::prepend(QLatin1StringView s)
    self.assertAnswer(
        one.prepend(QLatin1String('Hello World')),
        'Hello WorldbabcdefghlHello World')
    self.assertAnswer(one.size(), 32)
    self.assertAnswer(one.count(), 32)
    self.assertAnswer(one.length(), 32)
    self.assertAnswer(one.front(), QChar('H'))
    self.assertAnswer(one.toLower(), 'hello worldbabcdefghlhello world')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDBABCDEFGHLHELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'hello worldbabcdefghlhello world')
    self.assertAnswer(one.trimmed(), 'Hello WorldbabcdefghlHello World')
    self.assertAnswer(one.simplified(), 'Hello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.toHtmlEscaped(), 'Hello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.nullTerminated(), 'Hello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.toLatin1(), QByteArray(b'Hello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toUtf8(), QByteArray(b'Hello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'Hello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.prepend(QLatin1String('abcdefgh')),
        'abcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(other.size(), 38)
    self.assertAnswer(other.count(), 38)
    self.assertAnswer(other.length(), 38)
    self.assertAnswer(other.capacity(), 119)
    self.assertAnswer(other.front(), QChar('a'))
    self.assertAnswer(
        other.toLower(), 'abcdefghbabcdefghlhello worldbabcdefgh')
    self.assertAnswer(
        other.toUpper(), 'ABCDEFGHBABCDEFGHLHELLO WORLDBABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(), 'abcdefghbabcdefghlhello worldbabcdefgh')
    self.assertAnswer(
        other.trimmed(), 'abcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.simplified(), 'abcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(), 'abcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(), 'abcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(b'abcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(b'abcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(b'abcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::prepend(const char *s)
    self.assertAnswer(
        one.prepend('Hello World'),
        'Hello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(one.size(), 43)
    self.assertAnswer(one.count(), 43)
    self.assertAnswer(one.length(), 43)
    self.assertAnswer(one.capacity(), 119)
    self.assertAnswer(
        one.toLower(), 'hello worldhello worldbabcdefghlhello world')
    self.assertAnswer(
        one.toUpper(), 'HELLO WORLDHELLO WORLDBABCDEFGHLHELLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(), 'hello worldhello worldbabcdefghlhello world')
    self.assertAnswer(
        one.trimmed(), 'Hello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.simplified(), 'Hello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.toHtmlEscaped(), 'Hello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.nullTerminated(), 'Hello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(b'Hello WorldHello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(b'Hello WorldHello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(b'Hello WorldHello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.prepend('abcdefgh'),
        'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(other.size(), 46)
    self.assertAnswer(other.count(), 46)
    self.assertAnswer(other.length(), 46)
    self.assertAnswer(
        other.toLower(), 'abcdefghabcdefghbabcdefghlhello worldbabcdefgh')
    self.assertAnswer(
        other.toUpper(), 'ABCDEFGHABCDEFGHBABCDEFGHLHELLO WORLDBABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghabcdefghbabcdefghlhello worldbabcdefgh')
    self.assertAnswer(
        other.trimmed(), 'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.simplified(), 'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(b'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(b'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(b'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))
    #  QString &QString::prepend(const QByteArray &s)
    self.assertAnswer(
        one.prepend(QByteArray(b'Hello World')),
        'Hello WorldHello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(one.size(), 54)
    self.assertAnswer(one.count(), 54)
    self.assertAnswer(one.length(), 54)
    self.assertAnswer(
        one.toLower(),
        'hello worldhello worldhello worldbabcdefghlhello world')
    self.assertAnswer(
        one.toUpper(),
        'HELLO WORLDHELLO WORLDHELLO WORLDBABCDEFGHLHELLO WORLD')
    self.assertAnswer(
        one.toCaseFolded(),
        'hello worldhello worldhello worldbabcdefghlhello world')
    self.assertAnswer(
        one.trimmed(),
        'Hello WorldHello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.simplified(),
        'Hello WorldHello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.toHtmlEscaped(),
        'Hello WorldHello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.nullTerminated(),
        'Hello WorldHello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        one.toLatin1(),
        QByteArray(
            b'Hello WorldHello WorldHello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toUtf8(),
        QByteArray(
            b'Hello WorldHello WorldHello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toLocal8Bit(),
        QByteArray(
            b'Hello WorldHello WorldHello WorldbabcdefghlHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    self.assertAnswer(
        other.prepend(QByteArray(b'abcdefgh')),
        'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(other.size(), 54)
    self.assertAnswer(other.count(), 54)
    self.assertAnswer(other.length(), 54)
    self.assertAnswer(
        other.toLower(),
        'abcdefghabcdefghabcdefghbabcdefghlhello worldbabcdefgh')
    self.assertAnswer(
        other.toUpper(),
        'ABCDEFGHABCDEFGHABCDEFGHBABCDEFGHLHELLO WORLDBABCDEFGH')
    self.assertAnswer(
        other.toCaseFolded(),
        'abcdefghabcdefghabcdefghbabcdefghlhello worldbabcdefgh')
    self.assertAnswer(
        other.trimmed(),
        'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.simplified(),
        'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(),
        'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))

  def test_assign(self) -> None:
    """What 'assign' answers."""
    one, other = self.one, self.other
    #  QString &QString::assign(QAnyStringView s)
    self.assertAnswer(one.assign('Hello World'), 'Hello World')
    self.assertAnswer(other.assign('abcdefgh'), 'abcdefgh')
    #  QString &QString::assign(qsizetype n, QChar c)
    self.assertAnswer(one.assign(2, QChar('l')), 'll')
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.length(), 2)
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.back(), QChar('l'))
    self.assertAnswer(one.isLower(), True)
    self.assertAnswer(one.toLower(), 'll')
    self.assertAnswer(one.toUpper(), 'LL')
    self.assertAnswer(one.toCaseFolded(), 'll')
    self.assertAnswer(one.trimmed(), 'll')
    self.assertAnswer(one.simplified(), 'll')
    self.assertAnswer(one.toHtmlEscaped(), 'll')
    self.assertAnswer(one.nullTerminated(), 'll')
    self.assertAnswer(one.toLatin1(), QByteArray(b'll'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'll'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'll'))
    self.assertAnswer(one.toUcs4(), QList['quint32']([108, 108]))
    self.assertAnswer(other.assign(3, QChar('b')), 'bbb')
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.length(), 3)
    self.assertAnswer(other.front(), QChar('b'))
    self.assertAnswer(other.back(), QChar('b'))
    self.assertAnswer(other.toLower(), 'bbb')
    self.assertAnswer(other.toUpper(), 'BBB')
    self.assertAnswer(other.toCaseFolded(), 'bbb')
    self.assertAnswer(other.trimmed(), 'bbb')
    self.assertAnswer(other.simplified(), 'bbb')
    self.assertAnswer(other.toHtmlEscaped(), 'bbb')
    self.assertAnswer(other.nullTerminated(), 'bbb')
    self.assertAnswer(other.toLatin1(), QByteArray(b'bbb'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'bbb'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'bbb'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([98, 98, 98]))

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  QString &QString::remove(qsizetype i, qsizetype len)
    self.assertAnswer(one.remove(2, 3), 'He World')
    self.assertAnswer(one.size(), 8)
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.length(), 8)
    self.assertAnswer(one.toLower(), 'he world')
    self.assertAnswer(one.toUpper(), 'HE WORLD')
    self.assertAnswer(one.toCaseFolded(), 'he world')
    self.assertAnswer(one.trimmed(), 'He World')
    self.assertAnswer(one.simplified(), 'He World')
    self.assertAnswer(one.toHtmlEscaped(), 'He World')
    self.assertAnswer(one.nullTerminated(), 'He World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'He World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'He World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'He World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.remove(3, 5), 'abc')
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(other.length(), 3)
    self.assertAnswer(other.back(), QChar('c'))
    self.assertAnswer(other.toLower(), 'abc')
    self.assertAnswer(other.toUpper(), 'ABC')
    self.assertAnswer(other.toCaseFolded(), 'abc')
    self.assertAnswer(other.trimmed(), 'abc')
    self.assertAnswer(other.simplified(), 'abc')
    self.assertAnswer(other.toHtmlEscaped(), 'abc')
    self.assertAnswer(other.nullTerminated(), 'abc')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abc'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abc'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abc'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 98, 99]))
    #  QString &QString::remove(QChar c, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.remove(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 'He Word')
    self.assertAnswer(one.size(), 7)
    self.assertAnswer(one.count(), 7)
    self.assertAnswer(one.length(), 7)
    self.assertAnswer(one.toLower(), 'he word')
    self.assertAnswer(one.toUpper(), 'HE WORD')
    self.assertAnswer(one.toCaseFolded(), 'he word')
    self.assertAnswer(one.trimmed(), 'He Word')
    self.assertAnswer(one.simplified(), 'He Word')
    self.assertAnswer(one.toHtmlEscaped(), 'He Word')
    self.assertAnswer(one.nullTerminated(), 'He Word')
    self.assertAnswer(one.toLatin1(), QByteArray(b'He Word'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'He Word'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'He Word'))
    self.assertAnswer(
        one.toUcs4(), QList['quint32']([72, 101, 32, 87, 111, 114, 100]))
    self.assertAnswer(
        other.remove(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 'ac')
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.length(), 2)
    self.assertAnswer(other.toLower(), 'ac')
    self.assertAnswer(other.toUpper(), 'AC')
    self.assertAnswer(other.toCaseFolded(), 'ac')
    self.assertAnswer(other.trimmed(), 'ac')
    self.assertAnswer(other.simplified(), 'ac')
    self.assertAnswer(other.toHtmlEscaped(), 'ac')
    self.assertAnswer(other.nullTerminated(), 'ac')
    self.assertAnswer(other.toLatin1(), QByteArray(b'ac'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'ac'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'ac'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 99]))
    self.assertAnswer(one.remove(QChar('l')), 'He Word')
    #  QString &QString::remove(QLatin1StringView s, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.remove(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        'He Word')
    self.assertAnswer(
        other.remove(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        'ac')
    self.assertAnswer(one.remove(QLatin1String('Hello World')), 'He Word')
    #  QString &QString::remove(const QRegularExpression &re)
    self.assertAnswer(one.remove(QRegularExpression('l+(o)')), 'He Word')
    self.assertAnswer(other.remove(QRegularExpression('[a-e]+')), '')
    self.assertAnswer(other.size(), 0)
    self.assertAnswer(other.count(), 0)
    self.assertAnswer(other.length(), 0)
    self.assertAnswer(other.isEmpty(), True)
    self.assertAnswer(other.capacity(), 2)
    self.assertAnswer(other.isUpper(), True)
    self.assertAnswer(other.toLower(), '')
    self.assertAnswer(other.toUpper(), '')
    self.assertAnswer(other.toCaseFolded(), '')
    self.assertAnswer(other.trimmed(), '')
    self.assertAnswer(other.simplified(), '')
    self.assertAnswer(other.toHtmlEscaped(), '')
    self.assertAnswer(other.nullTerminated(), '')
    self.assertAnswer(other.toLatin1(), QByteArray(b''))
    self.assertAnswer(other.toUtf8(), QByteArray(b''))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b''))
    self.assertAnswer(other.toUcs4(), QList['quint32']([]))

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  QString &QString::removeAt(qsizetype pos)
    self.assertAnswer(one.removeAt(2), 'Helo World')
    self.assertAnswer(one.size(), 10)
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(one.length(), 10)
    self.assertAnswer(one.toLower(), 'helo world')
    self.assertAnswer(one.toUpper(), 'HELO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'helo world')
    self.assertAnswer(one.trimmed(), 'Helo World')
    self.assertAnswer(one.simplified(), 'Helo World')
    self.assertAnswer(one.toHtmlEscaped(), 'Helo World')
    self.assertAnswer(one.nullTerminated(), 'Helo World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Helo World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Helo World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Helo World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.removeAt(3), 'abcefgh')
    self.assertAnswer(other.size(), 7)
    self.assertAnswer(other.count(), 7)
    self.assertAnswer(other.length(), 7)
    self.assertAnswer(other.toLower(), 'abcefgh')
    self.assertAnswer(other.toUpper(), 'ABCEFGH')
    self.assertAnswer(other.toCaseFolded(), 'abcefgh')
    self.assertAnswer(other.trimmed(), 'abcefgh')
    self.assertAnswer(other.simplified(), 'abcefgh')
    self.assertAnswer(other.toHtmlEscaped(), 'abcefgh')
    self.assertAnswer(other.nullTerminated(), 'abcefgh')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcefgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcefgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcefgh'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([97, 98, 99, 101, 102, 103, 104]))

  def test_remove_first(self) -> None:
    """What 'removeFirst' answers."""
    one, other = self.one, self.other
    #  QString &QString::removeFirst()
    self.assertAnswer(one.removeFirst(), 'ello World')
    self.assertAnswer(one.size(), 10)
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(one.length(), 10)
    self.assertAnswer(one.front(), QChar('e'))
    self.assertAnswer(one.toLower(), 'ello world')
    self.assertAnswer(one.toUpper(), 'ELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'ello world')
    self.assertAnswer(one.trimmed(), 'ello World')
    self.assertAnswer(one.simplified(), 'ello World')
    self.assertAnswer(one.toHtmlEscaped(), 'ello World')
    self.assertAnswer(one.nullTerminated(), 'ello World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'ello World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'ello World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'ello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([101, 108, 108, 111, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.removeFirst(), 'bcdefgh')
    self.assertAnswer(other.size(), 7)
    self.assertAnswer(other.count(), 7)
    self.assertAnswer(other.length(), 7)
    self.assertAnswer(other.front(), QChar('b'))
    self.assertAnswer(other.toLower(), 'bcdefgh')
    self.assertAnswer(other.toUpper(), 'BCDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'bcdefgh')
    self.assertAnswer(other.trimmed(), 'bcdefgh')
    self.assertAnswer(other.simplified(), 'bcdefgh')
    self.assertAnswer(other.toHtmlEscaped(), 'bcdefgh')
    self.assertAnswer(other.nullTerminated(), 'bcdefgh')
    self.assertAnswer(other.toLatin1(), QByteArray(b'bcdefgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'bcdefgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'bcdefgh'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([98, 99, 100, 101, 102, 103, 104]))

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other = self.one, self.other
    #  QString &QString::removeLast()
    self.assertAnswer(one.removeLast(), 'Hello Worl')
    self.assertAnswer(one.size(), 10)
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(one.length(), 10)
    self.assertAnswer(one.back(), QChar('l'))
    self.assertAnswer(one.toLower(), 'hello worl')
    self.assertAnswer(one.toUpper(), 'HELLO WORL')
    self.assertAnswer(one.toCaseFolded(), 'hello worl')
    self.assertAnswer(one.trimmed(), 'Hello Worl')
    self.assertAnswer(one.simplified(), 'Hello Worl')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worl')
    self.assertAnswer(one.nullTerminated(), 'Hello Worl')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worl'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worl'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Worl'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 108, 108, 111, 32, 87, 111, 114, 108]))
    self.assertAnswer(other.removeLast(), 'abcdefg')
    self.assertAnswer(other.size(), 7)
    self.assertAnswer(other.count(), 7)
    self.assertAnswer(other.length(), 7)
    self.assertAnswer(other.back(), QChar('g'))
    self.assertAnswer(other.toLower(), 'abcdefg')
    self.assertAnswer(other.toUpper(), 'ABCDEFG')
    self.assertAnswer(other.toCaseFolded(), 'abcdefg')
    self.assertAnswer(other.trimmed(), 'abcdefg')
    self.assertAnswer(other.simplified(), 'abcdefg')
    self.assertAnswer(other.toHtmlEscaped(), 'abcdefg')
    self.assertAnswer(other.nullTerminated(), 'abcdefg')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcdefg'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcdefg'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcdefg'))
    self.assertAnswer(
        other.toUcs4(), QList['quint32']([97, 98, 99, 100, 101, 102, 103]))

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  QString &QString::replace(qsizetype i, qsizetype len, QChar after)
    self.assertAnswer(one.replace(2, 3, QChar('l')), 'Hel World')
    self.assertAnswer(one.size(), 9)
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.length(), 9)
    self.assertAnswer(one.toLower(), 'hel world')
    self.assertAnswer(one.toUpper(), 'HEL WORLD')
    self.assertAnswer(one.toCaseFolded(), 'hel world')
    self.assertAnswer(one.trimmed(), 'Hel World')
    self.assertAnswer(one.simplified(), 'Hel World')
    self.assertAnswer(one.toHtmlEscaped(), 'Hel World')
    self.assertAnswer(one.nullTerminated(), 'Hel World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hel World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hel World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hel World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 108, 32, 87, 111, 114, 108, 100]))
    self.assertAnswer(other.replace(3, 5, QChar('b')), 'abcb')
    self.assertAnswer(other.size(), 4)
    self.assertAnswer(other.count(), 4)
    self.assertAnswer(other.length(), 4)
    self.assertAnswer(other.back(), QChar('b'))
    self.assertAnswer(other.toLower(), 'abcb')
    self.assertAnswer(other.toUpper(), 'ABCB')
    self.assertAnswer(other.toCaseFolded(), 'abcb')
    self.assertAnswer(other.trimmed(), 'abcb')
    self.assertAnswer(other.simplified(), 'abcb')
    self.assertAnswer(other.toHtmlEscaped(), 'abcb')
    self.assertAnswer(other.nullTerminated(), 'abcb')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcb'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcb'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcb'))
    self.assertAnswer(other.toUcs4(), QList['quint32']([97, 98, 99, 98]))
    #  QString &QString::replace(qsizetype i, qsizetype len, const QString
    #      &after)
    self.assertAnswer(one.replace(2, 3, other), 'Heabcborld')
    self.assertAnswer(one.size(), 10)
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(one.length(), 10)
    self.assertAnswer(one.toLower(), 'heabcborld')
    self.assertAnswer(one.toUpper(), 'HEABCBORLD')
    self.assertAnswer(one.toCaseFolded(), 'heabcborld')
    self.assertAnswer(one.trimmed(), 'Heabcborld')
    self.assertAnswer(one.simplified(), 'Heabcborld')
    self.assertAnswer(one.toHtmlEscaped(), 'Heabcborld')
    self.assertAnswer(one.nullTerminated(), 'Heabcborld')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Heabcborld'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Heabcborld'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Heabcborld'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 97, 98, 99, 98, 111, 114, 108, 100]))
    self.assertAnswer(other.replace(3, 5, one), 'abcHeabcborld')
    self.assertAnswer(other.size(), 13)
    self.assertAnswer(other.count(), 13)
    self.assertAnswer(other.length(), 13)
    self.assertAnswer(other.capacity(), 13)
    self.assertAnswer(other.back(), QChar('d'))
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'abcheabcborld')
    self.assertAnswer(other.toUpper(), 'ABCHEABCBORLD')
    self.assertAnswer(other.toCaseFolded(), 'abcheabcborld')
    self.assertAnswer(other.trimmed(), 'abcHeabcborld')
    self.assertAnswer(other.simplified(), 'abcHeabcborld')
    self.assertAnswer(other.toHtmlEscaped(), 'abcHeabcborld')
    self.assertAnswer(other.nullTerminated(), 'abcHeabcborld')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcHeabcborld'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcHeabcborld'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcHeabcborld'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [97, 98, 99, 72, 101, 97, 98, 99, 98, 111, 114, 108, 100]))
    #  QString &QString::replace(QChar before, QChar after,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(
            QChar('l'), QChar('b'), Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(one.toLower(), 'heabcborbd')
    self.assertAnswer(one.toUpper(), 'HEABCBORBD')
    self.assertAnswer(one.toCaseFolded(), 'heabcborbd')
    self.assertAnswer(one.trimmed(), 'Heabcborbd')
    self.assertAnswer(one.simplified(), 'Heabcborbd')
    self.assertAnswer(one.toHtmlEscaped(), 'Heabcborbd')
    self.assertAnswer(one.nullTerminated(), 'Heabcborbd')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Heabcborbd'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Heabcborbd'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Heabcborbd'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32']([72, 101, 97, 98, 99, 98, 111, 114, 98, 100]))
    self.assertAnswer(
        other.replace(
            QChar('b'), QChar('='), Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(other.toLower(), 'a=chea=c=orld')
    self.assertAnswer(other.toUpper(), 'A=CHEA=C=ORLD')
    self.assertAnswer(other.toCaseFolded(), 'a=chea=c=orld')
    self.assertAnswer(other.trimmed(), 'a=cHea=c=orld')
    self.assertAnswer(other.simplified(), 'a=cHea=c=orld')
    self.assertAnswer(other.toHtmlEscaped(), 'a=cHea=c=orld')
    self.assertAnswer(other.nullTerminated(), 'a=cHea=c=orld')
    self.assertAnswer(other.toLatin1(), QByteArray(b'a=cHea=c=orld'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'a=cHea=c=orld'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'a=cHea=c=orld'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [97, 61, 99, 72, 101, 97, 61, 99, 61, 111, 114, 108, 100]))
    self.assertAnswer(one.replace(QChar('l'), QChar('b')), 'Heabcborbd')
    #  QString &QString::replace(QLatin1StringView before, QLatin1StringView
    #      after, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(
            QLatin1String('Hello World'),
            QLatin1String('abcdefgh'),
            Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(
            QLatin1String('abcdefgh'),
            QLatin1String('x=1; y=2'),
            Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(
        one.replace(QLatin1String('Hello World'), QLatin1String('abcdefgh')),
        'Heabcborbd')
    #  QString &QString::replace(QLatin1StringView before, const QString
    #      &after, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(
            QLatin1String('Hello World'),
            other,
            Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(
            QLatin1String('abcdefgh'),
            one,
            Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(
        one.replace(QLatin1String('Hello World'), other), 'Heabcborbd')
    #  QString &QString::replace(const QString &before, QLatin1StringView
    #      after, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(
            other,
            QLatin1String('Hello World'),
            Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(
            one,
            QLatin1String('abcdefgh'),
            Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(
        one.replace(other, QLatin1String('Hello World')), 'Heabcborbd')
    #  QString &QString::replace(const QString &before, const QString &after,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(other, other, Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(one, one, Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(one.replace(other, other), 'Heabcborbd')
    #  QString &QString::replace(QChar c, const QString &after,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(QChar('l'), other, Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(QChar('b'), one, Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(one.replace(QChar('l'), other), 'Heabcborbd')
    #  QString &QString::replace(QChar c, QLatin1StringView after,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(
            QChar('l'),
            QLatin1String('Hello World'),
            Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(
            QChar('b'),
            QLatin1String('abcdefgh'),
            Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
    self.assertAnswer(
        one.replace(QChar('l'), QLatin1String('Hello World')), 'Heabcborbd')
    #  QString &QString::replace(const QRegularExpression &re, const QString
    #      &after)
    self.assertAnswer(
        one.replace(QRegularExpression('l+(o)'), other), 'Heabcborbd')
    self.assertAnswer(
        other.replace(QRegularExpression('[a-e]+'), one),
        'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd')
    self.assertAnswer(other.size(), 57)
    self.assertAnswer(other.count(), 57)
    self.assertAnswer(other.length(), 57)
    self.assertAnswer(other.capacity(), 119)
    self.assertAnswer(other.front(), QChar('H'))
    self.assertAnswer(
        other.toLower(),
        'heabcborbd=heabcborbdhheabcborbd=heabcborbd=orlheabcborbd')
    self.assertAnswer(
        other.toUpper(),
        'HEABCBORBD=HEABCBORBDHHEABCBORBD=HEABCBORBD=ORLHEABCBORBD')
    self.assertAnswer(
        other.toCaseFolded(),
        'heabcborbd=heabcborbdhheabcborbd=heabcborbd=orlheabcborbd')
    self.assertAnswer(
        other.trimmed(),
        'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd')
    self.assertAnswer(
        other.simplified(),
        'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd')
    self.assertAnswer(
        other.toHtmlEscaped(),
        'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd')
    self.assertAnswer(
        other.nullTerminated(),
        'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd')
    self.assertAnswer(
        other.toLatin1(),
        QByteArray(
            b'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd'))
    self.assertAnswer(
        other.toUtf8(),
        QByteArray(
            b'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd'))
    self.assertAnswer(
        other.toLocal8Bit(),
        QByteArray(
            b'Heabcborbd=HeabcborbdHHeabcborbd=Heabcborbd=orlHeabcborbd'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                97,
                98,
                99,
                98,
                111,
                114,
                98,
                100,
                61,
                72,
                101,
                97,
                98,
                99,
                98,
                111,
                114,
                98,
                100,
                72,
                72,
                101,
                97,
                98,
                99,
                98,
                111,
                114,
                98,
                100,
                61,
                72,
                101,
                97,
                98,
                99,
                98,
                111,
                114,
                98,
                100,
                61,
                111,
                114,
                108,
                72,
                101,
                97,
                98,
                99,
                98,
                111,
                114,
                98,
                100]))

  def test_null_terminate(self) -> None:
    """What 'nullTerminate' answers."""
    one, other = self.one, self.other
    #  QString &QString::nullTerminate()
    self.assertAnswer(one.nullTerminate(), 'Hello World')
    self.assertAnswer(other.nullTerminate(), 'abcdefgh')

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  iterator QString::begin()
    self.assertIsNotNone(one.begin())
    self.assertIsNotNone(other.begin())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  iterator QString::end()
    self.assertIsNotNone(one.end())
    self.assertIsNotNone(other.end())

  def test_push_back(self) -> None:
    """What 'push_back' answers."""
    one, other = self.one, self.other
    #  void QString::push_back(QChar c)
    one.push_back(QChar('l'))
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(one.count(), 12)
    self.assertAnswer(one.length(), 12)
    self.assertAnswer(one.capacity(), 23)
    self.assertAnswer(one.back(), QChar('l'))
    self.assertAnswer(one.toLower(), 'hello worldl')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDL')
    self.assertAnswer(one.toCaseFolded(), 'hello worldl')
    self.assertAnswer(one.trimmed(), 'Hello Worldl')
    self.assertAnswer(one.simplified(), 'Hello Worldl')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worldl')
    self.assertAnswer(one.nullTerminated(), 'Hello Worldl')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worldl'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worldl'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'Hello Worldl'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100, 108]))
    other.push_back(QChar('b'))
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.length(), 9)
    self.assertAnswer(other.capacity(), 23)
    self.assertAnswer(other.back(), QChar('b'))
    self.assertAnswer(other.toLower(), 'abcdefghb')
    self.assertAnswer(other.toUpper(), 'ABCDEFGHB')
    self.assertAnswer(other.toCaseFolded(), 'abcdefghb')
    self.assertAnswer(other.trimmed(), 'abcdefghb')
    self.assertAnswer(other.simplified(), 'abcdefghb')
    self.assertAnswer(other.toHtmlEscaped(), 'abcdefghb')
    self.assertAnswer(other.nullTerminated(), 'abcdefghb')
    self.assertAnswer(other.toLatin1(), QByteArray(b'abcdefghb'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'abcdefghb'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'abcdefghb'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([97, 98, 99, 100, 101, 102, 103, 104, 98]))
    #  void QString::push_back(const QString &s)
    one.push_back(other)
    self.assertAnswer(one.size(), 21)
    self.assertAnswer(one.count(), 21)
    self.assertAnswer(one.length(), 21)
    self.assertAnswer(one.back(), QChar('b'))
    self.assertAnswer(one.toLower(), 'hello worldlabcdefghb')
    self.assertAnswer(one.toUpper(), 'HELLO WORLDLABCDEFGHB')
    self.assertAnswer(one.toCaseFolded(), 'hello worldlabcdefghb')
    self.assertAnswer(one.trimmed(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.simplified(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.toHtmlEscaped(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.nullTerminated(), 'Hello Worldlabcdefghb')
    self.assertAnswer(one.toLatin1(), QByteArray(b'Hello Worldlabcdefghb'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'Hello Worldlabcdefghb'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'Hello Worldlabcdefghb'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))
    other.push_back(one)
    self.assertAnswer(other.size(), 30)
    self.assertAnswer(other.count(), 30)
    self.assertAnswer(other.length(), 30)
    self.assertAnswer(other.capacity(), 55)
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'abcdefghbhello worldlabcdefghb')
    self.assertAnswer(other.toUpper(), 'ABCDEFGHBHELLO WORLDLABCDEFGHB')
    self.assertAnswer(other.toCaseFolded(), 'abcdefghbhello worldlabcdefghb')
    self.assertAnswer(other.trimmed(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(other.simplified(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(
        other.toHtmlEscaped(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(
        other.nullTerminated(), 'abcdefghbHello Worldlabcdefghb')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'abcdefghbHello Worldlabcdefghb'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'abcdefghbHello Worldlabcdefghb'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'abcdefghbHello Worldlabcdefghb'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                108,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                98]))

  def test_push_front(self) -> None:
    """What 'push_front' answers."""
    one, other = self.one, self.other
    #  void QString::push_front(QChar c)
    one.push_front(QChar('l'))
    self.assertAnswer(one.size(), 12)
    self.assertAnswer(one.count(), 12)
    self.assertAnswer(one.length(), 12)
    self.assertAnswer(one.capacity(), 23)
    self.assertAnswer(one.front(), QChar('l'))
    self.assertAnswer(one.toLower(), 'lhello world')
    self.assertAnswer(one.toUpper(), 'LHELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'lhello world')
    self.assertAnswer(one.trimmed(), 'lHello World')
    self.assertAnswer(one.simplified(), 'lHello World')
    self.assertAnswer(one.toHtmlEscaped(), 'lHello World')
    self.assertAnswer(one.nullTerminated(), 'lHello World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'lHello World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'lHello World'))
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b'lHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [108, 72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100]))
    other.push_front(QChar('b'))
    self.assertAnswer(other.size(), 9)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.length(), 9)
    self.assertAnswer(other.capacity(), 23)
    self.assertAnswer(other.front(), QChar('b'))
    self.assertAnswer(other.toLower(), 'babcdefgh')
    self.assertAnswer(other.toUpper(), 'BABCDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'babcdefgh')
    self.assertAnswer(other.trimmed(), 'babcdefgh')
    self.assertAnswer(other.simplified(), 'babcdefgh')
    self.assertAnswer(other.toHtmlEscaped(), 'babcdefgh')
    self.assertAnswer(other.nullTerminated(), 'babcdefgh')
    self.assertAnswer(other.toLatin1(), QByteArray(b'babcdefgh'))
    self.assertAnswer(other.toUtf8(), QByteArray(b'babcdefgh'))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b'babcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32']([98, 97, 98, 99, 100, 101, 102, 103, 104]))
    #  void QString::push_front(const QString &s)
    one.push_front(other)
    self.assertAnswer(one.size(), 21)
    self.assertAnswer(one.count(), 21)
    self.assertAnswer(one.length(), 21)
    self.assertAnswer(one.capacity(), 55)
    self.assertAnswer(one.front(), QChar('b'))
    self.assertAnswer(one.toLower(), 'babcdefghlhello world')
    self.assertAnswer(one.toUpper(), 'BABCDEFGHLHELLO WORLD')
    self.assertAnswer(one.toCaseFolded(), 'babcdefghlhello world')
    self.assertAnswer(one.trimmed(), 'babcdefghlHello World')
    self.assertAnswer(one.simplified(), 'babcdefghlHello World')
    self.assertAnswer(one.toHtmlEscaped(), 'babcdefghlHello World')
    self.assertAnswer(one.nullTerminated(), 'babcdefghlHello World')
    self.assertAnswer(one.toLatin1(), QByteArray(b'babcdefghlHello World'))
    self.assertAnswer(one.toUtf8(), QByteArray(b'babcdefghlHello World'))
    self.assertAnswer(
        one.toLocal8Bit(), QByteArray(b'babcdefghlHello World'))
    self.assertAnswer(
        one.toUcs4(),
        QList['quint32'](
            [
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100]))
    other.push_front(one)
    self.assertAnswer(other.size(), 30)
    self.assertAnswer(other.count(), 30)
    self.assertAnswer(other.length(), 30)
    self.assertAnswer(other.capacity(), 55)
    self.assertAnswer(other.isLower(), False)
    self.assertAnswer(other.toLower(), 'babcdefghlhello worldbabcdefgh')
    self.assertAnswer(other.toUpper(), 'BABCDEFGHLHELLO WORLDBABCDEFGH')
    self.assertAnswer(other.toCaseFolded(), 'babcdefghlhello worldbabcdefgh')
    self.assertAnswer(other.trimmed(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(other.simplified(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toHtmlEscaped(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.nullTerminated(), 'babcdefghlHello Worldbabcdefgh')
    self.assertAnswer(
        other.toLatin1(), QByteArray(b'babcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUtf8(), QByteArray(b'babcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toLocal8Bit(), QByteArray(b'babcdefghlHello Worldbabcdefgh'))
    self.assertAnswer(
        other.toUcs4(),
        QList['quint32'](
            [
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104,
                108,
                72,
                101,
                108,
                108,
                111,
                32,
                87,
                111,
                114,
                108,
                100,
                98,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104]))

  def test_shrink_to_fit(self) -> None:
    """What 'shrink_to_fit' answers."""
    one, other = self.one, self.other
    #  void QString::shrink_to_fit()
    one.shrink_to_fit()
    other.shrink_to_fit()
