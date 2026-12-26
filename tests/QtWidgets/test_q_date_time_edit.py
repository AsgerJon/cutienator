"""
TestQDateTimeEdit asks each function of QDateTimeEdit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCalendar, QDate, QDateTime, QEvent, QMetaType
from cutienator.QtCore import QPoint, QPointF, QRect, QSize, QTime, QTimeZone
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QFocusEvent, QKeyEvent, QMouseEvent, QPaintEvent
from cutienator.QtGui import QWheelEvent
from cutienator.QtWidgets import QAbstractSpinBox, QApplication
from cutienator.QtWidgets import QCalendarWidget, QDateTimeEdit
from cutienator.QtWidgets import QStyleOptionSpinBox, QWidget

from tests.charon_test import CharonTest


class TestQDateTimeEdit(CharonTest):
  """The functions of QDateTimeEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDateTimeEdit()
    self.other = QDateTimeEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDateTimeEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDateTimeEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDateTimeEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDateTimeEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDateTimeEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDateTimeEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_date_time(self) -> None:
    """What 'dateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTimeEdit::dateTime() const
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))

  def test_date(self) -> None:
    """What 'date' answers."""
    one, other = self.one, self.other
    #  QDate QDateTimeEdit::date() const
    self.assertAnswer(one.date(), QDate(2000, 1, 1))
    self.assertAnswer(other.date(), QDate(2000, 1, 1))

  def test_time(self) -> None:
    """What 'time' answers."""
    one, other = self.one, self.other
    #  QTime QDateTimeEdit::time() const
    self.assertAnswer(one.time(), QTime(0, 0, 0, 0))
    self.assertAnswer(other.time(), QTime(0, 0, 0, 0))

  def test_calendar(self) -> None:
    """What 'calendar' answers."""
    one, other = self.one, self.other
    #  QCalendar QDateTimeEdit::calendar() const
    given = one.calendar()
    self.assertIs(type(given), QCalendar)
    given = other.calendar()
    self.assertIs(type(given), QCalendar)

  def test_minimum_date_time(self) -> None:
    """What 'minimumDateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTimeEdit::minimumDateTime() const
    self.assertAnswer(
        one.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))

  def test_maximum_date_time(self) -> None:
    """What 'maximumDateTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTimeEdit::maximumDateTime() const
    self.assertAnswer(
        one.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))

  def test_minimum_date(self) -> None:
    """What 'minimumDate' answers."""
    one, other = self.one, self.other
    #  QDate QDateTimeEdit::minimumDate() const
    self.assertAnswer(one.minimumDate(), QDate(1752, 9, 14))
    self.assertAnswer(other.minimumDate(), QDate(1752, 9, 14))

  def test_maximum_date(self) -> None:
    """What 'maximumDate' answers."""
    one, other = self.one, self.other
    #  QDate QDateTimeEdit::maximumDate() const
    self.assertAnswer(one.maximumDate(), QDate(9999, 12, 31))
    self.assertAnswer(other.maximumDate(), QDate(9999, 12, 31))

  def test_minimum_time(self) -> None:
    """What 'minimumTime' answers."""
    one, other = self.one, self.other
    #  QTime QDateTimeEdit::minimumTime() const
    self.assertAnswer(one.minimumTime(), QTime(0, 0, 0, 0))
    self.assertAnswer(other.minimumTime(), QTime(0, 0, 0, 0))

  def test_maximum_time(self) -> None:
    """What 'maximumTime' answers."""
    one, other = self.one, self.other
    #  QTime QDateTimeEdit::maximumTime() const
    self.assertAnswer(one.maximumTime(), QTime(23, 59, 59, 999))
    self.assertAnswer(other.maximumTime(), QTime(23, 59, 59, 999))

  def test_current_section(self) -> None:
    """What 'currentSection' answers."""
    one, other = self.one, self.other
    #  Section QDateTimeEdit::currentSection() const
    self.assertAnswer(one.currentSection(), QDateTimeEdit.Section.DaySection)
    self.assertAnswer(
        other.currentSection(), QDateTimeEdit.Section.DaySection)

  def test_section_at(self) -> None:
    """What 'sectionAt' answers."""
    one, other = self.one, self.other
    #  Section QDateTimeEdit::sectionAt(int index) const
    self.assertAnswer(one.sectionAt(2), QDateTimeEdit.Section.YearSection)
    self.assertAnswer(other.sectionAt(3), QDateTimeEdit.Section.HourSection)

  def test_current_section_index(self) -> None:
    """What 'currentSectionIndex' answers."""
    one, other = self.one, self.other
    #  int QDateTimeEdit::currentSectionIndex() const
    self.assertAnswer(one.currentSectionIndex(), 0)
    self.assertAnswer(other.currentSectionIndex(), 0)

  def test_calendar_widget(self) -> None:
    """What 'calendarWidget' answers."""
    one, other = self.one, self.other
    #  QCalendarWidget *QDateTimeEdit::calendarWidget() const
    self.assertIsNone(one.calendarWidget())
    self.assertIsNone(other.calendarWidget())

  def test_section_text(self) -> None:
    """What 'sectionText' answers."""
    other = self.other
    #  QString QDateTimeEdit::sectionText(Section section) const
    self.assertAnswer(
        other.sectionText(QDateTimeEdit.Section.DateSections_Mask), '')

  def test_calendar_popup(self) -> None:
    """What 'calendarPopup' answers."""
    one, other = self.one, self.other
    #  bool QDateTimeEdit::calendarPopup() const
    self.assertAnswer(one.calendarPopup(), False)
    self.assertAnswer(other.calendarPopup(), False)

  def test_time_spec(self) -> None:
    """What 'timeSpec' answers."""
    one, other = self.one, self.other
    #  Qt::TimeSpec QDateTimeEdit::timeSpec() const
    self.assertAnswer(one.timeSpec(), Qt.TimeSpec.LocalTime)
    self.assertAnswer(other.timeSpec(), Qt.TimeSpec.LocalTime)

  def test_time_zone(self) -> None:
    """What 'timeZone' answers."""
    one, other = self.one, self.other
    #  QTimeZone QDateTimeEdit::timeZone() const
    self.assertAnswer(
        one.timeZone(), QTimeZone(QTimeZone.Initialization.LocalTime))
    self.assertAnswer(
        other.timeZone(), QTimeZone(QTimeZone.Initialization.LocalTime))

  def test_date_time_from_text(self) -> None:
    """What 'dateTimeFromText' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTimeEdit::dateTimeFromText(const QString &text) const
    self.assertAnswer(
        one.dateTimeFromText('Hello World'),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.dateTimeFromText('abcdefgh'),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))

  def test_step_enabled(self) -> None:
    """What 'stepEnabled' answers."""
    one, other = self.one, self.other
    #  StepEnabled QDateTimeEdit::stepEnabled() const
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepUpEnabled)
    self.assertAnswer(
        other.stepEnabled(), QAbstractSpinBox.StepEnabled.StepUpEnabled)

  def test_set_calendar(self) -> None:
    """What 'setCalendar' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setCalendar(QCalendar calendar)
    one.setCalendar(QCalendar(QCalendar.System.Gregorian))
    other.setCalendar(QCalendar(QCalendar.System.Julian))
    self.assertAnswer(
        other.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_set_minimum_date_time(self) -> None:
    """What 'setMinimumDateTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setMinimumDateTime(const QDateTime &dt)
    one.setMinimumDateTime(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(one.minimumDate(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    other.setMinimumDateTime(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.minimumDate(), QDate(1999, 12, 31))

  def test_set_maximum_date_time(self) -> None:
    """What 'setMaximumDateTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setMaximumDateTime(const QDateTime &dt)
    one.setMaximumDateTime(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.maximumDate(), QDate(2024, 2, 29))
    other.setMaximumDateTime(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.date(), QDate(1999, 12, 31))
    self.assertAnswer(other.maximumDate(), QDate(1999, 12, 31))
    self.assertAnswer(
        other.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_set_date_time_range(self) -> None:
    """What 'setDateTimeRange' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setDateTimeRange(const QDateTime &min, const
    #      QDateTime &max)
    one.setDateTimeRange(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(one.minimumDate(), QDate(2024, 2, 29))
    self.assertAnswer(one.maximumDate(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    other.setDateTimeRange(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(other.minimumDate(), QDate(1999, 12, 31))

  def test_set_minimum_date(self) -> None:
    """What 'setMinimumDate' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setMinimumDate(QDate min)
    one.setMinimumDate(QDate(2024, 2, 29))
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.minimumDateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.minimumDate(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    other.setMinimumDate(QDate(1999, 12, 31))
    self.assertAnswer(
        other.minimumDateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.minimumDate(), QDate(1999, 12, 31))

  def test_set_maximum_date(self) -> None:
    """What 'setMaximumDate' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setMaximumDate(QDate max)
    one.setMaximumDate(QDate(2024, 2, 29))
    self.assertAnswer(
        one.maximumDateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.maximumDate(), QDate(2024, 2, 29))
    other.setMaximumDate(QDate(1999, 12, 31))
    self.assertAnswer(
        other.dateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.date(), QDate(1999, 12, 31))
    self.assertAnswer(other.time(), QTime(23, 59, 59, 999))
    self.assertAnswer(
        other.maximumDateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.maximumDate(), QDate(1999, 12, 31))
    self.assertAnswer(
        other.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_set_date_range(self) -> None:
    """What 'setDateRange' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setDateRange(QDate min, QDate max)
    one.setDateRange(QDate(2024, 2, 29), QDate(1999, 12, 31))
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.minimumDateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        one.maximumDateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.minimumDate(), QDate(2024, 2, 29))
    self.assertAnswer(one.maximumDate(), QDate(2024, 2, 29))
    self.assertAnswer(one.maximumTime(), QTime(0, 0, 0, 0))
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    other.setDateRange(QDate(1999, 12, 31), QDate(2026, 7, 4))
    self.assertAnswer(
        other.minimumDateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.maximumDateTime(),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.minimumDate(), QDate(1999, 12, 31))
    self.assertAnswer(other.maximumDate(), QDate(2026, 7, 4))

  def test_set_minimum_time(self) -> None:
    """What 'setMinimumTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setMinimumTime(QTime min)
    one.setMinimumTime(QTime(13, 45, 30, 250))
    self.assertAnswer(
        one.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.minimumTime(), QTime(13, 45, 30, 250))
    other.setMinimumTime(QTime(6, 5, 4, 3))
    self.assertAnswer(
        other.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.minimumTime(), QTime(6, 5, 4, 3))

  def test_set_maximum_time(self) -> None:
    """What 'setMaximumTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setMaximumTime(QTime max)
    one.setMaximumTime(QTime(13, 45, 30, 250))
    self.assertAnswer(
        one.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.maximumTime(), QTime(13, 45, 30, 250))
    other.setMaximumTime(QTime(6, 5, 4, 3))
    self.assertAnswer(
        other.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.maximumTime(), QTime(6, 5, 4, 3))

  def test_set_time_range(self) -> None:
    """What 'setTimeRange' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setTimeRange(QTime min, QTime max)
    one.setTimeRange(QTime(13, 45, 30, 250), QTime(6, 5, 4, 3))
    self.assertAnswer(
        one.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        one.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.minimumTime(), QTime(13, 45, 30, 250))
    self.assertAnswer(one.maximumTime(), QTime(6, 5, 4, 3))
    other.setTimeRange(QTime(6, 5, 4, 3), QTime(23, 59, 58, 7))
    self.assertAnswer(
        other.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        other.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.minimumTime(), QTime(6, 5, 4, 3))
    self.assertAnswer(other.maximumTime(), QTime(23, 59, 58, 7))

  def test_set_current_section(self) -> None:
    """What 'setCurrentSection' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setCurrentSection(Section section)
    one.setCurrentSection(QDateTimeEdit.Section.AmPmSection)
    other.setCurrentSection(QDateTimeEdit.Section.DateSections_Mask)

  def test_set_current_section_index(self) -> None:
    """What 'setCurrentSectionIndex' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setCurrentSectionIndex(int index)
    one.setCurrentSectionIndex(2)
    self.assertAnswer(
        one.currentSection(), QDateTimeEdit.Section.YearSection)
    self.assertAnswer(one.currentSectionIndex(), 2)
    self.assertAnswer(
        one.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    other.setCurrentSectionIndex(3)
    self.assertAnswer(
        other.currentSection(), QDateTimeEdit.Section.HourSection)
    self.assertAnswer(other.currentSectionIndex(), 3)

  def test_set_calendar_widget(self) -> None:
    """What 'setCalendarWidget' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setCalendarWidget(QCalendarWidget *calendarWidget)
    calendarWidget = QCalendarWidget()
    one.setCalendarWidget(calendarWidget)
    calendarWidget2 = QCalendarWidget()
    other.setCalendarWidget(calendarWidget2)

  def test_set_selected_section(self) -> None:
    """What 'setSelectedSection' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setSelectedSection(Section section)
    one.setSelectedSection(QDateTimeEdit.Section.AmPmSection)
    other.setSelectedSection(QDateTimeEdit.Section.DateSections_Mask)

  def test_set_display_format(self) -> None:
    """What 'setDisplayFormat' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setDisplayFormat(const QString &format)
    one.setDisplayFormat('Hello World')
    self.assertAnswer(
        one.displayedSections(),
        QDateTimeEdit.Sections.HourSection |
        QDateTimeEdit.Sections.DaySection)
    self.assertAnswer(
        one.currentSection(), QDateTimeEdit.Section.HourSection)
    self.assertAnswer(one.sectionCount(), 2)
    self.assertAnswer(one.displayFormat(), 'Hello World')
    other.setDisplayFormat('abcdefgh')
    self.assertAnswer(
        other.displayedSections(),
        QDateTimeEdit.Sections.AmPmSection |
        QDateTimeEdit.Sections.HourSection |
        QDateTimeEdit.Sections.DaySection)
    self.assertAnswer(
        other.currentSection(), QDateTimeEdit.Section.AmPmSection)
    self.assertAnswer(other.sectionCount(), 3)
    self.assertAnswer(other.displayFormat(), 'abcdefgh')

  def test_set_calendar_popup(self) -> None:
    """What 'setCalendarPopup' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setCalendarPopup(bool enable)
    one.setCalendarPopup(True)
    self.assertAnswer(one.calendarPopup(), True)
    other.setCalendarPopup(False)

  def test_set_time_spec(self) -> None:
    """What 'setTimeSpec' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setTimeSpec(Qt::TimeSpec spec)
    one.setTimeSpec(Qt.TimeSpec.UTC)
    self.assertAnswer(one.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(
        one.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))
    other.setTimeSpec(Qt.TimeSpec.TimeZone)

  def test_set_time_zone(self) -> None:
    """What 'setTimeZone' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setTimeZone(const QTimeZone &zone)
    one.setTimeZone(QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(one.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(
        one.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))
    other.setTimeZone(QTimeZone.fromSecondsAheadOfUtc(3600))
    self.assertAnswer(other.timeSpec(), Qt.TimeSpec.OffsetFromUTC)
    self.assertAnswer(
        other.timeZone(), QTimeZone.fromSecondsAheadOfUtc(3600))

  def test_set_date_time(self) -> None:
    """What 'setDateTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setDateTime(const QDateTime &dateTime)
    one.setDateTime(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    other.setDateTime(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.date(), QDate(1999, 12, 31))
    self.assertAnswer(
        other.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_set_date(self) -> None:
    """What 'setDate' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setDate(QDate date)
    one.setDate(QDate(2024, 2, 29))
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    other.setDate(QDate(1999, 12, 31))
    self.assertAnswer(
        other.dateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.date(), QDate(1999, 12, 31))
    self.assertAnswer(
        other.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_set_time(self) -> None:
    """What 'setTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::setTime(QTime time)
    one.setTime(QTime(13, 45, 30, 250))
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.time(), QTime(13, 45, 30, 250))
    other.setTime(QTime(6, 5, 4, 3))
    self.assertAnswer(
        other.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.time(), QTime(6, 5, 4, 3))

  def test_made(self) -> None:
    """What a new QDateTimeEdit answers."""
    #  QDateTimeEdit::QDateTimeEdit(QWidget *parent)
    parent = QWidget()
    made = QDateTimeEdit(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QDateTimeEdit(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateTimeEdit()
    #  QDateTimeEdit::QDateTimeEdit(const QDateTime &dt, QWidget *parent)
    parent3 = QWidget()
    made = QDateTimeEdit(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        parent3)
    self.assertAnswer(made.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QDateTimeEdit(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        parent4)
    self.assertAnswer(made.date(), QDate(1999, 12, 31))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateTimeEdit(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    #  QDateTimeEdit::QDateTimeEdit(QDate d, QWidget *parent)
    parent5 = QWidget()
    made = QDateTimeEdit(QDate(2024, 2, 29), parent5)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        made.displayedSections(), QDateTimeEdit.Sections.DateSections_Mask)
    self.assertAnswer(made.sectionCount(), 3)
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent6 = QWidget()
    made = QDateTimeEdit(QDate(1999, 12, 31), parent6)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.date(), QDate(1999, 12, 31))
    self.assertAnswer(
        made.displayedSections(), QDateTimeEdit.Sections.DateSections_Mask)
    self.assertAnswer(made.sectionCount(), 3)
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateTimeEdit(QDate(2024, 2, 29))
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        made.displayedSections(), QDateTimeEdit.Sections.DateSections_Mask)
    self.assertAnswer(made.sectionCount(), 3)
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    #  QDateTimeEdit::QDateTimeEdit(QTime t, QWidget *parent)
    parent7 = QWidget()
    made = QDateTimeEdit(QTime(13, 45, 30, 250), parent7)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.time(), QTime(13, 45, 30, 250))
    self.assertAnswer(
        made.minimumDateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        made.maximumDateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.minimumDate(), QDate(2000, 1, 1))
    self.assertAnswer(made.maximumDate(), QDate(2000, 1, 1))
    self.assertAnswer(
        made.currentSection(), QDateTimeEdit.Section.HourSection)
    self.assertAnswer(
        made.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent8 = QWidget()
    made = QDateTimeEdit(QTime(6, 5, 4, 3), parent8)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.time(), QTime(6, 5, 4, 3))
    self.assertAnswer(
        made.minimumDateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        made.maximumDateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.minimumDate(), QDate(2000, 1, 1))
    self.assertAnswer(made.maximumDate(), QDate(2000, 1, 1))
    self.assertAnswer(
        made.currentSection(), QDateTimeEdit.Section.HourSection)
    self.assertAnswer(
        made.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateTimeEdit(QTime(13, 45, 30, 250))
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.time(), QTime(13, 45, 30, 250))
    self.assertAnswer(
        made.minimumDateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(
        made.maximumDateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(made.minimumDate(), QDate(2000, 1, 1))
    self.assertAnswer(made.maximumDate(), QDate(2000, 1, 1))
    self.assertAnswer(
        made.currentSection(), QDateTimeEdit.Section.HourSection)
    self.assertAnswer(
        made.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    #  QDateTimeEdit::QDateTimeEdit(const QVariant &val, QMetaType::Type
    #      parserType, QWidget *parent)
    parent9 = QWidget()
    made = QDateTimeEdit(QVariant(5), QMetaType.Type.Bool, parent9)
    self.assertAnswer(made.dateTime(), QDateTime())
    self.assertAnswer(made.date(), QDate())
    self.assertAnswer(made.time(), QTime())
    self.assertAnswer(
        made.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.displayedSections(), QDateTimeEdit.Sections.NoSection)
    self.assertAnswer(made.currentSection(), QDateTimeEdit.Section.NoSection)
    self.assertAnswer(made.currentSectionIndex(), -2)
    self.assertAnswer(made.sectionCount(), 0)
    self.assertAnswer(made.displayFormat(), '')
    self.assertAnswer(made.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(
        made.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    self.assertAnswer(made.hasAcceptableInput(), False)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent10 = QWidget()
    made = QDateTimeEdit(QVariant('12'), QMetaType.Type.User, parent10)
    self.assertAnswer(made.dateTime(), QDateTime())
    self.assertAnswer(made.date(), QDate())
    self.assertAnswer(made.time(), QTime())
    self.assertAnswer(
        made.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.displayedSections(), QDateTimeEdit.Sections.NoSection)
    self.assertAnswer(made.currentSection(), QDateTimeEdit.Section.NoSection)
    self.assertAnswer(made.currentSectionIndex(), -2)
    self.assertAnswer(made.sectionCount(), 0)
    self.assertAnswer(made.displayFormat(), '')
    self.assertAnswer(made.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(
        made.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    self.assertAnswer(made.hasAcceptableInput(), False)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateTimeEdit(QVariant(5), QMetaType.Type.Bool)
    self.assertAnswer(made.dateTime(), QDateTime())
    self.assertAnswer(made.date(), QDate())
    self.assertAnswer(made.time(), QTime())
    self.assertAnswer(
        made.minimumDateTime(),
        QDateTime(
            QDate(1752, 9, 14),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.maximumDateTime(),
        QDateTime(
            QDate(9999, 12, 31),
            QTime(23, 59, 59, 999),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        made.displayedSections(), QDateTimeEdit.Sections.NoSection)
    self.assertAnswer(made.currentSection(), QDateTimeEdit.Section.NoSection)
    self.assertAnswer(made.currentSectionIndex(), -2)
    self.assertAnswer(made.sectionCount(), 0)
    self.assertAnswer(made.displayFormat(), '')
    self.assertAnswer(made.timeSpec(), Qt.TimeSpec.UTC)
    self.assertAnswer(
        made.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    self.assertAnswer(made.hasAcceptableInput(), False)
    self.assertAnswer(made.text(), '')

  def test_clear_minimum_date_time(self) -> None:
    """What 'clearMinimumDateTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clearMinimumDateTime()
    one.clearMinimumDateTime()
    other.clearMinimumDateTime()

  def test_clear_maximum_date_time(self) -> None:
    """What 'clearMaximumDateTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clearMaximumDateTime()
    one.clearMaximumDateTime()
    other.clearMaximumDateTime()

  def test_clear_minimum_date(self) -> None:
    """What 'clearMinimumDate' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clearMinimumDate()
    one.clearMinimumDate()
    other.clearMinimumDate()

  def test_clear_maximum_date(self) -> None:
    """What 'clearMaximumDate' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clearMaximumDate()
    one.clearMaximumDate()
    other.clearMaximumDate()

  def test_clear_minimum_time(self) -> None:
    """What 'clearMinimumTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clearMinimumTime()
    one.clearMinimumTime()
    other.clearMinimumTime()

  def test_clear_maximum_time(self) -> None:
    """What 'clearMaximumTime' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clearMaximumTime()
    one.clearMaximumTime()
    other.clearMaximumTime()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::clear()
    one.clear()
    self.assertAnswer(one.hasAcceptableInput(), False)
    other.clear()
    self.assertAnswer(other.hasAcceptableInput(), False)

  def test_step_by(self) -> None:
    """What 'stepBy' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::stepBy(int steps)
    one.stepBy(2)
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2000, 1, 3),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.date(), QDate(2000, 1, 3))
    self.assertAnswer(
        one.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    other.stepBy(3)
    self.assertAnswer(
        other.dateTime(),
        QDateTime(
            QDate(2000, 1, 4),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(other.date(), QDate(2000, 1, 4))
    self.assertAnswer(
        other.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QDateTimeEdit::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_date_time_changed(self) -> None:
    """What 'dateTimeChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::dateTimeChanged(const QDateTime &dateTime)
    self.assertEmits(
        one.dateTimeChanged,
        (
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),),
        (
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),))
    self.assertEmits(
        other.dateTimeChanged,
        (
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),),
        (
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),))

  def test_time_changed(self) -> None:
    """What 'timeChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::timeChanged(QTime time)
    self.assertEmits(
        one.timeChanged,
        (QTime(13, 45, 30, 250),),
        (QTime(13, 45, 30, 250),))
    self.assertEmits(
        other.timeChanged, (QTime(6, 5, 4, 3),), (QTime(6, 5, 4, 3),))

  def test_date_changed(self) -> None:
    """What 'dateChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::dateChanged(QDate date)
    self.assertEmits(
        one.dateChanged, (QDate(2024, 2, 29),), (QDate(2024, 2, 29),))
    self.assertEmits(
        other.dateChanged, (QDate(1999, 12, 31),), (QDate(1999, 12, 31),))

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    self.assertAnswer(
        one.dateTime(),
        QDateTime(
            QDate(2000, 1, 2),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.LocalTime)))
    self.assertAnswer(one.date(), QDate(2000, 1, 2))
    self.assertAnswer(
        one.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QDateTimeEdit::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(
        one.currentSection(), QDateTimeEdit.Section.MonthSection)
    self.assertAnswer(one.currentSectionIndex(), 1)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(
        one.currentSection(), QDateTimeEdit.Section.YearSection)
    self.assertAnswer(one.currentSectionIndex(), 2)
    self.assertAnswer(
        one.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QDateTimeEdit::initStyleOption(QStyleOptionSpinBox *option) const
    option = QStyleOptionSpinBox()
    one.initStyleOption(option)
    option = QStyleOptionSpinBox()
    other.initStyleOption(option)

class TestQDateTimeEditOfQt(TestQDateTimeEdit):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
