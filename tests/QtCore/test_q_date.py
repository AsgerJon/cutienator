"""
TestQDate asks each function of QDate what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QCalendar, QDate, QDateTime, QTime
from cutienator.QtCore import QTimeZone, Qt

from tests.charon_test import CharonTest


class TestQDate(CharonTest):
  """The functions of QDate."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDate(2024, 2, 29)
    self.other = QDate(1999, 12, 31)
    self.empty = QDate()

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QDate QDate::fromString(QStringView string, Qt::DateFormat format)
    self.assertAnswer(
        QDate.fromString('Hello World', Qt.DateFormat.ISODate), QDate())
    self.assertAnswer(
        QDate.fromString('abcdefgh', Qt.DateFormat.ISODateWithMs), QDate())
    self.assertAnswer(QDate.fromString('Hello World'), QDate())
    #  QDate QDate::fromString(QStringView string, QStringView format,
    #      QCalendar cal)
    self.assertAnswer(
        QDate.fromString(
            'Hello World',
            'abcdefgh',
            QCalendar(QCalendar.System.Gregorian)),
        QDate())
    self.assertAnswer(
        QDate.fromString(
            'abcdefgh', 'x=1; y=2', QCalendar(QCalendar.System.Julian)),
        QDate())
    #  QDate QDate::fromString(QStringView string, QStringView format, int
    #      baseYear)
    self.assertAnswer(
        QDate.fromString('Hello World', 'abcdefgh', 2), QDate())
    self.assertAnswer(QDate.fromString('abcdefgh', 'x=1; y=2', 3), QDate())
    self.assertAnswer(QDate.fromString('Hello World', 'abcdefgh'), QDate())
    #  QDate QDate::fromString(QStringView string, QStringView format, int
    #      baseYear, QCalendar cal)
    self.assertAnswer(
        QDate.fromString(
            'Hello World',
            'abcdefgh',
            2,
            QCalendar(QCalendar.System.Gregorian)),
        QDate())
    self.assertAnswer(
        QDate.fromString(
            'abcdefgh', 'x=1; y=2', 3, QCalendar(QCalendar.System.Julian)),
        QDate())

  def test_is_leap_year(self) -> None:
    """What 'isLeapYear' answers."""
    #  bool QDate::isLeapYear(int year)
    self.assertAnswer(QDate.isLeapYear(2), False)
    self.assertAnswer(QDate.isLeapYear(3), False)
    self.assertAnswer(QDate.isLeapYear(5), False)
    self.assertAnswer(QDate.isLeapYear(7), False)

  def test_from_julian_day(self) -> None:
    """What 'fromJulianDay' answers."""
    #  QDate QDate::fromJulianDay(qint64 jd_)
    self.assertAnswer(QDate.fromJulianDay(2), QDate(-4714, 11, 26))
    self.assertAnswer(QDate.fromJulianDay(3), QDate(-4714, 11, 27))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QDate::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QDate::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)
    #  bool QDate::isValid(int y, int m, int d)
    self.assertAnswer(QDate.isValid(2, 3, 5), True)
    self.assertAnswer(QDate.isValid(3, 5, 7), True)
    self.assertAnswer(QDate.isValid(5, 7, 2), True)
    self.assertAnswer(QDate.isValid(7, 2, 3), True)

  def test_year(self) -> None:
    """What 'year' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::year() const
    self.assertAnswer(one.year(), 2024)
    self.assertAnswer(other.year(), 1999)
    self.assertAnswer(empty.year(), 0)
    #  int QDate::year(QCalendar cal) const
    self.assertAnswer(one.year(QCalendar(QCalendar.System.Gregorian)), 2024)
    self.assertAnswer(other.year(QCalendar(QCalendar.System.Julian)), 1999)

  def test_month(self) -> None:
    """What 'month' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::month() const
    self.assertAnswer(one.month(), 2)
    self.assertAnswer(other.month(), 12)
    self.assertAnswer(empty.month(), 0)
    #  int QDate::month(QCalendar cal) const
    self.assertAnswer(one.month(QCalendar(QCalendar.System.Gregorian)), 2)
    self.assertAnswer(other.month(QCalendar(QCalendar.System.Julian)), 12)

  def test_day(self) -> None:
    """What 'day' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::day() const
    self.assertAnswer(one.day(), 29)
    self.assertAnswer(other.day(), 31)
    self.assertAnswer(empty.day(), 0)
    #  int QDate::day(QCalendar cal) const
    self.assertAnswer(one.day(QCalendar(QCalendar.System.Gregorian)), 29)
    self.assertAnswer(other.day(QCalendar(QCalendar.System.Julian)), 18)

  def test_day_of_week(self) -> None:
    """What 'dayOfWeek' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::dayOfWeek() const
    self.assertAnswer(one.dayOfWeek(), 4)
    self.assertAnswer(other.dayOfWeek(), 5)
    self.assertAnswer(empty.dayOfWeek(), 0)
    #  int QDate::dayOfWeek(QCalendar cal) const
    self.assertAnswer(
        one.dayOfWeek(QCalendar(QCalendar.System.Gregorian)), 4)
    self.assertAnswer(other.dayOfWeek(QCalendar(QCalendar.System.Julian)), 5)

  def test_day_of_year(self) -> None:
    """What 'dayOfYear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::dayOfYear() const
    self.assertAnswer(one.dayOfYear(), 60)
    self.assertAnswer(other.dayOfYear(), 365)
    self.assertAnswer(empty.dayOfYear(), 0)
    #  int QDate::dayOfYear(QCalendar cal) const
    self.assertAnswer(
        one.dayOfYear(QCalendar(QCalendar.System.Gregorian)), 60)
    self.assertAnswer(
        other.dayOfYear(QCalendar(QCalendar.System.Julian)), 352)

  def test_days_in_month(self) -> None:
    """What 'daysInMonth' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::daysInMonth() const
    self.assertAnswer(one.daysInMonth(), 29)
    self.assertAnswer(other.daysInMonth(), 31)
    self.assertAnswer(empty.daysInMonth(), 0)
    #  int QDate::daysInMonth(QCalendar cal) const
    self.assertAnswer(
        one.daysInMonth(QCalendar(QCalendar.System.Gregorian)), 29)
    self.assertAnswer(
        other.daysInMonth(QCalendar(QCalendar.System.Julian)), 31)

  def test_days_in_year(self) -> None:
    """What 'daysInYear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDate::daysInYear() const
    self.assertAnswer(one.daysInYear(), 366)
    self.assertAnswer(other.daysInYear(), 365)
    self.assertAnswer(empty.daysInYear(), 0)
    #  int QDate::daysInYear(QCalendar cal) const
    self.assertAnswer(
        one.daysInYear(QCalendar(QCalendar.System.Gregorian)), 366)
    self.assertAnswer(
        other.daysInYear(QCalendar(QCalendar.System.Julian)), 365)

  def test_week_number(self) -> None:
    """What 'weekNumber' answers."""
    one, other = self.one, self.other
    #  int QDate::weekNumber(int *yearNum) const
    self.assertAnswer(one.weekNumber(), (9, 2024))
    self.assertAnswer(other.weekNumber(), (52, 1999))

  def test_start_of_day(self) -> None:
    """What 'startOfDay' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QDateTime QDate::startOfDay(Qt::TimeSpec spec, int offsetSeconds)
    #      const
    self.assertAnswer(
        one.startOfDay(Qt.TimeSpec.UTC, 2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(other.startOfDay(Qt.TimeSpec.TimeZone, 3), QDateTime())
    self.assertAnswer(
        one.startOfDay(Qt.TimeSpec.UTC),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    #  QDateTime QDate::startOfDay(const QTimeZone &zone) const
    self.assertAnswer(
        one.startOfDay(QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.startOfDay(QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    #  QDateTime QDate::startOfDay() const
    self.assertAnswer(
        one.startOfDay(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.startOfDay(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(empty.startOfDay(), QDateTime())

  def test_end_of_day(self) -> None:
    """What 'endOfDay' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QDateTime QDate::endOfDay(Qt::TimeSpec spec, int offsetSeconds) const
    self.assertAnswer(
        one.endOfDay(Qt.TimeSpec.UTC, 2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.endOfDay(Qt.TimeSpec.TimeZone, 3),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        one.endOfDay(Qt.TimeSpec.UTC),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.UTC)))
    #  QDateTime QDate::endOfDay(const QTimeZone &zone) const
    self.assertAnswer(
        one.endOfDay(QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.endOfDay(QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    #  QDateTime QDate::endOfDay() const
    self.assertAnswer(
        one.endOfDay(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.endOfDay(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(empty.endOfDay(), QDateTime())

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QDate::toString(Qt::DateFormat format) const
    self.assertAnswer(one.toString(Qt.DateFormat.ISODate), '2024-02-29')
    self.assertAnswer(
        other.toString(Qt.DateFormat.ISODateWithMs), '1999-12-31')
    self.assertAnswer(one.toString(), 'Thu Feb 29 2024')
    #  QString QDate::toString(const QString &format) const
    self.assertAnswer(one.toString('Hello World'), 'Hello Worl29')
    self.assertAnswer(other.toString('abcdefgh'), 'abc31efgh')
    #  QString QDate::toString(const QString &format, QCalendar cal) const
    self.assertAnswer(
        one.toString('Hello World', QCalendar(QCalendar.System.Gregorian)),
        'Hello Worl29')
    self.assertAnswer(
        other.toString('abcdefgh', QCalendar(QCalendar.System.Julian)),
        'abc18efgh')

  def test_add_days(self) -> None:
    """What 'addDays' answers."""
    one, other = self.one, self.other
    #  QDate QDate::addDays(qint64 days) const
    self.assertAnswer(one.addDays(2), QDate(2024, 3, 2))
    self.assertAnswer(other.addDays(3), QDate(2000, 1, 3))

  def test_add_months(self) -> None:
    """What 'addMonths' answers."""
    one, other = self.one, self.other
    #  QDate QDate::addMonths(int months) const
    self.assertAnswer(one.addMonths(2), QDate(2024, 4, 29))
    self.assertAnswer(other.addMonths(3), QDate(2000, 3, 31))
    #  QDate QDate::addMonths(int months, QCalendar cal) const
    self.assertAnswer(
        one.addMonths(2, QCalendar(QCalendar.System.Gregorian)),
        QDate(2024, 4, 29))
    self.assertAnswer(
        other.addMonths(3, QCalendar(QCalendar.System.Julian)),
        QDate(2000, 3, 31))

  def test_add_years(self) -> None:
    """What 'addYears' answers."""
    one, other = self.one, self.other
    #  QDate QDate::addYears(int years) const
    self.assertAnswer(one.addYears(2), QDate(2026, 2, 28))
    self.assertAnswer(other.addYears(3), QDate(2002, 12, 31))
    #  QDate QDate::addYears(int years, QCalendar cal) const
    self.assertAnswer(
        one.addYears(2, QCalendar(QCalendar.System.Gregorian)),
        QDate(2026, 2, 28))
    self.assertAnswer(
        other.addYears(3, QCalendar(QCalendar.System.Julian)),
        QDate(2002, 12, 31))

  def test_days_to(self) -> None:
    """What 'daysTo' answers."""
    one, other = self.one, self.other
    #  qint64 QDate::daysTo(QDate d) const
    self.assertAnswer(one.daysTo(other), -8826)
    self.assertAnswer(other.daysTo(one), 8826)

  def test_to_julian_day(self) -> None:
    """What 'toJulianDay' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qint64 QDate::toJulianDay() const
    self.assertAnswer(one.toJulianDay(), 2460370)
    self.assertAnswer(other.toJulianDay(), 2451544)
    self.assertAnswer(empty.toJulianDay(), -9223372036854775808)

  def test_set_date(self) -> None:
    """What 'setDate' answers."""
    one, other = self.one, self.other
    #  bool QDate::setDate(int year, int month, int day)
    self.assertAnswer(one.setDate(2, 3, 5), True)
    self.assertAnswer(one, QDate(2, 3, 5))
    self.assertAnswer(other.setDate(3, 5, 7), True)
    self.assertAnswer(other, QDate(3, 5, 7))
    self.assertAnswer(one.setDate(5, 7, 2), True)
    self.assertAnswer(one, QDate(5, 7, 2))
    self.assertAnswer(other.setDate(7, 2, 3), True)
    self.assertAnswer(other, QDate(7, 2, 3))
    #  bool QDate::setDate(int year, int month, int day, QCalendar cal)
    self.assertAnswer(
        one.setDate(2, 3, 5, QCalendar(QCalendar.System.Gregorian)), True)
    self.assertAnswer(one, QDate(2, 3, 5))
    self.assertAnswer(
        other.setDate(3, 5, 7, QCalendar(QCalendar.System.Julian)), True)
    self.assertAnswer(other, QDate(3, 5, 5))
    self.assertAnswer(
        one.setDate(5, 7, 2, QCalendar(QCalendar.System.Milankovic)), True)
    self.assertAnswer(one, QDate(5, 7, 2))
    self.assertAnswer(
        other.setDate(7, 2, 3, QCalendar(QCalendar.System.Gregorian)), True)
    self.assertAnswer(other, QDate(7, 2, 3))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QDate &lhs, const QDate &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QDate(1999, 12, 31), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QDate &lhs, const QDate &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QDate(1999, 12, 31), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QDate &lhs, const QDate &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QDate(1999, 12, 31), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QDate &lhs, const QDate &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QDate(1999, 12, 31), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QDate &lhs, const QDate &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QDate(1999, 12, 31), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QDate &lhs, const QDate &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QDate(1999, 12, 31), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, QDate a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x00\x00%\x8a\xd2'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x00\x00\x00\x00\x00%hX'))

  def test_made(self) -> None:
    """What a new QDate answers."""
    #  QDate::QDate()
    self.assertAnswer(QDate(), QDate())
    #  QDate::QDate(int y, int m, int d)
    self.assertAnswer(QDate(2, 3, 5), QDate(2, 3, 5))
    self.assertAnswer(QDate(3, 5, 7), QDate(3, 5, 7))
    #  QDate::QDate(int y, int m, int d, QCalendar cal)
    self.assertAnswer(
        QDate(2, 3, 5, QCalendar(QCalendar.System.Gregorian)),
        QDate(2, 3, 5))
    self.assertAnswer(
        QDate(3, 5, 7, QCalendar(QCalendar.System.Julian)), QDate(3, 5, 5))
    #  QDate::QDate(const QDate &other)
    self.assertAnswer(QDate(QDate(1999, 12, 31)), QDate(1999, 12, 31))
    self.assertAnswer(QDate(QDate(2026, 7, 4)), QDate(2026, 7, 4))

  def test_get_date(self) -> None:
    """What 'getDate' answers."""
    one, other = self.one, self.other
    #  void QDate::getDate(int *year, int *month, int *day) const
    self.assertAnswer(one.getDate(), (2024, 2, 29))
    self.assertAnswer(other.getDate(), (1999, 12, 31))
