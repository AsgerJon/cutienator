"""
TestQCalendar asks each function of QCalendar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCalendar, QDate, QDateTime, QLocale
from cutienator.QtCore import QStringList, QTime, QTimeZone

from tests.charon_test import CharonTest


class TestQCalendar(CharonTest):
  """The functions of QCalendar."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCalendar(QCalendar.System.Gregorian)
    self.other = QCalendar(QCalendar.System.Julian)

  def test_available_calendars(self) -> None:
    """What 'availableCalendars' answers."""
    #  QStringList QCalendar::availableCalendars()
    self.assertAnswer(
        QCalendar.availableCalendars(),
        QStringList(
            [
                'Gregorian',
                'gregory',
                'Islamic',
                'Islamic Civil',
                'islamic-civil',
                'islamicc',
                'Jalali',
                'Julian',
                'Milankovic',
                'Persian']))

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_days_in_month(self) -> None:
    """What 'daysInMonth' answers."""
    one, other = self.one, self.other
    #  int QCalendar::daysInMonth(int month, int year) const
    self.assertAnswer(one.daysInMonth(2, 3), 28)
    self.assertAnswer(other.daysInMonth(3, 5), 31)
    self.assertAnswer(one.daysInMonth(2), 29)

  def test_days_in_year(self) -> None:
    """What 'daysInYear' answers."""
    one, other = self.one, self.other
    #  int QCalendar::daysInYear(int year) const
    self.assertAnswer(one.daysInYear(2), 365)
    self.assertAnswer(other.daysInYear(3), 365)

  def test_months_in_year(self) -> None:
    """What 'monthsInYear' answers."""
    one, other = self.one, self.other
    #  int QCalendar::monthsInYear(int year) const
    self.assertAnswer(one.monthsInYear(2), 12)
    self.assertAnswer(other.monthsInYear(3), 12)

  def test_is_date_valid(self) -> None:
    """What 'isDateValid' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isDateValid(int year, int month, int day) const
    self.assertAnswer(one.isDateValid(2, 3, 5), True)
    self.assertAnswer(other.isDateValid(3, 5, 7), True)
    self.assertAnswer(one.isDateValid(5, 7, 2), True)
    self.assertAnswer(other.isDateValid(7, 2, 3), True)

  def test_is_leap_year(self) -> None:
    """What 'isLeapYear' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isLeapYear(int year) const
    self.assertAnswer(one.isLeapYear(2), False)
    self.assertAnswer(other.isLeapYear(3), False)
    self.assertAnswer(one.isLeapYear(5), False)
    self.assertAnswer(other.isLeapYear(7), False)

  def test_is_gregorian(self) -> None:
    """What 'isGregorian' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isGregorian() const
    self.assertAnswer(one.isGregorian(), True)
    self.assertAnswer(other.isGregorian(), False)

  def test_is_lunar(self) -> None:
    """What 'isLunar' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isLunar() const
    self.assertAnswer(one.isLunar(), False)
    self.assertAnswer(other.isLunar(), False)

  def test_is_luni_solar(self) -> None:
    """What 'isLuniSolar' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isLuniSolar() const
    self.assertAnswer(one.isLuniSolar(), False)
    self.assertAnswer(other.isLuniSolar(), False)

  def test_is_solar(self) -> None:
    """What 'isSolar' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isSolar() const
    self.assertAnswer(one.isSolar(), True)
    self.assertAnswer(other.isSolar(), True)

  def test_is_proleptic(self) -> None:
    """What 'isProleptic' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::isProleptic() const
    self.assertAnswer(one.isProleptic(), True)
    self.assertAnswer(other.isProleptic(), True)

  def test_has_year_zero(self) -> None:
    """What 'hasYearZero' answers."""
    one, other = self.one, self.other
    #  bool QCalendar::hasYearZero() const
    self.assertAnswer(one.hasYearZero(), False)
    self.assertAnswer(other.hasYearZero(), False)

  def test_maximum_days_in_month(self) -> None:
    """What 'maximumDaysInMonth' answers."""
    one, other = self.one, self.other
    #  int QCalendar::maximumDaysInMonth() const
    self.assertAnswer(one.maximumDaysInMonth(), 31)
    self.assertAnswer(other.maximumDaysInMonth(), 31)

  def test_minimum_days_in_month(self) -> None:
    """What 'minimumDaysInMonth' answers."""
    one, other = self.one, self.other
    #  int QCalendar::minimumDaysInMonth() const
    self.assertAnswer(one.minimumDaysInMonth(), 28)
    self.assertAnswer(other.minimumDaysInMonth(), 28)

  def test_maximum_months_in_year(self) -> None:
    """What 'maximumMonthsInYear' answers."""
    one, other = self.one, self.other
    #  int QCalendar::maximumMonthsInYear() const
    self.assertAnswer(one.maximumMonthsInYear(), 12)
    self.assertAnswer(other.maximumMonthsInYear(), 12)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QCalendar::name() const
    self.assertAnswer(one.name(), 'Gregorian')
    self.assertAnswer(other.name(), 'Julian')

  def test_date_from_parts(self) -> None:
    """What 'dateFromParts' answers."""
    one, other = self.one, self.other
    #  QDate QCalendar::dateFromParts(int year, int month, int day) const
    self.assertAnswer(one.dateFromParts(2, 3, 5), QDate(2, 3, 5))
    self.assertAnswer(other.dateFromParts(3, 5, 7), QDate(3, 5, 5))

  def test_day_of_week(self) -> None:
    """What 'dayOfWeek' answers."""
    one, other = self.one, self.other
    #  int QCalendar::dayOfWeek(QDate date) const
    self.assertAnswer(one.dayOfWeek(QDate(2024, 2, 29)), 4)
    self.assertAnswer(other.dayOfWeek(QDate(1999, 12, 31)), 5)

  def test_month_name(self) -> None:
    """What 'monthName' answers."""
    one, other = self.one, self.other
    #  QString QCalendar::monthName(const QLocale &locale, int month, int
    #      year, QLocale::FormatType format) const
    self.assertAnswer(
        one.monthName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany),
            2,
            3,
            QLocale.FormatType.ShortFormat),
        'Feb.')
    self.assertAnswer(
        other.monthName(
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates),
            3,
            5,
            QLocale.FormatType.NarrowFormat),
        'M')
    self.assertAnswer(
        one.monthName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany), 2),
        'Februar')
    self.assertAnswer(
        one.monthName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany), 2, 3),
        'Februar')

  def test_standalone_month_name(self) -> None:
    """What 'standaloneMonthName' answers."""
    one, other = self.one, self.other
    #  QString QCalendar::standaloneMonthName(const QLocale &locale, int
    #      month, int year, QLocale::FormatType format) const
    self.assertAnswer(
        one.standaloneMonthName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany),
            2,
            3,
            QLocale.FormatType.ShortFormat),
        'Feb')
    self.assertAnswer(
        other.standaloneMonthName(
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates),
            3,
            5,
            QLocale.FormatType.NarrowFormat),
        'M')
    self.assertAnswer(
        one.standaloneMonthName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany), 2),
        'Februar')
    self.assertAnswer(
        one.standaloneMonthName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany), 2, 3),
        'Februar')

  def test_week_day_name(self) -> None:
    """What 'weekDayName' answers."""
    one, other = self.one, self.other
    #  QString QCalendar::weekDayName(const QLocale &locale, int day,
    #      QLocale::FormatType format) const
    self.assertAnswer(
        one.weekDayName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany),
            2,
            QLocale.FormatType.ShortFormat),
        'Di.')
    self.assertAnswer(
        other.weekDayName(
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates),
            3,
            QLocale.FormatType.NarrowFormat),
        'W')
    self.assertAnswer(
        one.weekDayName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany), 2),
        'Dienstag')

  def test_standalone_week_day_name(self) -> None:
    """What 'standaloneWeekDayName' answers."""
    one, other = self.one, self.other
    #  QString QCalendar::standaloneWeekDayName(const QLocale &locale, int
    #      day, QLocale::FormatType format) const
    self.assertAnswer(
        one.standaloneWeekDayName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany),
            2,
            QLocale.FormatType.ShortFormat),
        'Di')
    self.assertAnswer(
        other.standaloneWeekDayName(
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates),
            3,
            QLocale.FormatType.NarrowFormat),
        'W')
    self.assertAnswer(
        one.standaloneWeekDayName(
            QLocale(QLocale.Language.German, QLocale.Country.Germany), 2),
        'Dienstag')

  def test_date_time_to_string(self) -> None:
    """What 'dateTimeToString' answers."""
    one, other = self.one, self.other
    #  QString QCalendar::dateTimeToString(QStringView format, const
    #      QDateTime &datetime, QDate dateOnly, QTime timeOnly, const QLocale
    #      &locale) const
    self.assertAnswer(
        one.dateTimeToString(
            'Hello World',
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QLocale(QLocale.Language.German, QLocale.Country.Germany)),
        '13ello Worl29')
    self.assertAnswer(
        other.dateTimeToString(
            'abcdefgh',
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)),
        'ambc18efg6')

  def test_made(self) -> None:
    """What a new QCalendar answers."""
    one, other = self.one, self.other
    #  QCalendar::QCalendar()
    made = QCalendar()
    #  QCalendar::QCalendar(System system)
    made = QCalendar(QCalendar.System.Julian)
    self.assertAnswer(made.isGregorian(), False)
    self.assertAnswer(made.name(), 'Julian')
    made = QCalendar(QCalendar.System.User)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.isGregorian(), False)
    self.assertAnswer(made.isSolar(), False)
    self.assertAnswer(made.isProleptic(), False)
    self.assertAnswer(made.maximumDaysInMonth(), 0)
    self.assertAnswer(made.minimumDaysInMonth(), 0)
    self.assertAnswer(made.maximumMonthsInYear(), 0)
    self.assertAnswer(made.name(), '')
    #  QCalendar::QCalendar(QAnyStringView name)
    made = QCalendar('Hello World')
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.isGregorian(), False)
    self.assertAnswer(made.isSolar(), False)
    self.assertAnswer(made.isProleptic(), False)
    self.assertAnswer(made.maximumDaysInMonth(), 0)
    self.assertAnswer(made.minimumDaysInMonth(), 0)
    self.assertAnswer(made.maximumMonthsInYear(), 0)
    self.assertAnswer(made.name(), '')
    made = QCalendar('abcdefgh')
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.isGregorian(), False)
    self.assertAnswer(made.isSolar(), False)
    self.assertAnswer(made.isProleptic(), False)
    self.assertAnswer(made.maximumDaysInMonth(), 0)
    self.assertAnswer(made.minimumDaysInMonth(), 0)
    self.assertAnswer(made.maximumMonthsInYear(), 0)
    self.assertAnswer(made.name(), '')
    #  QCalendar::QCalendar(const QCalendar &other)
    made = QCalendar(other)
    self.assertAnswer(made.isGregorian(), False)
    self.assertAnswer(made.name(), 'Julian')
    made = QCalendar(one)
