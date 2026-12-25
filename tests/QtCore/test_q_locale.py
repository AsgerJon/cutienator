"""
TestQLocale asks each function of QLocale what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCalendar, QDate, QDateTime, QList, QLocale
from cutienator.QtCore import QStringList, QTime, QTimeZone

from tests.charon_test import CharonTest


class TestQLocale(CharonTest):
  """The functions of QLocale."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLocale(QLocale.Language.German, QLocale.Country.Germany)
    self.other = QLocale(
        QLocale.Language.English, QLocale.Country.UnitedStates)
    self.empty = QLocale()

  def test_language_to_code(self) -> None:
    """What 'languageToCode' answers."""
    #  QString QLocale::languageToCode(Language language, LanguageCodeTypes
    #      codeTypes)
    self.assertAnswer(
        QLocale.languageToCode(
            QLocale.Language.C, QLocale.LanguageCodeTypes.ISO639Part1),
        'C')
    self.assertAnswer(
        QLocale.languageToCode(
            QLocale.Language.Walamo,
            QLocale.LanguageCodeTypes.AnyLanguageCode),
        'wal')
    self.assertAnswer(QLocale.languageToCode(QLocale.Language.C), 'C')

  def test_code_to_language(self) -> None:
    """What 'codeToLanguage' answers."""
    #  Language QLocale::codeToLanguage(QStringView languageCode,
    #      LanguageCodeTypes codeTypes)
    self.assertAnswer(
        QLocale.codeToLanguage(
            'Hello World', QLocale.LanguageCodeTypes.ISO639Part1),
        QLocale.Language.AnyLanguage)
    self.assertAnswer(
        QLocale.codeToLanguage(
            'abcdefgh', QLocale.LanguageCodeTypes.AnyLanguageCode),
        QLocale.Language.AnyLanguage)
    self.assertAnswer(
        QLocale.codeToLanguage('Hello World'), QLocale.Language.AnyLanguage)

  def test_territory_to_code(self) -> None:
    """What 'territoryToCode' answers."""
    #  QString QLocale::territoryToCode(Territory territory)
    self.assertAnswer(
        QLocale.territoryToCode(QLocale.Country.Afghanistan), 'AF')
    self.assertAnswer(
        QLocale.territoryToCode(QLocale.Country.WallisAndFutunaIslands),
        'WF')

  def test_country_to_code(self) -> None:
    """What 'countryToCode' answers."""
    #  QString QLocale::countryToCode(Country country)
    self.assertAnswer(
        QLocale.countryToCode(QLocale.Country.Afghanistan), 'AF')
    self.assertAnswer(
        QLocale.countryToCode(QLocale.Country.WallisAndFutunaIslands), 'WF')

  def test_code_to_country(self) -> None:
    """What 'codeToCountry' answers."""
    #  Country QLocale::codeToCountry(QStringView countryCode)
    self.assertAnswer(
        QLocale.codeToCountry('Hello World'), QLocale.Country.AnyTerritory)
    self.assertAnswer(
        QLocale.codeToCountry('abcdefgh'), QLocale.Country.AnyTerritory)

  def test_script_to_code(self) -> None:
    """What 'scriptToCode' answers."""
    #  QString QLocale::scriptToCode(Script script)
    self.assertAnswer(
        QLocale.scriptToCode(QLocale.Script.AdlamScript), 'Adlm')
    self.assertAnswer(
        QLocale.scriptToCode(QLocale.Script.TraditionalChineseScript),
        'Hant')

  def test_code_to_script(self) -> None:
    """What 'codeToScript' answers."""
    #  Script QLocale::codeToScript(QStringView scriptCode)
    self.assertAnswer(
        QLocale.codeToScript('Hello World'), QLocale.Script.AnyScript)
    self.assertAnswer(
        QLocale.codeToScript('abcdefgh'), QLocale.Script.AnyScript)

  def test_language_to_string(self) -> None:
    """What 'languageToString' answers."""
    #  QString QLocale::languageToString(Language language)
    self.assertAnswer(QLocale.languageToString(QLocale.Language.C), 'C')
    self.assertAnswer(
        QLocale.languageToString(QLocale.Language.Walamo), 'Wolaytta')

  def test_territory_to_string(self) -> None:
    """What 'territoryToString' answers."""
    #  QString QLocale::territoryToString(Territory territory)
    self.assertAnswer(
        QLocale.territoryToString(QLocale.Country.Afghanistan),
        'Afghanistan')
    self.assertAnswer(
        QLocale.territoryToString(QLocale.Country.WallisAndFutunaIslands),
        'Wallis & Futuna')

  def test_country_to_string(self) -> None:
    """What 'countryToString' answers."""
    #  QString QLocale::countryToString(Country country)
    self.assertAnswer(
        QLocale.countryToString(QLocale.Country.Afghanistan), 'Afghanistan')
    self.assertAnswer(
        QLocale.countryToString(QLocale.Country.WallisAndFutunaIslands),
        'Wallis & Futuna')

  def test_script_to_string(self) -> None:
    """What 'scriptToString' answers."""
    #  QString QLocale::scriptToString(Script script)
    self.assertAnswer(
        QLocale.scriptToString(QLocale.Script.AdlamScript), 'Adlam')
    self.assertAnswer(
        QLocale.scriptToString(QLocale.Script.TraditionalChineseScript),
        'Traditional Han')

  def test_c(self) -> None:
    """What 'c' answers."""
    #  QLocale QLocale::c()
    self.assertAnswer(QLocale.c(), QLocale('C'))

  def test_matching_locales(self) -> None:
    """What 'matchingLocales' answers."""
    #  QList<QLocale> QLocale::matchingLocales(QLocale::Language language,
    #      QLocale::Script script, QLocale::Territory territory)
    self.assertAnswer(
        QLocale.matchingLocales(
            QLocale.Language.C,
            QLocale.Script.AdlamScript,
            QLocale.Country.Afghanistan),
        QList[QLocale]([QLocale('C')]))
    self.assertAnswer(
        QLocale.matchingLocales(
            QLocale.Language.Walamo,
            QLocale.Script.TraditionalChineseScript,
            QLocale.Country.WallisAndFutunaIslands),
        QList[QLocale]([]))

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QLocale::name(TagSeparator separator) const
    self.assertAnswer(one.name(QLocale.TagSeparator.Dash), 'de-DE')
    self.assertAnswer(other.name(QLocale.TagSeparator.Underscore), 'en_US')
    self.assertAnswer(one.name(), 'de_DE')

  def test_bcp47_name(self) -> None:
    """What 'bcp47Name' answers."""
    one, other = self.one, self.other
    #  QString QLocale::bcp47Name(TagSeparator separator) const
    self.assertAnswer(one.bcp47Name(QLocale.TagSeparator.Dash), 'de')
    self.assertAnswer(other.bcp47Name(QLocale.TagSeparator.Underscore), 'en')
    self.assertAnswer(one.bcp47Name(), 'de')

  def test_to_short(self) -> None:
    """What 'toShort' answers."""
    one, other = self.one, self.other
    #  short QLocale::toShort(const QString &s, bool *ok) const
    self.assertAnswer(one.toShort('Hello World'), (0, False))
    self.assertAnswer(other.toShort('abcdefgh'), (0, False))

  def test_to_ushort(self) -> None:
    """What 'toUShort' answers."""
    one, other = self.one, self.other
    #  ushort QLocale::toUShort(const QString &s, bool *ok) const
    self.assertAnswer(one.toUShort('Hello World'), (0, False))
    self.assertAnswer(other.toUShort('abcdefgh'), (0, False))

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QLocale::toInt(const QString &s, bool *ok) const
    self.assertAnswer(one.toInt('Hello World'), (0, False))
    self.assertAnswer(other.toInt('abcdefgh'), (0, False))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QLocale::toUInt(const QString &s, bool *ok) const
    self.assertAnswer(one.toUInt('Hello World'), (0, False))
    self.assertAnswer(other.toUInt('abcdefgh'), (0, False))

  def test_to_long(self) -> None:
    """What 'toLong' answers."""
    one, other = self.one, self.other
    #  long QLocale::toLong(const QString &s, bool *ok) const
    self.assertAnswer(one.toLong('Hello World'), (0, False))
    self.assertAnswer(other.toLong('abcdefgh'), (0, False))

  def test_to_ulong(self) -> None:
    """What 'toULong' answers."""
    one, other = self.one, self.other
    #  ulong QLocale::toULong(const QString &s, bool *ok) const
    self.assertAnswer(one.toULong('Hello World'), (0, False))
    self.assertAnswer(other.toULong('abcdefgh'), (0, False))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QLocale::toLongLong(const QString &s, bool *ok) const
    self.assertAnswer(one.toLongLong('Hello World'), (0, False))
    self.assertAnswer(other.toLongLong('abcdefgh'), (0, False))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QLocale::toULongLong(const QString &s, bool *ok) const
    self.assertAnswer(one.toULongLong('Hello World'), (0, False))
    self.assertAnswer(other.toULongLong('abcdefgh'), (0, False))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QLocale::toFloat(const QString &s, bool *ok) const
    self.assertAnswer(one.toFloat('Hello World'), (0.0, False))
    self.assertAnswer(other.toFloat('abcdefgh'), (0.0, False))

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QLocale::toDouble(const QString &s, bool *ok) const
    self.assertAnswer(one.toDouble('Hello World'), (0.0, False))
    self.assertAnswer(other.toDouble('abcdefgh'), (0.0, False))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QLocale::toString(qlonglong i) const
    self.assertAnswer(one.toString(2), '2')
    self.assertAnswer(other.toString(3), '3')
    #  QString QLocale::toString(qlonglong number, int fieldWidth, char32_t
    #      fillChar) const
    self.assertAnswer(one.toString(2, 2, ord('l')), 'l2')
    self.assertAnswer(other.toString(3, 3, ord('b')), 'bb3')
    #  QString QLocale::toString(double f, char format, int precision) const
    self.assertAnswer(one.toString(1.5, 'l', 2), '1,50')
    self.assertAnswer(other.toString(0.25, 'b', 3), '0.250')
    self.assertAnswer(one.toString(1.5), '1,5')
    self.assertAnswer(one.toString(1.5, 'l'), '1,500000')
    #  QString QLocale::toString(QDate date, const QString &format) const
    self.assertAnswer(
        one.toString(QDate(2024, 2, 29), 'Hello World'), 'Hello Worl29')
    self.assertAnswer(
        other.toString(QDate(1999, 12, 31), 'abcdefgh'), 'abc31efgh')
    #  QString QLocale::toString(QTime time, const QString &format) const
    self.assertAnswer(
        one.toString(QTime(13, 45, 30, 250), 'Hello World'), '13ello World')
    self.assertAnswer(
        other.toString(QTime(6, 5, 4, 3), 'abcdefgh'), 'ambcdefg6')
    #  QString QLocale::toString(const QDateTime &dateTime, const QString
    #      &format) const
    self.assertAnswer(
        one.toString(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            'Hello World'),
        '13ello Worl29')
    self.assertAnswer(
        other.toString(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            'abcdefgh'),
        'ambc31efg6')
    #  QString QLocale::toString(QDate date, FormatType format) const
    self.assertAnswer(
        one.toString(QDate(2024, 2, 29), QLocale.FormatType.ShortFormat),
        '29.02.24')
    self.assertAnswer(
        other.toString(QDate(1999, 12, 31), QLocale.FormatType.NarrowFormat),
        '12/31/99')
    self.assertAnswer(
        one.toString(QDate(2024, 2, 29)), 'Donnerstag, 29. Februar 2024')
    #  QString QLocale::toString(QTime time, FormatType format) const
    self.assertAnswer(
        one.toString(QTime(13, 45, 30, 250), QLocale.FormatType.ShortFormat),
        '13:45')
    self.assertAnswer(
        other.toString(QTime(6, 5, 4, 3), QLocale.FormatType.NarrowFormat),
        '6:05\u202fAM')
    #  QString QLocale::toString(const QDateTime &dateTime, FormatType
    #      format) const
    self.assertAnswer(
        one.toString(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QLocale.FormatType.ShortFormat),
        '29.02.24 13:45')
    self.assertAnswer(
        other.toString(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            QLocale.FormatType.NarrowFormat),
        '12/31/99 6:05\u202fAM')
    self.assertAnswer(
        one.toString(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        'Donnerstag, 29. Februar 2024 13:45:30 Koordinierte Weltzeit')
    #  QString QLocale::toString(QDate date, QStringView format, QCalendar
    #      cal) const
    self.assertAnswer(
        one.toString(
            QDate(2024, 2, 29),
            'Hello World',
            QCalendar(QCalendar.System.Gregorian)),
        'Hello Worl29')
    self.assertAnswer(
        other.toString(
            QDate(1999, 12, 31),
            'abcdefgh',
            QCalendar(QCalendar.System.Julian)),
        'abc18efgh')
    #  QString QLocale::toString(QDate date, FormatType format, QCalendar
    #      cal) const
    self.assertAnswer(
        one.toString(
            QDate(2024, 2, 29),
            QLocale.FormatType.ShortFormat,
            QCalendar(QCalendar.System.Gregorian)),
        '29.02.24')
    self.assertAnswer(
        other.toString(
            QDate(1999, 12, 31),
            QLocale.FormatType.NarrowFormat,
            QCalendar(QCalendar.System.Julian)),
        '12/18/99')
    #  QString QLocale::toString(const QDateTime &dateTime, FormatType
    #      format, QCalendar cal) const
    self.assertAnswer(
        one.toString(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QLocale.FormatType.ShortFormat,
            QCalendar(QCalendar.System.Gregorian)),
        '29.02.24 13:45')
    self.assertAnswer(
        other.toString(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            QLocale.FormatType.NarrowFormat,
            QCalendar(QCalendar.System.Julian)),
        '12/18/99 6:05\u202fAM')
    #  QString QLocale::toString(const QDateTime &dateTime, QStringView
    #      format, QCalendar cal) const
    self.assertAnswer(
        one.toString(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            'Hello World',
            QCalendar(QCalendar.System.Gregorian)),
        '13ello Worl29')
    self.assertAnswer(
        other.toString(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            'abcdefgh',
            QCalendar(QCalendar.System.Julian)),
        'ambc18efg6')

  def test_date_format(self) -> None:
    """What 'dateFormat' answers."""
    one, other = self.one, self.other
    #  QString QLocale::dateFormat(FormatType format) const
    self.assertAnswer(
        one.dateFormat(QLocale.FormatType.ShortFormat), 'dd.MM.yy')
    self.assertAnswer(
        other.dateFormat(QLocale.FormatType.NarrowFormat), 'M/d/yy')
    self.assertAnswer(one.dateFormat(), 'dddd, d. MMMM yyyy')

  def test_time_format(self) -> None:
    """What 'timeFormat' answers."""
    one, other = self.one, self.other
    #  QString QLocale::timeFormat(FormatType format) const
    self.assertAnswer(
        one.timeFormat(QLocale.FormatType.ShortFormat), 'HH:mm')
    self.assertAnswer(
        other.timeFormat(QLocale.FormatType.NarrowFormat), 'h:mm\u202fAp')
    self.assertAnswer(one.timeFormat(), 'HH:mm:ss tttt')

  def test_date_time_format(self) -> None:
    """What 'dateTimeFormat' answers."""
    one, other = self.one, self.other
    #  QString QLocale::dateTimeFormat(FormatType format) const
    self.assertAnswer(
        one.dateTimeFormat(QLocale.FormatType.ShortFormat), 'dd.MM.yy HH:mm')
    self.assertAnswer(
        other.dateTimeFormat(QLocale.FormatType.NarrowFormat),
        'M/d/yy h:mm\u202fAp')
    self.assertAnswer(
        one.dateTimeFormat(), 'dddd, d. MMMM yyyy HH:mm:ss tttt')

  def test_to_time(self) -> None:
    """What 'toTime' answers."""
    one, other = self.one, self.other
    #  QTime QLocale::toTime(const QString &string, FormatType a1) const
    self.assertAnswer(
        one.toTime('Hello World', QLocale.FormatType.ShortFormat), QTime())
    self.assertAnswer(
        other.toTime('abcdefgh', QLocale.FormatType.NarrowFormat), QTime())
    self.assertAnswer(one.toTime('Hello World'), QTime())
    #  QTime QLocale::toTime(const QString &string, const QString &format)
    #      const
    self.assertAnswer(one.toTime('Hello World', 'abcdefgh'), QTime())
    self.assertAnswer(other.toTime('abcdefgh', 'x=1; y=2'), QTime())

  def test_to_date(self) -> None:
    """What 'toDate' answers."""
    one, other = self.one, self.other
    #  QDate QLocale::toDate(const QString &string, FormatType a1, int
    #      baseYear) const
    self.assertAnswer(
        one.toDate('Hello World', QLocale.FormatType.ShortFormat, 2),
        QDate())
    self.assertAnswer(
        other.toDate('abcdefgh', QLocale.FormatType.NarrowFormat, 3),
        QDate())
    self.assertAnswer(one.toDate('Hello World'), QDate())
    self.assertAnswer(
        one.toDate('Hello World', QLocale.FormatType.ShortFormat), QDate())
    #  QDate QLocale::toDate(const QString &string, const QString &format,
    #      int baseYear) const
    self.assertAnswer(one.toDate('Hello World', 'abcdefgh', 2), QDate())
    self.assertAnswer(other.toDate('abcdefgh', 'x=1; y=2', 3), QDate())
    self.assertAnswer(one.toDate('Hello World', 'abcdefgh'), QDate())
    #  QDate QLocale::toDate(const QString &string, FormatType format,
    #      QCalendar cal, int baseYear) const
    self.assertAnswer(
        one.toDate(
            'Hello World',
            QLocale.FormatType.ShortFormat,
            QCalendar(QCalendar.System.Gregorian),
            2),
        QDate())
    self.assertAnswer(
        other.toDate(
            'abcdefgh',
            QLocale.FormatType.NarrowFormat,
            QCalendar(QCalendar.System.Julian),
            3),
        QDate())
    self.assertAnswer(
        one.toDate(
            'Hello World',
            QLocale.FormatType.ShortFormat,
            QCalendar(QCalendar.System.Gregorian)),
        QDate())
    #  QDate QLocale::toDate(const QString &string, const QString &format,
    #      QCalendar cal, int baseYear) const
    self.assertAnswer(
        one.toDate(
            'Hello World',
            'abcdefgh',
            QCalendar(QCalendar.System.Gregorian),
            2),
        QDate())
    self.assertAnswer(
        other.toDate(
            'abcdefgh', 'x=1; y=2', QCalendar(QCalendar.System.Julian), 3),
        QDate())
    self.assertAnswer(
        one.toDate(
            'Hello World',
            'abcdefgh',
            QCalendar(QCalendar.System.Gregorian)),
        QDate())

  def test_to_date_time(self) -> None:
    """What 'toDateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QLocale::toDateTime(const QString &string, FormatType
    #      format, int baseYear) const
    self.assertAnswer(
        one.toDateTime('Hello World', QLocale.FormatType.ShortFormat, 2),
        QDateTime())
    self.assertAnswer(
        other.toDateTime('abcdefgh', QLocale.FormatType.NarrowFormat, 3),
        QDateTime())
    self.assertAnswer(one.toDateTime('Hello World'), QDateTime())
    self.assertAnswer(
        one.toDateTime('Hello World', QLocale.FormatType.ShortFormat),
        QDateTime())
    #  QDateTime QLocale::toDateTime(const QString &string, const QString
    #      &format, int baseYear) const
    self.assertAnswer(
        one.toDateTime('Hello World', 'abcdefgh', 2), QDateTime())
    self.assertAnswer(
        other.toDateTime('abcdefgh', 'x=1; y=2', 3), QDateTime())
    self.assertAnswer(one.toDateTime('Hello World', 'abcdefgh'), QDateTime())
    #  QDateTime QLocale::toDateTime(const QString &string, FormatType
    #      format, QCalendar cal, int baseYear) const
    self.assertAnswer(
        one.toDateTime(
            'Hello World',
            QLocale.FormatType.ShortFormat,
            QCalendar(QCalendar.System.Gregorian),
            2),
        QDateTime())
    self.assertAnswer(
        other.toDateTime(
            'abcdefgh',
            QLocale.FormatType.NarrowFormat,
            QCalendar(QCalendar.System.Julian),
            3),
        QDateTime())
    self.assertAnswer(
        one.toDateTime(
            'Hello World',
            QLocale.FormatType.ShortFormat,
            QCalendar(QCalendar.System.Gregorian)),
        QDateTime())
    #  QDateTime QLocale::toDateTime(const QString &string, const QString
    #      &format, QCalendar cal, int baseYear) const
    self.assertAnswer(
        one.toDateTime(
            'Hello World',
            'abcdefgh',
            QCalendar(QCalendar.System.Gregorian),
            2),
        QDateTime())
    self.assertAnswer(
        other.toDateTime(
            'abcdefgh', 'x=1; y=2', QCalendar(QCalendar.System.Julian), 3),
        QDateTime())
    self.assertAnswer(
        one.toDateTime(
            'Hello World',
            'abcdefgh',
            QCalendar(QCalendar.System.Gregorian)),
        QDateTime())

  def test_month_name(self) -> None:
    """What 'monthName' answers."""
    one, other = self.one, self.other
    #  QString QLocale::monthName(int a0, FormatType format) const
    self.assertAnswer(
        one.monthName(2, QLocale.FormatType.ShortFormat), 'Feb.')
    self.assertAnswer(
        other.monthName(3, QLocale.FormatType.NarrowFormat), 'M')
    self.assertAnswer(one.monthName(2), 'Februar')

  def test_standalone_month_name(self) -> None:
    """What 'standaloneMonthName' answers."""
    one, other = self.one, self.other
    #  QString QLocale::standaloneMonthName(int a0, FormatType format) const
    self.assertAnswer(
        one.standaloneMonthName(2, QLocale.FormatType.ShortFormat), 'Feb')
    self.assertAnswer(
        other.standaloneMonthName(3, QLocale.FormatType.NarrowFormat), 'M')
    self.assertAnswer(one.standaloneMonthName(2), 'Februar')

  def test_day_name(self) -> None:
    """What 'dayName' answers."""
    one, other = self.one, self.other
    #  QString QLocale::dayName(int a0, FormatType format) const
    self.assertAnswer(one.dayName(2, QLocale.FormatType.ShortFormat), 'Di.')
    self.assertAnswer(other.dayName(3, QLocale.FormatType.NarrowFormat), 'W')
    self.assertAnswer(one.dayName(2), 'Dienstag')

  def test_standalone_day_name(self) -> None:
    """What 'standaloneDayName' answers."""
    one, other = self.one, self.other
    #  QString QLocale::standaloneDayName(int a0, FormatType format) const
    self.assertAnswer(
        one.standaloneDayName(2, QLocale.FormatType.ShortFormat), 'Di')
    self.assertAnswer(
        other.standaloneDayName(3, QLocale.FormatType.NarrowFormat), 'W')
    self.assertAnswer(one.standaloneDayName(2), 'Dienstag')

  def test_measurement_system(self) -> None:
    """What 'measurementSystem' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  MeasurementSystem QLocale::measurementSystem() const
    self.assertAnswer(
        one.measurementSystem(), QLocale.MeasurementSystem.MetricSystem)
    self.assertAnswer(
        other.measurementSystem(),
        QLocale.MeasurementSystem.ImperialUSSystem)
    self.assertAnswer(
        empty.measurementSystem(), QLocale.MeasurementSystem.MetricSystem)

  def test_to_upper(self) -> None:
    """What 'toUpper' answers."""
    one, other = self.one, self.other
    #  QString QLocale::toUpper(const QString &str) const
    self.assertAnswer(one.toUpper('Hello World'), 'HELLO WORLD')
    self.assertAnswer(other.toUpper('abcdefgh'), 'ABCDEFGH')

  def test_to_lower(self) -> None:
    """What 'toLower' answers."""
    one, other = self.one, self.other
    #  QString QLocale::toLower(const QString &str) const
    self.assertAnswer(one.toLower('Hello World'), 'hello world')
    self.assertAnswer(other.toLower('abcdefgh'), 'abcdefgh')

  def test_currency_symbol(self) -> None:
    """What 'currencySymbol' answers."""
    one, other = self.one, self.other
    #  QString QLocale::currencySymbol(CurrencySymbolFormat a0) const
    self.assertAnswer(
        one.currencySymbol(QLocale.CurrencySymbolFormat.CurrencySymbol), '€')
    self.assertAnswer(
        other.currencySymbol(
            QLocale.CurrencySymbolFormat.CurrencyDisplayName),
        'US Dollar')
    self.assertAnswer(one.currencySymbol(), '€')

  def test_to_currency_string(self) -> None:
    """What 'toCurrencyString' answers."""
    one, other = self.one, self.other
    #  QString QLocale::toCurrencyString(qlonglong a0, const QString &symbol)
    #      const
    self.assertAnswer(
        one.toCurrencyString(2, 'Hello World'), '2\xa0Hello World')
    self.assertAnswer(other.toCurrencyString(3, 'abcdefgh'), 'abcdefgh3')
    self.assertAnswer(one.toCurrencyString(2), '2\xa0€')
    #  QString QLocale::toCurrencyString(double a0, const QString &symbol,
    #      int precision) const
    self.assertAnswer(
        one.toCurrencyString(1.5, 'Hello World', 2), '1,50\xa0Hello World')
    self.assertAnswer(
        other.toCurrencyString(0.25, 'abcdefgh', 3), 'abcdefgh0.250')
    self.assertAnswer(one.toCurrencyString(1.5), '1,50\xa0€')
    self.assertAnswer(
        one.toCurrencyString(1.5, 'Hello World'), '1,50\xa0Hello World')

  def test_formatted_data_size(self) -> None:
    """What 'formattedDataSize' answers."""
    one, other = self.one, self.other
    #  QString QLocale::formattedDataSize(qint64 bytes, int precision,
    #      DataSizeFormats format) const
    self.assertAnswer(
        one.formattedDataSize(
            2, 2, QLocale.DataSizeFormats.DataSizeBase1000),
        '2 Bytes')
    self.assertAnswer(
        other.formattedDataSize(
            3, 3, QLocale.DataSizeFormats.DataSizeSIFormat),
        '3 bytes')
    self.assertAnswer(one.formattedDataSize(2), '2 Bytes')
    self.assertAnswer(one.formattedDataSize(2, 2), '2 Bytes')

  def test_ui_languages(self) -> None:
    """What 'uiLanguages' answers."""
    one, other = self.one, self.other
    #  QStringList QLocale::uiLanguages(TagSeparator separator) const
    self.assertAnswer(
        one.uiLanguages(QLocale.TagSeparator.Dash),
        QStringList(['de-Latn-DE', 'de-DE', 'de-Latn', 'de']))
    self.assertAnswer(
        other.uiLanguages(QLocale.TagSeparator.Underscore),
        QStringList(['en_Latn_US', 'en_US', 'en_Latn', 'en']))
    self.assertAnswer(
        one.uiLanguages(),
        QStringList(['de-Latn-DE', 'de-DE', 'de-Latn', 'de']))

  def test_quote_string(self) -> None:
    """What 'quoteString' answers."""
    one, other = self.one, self.other
    #  QString QLocale::quoteString(const QString &str, QuotationStyle style)
    #      const
    self.assertAnswer(
        one.quoteString(
            'Hello World', QLocale.QuotationStyle.AlternateQuotation),
        '‚Hello World‘')
    self.assertAnswer(
        other.quoteString(
            'abcdefgh', QLocale.QuotationStyle.AlternateQuotation),
        '‘abcdefgh’')
    self.assertAnswer(one.quoteString('Hello World'), '„Hello World“')

  def test_create_separated_list(self) -> None:
    """What 'createSeparatedList' answers."""
    one, other = self.one, self.other
    #  QString QLocale::createSeparatedList(const QStringList &strl) const
    self.assertAnswer(
        one.createSeparatedList(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        'a, bc, def, gh, i, jk, lmn und op')
    self.assertAnswer(
        other.createSeparatedList(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        'x, gh, yz, a, bb, ccc, d, and e')

  def test_set_number_options(self) -> None:
    """What 'setNumberOptions' answers."""
    one, other = self.one, self.other
    #  void QLocale::setNumberOptions(NumberOptions options)
    one.setNumberOptions(QLocale.NumberOptions.OmitGroupSeparator)
    other.setNumberOptions(
        QLocale.NumberOptions.RejectTrailingZeroesAfterDot)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLocale &lhs, const QLocale &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QLocale(
            QLocale.Language.English, QLocale.Country.UnitedStates),
        True)
    #  bool operator==(const QLocale &lhs, const Language &rhs)
    self.assertAnswer(one == QLocale.Language.C, False)
    self.assertAnswer(other == QLocale.Language.Walamo, False)
    self.assertAnswer(one == QLocale.Language.Marshallese, False)
    self.assertAnswer(other == QLocale.Language.JolaFonyi, False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLocale &lhs, const QLocale &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QLocale(
            QLocale.Language.English, QLocale.Country.UnitedStates),
        False)
    #  bool operator!=(const QLocale &lhs, const Language &rhs)
    self.assertAnswer(one != QLocale.Language.C, True)
    self.assertAnswer(other != QLocale.Language.Walamo, True)
    self.assertAnswer(one != QLocale.Language.Marshallese, True)
    self.assertAnswer(other != QLocale.Language.JolaFonyi, True)

  def test_made(self) -> None:
    """What a new QLocale answers."""
    #  QLocale::QLocale(const QString &name)
    self.assertAnswer(QLocale('Hello World'), QLocale('C'))
    self.assertAnswer(QLocale('abcdefgh'), QLocale('C'))
    #  QLocale::QLocale(Language language, Territory territory)
    self.assertAnswer(
        QLocale(QLocale.Language.C, QLocale.Country.Afghanistan),
        QLocale('C'))
    self.assertAnswer(
        QLocale(
            QLocale.Language.Walamo, QLocale.Country.WallisAndFutunaIslands),
        QLocale('wal_ET'))
    #  QLocale::QLocale(Language language, Script script, Territory
    #      territory)
    self.assertAnswer(
        QLocale(
            QLocale.Language.C,
            QLocale.Script.AdlamScript,
            QLocale.Country.Afghanistan),
        QLocale('C'))
    self.assertAnswer(
        QLocale(
            QLocale.Language.Walamo,
            QLocale.Script.TraditionalChineseScript,
            QLocale.Country.WallisAndFutunaIslands),
        QLocale('wal_ET'))
    self.assertAnswer(QLocale(QLocale.Language.C), QLocale('C'))
    self.assertAnswer(
        QLocale(QLocale.Language.C, QLocale.Script.AdlamScript),
        QLocale('C'))
    #  QLocale::QLocale(const QLocale &other)
    self.assertAnswer(
        QLocale(
            QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)),
        QLocale('en_US'))
    self.assertAnswer(
        QLocale(QLocale(QLocale.Language.Danish, QLocale.Country.Denmark)),
        QLocale('da_DK'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLocale::swap(QLocale &other)
    given = QLocale(QLocale.Language.German, QLocale.Country.Germany)
    one.swap(given)
    self.assertAnswer(one, QLocale('de_DE'))
    self.assertAnswer(given, QLocale('de_DE'))
    given = QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)
    other.swap(given)
    self.assertAnswer(other, QLocale('en_US'))
    self.assertAnswer(given, QLocale('en_US'))
