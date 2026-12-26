"""
TestQDateTimeAxis asks each function of QDateTimeAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractAxis, QDateTimeAxis
from cutienator.QtCore import QDate, QDateTime, QObject, QTime, QTimeZone
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQDateTimeAxis(CharonTest):
  """The functions of QDateTimeAxis."""

  __needed_application__ = QApplication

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
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.AxisTypeDateTime)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.AxisTypeDateTime)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QString QDateTimeAxis::format() const
    self.assertAnswer(one.format(), 'dd-MM-yyyy\nh:mm')
    self.assertAnswer(other.format(), 'dd-MM-yyyy\nh:mm')

  def test_tick_count(self) -> None:
    """What 'tickCount' answers."""
    one, other = self.one, self.other
    #  int QDateTimeAxis::tickCount() const
    self.assertAnswer(one.tickCount(), 5)
    self.assertAnswer(other.tickCount(), 5)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setMin(QDateTime min)
    one.setMin(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setMin(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setMax(QDateTime max)
    one.setMax(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setMax(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setRange(QDateTime min, QDateTime max)
    one.setRange(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    other.setRange(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        QDateTime(
            QDate(2026, 7, 4),
            QTime(23, 59, 58, 7),
            QTimeZone(QTimeZone.Initialization.UTC)))

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setFormat(QString format)
    one.setFormat('Hello World')
    self.assertAnswer(one.format(), 'Hello World')
    other.setFormat('abcdefgh')
    self.assertAnswer(other.format(), 'abcdefgh')

  def test_set_tick_count(self) -> None:
    """What 'setTickCount' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::setTickCount(int count)
    one.setTickCount(2)
    self.assertAnswer(one.tickCount(), 2)
    other.setTickCount(3)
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
    #  void QDateTimeAxis::minChanged(QDateTime min)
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
    #  void QDateTimeAxis::maxChanged(QDateTime max)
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

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::rangeChanged(QDateTime min, QDateTime max)
    self.assertEmits(
        one.rangeChanged,
        (
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        (
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))))
    self.assertEmits(
        other.rangeChanged,
        (
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            QDateTime(
                QDate(2026, 7, 4),
                QTime(23, 59, 58, 7),
                QTimeZone(QTimeZone.Initialization.UTC))),
        (
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),
            QDateTime(
                QDate(2026, 7, 4),
                QTime(23, 59, 58, 7),
                QTimeZone(QTimeZone.Initialization.UTC))))

  def test_format_changed(self) -> None:
    """What 'formatChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::formatChanged(QString format)
    self.assertEmits(one.formatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.formatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_tick_count_changed(self) -> None:
    """What 'tickCountChanged' answers."""
    one, other = self.one, self.other
    #  void QDateTimeAxis::tickCountChanged(int tick)
    self.assertEmits(one.tickCountChanged, (2,), (2,))
    self.assertEmits(other.tickCountChanged, (3,), (3,))

class TestQDateTimeAxisOfQt(TestQDateTimeAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
