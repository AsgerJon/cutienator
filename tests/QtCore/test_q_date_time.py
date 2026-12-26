"""
TestQDateTime asks each function of QDateTime what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QCalendar, QDate, QDateTime, QTime
from cutienator.QtCore import QTimeZone, Qt

from tests.charon_test import CharonTest


class TestQDateTime(CharonTest):
  """The functions of QDateTime."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDateTime(
        QDate(2024, 2, 29),
        QTime(13, 45, 30, 250),
        QTimeZone(QTimeZone.Initialization.UTC))
    self.other = QDateTime(
        QDate(1999, 12, 31),
        QTime(6, 5, 4, 3),
        QTimeZone.fromSecondsAheadOfUtc(3600))
    self.empty = QDateTime()

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QDateTime QDateTime::fromString(QStringView string, Qt::DateFormat
    #      format)
    self.assertAnswer(
        QDateTime.fromString('Hello World', Qt.DateFormat.ISODate),
        QDateTime())
    self.assertAnswer(
        QDateTime.fromString('abcdefgh', Qt.DateFormat.ISODateWithMs),
        QDateTime())
    self.assertAnswer(QDateTime.fromString('Hello World'), QDateTime())
    #  QDateTime QDateTime::fromString(QStringView string, QStringView
    #      format, QCalendar cal)
    self.assertAnswer(
        QDateTime.fromString(
            'Hello World',
            'abcdefgh',
            QCalendar(QCalendar.System.Gregorian)),
        QDateTime())
    self.assertAnswer(
        QDateTime.fromString(
            'abcdefgh', 'x=1; y=2', QCalendar(QCalendar.System.Julian)),
        QDateTime())
    #  QDateTime QDateTime::fromString(QStringView string, QStringView
    #      format, int baseYear)
    self.assertAnswer(
        QDateTime.fromString('Hello World', 'abcdefgh', 2), QDateTime())
    self.assertAnswer(
        QDateTime.fromString('abcdefgh', 'x=1; y=2', 3), QDateTime())
    self.assertAnswer(
        QDateTime.fromString('Hello World', 'abcdefgh'), QDateTime())
    #  QDateTime QDateTime::fromString(QStringView string, QStringView
    #      format, int baseYear, QCalendar cal)
    self.assertAnswer(
        QDateTime.fromString(
            'Hello World',
            'abcdefgh',
            2,
            QCalendar(QCalendar.System.Gregorian)),
        QDateTime())
    self.assertAnswer(
        QDateTime.fromString(
            'abcdefgh', 'x=1; y=2', 3, QCalendar(QCalendar.System.Julian)),
        QDateTime())

  def test_from_msecs_since_epoch(self) -> None:
    """What 'fromMSecsSinceEpoch' answers."""
    #  QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs, Qt::TimeSpec
    #      spec, int offsetFromUtc)
    self.assertAnswer(
        QDateTime.fromMSecsSinceEpoch(2, Qt.TimeSpec.UTC, 2),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 2),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        QDateTime.fromMSecsSinceEpoch(2, Qt.TimeSpec.UTC),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 2),
            QTimeZone(QTimeZone.Initialization.UTC)))
    #  QDateTime QDateTime::fromMSecsSinceEpoch(qint64 msecs, const QTimeZone
    #      &timeZone)
    self.assertAnswer(
        QDateTime.fromMSecsSinceEpoch(
            2, QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 2),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        QDateTime.fromMSecsSinceEpoch(
            3, QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(1, 0, 0, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_from_secs_since_epoch(self) -> None:
    """What 'fromSecsSinceEpoch' answers."""
    #  QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs, Qt::TimeSpec
    #      spec, int offsetFromUtc)
    self.assertAnswer(
        QDateTime.fromSecsSinceEpoch(2, Qt.TimeSpec.UTC, 2),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 2, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        QDateTime.fromSecsSinceEpoch(2, Qt.TimeSpec.UTC),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 2, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    #  QDateTime QDateTime::fromSecsSinceEpoch(qint64 secs, const QTimeZone
    #      &timeZone)
    self.assertAnswer(
        QDateTime.fromSecsSinceEpoch(
            2, QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 2, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        QDateTime.fromSecsSinceEpoch(
            3, QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(1, 0, 3, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QDateTime::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QDateTime::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_date(self) -> None:
    """What 'date' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QDate QDateTime::date() const
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(other.date(), QDate(1999, 12, 31))
    self.assertAnswer(empty.date(), QDate())

  def test_time(self) -> None:
    """What 'time' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTime QDateTime::time() const
    self.assertAnswer(one.time(), QTime(13, 45, 30, 250))
    self.assertAnswer(other.time(), QTime(6, 5, 4, 3))
    self.assertAnswer(empty.time(), QTime())

  def test_time_spec(self) -> None:
    """What 'timeSpec' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::TimeSpec QDateTime::timeSpec() const
    self.assertAnswer(one.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(other.timeSpec(), Qt.TimeSpec.OffsetFromUTC)
    self.assertAnswer(empty.timeSpec(), Qt.TimeSpec.LocalTime)

  def test_offset_from_utc(self) -> None:
    """What 'offsetFromUtc' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QDateTime::offsetFromUtc() const
    self.assertAnswer(one.offsetFromUtc(), 0)
    self.assertAnswer(other.offsetFromUtc(), 3600)
    self.assertAnswer(empty.offsetFromUtc(), 0)

  def test_time_representation(self) -> None:
    """What 'timeRepresentation' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTimeZone QDateTime::timeRepresentation() const
    self.assertAnswer(
        one.timeRepresentation(), QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        other.timeRepresentation(), QTimeZone.fromSecondsAheadOfUtc(3600))
    self.assertAnswer(
        empty.timeRepresentation(),
        QTimeZone(QTimeZone.Initialization.LocalTime))

  def test_time_zone_abbreviation(self) -> None:
    """What 'timeZoneAbbreviation' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QDateTime::timeZoneAbbreviation() const
    self.assertAnswer(one.timeZoneAbbreviation(), 'UTC')
    self.assertAnswer(other.timeZoneAbbreviation(), 'UTC+01:00')
    self.assertAnswer(empty.timeZoneAbbreviation(), '')

  def test_is_daylight_time(self) -> None:
    """What 'isDaylightTime' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QDateTime::isDaylightTime() const
    self.assertAnswer(one.isDaylightTime(), False)
    self.assertAnswer(other.isDaylightTime(), False)
    self.assertAnswer(empty.isDaylightTime(), False)

  def test_to_msecs_since_epoch(self) -> None:
    """What 'toMSecsSinceEpoch' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qint64 QDateTime::toMSecsSinceEpoch() const
    self.assertAnswer(one.toMSecsSinceEpoch(), 1709214330250)
    self.assertAnswer(other.toMSecsSinceEpoch(), 946616704003)
    self.assertAnswer(empty.toMSecsSinceEpoch(), 0)

  def test_to_secs_since_epoch(self) -> None:
    """What 'toSecsSinceEpoch' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qint64 QDateTime::toSecsSinceEpoch() const
    self.assertAnswer(one.toSecsSinceEpoch(), 1709214330)
    self.assertAnswer(other.toSecsSinceEpoch(), 946616704)
    self.assertAnswer(empty.toSecsSinceEpoch(), 0)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QDateTime::toString(Qt::DateFormat format) const
    self.assertAnswer(
        one.toString(Qt.DateFormat.ISODate), '2024-02-29T13:45:30Z')
    self.assertAnswer(
        other.toString(Qt.DateFormat.ISODateWithMs),
        '1999-12-31T06:05:04.003+01:00')
    self.assertAnswer(one.toString(), 'Thu Feb 29 13:45:30 2024 GMT')
    #  QString QDateTime::toString(const QString &format) const
    self.assertAnswer(one.toString('Hello World'), '13ello Worl29')
    self.assertAnswer(other.toString('abcdefgh'), 'ambc31efg6')
    #  QString QDateTime::toString(const QString &format, QCalendar cal)
    #      const
    self.assertAnswer(
        one.toString('Hello World', QCalendar(QCalendar.System.Gregorian)),
        '13ello Worl29')
    self.assertAnswer(
        other.toString('abcdefgh', QCalendar(QCalendar.System.Julian)),
        'ambc18efg6')

  def test_add_days(self) -> None:
    """What 'addDays' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::addDays(qint64 days) const
    self.assertAnswer(
        one.addDays(2),
        QDateTime(
            QDate(2024, 3, 2),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.addDays(3),
        QDateTime(
            QDate(2000, 1, 3),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_add_months(self) -> None:
    """What 'addMonths' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::addMonths(int months) const
    self.assertAnswer(
        one.addMonths(2),
        QDateTime(
            QDate(2024, 4, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.addMonths(3),
        QDateTime(
            QDate(2000, 3, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_add_years(self) -> None:
    """What 'addYears' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::addYears(int years) const
    self.assertAnswer(
        one.addYears(2),
        QDateTime(
            QDate(2026, 2, 28),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.addYears(3),
        QDateTime(
            QDate(2002, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_add_secs(self) -> None:
    """What 'addSecs' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::addSecs(qint64 secs) const
    self.assertAnswer(
        one.addSecs(2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 32, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.addSecs(3),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 7, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_add_msecs(self) -> None:
    """What 'addMSecs' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::addMSecs(qint64 msecs) const
    self.assertAnswer(
        one.addMSecs(2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 252),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.addMSecs(3),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 6),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_add_duration(self) -> None:
    """What 'addDuration' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::addDuration(std::chrono::milliseconds msecs)
    #      const
    self.assertAnswer(
        one.addDuration(2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 252),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.addDuration(3),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 6),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_to_time_spec(self) -> None:
    """What 'toTimeSpec' answers."""
    one = self.one
    #  QDateTime QDateTime::toTimeSpec(Qt::TimeSpec spec) const
    self.assertAnswer(
        one.toTimeSpec(Qt.TimeSpec.UTC),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_to_utc(self) -> None:
    """What 'toUTC' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QDateTime QDateTime::toUTC() const
    self.assertAnswer(
        one.toUTC(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.toUTC(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(5, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(empty.toUTC(), QDateTime())

  def test_to_offset_from_utc(self) -> None:
    """What 'toOffsetFromUtc' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::toOffsetFromUtc(int offsetSeconds) const
    self.assertAnswer(
        one.toOffsetFromUtc(2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 32, 250),
            QTimeZone.fromSecondsAheadOfUtc(2)))
    self.assertAnswer(
        other.toOffsetFromUtc(3),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(5, 5, 7, 3),
            QTimeZone.fromSecondsAheadOfUtc(3)))

  def test_to_time_zone(self) -> None:
    """What 'toTimeZone' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTime::toTimeZone(const QTimeZone &toZone) const
    self.assertAnswer(
        one.toTimeZone(QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.toTimeZone(QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_days_to(self) -> None:
    """What 'daysTo' answers."""
    one, other = self.one, self.other
    #  qint64 QDateTime::daysTo(const QDateTime &a0) const
    self.assertAnswer(one.daysTo(other), -8826)
    self.assertAnswer(other.daysTo(one), 8826)

  def test_secs_to(self) -> None:
    """What 'secsTo' answers."""
    one, other = self.one, self.other
    #  qint64 QDateTime::secsTo(const QDateTime &a0) const
    self.assertAnswer(one.secsTo(other), -762597626)
    self.assertAnswer(other.secsTo(one), 762597626)

  def test_msecs_to(self) -> None:
    """What 'msecsTo' answers."""
    one, other = self.one, self.other
    #  qint64 QDateTime::msecsTo(const QDateTime &a0) const
    self.assertAnswer(one.msecsTo(other), -762597626247)
    self.assertAnswer(other.msecsTo(one), 762597626247)

  def test_set_date(self) -> None:
    """What 'setDate' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setDate(QDate date, TransitionResolution resolve)
    one.setDate(
        QDate(2024, 2, 29), QDateTime.TransitionResolution.RelativeToBefore)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setDate(
        QDate(1999, 12, 31), QDateTime.TransitionResolution.LegacyBehavior)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    one.setDate(QDate(2024, 2, 29))
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_time(self) -> None:
    """What 'setTime' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setTime(QTime time, TransitionResolution resolve)
    one.setTime(
        QTime(13, 45, 30, 250),
        QDateTime.TransitionResolution.RelativeToBefore)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setTime(
        QTime(6, 5, 4, 3), QDateTime.TransitionResolution.LegacyBehavior)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    one.setTime(QTime(13, 45, 30, 250))
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_time_spec(self) -> None:
    """What 'setTimeSpec' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setTimeSpec(Qt::TimeSpec spec)
    one.setTimeSpec(Qt.TimeSpec.UTC)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setTimeSpec(Qt.TimeSpec.TimeZone)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))

  def test_set_offset_from_utc(self) -> None:
    """What 'setOffsetFromUtc' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setOffsetFromUtc(int offsetSeconds)
    one.setOffsetFromUtc(2)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone.fromSecondsAheadOfUtc(2)))
    other.setOffsetFromUtc(3)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3)))

  def test_set_time_zone(self) -> None:
    """What 'setTimeZone' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setTimeZone(const QTimeZone &toZone,
    #      TransitionResolution resolve)
    one.setTimeZone(
        QTimeZone(QTimeZone.Initialization.UTC),
        QDateTime.TransitionResolution.RelativeToBefore)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setTimeZone(
        QTimeZone.fromSecondsAheadOfUtc(3600),
        QDateTime.TransitionResolution.LegacyBehavior)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    one.setTimeZone(QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_msecs_since_epoch(self) -> None:
    """What 'setMSecsSinceEpoch' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setMSecsSinceEpoch(qint64 msecs)
    one.setMSecsSinceEpoch(2)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 2),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setMSecsSinceEpoch(3)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1970, 1, 1),
            QTime(1, 0, 0, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_secs_since_epoch(self) -> None:
    """What 'setSecsSinceEpoch' answers."""
    one, other = self.one, self.other
    #  void QDateTime::setSecsSinceEpoch(qint64 secs)
    one.setSecsSinceEpoch(2)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 2, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setSecsSinceEpoch(3)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1970, 1, 1),
            QTime(1, 0, 3, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds operator-(const QDateTime &lhs, const
    #      QDateTime &rhs)
    self.assertAnswer(one - other, 762597626247)
    self.assertAnswer(other - one, -762597626247)
    #  QDateTime operator-(const QDateTime &dateTime,
    #      std::chrono::milliseconds duration)
    self.assertAnswer(
        one - 2,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 248),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other - 3,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QDateTime operator+(const QDateTime &dateTime,
    #      std::chrono::milliseconds duration)
    self.assertAnswer(
        one + 2,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 252),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other + 3,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 6),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_radd(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QDateTime operator+(std::chrono::milliseconds duration, const
    #      QDateTime &dateTime)
    self.assertAnswer(
        2 + one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 252),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        3 + other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 6),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QDateTime &QDateTime::operator+=(std::chrono::milliseconds duration)
    one += 2
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 252),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other += 3
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 6),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QDateTime &QDateTime::operator-=(std::chrono::milliseconds duration)
    one -= 2
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 248),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other -= 3
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QDateTime &lhs, const QDateTime &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QDateTime &lhs, const QDateTime &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QDateTime &lhs, const QDateTime &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QDateTime &lhs, const QDateTime &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(
        other > QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QDateTime &lhs, const QDateTime &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(
        other <= QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QDateTime &lhs, const QDateTime &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(
        other >= QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QDateTime &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(b'\x00\x00\x00\x00\x00%\x8a\xd2\x02\xf3\xc5\x8a\x01'))
    self.assertAnswer(
        self.written(other),
        QByteArray(b'\x00\x00\x00\x00\x00%hX\x01N:\x83\x02\x00\x00\x0e\x10'))
    #  QDebug operator<<(QDebug a0, const QDateTime &a1)
    self.assertAnswer(
        self.debugged(one),
        'QDateTime(2024-02-29 13:45:30.250 UTC Qt::UTC) ')
    self.assertAnswer(
        self.debugged(other),
        'QDateTime(1999-12-31 06:05:04.003 UTC+01:00 Qt::OffsetFromUTC 3600'
        ' s ) ')

  def test_made(self) -> None:
    """What a new QDateTime answers."""
    #  QDateTime::QDateTime()
    self.assertAnswer(QDateTime(), QDateTime())
    #  QDateTime::QDateTime(QDate date, QTime time, Qt::TimeSpec spec, int
    #      offsetSeconds)
    self.assertAnswer(
        QDateTime(
            QDate(2024, 2, 29), QTime(13, 45, 30, 250), Qt.TimeSpec.UTC, 2),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        QDateTime(
            QDate(1999, 12, 31), QTime(6, 5, 4, 3), Qt.TimeSpec.TimeZone, 3),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        QDateTime(
            QDate(2024, 2, 29), QTime(13, 45, 30, 250), Qt.TimeSpec.UTC),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    #  QDateTime::QDateTime(QDate date, QTime time, const QTimeZone
    #      &timeZone, TransitionResolution resolve)
    self.assertAnswer(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC),
            QDateTime.TransitionResolution.RelativeToBefore),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600),
            QDateTime.TransitionResolution.LegacyBehavior),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    #  QDateTime::QDateTime(QDate date, QTime time, TransitionResolution
    #      resolve)
    self.assertAnswer(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QDateTime.TransitionResolution.RelativeToBefore),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QDateTime.TransitionResolution.LegacyBehavior),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        QDateTime(QDate(2024, 2, 29), QTime(13, 45, 30, 250)),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    #  QDateTime::QDateTime(const QDateTime &other)
    self.assertAnswer(
        QDateTime(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        QDateTime(
            QDateTime(
                QDate(2026, 7, 4),
                QTime(23, 59, 58, 7),
                QTimeZone(QTimeZone.Initialization.UTC))),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDateTime::swap(QDateTime &other)
    given = QDateTime(
        QDate(2024, 2, 29),
        QTime(13, 45, 30, 250),
        QTimeZone(QTimeZone.Initialization.UTC))
    one.swap(given)
    self.assertAnswer(
        one,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        given,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    given = QDateTime(
        QDate(1999, 12, 31),
        QTime(6, 5, 4, 3),
        QTimeZone.fromSecondsAheadOfUtc(3600))
    other.swap(given)
    self.assertAnswer(
        other,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        given,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
