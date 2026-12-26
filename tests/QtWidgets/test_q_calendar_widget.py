"""
TestQCalendarWidget asks each function of QCalendarWidget what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCalendar, QDate, QEvent, QObject, QPointF
from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtGui import QBrush, QColor, QKeyEvent, QMouseEvent, QPainter
from cutienator.QtGui import QPixmap, QResizeEvent, QTextCharFormat
from cutienator.QtGui import QTextFormat
from cutienator.QtWidgets import QApplication, QCalendarWidget, QWidget

from tests.charon_test import CharonTest


class TestQCalendarWidget(CharonTest):
  """The functions of QCalendarWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCalendarWidget()
    self.other = QCalendarWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCalendarWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCalendarWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCalendarWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCalendarWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCalendarWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCalendarWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_minimum_date(self) -> None:
    """What 'minimumDate' answers."""
    one, other = self.one, self.other
    #  QDate QCalendarWidget::minimumDate() const
    self.assertAnswer(one.minimumDate(), QDate(-4714, 11, 25))
    self.assertAnswer(other.minimumDate(), QDate(-4714, 11, 25))

  def test_maximum_date(self) -> None:
    """What 'maximumDate' answers."""
    one, other = self.one, self.other
    #  QDate QCalendarWidget::maximumDate() const
    self.assertAnswer(one.maximumDate(), QDate(9999, 12, 31))
    self.assertAnswer(other.maximumDate(), QDate(9999, 12, 31))

  def test_is_navigation_bar_visible(self) -> None:
    """What 'isNavigationBarVisible' answers."""
    one, other = self.one, self.other
    #  bool QCalendarWidget::isNavigationBarVisible() const
    self.assertAnswer(one.isNavigationBarVisible(), True)
    self.assertAnswer(other.isNavigationBarVisible(), True)

  def test_is_grid_visible(self) -> None:
    """What 'isGridVisible' answers."""
    one, other = self.one, self.other
    #  bool QCalendarWidget::isGridVisible() const
    self.assertAnswer(one.isGridVisible(), False)
    self.assertAnswer(other.isGridVisible(), False)

  def test_calendar(self) -> None:
    """What 'calendar' answers."""
    one, other = self.one, self.other
    #  QCalendar QCalendarWidget::calendar() const
    given = one.calendar()
    self.assertIs(type(given), QCalendar)
    given = other.calendar()
    self.assertIs(type(given), QCalendar)

  def test_selection_mode(self) -> None:
    """What 'selectionMode' answers."""
    one, other = self.one, self.other
    #  SelectionMode QCalendarWidget::selectionMode() const
    self.assertAnswer(
        one.selectionMode(), QCalendarWidget.SelectionMode.SingleSelection)
    self.assertAnswer(
        other.selectionMode(), QCalendarWidget.SelectionMode.SingleSelection)

  def test_horizontal_header_format(self) -> None:
    """What 'horizontalHeaderFormat' answers."""
    one, other = self.one, self.other
    #  HorizontalHeaderFormat QCalendarWidget::horizontalHeaderFormat() const
    self.assertAnswer(
        one.horizontalHeaderFormat(),
        QCalendarWidget.HorizontalHeaderFormat.ShortDayNames)
    self.assertAnswer(
        other.horizontalHeaderFormat(),
        QCalendarWidget.HorizontalHeaderFormat.ShortDayNames)

  def test_vertical_header_format(self) -> None:
    """What 'verticalHeaderFormat' answers."""
    one, other = self.one, self.other
    #  VerticalHeaderFormat QCalendarWidget::verticalHeaderFormat() const
    self.assertAnswer(
        one.verticalHeaderFormat(),
        QCalendarWidget.VerticalHeaderFormat.ISOWeekNumbers)
    self.assertAnswer(
        other.verticalHeaderFormat(),
        QCalendarWidget.VerticalHeaderFormat.ISOWeekNumbers)

  def test_header_text_format(self) -> None:
    """What 'headerTextFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QCalendarWidget::headerTextFormat() const
    given = one.headerTextFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.headerTextFormat()
    self.assertIs(type(given), QTextCharFormat)

  def test_weekday_text_format(self) -> None:
    """What 'weekdayTextFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QCalendarWidget::weekdayTextFormat(Qt::DayOfWeek
    #      dayOfWeek) const
    given = one.weekdayTextFormat(Qt.DayOfWeek.Monday)
    self.assertIs(type(given), QTextCharFormat)
    given = other.weekdayTextFormat(Qt.DayOfWeek.Sunday)
    self.assertIs(type(given), QTextCharFormat)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.propertyCount(), 1)
    self.assertAnswer(
        given.foreground(), QBrush(QColor(255, 0, 0, 255), Qt.BrushStyle(1)))

  def test_date_text_format(self) -> None:
    """What 'dateTextFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QCalendarWidget::dateTextFormat(QDate date) const
    given = one.dateTextFormat(QDate(2024, 2, 29))
    self.assertIs(type(given), QTextCharFormat)
    given = other.dateTextFormat(QDate(1999, 12, 31))
    self.assertIs(type(given), QTextCharFormat)

  def test_is_date_edit_enabled(self) -> None:
    """What 'isDateEditEnabled' answers."""
    one, other = self.one, self.other
    #  bool QCalendarWidget::isDateEditEnabled() const
    self.assertAnswer(one.isDateEditEnabled(), True)
    self.assertAnswer(other.isDateEditEnabled(), True)

  def test_date_edit_accept_delay(self) -> None:
    """What 'dateEditAcceptDelay' answers."""
    one, other = self.one, self.other
    #  int QCalendarWidget::dateEditAcceptDelay() const
    self.assertAnswer(one.dateEditAcceptDelay(), 1500)
    self.assertAnswer(other.dateEditAcceptDelay(), 1500)

  def test_set_minimum_date(self) -> None:
    """What 'setMinimumDate' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setMinimumDate(QDate date)
    one.setMinimumDate(QDate(2024, 2, 29))
    self.assertAnswer(one.minimumDate(), QDate(2024, 2, 29))
    other.setMinimumDate(QDate(1999, 12, 31))
    self.assertAnswer(other.minimumDate(), QDate(1999, 12, 31))

  def test_set_maximum_date(self) -> None:
    """What 'setMaximumDate' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setMaximumDate(QDate date)
    one.setMaximumDate(QDate(2024, 2, 29))
    self.assertAnswer(one.selectedDate(), QDate(2024, 2, 29))
    self.assertAnswer(one.yearShown(), 2024)
    self.assertAnswer(one.monthShown(), 2)
    self.assertAnswer(one.maximumDate(), QDate(2024, 2, 29))
    other.setMaximumDate(QDate(1999, 12, 31))
    self.assertAnswer(other.selectedDate(), QDate(1999, 12, 31))
    self.assertAnswer(other.yearShown(), 1999)
    self.assertAnswer(other.maximumDate(), QDate(1999, 12, 31))

  def test_set_first_day_of_week(self) -> None:
    """What 'setFirstDayOfWeek' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setFirstDayOfWeek(Qt::DayOfWeek dayOfWeek)
    one.setFirstDayOfWeek(Qt.DayOfWeek.Monday)
    other.setFirstDayOfWeek(Qt.DayOfWeek.Sunday)
    self.assertAnswer(other.firstDayOfWeek(), Qt.DayOfWeek.Sunday)

  def test_set_calendar(self) -> None:
    """What 'setCalendar' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setCalendar(QCalendar calendar)
    one.setCalendar(QCalendar(QCalendar.System.Gregorian))
    other.setCalendar(QCalendar(QCalendar.System.Julian))

  def test_set_selection_mode(self) -> None:
    """What 'setSelectionMode' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setSelectionMode(SelectionMode mode)
    one.setSelectionMode(QCalendarWidget.SelectionMode.SingleSelection)
    other.setSelectionMode(QCalendarWidget.SelectionMode.SingleSelection)

  def test_set_horizontal_header_format(self) -> None:
    """What 'setHorizontalHeaderFormat' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setHorizontalHeaderFormat(HorizontalHeaderFormat
    #      format)
    one.setHorizontalHeaderFormat(
        QCalendarWidget.HorizontalHeaderFormat.SingleLetterDayNames)
    self.assertAnswer(
        one.horizontalHeaderFormat(),
        QCalendarWidget.HorizontalHeaderFormat.SingleLetterDayNames)
    other.setHorizontalHeaderFormat(
        QCalendarWidget.HorizontalHeaderFormat.LongDayNames)
    self.assertAnswer(
        other.horizontalHeaderFormat(),
        QCalendarWidget.HorizontalHeaderFormat.LongDayNames)

  def test_set_vertical_header_format(self) -> None:
    """What 'setVerticalHeaderFormat' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setVerticalHeaderFormat(VerticalHeaderFormat
    #      format)
    one.setVerticalHeaderFormat(
        QCalendarWidget.VerticalHeaderFormat.ISOWeekNumbers)
    other.setVerticalHeaderFormat(
        QCalendarWidget.VerticalHeaderFormat.ISOWeekNumbers)

  def test_set_header_text_format(self) -> None:
    """What 'setHeaderTextFormat' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setHeaderTextFormat(const QTextCharFormat
    #      &format)
    one.setHeaderTextFormat(QTextCharFormat(QTextFormat(2)))
    other.setHeaderTextFormat(QTextCharFormat())

  def test_set_weekday_text_format(self) -> None:
    """What 'setWeekdayTextFormat' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setWeekdayTextFormat(Qt::DayOfWeek dayOfWeek,
    #      const QTextCharFormat &format)
    one.setWeekdayTextFormat(
        Qt.DayOfWeek.Monday, QTextCharFormat(QTextFormat(2)))
    other.setWeekdayTextFormat(Qt.DayOfWeek.Sunday, QTextCharFormat())

  def test_set_date_text_format(self) -> None:
    """What 'setDateTextFormat' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setDateTextFormat(QDate date, const
    #      QTextCharFormat &format)
    one.setDateTextFormat(
        QDate(2024, 2, 29), QTextCharFormat(QTextFormat(2)))
    other.setDateTextFormat(QDate(1999, 12, 31), QTextCharFormat())

  def test_set_date_edit_enabled(self) -> None:
    """What 'setDateEditEnabled' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setDateEditEnabled(bool enable)
    one.setDateEditEnabled(True)
    other.setDateEditEnabled(False)
    self.assertAnswer(other.isDateEditEnabled(), False)

  def test_set_date_edit_accept_delay(self) -> None:
    """What 'setDateEditAcceptDelay' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setDateEditAcceptDelay(int delay)
    one.setDateEditAcceptDelay(2)
    self.assertAnswer(one.dateEditAcceptDelay(), 2)
    other.setDateEditAcceptDelay(3)
    self.assertAnswer(other.dateEditAcceptDelay(), 3)

  def test_set_selected_date(self) -> None:
    """What 'setSelectedDate' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setSelectedDate(QDate date)
    one.setSelectedDate(QDate(2024, 2, 29))
    self.assertAnswer(one.selectedDate(), QDate(2024, 2, 29))
    self.assertAnswer(one.yearShown(), 2024)
    self.assertAnswer(one.monthShown(), 2)
    other.setSelectedDate(QDate(1999, 12, 31))
    self.assertAnswer(other.selectedDate(), QDate(1999, 12, 31))
    self.assertAnswer(other.yearShown(), 1999)

  def test_set_date_range(self) -> None:
    """What 'setDateRange' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setDateRange(QDate min, QDate max)
    one.setDateRange(QDate(2024, 2, 29), QDate(1999, 12, 31))
    self.assertAnswer(one.selectedDate(), QDate(2024, 2, 29))
    self.assertAnswer(one.yearShown(), 2024)
    self.assertAnswer(one.monthShown(), 2)
    self.assertAnswer(one.minimumDate(), QDate(1999, 12, 31))
    self.assertAnswer(one.maximumDate(), QDate(2024, 2, 29))
    other.setDateRange(QDate(1999, 12, 31), QDate(2026, 7, 4))
    self.assertAnswer(other.selectedDate(), QDate(2026, 7, 4))
    self.assertAnswer(other.monthShown(), 7)
    self.assertAnswer(other.minimumDate(), QDate(1999, 12, 31))
    self.assertAnswer(other.maximumDate(), QDate(2026, 7, 4))

  def test_set_current_page(self) -> None:
    """What 'setCurrentPage' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setCurrentPage(int year, int month)
    one.setCurrentPage(2, 3)
    self.assertAnswer(one.yearShown(), 2)
    self.assertAnswer(one.monthShown(), 3)
    other.setCurrentPage(3, 5)
    self.assertAnswer(other.yearShown(), 3)
    self.assertAnswer(other.monthShown(), 5)

  def test_set_grid_visible(self) -> None:
    """What 'setGridVisible' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setGridVisible(bool show)
    one.setGridVisible(True)
    self.assertAnswer(one.isGridVisible(), True)
    other.setGridVisible(False)

  def test_set_navigation_bar_visible(self) -> None:
    """What 'setNavigationBarVisible' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::setNavigationBarVisible(bool visible)
    one.setNavigationBarVisible(True)
    other.setNavigationBarVisible(False)
    self.assertAnswer(other.isNavigationBarVisible(), False)

  def test_made(self) -> None:
    """What a new QCalendarWidget answers."""
    #  QCalendarWidget::QCalendarWidget(QWidget *parent)
    parent = QWidget()
    made = QCalendarWidget(parent)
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
    made = QCalendarWidget(parent2)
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
    made = QCalendarWidget()

  def test_clear_minimum_date(self) -> None:
    """What 'clearMinimumDate' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::clearMinimumDate()
    one.clearMinimumDate()
    other.clearMinimumDate()

  def test_clear_maximum_date(self) -> None:
    """What 'clearMaximumDate' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::clearMaximumDate()
    one.clearMaximumDate()
    other.clearMaximumDate()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QCalendarWidget::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QCalendarWidget::eventFilter(QObject *watched, QEvent *event)
    watched = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched, event), False)
    watched2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched2, event), False)
    watched3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched3, event), False)
    watched4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched4, event), False)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::mousePressEvent(QMouseEvent *event)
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

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_paint_cell(self) -> None:
    """What 'paintCell' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::paintCell(QPainter *painter, const QRect &rect,
    #      QDate date) const
    painter = QPainter(QPixmap(40, 30))
    one.paintCell(painter, QRect(2, 3, 40, 30), QDate(2024, 2, 29))
    painter2 = QPainter(QPixmap(40, 30))
    other.paintCell(painter2, QRect(-5, 10, 25, 15), QDate(1999, 12, 31))

  def test_update_cell(self) -> None:
    """What 'updateCell' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::updateCell(QDate date)
    one.updateCell(QDate(2024, 2, 29))
    other.updateCell(QDate(1999, 12, 31))

  def test_update_cells(self) -> None:
    """What 'updateCells' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::updateCells()
    one.updateCells()
    other.updateCells()

  def test_show_next_month(self) -> None:
    """What 'showNextMonth' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::showNextMonth()
    one.showNextMonth()
    other.showNextMonth()

  def test_show_previous_month(self) -> None:
    """What 'showPreviousMonth' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::showPreviousMonth()
    one.showPreviousMonth()
    other.showPreviousMonth()

  def test_show_next_year(self) -> None:
    """What 'showNextYear' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::showNextYear()
    one.showNextYear()
    other.showNextYear()

  def test_show_previous_year(self) -> None:
    """What 'showPreviousYear' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::showPreviousYear()
    one.showPreviousYear()
    other.showPreviousYear()

  def test_show_selected_date(self) -> None:
    """What 'showSelectedDate' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::showSelectedDate()
    one.showSelectedDate()
    other.showSelectedDate()

  def test_show_today(self) -> None:
    """What 'showToday' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::showToday()
    one.showToday()
    other.showToday()

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::clicked(QDate date)
    self.assertEmits(
        one.clicked, (QDate(2024, 2, 29),), (QDate(2024, 2, 29),))
    self.assertEmits(
        other.clicked, (QDate(1999, 12, 31),), (QDate(1999, 12, 31),))

  def test_activated(self) -> None:
    """What 'activated' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::activated(QDate date)
    self.assertEmits(
        one.activated, (QDate(2024, 2, 29),), (QDate(2024, 2, 29),))
    self.assertEmits(
        other.activated, (QDate(1999, 12, 31),), (QDate(1999, 12, 31),))

  def test_current_page_changed(self) -> None:
    """What 'currentPageChanged' answers."""
    one, other = self.one, self.other
    #  void QCalendarWidget::currentPageChanged(int year, int month)
    self.assertEmits(one.currentPageChanged, (2, 3), (2, 3))
    self.assertEmits(other.currentPageChanged, (3, 5), (3, 5))

class TestQCalendarWidgetOfQt(TestQCalendarWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
