"""
TestQStringRef asks each function of QStringRef what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QChar, QLatin1String, QList, Qt
from cutienator.QtCore5Compat import QStringRef

from tests.charon_test import CharonTest


class TestQStringRef(CharonTest):
  """The functions of QStringRef."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringRef()
    self.other = QStringRef()

  def test_string(self) -> None:
    """What 'string' answers."""
    one, other = self.one, self.other
    #  const QString *QStringRef::string() const
    self.assertIsNone(one.string())
    self.assertIsNone(other.string())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  int QStringRef::position() const
    self.assertAnswer(one.position(), 0)
    self.assertAnswer(other.position(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  int QStringRef::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QStringRef::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)
    #  int QStringRef::count(const QString &s, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.count('Hello World', Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(
        other.count('abcdefgh', Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(one.count('Hello World'), 0)
    #  int QStringRef::count(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.count(QChar('l'), Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(
        other.count(QChar('b'), Qt.CaseSensitivity.CaseSensitive), 0)
    self.assertAnswer(one.count(QChar('l')), 0)
    #  int QStringRef::count(const QStringRef &s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(one.count(other, Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(other.count(one, Qt.CaseSensitivity.CaseSensitive), 1)
    self.assertAnswer(one.count(other), 1)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QStringRef::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QStringRef::indexOf(const QString &str, int from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf('Hello World', 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.indexOf('abcdefgh', 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf('Hello World'), -1)
    self.assertAnswer(one.indexOf('Hello World', 2), -1)
    #  int QStringRef::indexOf(const QStringRef &str, int from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.indexOf(other, 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.indexOf(one, 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf(other), 0)
    self.assertAnswer(one.indexOf(other, 2), -1)
    #  int QStringRef::indexOf(QChar ch, int from, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.indexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.indexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.indexOf(QChar('l')), -1)
    self.assertAnswer(one.indexOf(QChar('l'), 2), -1)
    #  int QStringRef::indexOf(QLatin1String str, int from,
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
    self.assertAnswer(one.indexOf(QLatin1String('Hello World')), -1)
    self.assertAnswer(one.indexOf(QLatin1String('Hello World'), 2), -1)

  def test_last_index_of(self) -> None:
    """What 'lastIndexOf' answers."""
    one, other = self.one, self.other
    #  int QStringRef::lastIndexOf(const QStringRef &str, int from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(other, 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.lastIndexOf(one, 3, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(one.lastIndexOf(other), -1)
    self.assertAnswer(one.lastIndexOf(other, 2), -1)
    #  int QStringRef::lastIndexOf(const QString &str, int from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf('Hello World', 2, Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(
        other.lastIndexOf('abcdefgh', 3, Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(one.lastIndexOf('Hello World'), -1)
    self.assertAnswer(one.lastIndexOf('Hello World', 2), -1)
    #  int QStringRef::lastIndexOf(QChar ch, int from, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.lastIndexOf(QChar('l'), 2, Qt.CaseSensitivity.CaseSensitive), -1)
    self.assertAnswer(
        other.lastIndexOf(QChar('b'), 3, Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(one.lastIndexOf(QChar('l')), -1)
    self.assertAnswer(one.lastIndexOf(QChar('l'), 2), -1)
    #  int QStringRef::lastIndexOf(QLatin1String str, int from,
    #      Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.lastIndexOf(
            QLatin1String('Hello World'),
            2,
            Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(
        other.lastIndexOf(
            QLatin1String('abcdefgh'), 3, Qt.CaseSensitivity.CaseSensitive),
        -1)
    self.assertAnswer(one.lastIndexOf(QLatin1String('Hello World')), -1)
    self.assertAnswer(one.lastIndexOf(QLatin1String('Hello World'), 2), -1)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::contains(const QString &str, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.contains('Hello World', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains('abcdefgh', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.contains('x=1; y=2', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.contains('Hello World'), False)
    #  bool QStringRef::contains(const QStringRef &str, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.contains(other, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.contains(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.contains(QStringRef(), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.contains(other), True)
    #  bool QStringRef::contains(QChar ch, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(QChar('b'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.contains(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.contains(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(one.contains(QChar('l')), False)
    #  bool QStringRef::contains(QLatin1String str, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.contains(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.contains(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        one.contains(
            QLatin1String('x=1; y=2'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.contains(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.contains(QLatin1String('Hello World')), False)

  def test_split(self) -> None:
    """What 'split' answers."""
    one, other = self.one, self.other
    #  QList<QStringRef> QStringRef::split(const QString &sep,
    #      Qt::SplitBehavior behavior, Qt::CaseSensitivity cs) const
    self.assertEqual(
        len(
            one.split(
                'Hello World',
                Qt.SplitBehavior.SkipEmptyParts,
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertEqual(
        len(
            other.split(
                'abcdefgh',
                Qt.SplitBehavior.SkipEmptyParts,
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertEqual(len(one.split('Hello World')), 1)
    self.assertEqual(
        len(one.split('Hello World', Qt.SplitBehavior.SkipEmptyParts)), 0)
    #  QList<QStringRef> QStringRef::split(QChar sep, Qt::SplitBehavior
    #      behavior, Qt::CaseSensitivity cs) const
    self.assertEqual(
        len(
            one.split(
                QChar('l'),
                Qt.SplitBehavior.SkipEmptyParts,
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertEqual(
        len(
            other.split(
                QChar('b'),
                Qt.SplitBehavior.SkipEmptyParts,
                Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertEqual(len(one.split(QChar('l'))), 1)
    self.assertEqual(
        len(one.split(QChar('l'), Qt.SplitBehavior.SkipEmptyParts)), 0)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  QStringRef QStringRef::left(int n) const
    given = one.left(2)
    self.assertIs(type(given), QStringRef)
    given = other.left(3)
    self.assertIs(type(given), QStringRef)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  QStringRef QStringRef::right(int n) const
    given = one.right(2)
    self.assertIs(type(given), QStringRef)
    given = other.right(3)
    self.assertIs(type(given), QStringRef)

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  QStringRef QStringRef::mid(int pos, int n) const
    given = one.mid(2, 3)
    self.assertIs(type(given), QStringRef)
    given = other.mid(3, 5)
    self.assertIs(type(given), QStringRef)
    given = one.mid(2)
    self.assertIs(type(given), QStringRef)

  def test_is_right_to_left(self) -> None:
    """What 'isRightToLeft' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::isRightToLeft() const
    self.assertAnswer(one.isRightToLeft(), False)
    self.assertAnswer(other.isRightToLeft(), False)

  def test_starts_with(self) -> None:
    """What 'startsWith' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::startsWith(QStringView s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.startsWith('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.startsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        one.startsWith('x=1; y=2', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.startsWith('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.startsWith('Hello World'), False)
    #  bool QStringRef::startsWith(QLatin1String s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.startsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.startsWith(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        one.startsWith(
            QLatin1String('x=1; y=2'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.startsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.startsWith(QLatin1String('Hello World')), False)
    #  bool QStringRef::startsWith(QChar c, Qt::CaseSensitivity cs) const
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
    #  bool QStringRef::startsWith(const QStringRef &c, Qt::CaseSensitivity
    #      cs) const
    self.assertAnswer(
        one.startsWith(other, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.startsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.startsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.startsWith(QStringRef(), Qt.CaseSensitivity.CaseSensitive),
        True)
    self.assertAnswer(one.startsWith(other), True)

  def test_ends_with(self) -> None:
    """What 'endsWith' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::endsWith(QStringView s, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.endsWith('Hello World', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith('abcdefgh', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.endsWith('x=1; y=2', Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith('Hello World', Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.endsWith('Hello World'), False)
    #  bool QStringRef::endsWith(QLatin1String s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.endsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.endsWith(
            QLatin1String('abcdefgh'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        one.endsWith(
            QLatin1String('x=1; y=2'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(
        other.endsWith(
            QLatin1String('Hello World'), Qt.CaseSensitivity.CaseSensitive),
        False)
    self.assertAnswer(one.endsWith(QLatin1String('Hello World')), False)
    #  bool QStringRef::endsWith(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        one.endsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(QChar('b'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        one.endsWith(QChar('='), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(
        other.endsWith(QChar('l'), Qt.CaseSensitivity.CaseSensitive), False)
    self.assertAnswer(one.endsWith(QChar('l')), False)
    #  bool QStringRef::endsWith(const QStringRef &c, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        one.endsWith(other, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.endsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        one.endsWith(one, Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(
        other.endsWith(QStringRef(), Qt.CaseSensitivity.CaseSensitive), True)
    self.assertAnswer(one.endsWith(other), True)

  def test_unicode(self) -> None:
    """What 'unicode' answers."""
    one, other = self.one, self.other
    #  const QChar *QStringRef::unicode() const
    self.assertIsNotNone(one.unicode())
    self.assertIsNotNone(other.unicode())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  const QChar *QStringRef::data() const
    self.assertIsNotNone(one.data())
    self.assertIsNotNone(other.data())

  def test_const_data(self) -> None:
    """What 'constData' answers."""
    one, other = self.one, self.other
    #  const QChar *QStringRef::constData() const
    self.assertIsNotNone(one.constData())
    self.assertIsNotNone(other.constData())

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringRef::begin() const
    self.assertIsNotNone(one.begin())
    self.assertIsNotNone(other.begin())

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringRef::cbegin() const
    self.assertIsNotNone(one.cbegin())
    self.assertIsNotNone(other.cbegin())

  def test_const_begin(self) -> None:
    """What 'constBegin' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringRef::constBegin() const
    self.assertIsNotNone(one.constBegin())
    self.assertIsNotNone(other.constBegin())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringRef::end() const
    self.assertIsNotNone(one.end())
    self.assertIsNotNone(other.end())

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringRef::cend() const
    self.assertIsNotNone(one.cend())
    self.assertIsNotNone(other.cend())

  def test_const_end(self) -> None:
    """What 'constEnd' answers."""
    one, other = self.one, self.other
    #  const_iterator QStringRef::constEnd() const
    self.assertIsNotNone(one.constEnd())
    self.assertIsNotNone(other.constEnd())

  def test_to_latin1(self) -> None:
    """What 'toLatin1' answers."""
    one, other = self.one, self.other
    #  QByteArray QStringRef::toLatin1() const
    self.assertAnswer(one.toLatin1(), QByteArray(b''))
    self.assertAnswer(other.toLatin1(), QByteArray(b''))

  def test_to_utf8(self) -> None:
    """What 'toUtf8' answers."""
    one, other = self.one, self.other
    #  QByteArray QStringRef::toUtf8() const
    self.assertAnswer(one.toUtf8(), QByteArray(b''))
    self.assertAnswer(other.toUtf8(), QByteArray(b''))

  def test_to_local8_bit(self) -> None:
    """What 'toLocal8Bit' answers."""
    one, other = self.one, self.other
    #  QByteArray QStringRef::toLocal8Bit() const
    self.assertAnswer(one.toLocal8Bit(), QByteArray(b''))
    self.assertAnswer(other.toLocal8Bit(), QByteArray(b''))

  def test_to_ucs4(self) -> None:
    """What 'toUcs4' answers."""
    one, other = self.one, self.other
    #  QList<uint> QStringRef::toUcs4() const
    self.assertAnswer(one.toUcs4(), QList['quint32']([]))
    self.assertAnswer(other.toUcs4(), QList['quint32']([]))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QStringRef::toString() const
    self.assertAnswer(one.toString(), '')
    self.assertAnswer(other.toString(), '')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QStringRef::compare(const QString &s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        self.sign(
            one.compare('Hello World', Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            other.compare('abcdefgh', Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(self.sign(one.compare('Hello World')), -1)
    #  int QStringRef::compare(const QStringRef &s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        self.sign(one.compare(other, Qt.CaseSensitivity.CaseSensitive)), 0)
    self.assertAnswer(
        self.sign(other.compare(one, Qt.CaseSensitivity.CaseSensitive)), 0)
    self.assertAnswer(self.sign(one.compare(other)), 0)
    #  int QStringRef::compare(QChar c, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        self.sign(one.compare(QChar('l'), Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            other.compare(QChar('b'), Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(self.sign(one.compare(QChar('l'))), -1)
    #  int QStringRef::compare(QLatin1String s, Qt::CaseSensitivity cs) const
    self.assertAnswer(
        self.sign(
            one.compare(
                QLatin1String('Hello World'),
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            other.compare(
                QLatin1String('abcdefgh'),
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(one.compare(QLatin1String('Hello World'))), -1)
    #  int QStringRef::compare(const QByteArray &s, Qt::CaseSensitivity cs)
    #      const
    self.assertAnswer(
        self.sign(
            one.compare(
                QByteArray(b'Hello World'),
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            other.compare(
                QByteArray(b'abcdefgh'), Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(self.sign(one.compare(QByteArray(b'Hello World'))), -1)
    #  int QStringRef::compare(const QStringRef &s1, const QString &s2,
    #      Qt::CaseSensitivity a2)
    self.assertAnswer(
        self.sign(
            QStringRef.compare(
                other, 'Hello World', Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            QStringRef.compare(
                one, 'abcdefgh', Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(QStringRef.compare(other, 'Hello World')), -1)
    #  int QStringRef::compare(const QStringRef &s1, const QStringRef &s2,
    #      Qt::CaseSensitivity a2)
    self.assertAnswer(
        self.sign(
            QStringRef.compare(
                other, other, Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(
        self.sign(
            QStringRef.compare(one, one, Qt.CaseSensitivity.CaseSensitive)),
        0)
    self.assertAnswer(self.sign(QStringRef.compare(other, other)), 0)
    #  int QStringRef::compare(const QStringRef &s1, QLatin1String s2,
    #      Qt::CaseSensitivity cs)
    self.assertAnswer(
        self.sign(
            QStringRef.compare(
                other,
                QLatin1String('Hello World'),
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(
            QStringRef.compare(
                one,
                QLatin1String('abcdefgh'),
                Qt.CaseSensitivity.CaseSensitive)),
        -1)
    self.assertAnswer(
        self.sign(QStringRef.compare(other, QLatin1String('Hello World'))),
        -1)

  def test_locale_aware_compare(self) -> None:
    """What 'localeAwareCompare' answers."""
    one, other = self.one, self.other
    #  int QStringRef::localeAwareCompare(const QString &s) const
    self.assertAnswer(self.sign(one.localeAwareCompare('Hello World')), -1)
    self.assertAnswer(self.sign(other.localeAwareCompare('abcdefgh')), -1)
    #  int QStringRef::localeAwareCompare(const QStringRef &s) const
    self.assertAnswer(self.sign(one.localeAwareCompare(other)), 0)
    self.assertAnswer(self.sign(other.localeAwareCompare(one)), 0)
    #  int QStringRef::localeAwareCompare(const QStringRef &s1, const QString
    #      &s2)
    self.assertAnswer(
        self.sign(QStringRef.localeAwareCompare(other, 'Hello World')), -1)
    self.assertAnswer(
        self.sign(QStringRef.localeAwareCompare(one, 'abcdefgh')), -1)
    #  int QStringRef::localeAwareCompare(const QStringRef &s1, const
    #      QStringRef &s2)
    self.assertAnswer(
        self.sign(QStringRef.localeAwareCompare(other, other)), 0)
    self.assertAnswer(self.sign(QStringRef.localeAwareCompare(one, one)), 0)

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other = self.one, self.other
    #  QStringRef QStringRef::trimmed() const
    given = one.trimmed()
    self.assertIs(type(given), QStringRef)
    given = other.trimmed()
    self.assertIs(type(given), QStringRef)

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QStringRef::toShort(bool *ok, int base) const
    self.assertAnswer(one.toShort(2), (0, False))
    self.assertAnswer(other.toShort(3), (0, False))
    self.assertAnswer(one.toShort(), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QStringRef::toUShort(bool *ok, int base) const
    self.assertAnswer(one.toUShort(2), (0, False))
    self.assertAnswer(other.toUShort(3), (0, False))
    self.assertAnswer(one.toUShort(), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QStringRef::toInt(bool *ok, int base) const
    self.assertAnswer(one.toInt(2), (0, False))
    self.assertAnswer(other.toInt(3), (0, False))
    self.assertAnswer(one.toInt(), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QStringRef::toUInt(bool *ok, int base) const
    self.assertAnswer(one.toUInt(2), (0, False))
    self.assertAnswer(other.toUInt(3), (0, False))
    self.assertAnswer(one.toUInt(), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QStringRef::toLong(bool *ok, int base) const
    self.assertAnswer(one.toLong(2), (0, False))
    self.assertAnswer(other.toLong(3), (0, False))
    self.assertAnswer(one.toLong(), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QStringRef::toULong(bool *ok, int base) const
    self.assertAnswer(one.toULong(2), (0, False))
    self.assertAnswer(other.toULong(3), (0, False))
    self.assertAnswer(one.toULong(), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QStringRef::toLongLong(bool *ok, int base) const
    self.assertAnswer(one.toLongLong(2), (0, False))
    self.assertAnswer(other.toLongLong(3), (0, False))
    self.assertAnswer(one.toLongLong(), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QStringRef::toULongLong(bool *ok, int base) const
    self.assertAnswer(one.toULongLong(2), (0, False))
    self.assertAnswer(other.toULongLong(3), (0, False))
    self.assertAnswer(one.toULongLong(), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QStringRef::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (0.0, False))
    self.assertAnswer(other.toFloat(), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QStringRef::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (0.0, False))
    self.assertAnswer(other.toDouble(), (0.0, False))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::operator==(const char *s) const
    self.assertAnswer(one == 'Hello World', False)
    self.assertAnswer(other == 'abcdefgh', False)
    self.assertAnswer(one == 'x=1; y=2', False)
    self.assertAnswer(other == 'Hello World', False)
    #  bool operator==(QChar a0, const QStringRef &a1)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QStringRef(), True)
    #  bool operator==(const QStringRef &s1, const QStringRef &s2)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QStringRef(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::operator!=(const char *s) const
    self.assertAnswer(one != 'Hello World', True)
    self.assertAnswer(other != 'abcdefgh', True)
    self.assertAnswer(one != 'x=1; y=2', True)
    self.assertAnswer(other != 'Hello World', True)
    #  bool operator!=(const QStringRef &s1, const QStringRef &s2)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QStringRef(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::operator<(const char *s) const
    self.assertAnswer(one < 'Hello World', True)
    self.assertAnswer(other < 'abcdefgh', True)
    self.assertAnswer(one < 'x=1; y=2', True)
    self.assertAnswer(other < 'Hello World', True)
    #  bool operator>(QChar a0, const QStringRef &a1)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QStringRef(), False)
    #  bool operator<(const QStringRef &s1, const QStringRef &s2)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QStringRef(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::operator<=(const char *s) const
    self.assertAnswer(one <= 'Hello World', True)
    self.assertAnswer(other <= 'abcdefgh', True)
    self.assertAnswer(one <= 'x=1; y=2', True)
    self.assertAnswer(other <= 'Hello World', True)
    #  bool operator<=(const QStringRef &s1, const QStringRef &s2)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QStringRef(), True)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::operator>(const char *s) const
    self.assertAnswer(one > 'Hello World', False)
    self.assertAnswer(other > 'abcdefgh', False)
    self.assertAnswer(one > 'x=1; y=2', False)
    self.assertAnswer(other > 'Hello World', False)
    #  bool operator<(QChar a0, const QStringRef &a1)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QStringRef(), False)
    #  bool operator>(const QStringRef &s1, const QStringRef &s2)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QStringRef(), False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool QStringRef::operator>=(const char *s) const
    self.assertAnswer(one >= 'Hello World', False)
    self.assertAnswer(other >= 'abcdefgh', False)
    self.assertAnswer(one >= 'x=1; y=2', False)
    self.assertAnswer(other >= 'Hello World', False)
    #  bool operator>=(const QStringRef &s1, const QStringRef &s2)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QStringRef(), True)

  def test_made(self) -> None:
    """What a new QStringRef answers."""
    one, other = self.one, self.other
    #  QStringRef::QStringRef()
    made = QStringRef()
    #  QStringRef::QStringRef(const QStringRef &other)
    made = QStringRef(other)
    made = QStringRef(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QStringRef::clear()
    one.clear()
    other.clear()
