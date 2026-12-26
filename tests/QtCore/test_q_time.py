"""
TestQTime asks each function of QTime what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QTime, Qt

from tests.charon_test import CharonTest


class TestQTime(CharonTest):
  """The functions of QTime."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTime(13, 45, 30, 250)
    self.other = QTime(6, 5, 4, 3)
    self.empty = QTime()

  def test_from_msecs_since_start_of_day(self) -> None:
    """What 'fromMSecsSinceStartOfDay' answers."""
    #  QTime QTime::fromMSecsSinceStartOfDay(int msecs)
    self.assertAnswer(QTime.fromMSecsSinceStartOfDay(2), QTime(0, 0, 0, 2))
    self.assertAnswer(QTime.fromMSecsSinceStartOfDay(3), QTime(0, 0, 0, 3))

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QTime QTime::fromString(QStringView string, Qt::DateFormat format)
    self.assertAnswer(
        QTime.fromString('Hello World', Qt.DateFormat.ISODate), QTime())
    self.assertAnswer(
        QTime.fromString('abcdefgh', Qt.DateFormat.ISODateWithMs), QTime())
    self.assertAnswer(QTime.fromString('Hello World'), QTime())
    #  QTime QTime::fromString(QStringView string, QStringView format)
    self.assertAnswer(QTime.fromString('Hello World', 'abcdefgh'), QTime())
    self.assertAnswer(QTime.fromString('abcdefgh', 'x=1; y=2'), QTime())

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTime::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTime::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)
    #  bool QTime::isValid(int h, int m, int s, int ms)
    self.assertAnswer(QTime.isValid(2, 3, 5, 7), True)
    self.assertAnswer(QTime.isValid(3, 5, 7, 2), True)
    self.assertAnswer(QTime.isValid(5, 7, 2, 3), True)
    self.assertAnswer(QTime.isValid(7, 2, 3, 5), True)
    self.assertAnswer(QTime.isValid(2, 3, 5), True)

  def test_hour(self) -> None:
    """What 'hour' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QTime::hour() const
    self.assertAnswer(one.hour(), 13)
    self.assertAnswer(other.hour(), 6)
    self.assertAnswer(empty.hour(), -1)

  def test_minute(self) -> None:
    """What 'minute' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QTime::minute() const
    self.assertAnswer(one.minute(), 45)
    self.assertAnswer(other.minute(), 5)
    self.assertAnswer(empty.minute(), -1)

  def test_second(self) -> None:
    """What 'second' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QTime::second() const
    self.assertAnswer(one.second(), 30)
    self.assertAnswer(other.second(), 4)
    self.assertAnswer(empty.second(), -1)

  def test_msec(self) -> None:
    """What 'msec' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QTime::msec() const
    self.assertAnswer(one.msec(), 250)
    self.assertAnswer(other.msec(), 3)
    self.assertAnswer(empty.msec(), -1)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QTime::toString(Qt::DateFormat f) const
    self.assertAnswer(one.toString(Qt.DateFormat.ISODate), '13:45:30')
    self.assertAnswer(
        other.toString(Qt.DateFormat.ISODateWithMs), '06:05:04.003')
    self.assertAnswer(one.toString(), '13:45:30')
    #  QString QTime::toString(const QString &format) const
    self.assertAnswer(one.toString('Hello World'), '13ello World')
    self.assertAnswer(other.toString('abcdefgh'), 'ambcdefg6')

  def test_add_secs(self) -> None:
    """What 'addSecs' answers."""
    one, other = self.one, self.other
    #  QTime QTime::addSecs(int secs) const
    self.assertAnswer(one.addSecs(2), QTime(13, 45, 32, 250))
    self.assertAnswer(other.addSecs(3), QTime(6, 5, 7, 3))

  def test_secs_to(self) -> None:
    """What 'secsTo' answers."""
    one, other = self.one, self.other
    #  int QTime::secsTo(QTime t) const
    self.assertAnswer(one.secsTo(other), -27626)
    self.assertAnswer(other.secsTo(one), 27626)

  def test_add_msecs(self) -> None:
    """What 'addMSecs' answers."""
    one, other = self.one, self.other
    #  QTime QTime::addMSecs(int ms) const
    self.assertAnswer(one.addMSecs(2), QTime(13, 45, 30, 252))
    self.assertAnswer(other.addMSecs(3), QTime(6, 5, 4, 6))

  def test_msecs_to(self) -> None:
    """What 'msecsTo' answers."""
    one, other = self.one, self.other
    #  int QTime::msecsTo(QTime t) const
    self.assertAnswer(one.msecsTo(other), -27626247)
    self.assertAnswer(other.msecsTo(one), 27626247)

  def test_msecs_since_start_of_day(self) -> None:
    """What 'msecsSinceStartOfDay' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QTime::msecsSinceStartOfDay() const
    self.assertAnswer(one.msecsSinceStartOfDay(), 49530250)
    self.assertAnswer(other.msecsSinceStartOfDay(), 21904003)
    self.assertAnswer(empty.msecsSinceStartOfDay(), 0)

  def test_set_hms(self) -> None:
    """What 'setHMS' answers."""
    one, other = self.one, self.other
    #  bool QTime::setHMS(int h, int m, int s, int ms)
    self.assertAnswer(one.setHMS(2, 3, 5, 7), True)
    self.assertAnswer(one, QTime(2, 3, 5, 7))
    self.assertAnswer(other.setHMS(3, 5, 7, 2), True)
    self.assertAnswer(other, QTime(3, 5, 7, 2))
    self.assertAnswer(one.setHMS(5, 7, 2, 3), True)
    self.assertAnswer(one, QTime(5, 7, 2, 3))
    self.assertAnswer(other.setHMS(7, 2, 3, 5), True)
    self.assertAnswer(other, QTime(7, 2, 3, 5))
    self.assertAnswer(one.setHMS(2, 3, 5), True)
    self.assertAnswer(one, QTime(2, 3, 5, 0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QTime &lhs, const QTime &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTime(6, 5, 4, 3), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QTime &lhs, const QTime &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTime(6, 5, 4, 3), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QTime &lhs, const QTime &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QTime(6, 5, 4, 3), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QTime &lhs, const QTime &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QTime(6, 5, 4, 3), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QTime &lhs, const QTime &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QTime(6, 5, 4, 3), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QTime &lhs, const QTime &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QTime(6, 5, 4, 3), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, QTime a1)
    self.assertAnswer(self.written(one), QByteArray(b'\x02\xf3\xc5\x8a'))
    self.assertAnswer(self.written(other), QByteArray(b'\x01N:\x83'))

  def test_made(self) -> None:
    """What a new QTime answers."""
    #  QTime::QTime()
    self.assertAnswer(QTime(), QTime())
    #  QTime::QTime(int h, int m, int s, int ms)
    self.assertAnswer(QTime(2, 3, 5, 7), QTime(2, 3, 5, 7))
    self.assertAnswer(QTime(3, 5, 7, 2), QTime(3, 5, 7, 2))
    self.assertAnswer(QTime(2, 3), QTime(2, 3, 0, 0))
    self.assertAnswer(QTime(2, 3, 5), QTime(2, 3, 5, 0))
    #  QTime::QTime(const QTime &other)
    self.assertAnswer(QTime(QTime(6, 5, 4, 3)), QTime(6, 5, 4, 3))
    self.assertAnswer(QTime(QTime(23, 59, 58, 7)), QTime(23, 59, 58, 7))
