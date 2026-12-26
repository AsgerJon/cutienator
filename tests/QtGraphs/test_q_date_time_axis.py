"""
TestQDateTimeAxis asks each function of QDateTimeAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QObject, QTime, QTimeZone
from cutienator.QtGraphs import QAbstractAxis, QDateTimeAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQDateTimeAxis(CharonTest):
  """The functions of QDateTimeAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDateTimeAxis()
    self.other = QDateTimeAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDateTimeAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDateTimeAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDateTimeAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDateTimeAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDateTimeAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDateTimeAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QDateTimeAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.DateTime)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.DateTime)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTimeAxis::min() const
    self.assertAnswer(
        one.min(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.min(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  QDateTime QDateTimeAxis::max() const
    self.assertAnswer(
        one.max(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.max(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_label_format(self) -> None:
    """What 'labelFormat' answers."""
    one, other = self.one, self.other
    #  QString QDateTimeAxis::labelFormat() const
    self.assertAnswer(one.labelFormat(), 'dd-MMMM-yy')
    self.assertAnswer(other.labelFormat(), 'dd-MMMM-yy')

  def test_tick_interval(self) -> None:
    """What 'tickInterval' answers."""
    one, other = self.one, self.other
    #  qreal QDateTimeAxis::tickInterval() const
    self.assertAnswer(one.tickInterval(), 0.0)
    self.assertAnswer(other.tickInterval(), 0.0)

  def test_sub_tick_count(self) -> None:
    """What 'subTickCount' answers."""
    one, other = self.one, self.other
    #  int QDateTimeAxis::subTickCount() const
    self.assertAnswer(one.subTickCount(), 0)
    self.assertAnswer(other.subTickCount(), 0)

  def test_time_zone(self) -> None:
    """What 'timeZone' answers."""
    one, other = self.one, self.other
    #  QTimeZone QDateTimeAxis::timeZone() const
    self.assertAnswer(
        one.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))
    self.assertAnswer(
        other.timeZone(), QTimeZone(QTimeZone.Initialization.UTC))

  def test_zoom(self) -> None:
    """What 'zoom' answers."""
    one, other = self.one, self.other
    #  qreal QDateTimeAxis::zoom() const
    self.assertAnswer(one.zoom(), 1.0)
    self.assertAnswer(other.zoom(), 1.0)

  def test_pan(self) -> None:
    """What 'pan' answers."""
    one, other = self.one, self.other
    #  qreal QDateTimeAxis::pan() const
    self.assertAnswer(one.pan(), 0.0)
    self.assertAnswer(other.pan(), 0.0)

  def test_time_zone_as_string(self) -> None:
    """What 'timeZoneAsString' answers."""
    one, other = self.one, self.other
    #  QString QDateTimeAxis::timeZoneAsString() const
    self.assertAnswer(one.timeZoneAsString(), 'UTC')
    self.assertAnswer(other.timeZoneAsString(), 'UTC')

  def test_tick_count(self) -> None:
    """What 'tickCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QDateTimeAxis::tickCount() const
    self.assertAnswer(one.tickCount(), 0)
    self.assertAnswer(other.tickCount(), 0)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setMin(const QDateTime &min)
    one.setMin(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.min(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.visualMin(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.visualMax(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setMin(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.min(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(5, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.visualMin(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(5, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.visualMax(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setMax(const QDateTime &max)
    one.setMax(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.max(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.visualMin(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.visualMax(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setMax(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.max(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(5, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.visualMin(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.visualMax(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(5, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_label_format(self) -> None:
    """What 'setLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setLabelFormat(const QString &format)
    one.setLabelFormat('Hello World')
    self.assertAnswer(one.labelFormat(), 'Hello World')
    other.setLabelFormat('abcdefgh')
    self.assertAnswer(other.labelFormat(), 'abcdefgh')

  def test_set_tick_interval(self) -> None:
    """What 'setTickInterval' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setTickInterval(qreal newTickInterval)
    one.setTickInterval(1.5)
    self.assertAnswer(one.tickInterval(), 1.0)
    self.assertAnswer(one.tickCount(), 1)
    other.setTickInterval(0.25)

  def test_set_sub_tick_count(self) -> None:
    """What 'setSubTickCount' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setSubTickCount(int newSubTickCount)
    one.setSubTickCount(2)
    self.assertAnswer(one.subTickCount(), 2)
    other.setSubTickCount(3)
    self.assertAnswer(other.subTickCount(), 3)

  def test_set_time_zone(self) -> None:
    """What 'setTimeZone' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setTimeZone(const QTimeZone &zoneId)
    one.setTimeZone(QTimeZone(QTimeZone.Initialization.UTC))
    other.setTimeZone(QTimeZone.fromSecondsAheadOfUtc(3600))
    self.assertAnswer(
        other.min(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(1, 0, 0, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.max(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(1, 0, 0, 0),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.timeZone(), QTimeZone.fromSecondsAheadOfUtc(3600))
    self.assertAnswer(other.timeZoneAsString(), 'UTC+01:00')

  def test_set_zoom(self) -> None:
    """What 'setZoom' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setZoom(qreal zoom)
    one.setZoom(1.5)
    self.assertAnswer(one.zoom(), 1.5)
    self.assertAnswer(
        one.visualMin(),
        QDateTime(
            QDate(1971, 9, 1),
            QTime(16, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.visualMax(),
        QDateTime(
            QDate(1978, 5, 2),
            QTime(8, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setZoom(0.25)
    self.assertAnswer(other.zoom(), 0.25)
    self.assertAnswer(
        other.visualMin(),
        QDateTime(
            QDate(1955, 1, 2),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.visualMax(),
        QDateTime(
            QDate(1994, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_pan(self) -> None:
    """What 'setPan' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setPan(qreal pan)
    one.setPan(1.5)
    self.assertAnswer(one.pan(), 1.5)
    self.assertAnswer(
        one.visualMin(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 1),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.visualMax(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(0, 0, 0, 1),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setPan(0.25)
    self.assertAnswer(other.pan(), 0.25)
    self.assertAnswer(
        other.visualMin(),
        QDateTime(
            QDate(1970, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        other.visualMax(),
        QDateTime(
            QDate(1980, 1, 1),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_tick_count(self) -> None:
    """What 'setTickCount' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setTickCount(qsizetype count)
    one.setTickCount(2)
    self.assertAnswer(one.tickInterval(), 2.0)
    self.assertAnswer(one.tickCount(), 2)
    other.setTickCount(3)
    self.assertAnswer(other.tickInterval(), 3.0)
    self.assertAnswer(other.tickCount(), 3)

  def test_made(self) -> None:
    """What a new QDateTimeAxis answers."""
    #  QDateTimeAxis::QDateTimeAxis(QObject *parent)
    parent = QObject()
    made = QDateTimeAxis(parent)
    parent2 = QObject()
    made = QDateTimeAxis(parent2)
    made = QDateTimeAxis()

  def test_min_changed(self) -> None:
    """What 'minChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::minChanged(const QDateTime &min)
    self.assertEmits(
        one.minChanged,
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
        other.minChanged,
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

  def test_max_changed(self) -> None:
    """What 'maxChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::maxChanged(const QDateTime &max)
    self.assertEmits(
        one.maxChanged,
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
        other.maxChanged,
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

  def test_label_format_changed(self) -> None:
    """What 'labelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::labelFormatChanged(const QString &format)
    self.assertEmits(
        one.labelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_tick_interval_changed(self) -> None:
    """What 'tickIntervalChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::tickIntervalChanged()
    self.assertEmits(one.tickIntervalChanged, (), ())
    self.assertEmits(other.tickIntervalChanged, (), ())

  def test_sub_tick_count_changed(self) -> None:
    """What 'subTickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::subTickCountChanged()
    self.assertEmits(one.subTickCountChanged, (), ())
    self.assertEmits(other.subTickCountChanged, (), ())

  def test_time_zone_changed(self) -> None:
    """What 'timeZoneChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::timeZoneChanged(const QTimeZone &newTimeZone)
    self.assertEmits(
        one.timeZoneChanged,
        (QTimeZone(QTimeZone.Initialization.UTC),),
        (QTimeZone(QTimeZone.Initialization.UTC),))
    self.assertEmits(
        other.timeZoneChanged,
        (QTimeZone.fromSecondsAheadOfUtc(3600),),
        (QTimeZone.fromSecondsAheadOfUtc(3600),))

  def test_zoom_changed(self) -> None:
    """What 'zoomChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::zoomChanged(qreal newZoom)
    self.assertEmits(one.zoomChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomChanged, (0.25,), (0.25,))

  def test_pan_changed(self) -> None:
    """What 'panChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::panChanged(qreal newPan)
    self.assertEmits(one.panChanged, (1.5,), (1.5,))
    self.assertEmits(other.panChanged, (0.25,), (0.25,))

  def test_visual_min_changed(self) -> None:
    """What 'visualMinChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::visualMinChanged(const QDateTime &newMin)
    self.assertEmits(
        one.visualMinChanged,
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
        other.visualMinChanged,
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

  def test_visual_max_changed(self) -> None:
    """What 'visualMaxChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::visualMaxChanged(const QDateTime &newMax)
    self.assertEmits(
        one.visualMaxChanged,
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
        other.visualMaxChanged,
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

  def test_tick_count_changed(self) -> None:
    """What 'tickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::tickCountChanged(qsizetype count)
    self.assertEmits(one.tickCountChanged, (2,), (2,))
    self.assertEmits(other.tickCountChanged, (3,), (3,))

class TestQDateTimeAxisOfQt(TestQDateTimeAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
