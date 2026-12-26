"""
TestQHttpHeaders asks each function of QHttpHeaders what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QByteArrayView, QDate, QDateTime
from cutienator.QtCore import QList, QTime, QTimeZone
from cutienator.QtNetwork import QHttpHeaderRangeSet, QHttpHeaders

from tests.charon_test import CharonTest


class TestQHttpHeaders(CharonTest):
  """The functions of QHttpHeaders."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpHeaders()
    self.other = QHttpHeaders()

  def test_well_known_header_name(self) -> None:
    """What 'wellKnownHeaderName' answers."""
    #  QByteArrayView QHttpHeaders::wellKnownHeaderName(WellKnownHeader name)
    self.assertAnswer(
        QHttpHeaders.wellKnownHeaderName(
            QHttpHeaders.WellKnownHeader.Accept),
        QByteArrayView(b'accept'))
    self.assertAnswer(
        QHttpHeaders.wellKnownHeaderName(
            QHttpHeaders.WellKnownHeader.ProtocolQuery),
        QByteArrayView(b'protocol-query'))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QHttpHeaders::contains(QAnyStringView name) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), False)
    #  bool QHttpHeaders::contains(WellKnownHeader name) const
    self.assertAnswer(
        one.contains(QHttpHeaders.WellKnownHeader.Accept), False)
    self.assertAnswer(
        other.contains(QHttpHeaders.WellKnownHeader.ProtocolQuery), False)
    self.assertAnswer(
        one.contains(QHttpHeaders.WellKnownHeader.KeepAlive), False)
    self.assertAnswer(
        other.contains(
            QHttpHeaders.WellKnownHeader.CrossOriginOpenerPolicyReportOnly),
        False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArrayView QHttpHeaders::value(QAnyStringView name, QByteArrayView
    #      defaultValue) const
    self.assertAnswer(
        one.value('Hello World', QByteArrayView(b'Hello World')),
        QByteArrayView(b'Hello World'))
    self.assertAnswer(
        other.value('abcdefgh', QByteArrayView(b'abcdefgh')),
        QByteArrayView(b'abcdefgh'))
    self.assertAnswer(one.value('Hello World'), QByteArrayView(b''))
    #  QByteArrayView QHttpHeaders::value(WellKnownHeader name,
    #      QByteArrayView defaultValue) const
    self.assertAnswer(
        one.value(
            QHttpHeaders.WellKnownHeader.Accept,
            QByteArrayView(b'Hello World')),
        QByteArrayView(b'Hello World'))
    self.assertAnswer(
        other.value(
            QHttpHeaders.WellKnownHeader.ProtocolQuery,
            QByteArrayView(b'abcdefgh')),
        QByteArrayView(b'abcdefgh'))
    self.assertAnswer(
        one.value(QHttpHeaders.WellKnownHeader.Accept), QByteArrayView(b''))

  def test_values(self) -> None:
    """What 'values' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QHttpHeaders::values(QAnyStringView name) const
    self.assertAnswer(one.values('Hello World'), QList[QByteArray]([]))
    self.assertAnswer(other.values('abcdefgh'), QList[QByteArray]([]))
    #  QList<QByteArray> QHttpHeaders::values(WellKnownHeader name) const
    self.assertAnswer(
        one.values(QHttpHeaders.WellKnownHeader.Accept),
        QList[QByteArray]([]))
    self.assertAnswer(
        other.values(QHttpHeaders.WellKnownHeader.ProtocolQuery),
        QList[QByteArray]([]))

  def test_combined_value(self) -> None:
    """What 'combinedValue' answers."""
    one, other = self.one, self.other
    #  QByteArray QHttpHeaders::combinedValue(QAnyStringView name) const
    self.assertAnswer(one.combinedValue('Hello World'), QByteArray(b''))
    self.assertAnswer(other.combinedValue('abcdefgh'), QByteArray(b''))
    #  QByteArray QHttpHeaders::combinedValue(WellKnownHeader name) const
    self.assertAnswer(
        one.combinedValue(QHttpHeaders.WellKnownHeader.Accept),
        QByteArray(b''))
    self.assertAnswer(
        other.combinedValue(QHttpHeaders.WellKnownHeader.ProtocolQuery),
        QByteArray(b''))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QHttpHeaders::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QHttpHeaders::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_date_time_value(self) -> None:
    """What 'setDateTimeValue' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaders::setDateTimeValue(QAnyStringView name, const
    #      QDateTime &dateTime)
    one.setDateTimeValue(
        'Hello World',
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setDateTimeValue(
        'abcdefgh',
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.size(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.toListOfPairs(),
        [
            (
                QByteArray(b'abcdefgh'),
                QByteArray(b'Fri, 31 Dec 1999 05:05:04 GMT'))])
    #  void QHttpHeaders::setDateTimeValue(WellKnownHeader name, const
    #      QDateTime &dateTime)
    one.setDateTimeValue(
        QHttpHeaders.WellKnownHeader.Accept,
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.toListOfPairs(),
        [
            (
                QByteArray(b'accept'),
                QByteArray(b'Thu, 29 Feb 2024 13:45:30 GMT'))])
    other.setDateTimeValue(
        QHttpHeaders.WellKnownHeader.ProtocolQuery,
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(
        other.toListOfPairs(),
        [
            (
                QByteArray(b'abcdefgh'),
                QByteArray(b'Fri, 31 Dec 1999 05:05:04 GMT')),
            (
                QByteArray(b'protocol-query'),
                QByteArray(b'Fri, 31 Dec 1999 05:05:04 GMT'))])

  def test_set_range_values(self) -> None:
    """What 'setRangeValues' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaders::setRangeValues(const QHttpHeaderRangeSet &ranges)
    one.setRangeValues(QHttpHeaderRangeSet())
    other.setRangeValues(QHttpHeaderRangeSet())

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QHttpHeaders &headers)
    self.assertAnswer(self.debugged(one), 'QHttpHeaders() ')
    self.assertAnswer(self.debugged(other), 'QHttpHeaders() ')
    #  QDataStream &operator<<(QDataStream &stream, const QHttpHeaders
    #      &headers)
    self.assertAnswer(self.written(one), QByteArray(b'\x00\x00\x00\x00'))
    self.assertAnswer(self.written(other), QByteArray(b'\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QHttpHeaders answers."""
    one, other = self.one, self.other
    #  QHttpHeaders::QHttpHeaders()
    made = QHttpHeaders()
    #  QHttpHeaders::QHttpHeaders(const QHttpHeaders &other)
    made = QHttpHeaders(other)
    made = QHttpHeaders(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaders::swap(QHttpHeaders &other)
    one.swap(other)
    other.swap(one)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QHttpHeaders::append(QAnyStringView name, QAnyStringView value)
    self.assertAnswer(one.append('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.append('abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(other.size(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.toListOfPairs(),
        [(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))])
    self.assertAnswer(one.append('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(other.append('Hello World', 'abcdefgh'), False)
    #  bool QHttpHeaders::append(WellKnownHeader name, QAnyStringView value)
    self.assertAnswer(
        one.append(QHttpHeaders.WellKnownHeader.Accept, 'Hello World'), True)
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.toListOfPairs(),
        [(QByteArray(b'accept'), QByteArray(b'Hello World'))])
    self.assertAnswer(
        other.append(QHttpHeaders.WellKnownHeader.ProtocolQuery, 'abcdefgh'),
        True)
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(
        other.toListOfPairs(),
        [
            (QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2')),
            (QByteArray(b'protocol-query'), QByteArray(b'abcdefgh'))])
    self.assertAnswer(
        one.append(QHttpHeaders.WellKnownHeader.KeepAlive, 'x=1; y=2'), True)
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(
        one.toListOfPairs(),
        [
            (QByteArray(b'accept'), QByteArray(b'Hello World')),
            (QByteArray(b'keep-alive'), QByteArray(b'x=1; y=2'))])
    self.assertAnswer(
        other.append(
            QHttpHeaders.WellKnownHeader.CrossOriginOpenerPolicyReportOnly,
            'Hello World'),
        True)
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(
        other.toListOfPairs(),
        [
            (QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2')),
            (QByteArray(b'protocol-query'), QByteArray(b'abcdefgh')),
            (
                QByteArray(b'cross-origin-opener-policy-report-only'),
                QByteArray(b'Hello World'))])

  def test_replace_or_append(self) -> None:
    """What 'replaceOrAppend' answers."""
    one, other = self.one, self.other
    #  bool QHttpHeaders::replaceOrAppend(QAnyStringView name, QAnyStringView
    #      newValue)
    self.assertAnswer(one.replaceOrAppend('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.replaceOrAppend('abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(other.size(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.toListOfPairs(),
        [(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))])
    self.assertAnswer(one.replaceOrAppend('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(
        other.replaceOrAppend('Hello World', 'abcdefgh'), False)
    #  bool QHttpHeaders::replaceOrAppend(WellKnownHeader name,
    #      QAnyStringView newValue)
    self.assertAnswer(
        one.replaceOrAppend(
            QHttpHeaders.WellKnownHeader.Accept, 'Hello World'),
        True)
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.toListOfPairs(),
        [(QByteArray(b'accept'), QByteArray(b'Hello World'))])
    self.assertAnswer(
        other.replaceOrAppend(
            QHttpHeaders.WellKnownHeader.ProtocolQuery, 'abcdefgh'),
        True)
    self.assertAnswer(other.size(), 2)
    self.assertAnswer(
        other.toListOfPairs(),
        [
            (QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2')),
            (QByteArray(b'protocol-query'), QByteArray(b'abcdefgh'))])
    self.assertAnswer(
        one.replaceOrAppend(
            QHttpHeaders.WellKnownHeader.KeepAlive, 'x=1; y=2'),
        True)
    self.assertAnswer(one.size(), 2)
    self.assertAnswer(
        one.toListOfPairs(),
        [
            (QByteArray(b'accept'), QByteArray(b'Hello World')),
            (QByteArray(b'keep-alive'), QByteArray(b'x=1; y=2'))])
    self.assertAnswer(
        other.replaceOrAppend(
            QHttpHeaders.WellKnownHeader.CrossOriginOpenerPolicyReportOnly,
            'Hello World'),
        True)
    self.assertAnswer(other.size(), 3)
    self.assertAnswer(
        other.toListOfPairs(),
        [
            (QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2')),
            (QByteArray(b'protocol-query'), QByteArray(b'abcdefgh')),
            (
                QByteArray(b'cross-origin-opener-policy-report-only'),
                QByteArray(b'Hello World'))])

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaders::clear()
    one.clear()
    other.clear()

  def test_remove_all(self) -> None:
    """What 'removeAll' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaders::removeAll(WellKnownHeader name)
    one.removeAll(QHttpHeaders.WellKnownHeader.Accept)
    other.removeAll(QHttpHeaders.WellKnownHeader.ProtocolQuery)

  def test_reserve(self) -> None:
    """What 'reserve' answers."""
    one, other = self.one, self.other
    #  void QHttpHeaders::reserve(qsizetype size)
    one.reserve(2)
    other.reserve(3)

  def test_to_list_of_pairs(self) -> None:
    """What 'toListOfPairs' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<QByteArray, QByteArray>> QHttpHeaders::toListOfPairs()
    #      const
    self.assertAnswer(one.toListOfPairs(), [])
    self.assertAnswer(other.toListOfPairs(), [])
