"""
TestQString asks each function of QString what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtCore import QByteArrayView
from cutienator.QtCore import QChar
from cutienator.QtCore import QLatin1String
from cutienator.QtCore import QList
from cutienator.QtCore import QRegularExpression
from cutienator.QtCore import QString
from cutienator.QtCore import QStringList
from cutienator.QtCore import Qt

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
    self.assertAnswer(other.setNum(3, 3), '10')
    self.assertAnswer(one.setNum(2), '2')
    #  QString &QString::setNum(double a0, char format, int precision)
    self.assertAnswer(one.setNum(1.5, 'l', 2), '1.50')
    self.assertAnswer(other.setNum(0.25, 'b', 3), '0.250')
    self.assertAnswer(one.setNum(1.5), '1.5')
    self.assertAnswer(one.setNum(1.5, 'l'), '1.500000')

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

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QString &QString::operator+=(const QString &s)
    one += other
    other += one
    #  QString &QString::operator+=(QChar c)
    one += QChar('l')
    other += QChar('b')
    #  QString &QString::operator+=(const QString &s)
    one += other
    other += one
    #  QString &QString::operator+=(QLatin1StringView s)
    one += QLatin1String('Hello World')
    other += QLatin1String('abcdefgh')
    #  QString &QString::operator+=(const char *s)
    one += 'Hello World'
    other += 'abcdefgh'
    #  QString &QString::operator+=(const QByteArray &s)
    one += QByteArray(b'Hello World')
    other += QByteArray(b'abcdefgh')

  def test_made(self) -> None:
    """What a new QString answers."""
    #  QString::QString()
    made = QString()
    #  QString::QString(QChar ch)
    made = QString(QChar('l'))
    made = QString(QChar('b'))
    #  QString::QString(qsizetype size, QChar c)
    made = QString(2, QChar('l'))
    made = QString(3, QChar('b'))
    #  QString::QString(QLatin1StringView latin1)
    made = QString(QLatin1String('Hello World'))
    made = QString(QLatin1String('abcdefgh'))
    #  QString::QString(QStringView sv)
    made = QString('Hello World')
    made = QString('abcdefgh')
    #  QString::QString(const QByteArray &a)
    made = QString(QByteArray(b'Hello World'))
    made = QString(QByteArray(b'abcdefgh'))

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QString::resize(qsizetype size)
    one.resize(2)
    other.resize(3)
    #  void QString::resize(qsizetype size, QChar fillChar)
    one.resize(2, QChar('l'))
    other.resize(3, QChar('b'))

  def test_resize_for_overwrite(self) -> None:
    """What 'resizeForOverwrite' answers."""
    one, other = self.one, self.other
    #  void QString::resizeForOverwrite(qsizetype size)
    one.resizeForOverwrite(2)
    other.resizeForOverwrite(3)

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  QString &QString::fill(QChar c, qsizetype size)
    self.assertAnswer(one.fill(QChar('l'), 2), 'll')
    self.assertAnswer(other.fill(QChar('b'), 3), 'bbb')
    self.assertAnswer(one.fill(QChar('l')), 'll')

  def test_truncate(self) -> None:
    """What 'truncate' answers."""
    one, other = self.one, self.other
    #  void QString::truncate(qsizetype pos)
    one.truncate(2)
    other.truncate(3)

  def test_chop(self) -> None:
    """What 'chop' answers."""
    one, other = self.one, self.other
    #  void QString::chop(qsizetype n)
    one.chop(2)
    other.chop(3)

  def test_slice(self) -> None:
    """What 'slice' answers."""
    one, other = self.one, self.other
    #  QString &QString::slice(qsizetype pos)
    self.assertAnswer(one.slice(2), 'llo World')
    self.assertAnswer(other.slice(3), 'defgh')
    #  QString &QString::slice(qsizetype pos, qsizetype n)
    self.assertAnswer(one.slice(2, 3), 'o W')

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
    other.clear()

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  QString &QString::insert(qsizetype i, QChar c)
    self.assertAnswer(one.insert(2, QChar('l')), 'Helllo World')
    self.assertAnswer(other.insert(3, QChar('b')), 'abcbdefgh')
    #  QString &QString::insert(qsizetype i, const QString &s)
    self.assertAnswer(one.insert(2, other), 'Heabcbdefghlllo World')
    self.assertAnswer(other.insert(3, one), 'abcHeabcbdefghlllo Worldbdefgh')
    #  QString &QString::insert(qsizetype i, QLatin1StringView s)
    self.assertAnswer(
        one.insert(2, QLatin1String('Hello World')),
        'HeHello Worldabcbdefghlllo World')
    self.assertAnswer(
        other.insert(3, QLatin1String('abcdefgh')),
        'abcabcdefghHeabcbdefghlllo Worldbdefgh')
    #  QString &QString::insert(qsizetype i, const char *s)
    self.assertAnswer(
        one.insert(2, 'Hello World'),
        'HeHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        other.insert(3, 'abcdefgh'),
        'abcabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')
    #  QString &QString::insert(qsizetype i, const QByteArray &s)
    self.assertAnswer(
        one.insert(2, QByteArray(b'Hello World')),
        'HeHello WorldHello WorldHello Worldabcbdefghlllo World')
    self.assertAnswer(
        other.insert(3, QByteArray(b'abcdefgh')),
        'abcabcdefghabcdefghabcdefghHeabcbdefghlllo Worldbdefgh')

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  QString &QString::append(QChar c)
    self.assertAnswer(one.append(QChar('l')), 'Hello Worldl')
    self.assertAnswer(other.append(QChar('b')), 'abcdefghb')
    #  QString &QString::append(const QString &s)
    self.assertAnswer(one.append(other), 'Hello Worldlabcdefghb')
    self.assertAnswer(other.append(one), 'abcdefghbHello Worldlabcdefghb')
    #  QString &QString::append(QLatin1StringView s)
    self.assertAnswer(
        one.append(QLatin1String('Hello World')),
        'Hello WorldlabcdefghbHello World')
    self.assertAnswer(
        other.append(QLatin1String('abcdefgh')),
        'abcdefghbHello Worldlabcdefghbabcdefgh')
    #  QString &QString::append(const char *s)
    self.assertAnswer(
        one.append('Hello World'),
        'Hello WorldlabcdefghbHello WorldHello World')
    self.assertAnswer(
        other.append('abcdefgh'),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefgh')
    #  QString &QString::append(const QByteArray &s)
    self.assertAnswer(
        one.append(QByteArray(b'Hello World')),
        'Hello WorldlabcdefghbHello WorldHello WorldHello World')
    self.assertAnswer(
        other.append(QByteArray(b'abcdefgh')),
        'abcdefghbHello Worldlabcdefghbabcdefghabcdefghabcdefgh')

  def test_prepend(self) -> None:
    """What 'prepend' answers."""
    one, other = self.one, self.other
    #  QString &QString::prepend(QChar c)
    self.assertAnswer(one.prepend(QChar('l')), 'lHello World')
    self.assertAnswer(other.prepend(QChar('b')), 'babcdefgh')
    #  QString &QString::prepend(const QString &s)
    self.assertAnswer(one.prepend(other), 'babcdefghlHello World')
    self.assertAnswer(other.prepend(one), 'babcdefghlHello Worldbabcdefgh')
    #  QString &QString::prepend(QLatin1StringView s)
    self.assertAnswer(
        one.prepend(QLatin1String('Hello World')),
        'Hello WorldbabcdefghlHello World')
    self.assertAnswer(
        other.prepend(QLatin1String('abcdefgh')),
        'abcdefghbabcdefghlHello Worldbabcdefgh')
    #  QString &QString::prepend(const char *s)
    self.assertAnswer(
        one.prepend('Hello World'),
        'Hello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        other.prepend('abcdefgh'),
        'abcdefghabcdefghbabcdefghlHello Worldbabcdefgh')
    #  QString &QString::prepend(const QByteArray &s)
    self.assertAnswer(
        one.prepend(QByteArray(b'Hello World')),
        'Hello WorldHello WorldHello WorldbabcdefghlHello World')
    self.assertAnswer(
        other.prepend(QByteArray(b'abcdefgh')),
        'abcdefghabcdefghabcdefghbabcdefghlHello Worldbabcdefgh')

  def test_assign(self) -> None:
    """What 'assign' answers."""
    one, other = self.one, self.other
    #  QString &QString::assign(QAnyStringView s)
    self.assertAnswer(one.assign('Hello World'), 'Hello World')
    self.assertAnswer(other.assign('abcdefgh'), 'abcdefgh')
    #  QString &QString::assign(qsizetype n, QChar c)
    self.assertAnswer(one.assign(2, QChar('l')), 'll')
    self.assertAnswer(other.assign(3, QChar('b')), 'bbb')

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  QString &QString::remove(qsizetype i, qsizetype len)
    self.assertAnswer(one.remove(2, 3), 'He World')
    self.assertAnswer(other.remove(3, 5), 'abc')
    #  QString &QString::remove(QChar c, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.remove(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 'He Word')
    self.assertAnswer(
        other.remove(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 'ac')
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
    #  QString &QString::remove(const QString &s, Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.remove(other, Qt.CaseSensitivity.CaseSensitive), 'He Word')
    self.assertAnswer(
        other.remove(one, Qt.CaseSensitivity.CaseSensitive), 'ac')
    self.assertAnswer(one.remove(other), 'He Word')
    #  QString &QString::remove(const QRegularExpression &re)
    self.assertAnswer(one.remove(QRegularExpression('l+(o)')), 'He Word')
    self.assertAnswer(other.remove(QRegularExpression('[a-e]+')), '')

  def test_remove_at(self) -> None:
    """What 'removeAt' answers."""
    one, other = self.one, self.other
    #  QString &QString::removeAt(qsizetype pos)
    self.assertAnswer(one.removeAt(2), 'Helo World')
    self.assertAnswer(other.removeAt(3), 'abcefgh')

  def test_remove_first(self) -> None:
    """What 'removeFirst' answers."""
    one, other = self.one, self.other
    #  QString &QString::removeFirst()
    self.assertAnswer(one.removeFirst(), 'ello World')
    self.assertAnswer(other.removeFirst(), 'bcdefgh')

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other = self.one, self.other
    #  QString &QString::removeLast()
    self.assertAnswer(one.removeLast(), 'Hello Worl')
    self.assertAnswer(other.removeLast(), 'abcdefg')

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  QString &QString::replace(qsizetype i, qsizetype len, QChar after)
    self.assertAnswer(one.replace(2, 3, QChar('l')), 'Hel World')
    self.assertAnswer(other.replace(3, 5, QChar('b')), 'abcb')
    #  QString &QString::replace(qsizetype i, qsizetype len, const QString
    #      &after)
    self.assertAnswer(one.replace(2, 3, other), 'Heabcborld')
    self.assertAnswer(other.replace(3, 5, one), 'abcHeabcborld')
    #  QString &QString::replace(QChar before, QChar after,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        one.replace(
            QChar('l'), QChar('b'), Qt.CaseSensitivity.CaseSensitive),
        'Heabcborbd')
    self.assertAnswer(
        other.replace(
            QChar('b'), QChar('='), Qt.CaseSensitivity.CaseSensitive),
        'a=cHea=c=orld')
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

  def test_null_terminate(self) -> None:
    """What 'nullTerminate' answers."""
    one, other = self.one, self.other
    #  QString &QString::nullTerminate()
    self.assertAnswer(one.nullTerminate(), 'Hello World')
    self.assertAnswer(other.nullTerminate(), 'abcdefgh')

  def test_push_back(self) -> None:
    """What 'push_back' answers."""
    one, other = self.one, self.other
    #  void QString::push_back(QChar c)
    one.push_back(QChar('l'))
    other.push_back(QChar('b'))
    #  void QString::push_back(const QString &s)
    one.push_back(other)
    other.push_back(one)

  def test_push_front(self) -> None:
    """What 'push_front' answers."""
    one, other = self.one, self.other
    #  void QString::push_front(QChar c)
    one.push_front(QChar('l'))
    other.push_front(QChar('b'))
    #  void QString::push_front(const QString &s)
    one.push_front(other)
    other.push_front(one)

  def test_shrink_to_fit(self) -> None:
    """What 'shrink_to_fit' answers."""
    one, other = self.one, self.other
    #  void QString::shrink_to_fit()
    one.shrink_to_fit()
    other.shrink_to_fit()
