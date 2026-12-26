"""
TestQGeoPositionInfo asks each function of QGeoPositionInfo what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QDate, QDateTime, QTime, QTimeZone
from cutienator.QtPositioning import QGeoCoordinate, QGeoPositionInfo

from tests.charon_test import CharonTest


class TestQGeoPositionInfo(CharonTest):
  """The functions of QGeoPositionInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoPositionInfo()
    self.other = QGeoPositionInfo()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoPositionInfo::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  QDateTime QGeoPositionInfo::timestamp() const
    self.assertAnswer(one.timestamp(), QDateTime())
    self.assertAnswer(other.timestamp(), QDateTime())

  def test_coordinate(self) -> None:
    """What 'coordinate' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoPositionInfo::coordinate() const
    self.assertAnswer(one.coordinate(), QGeoCoordinate())
    self.assertAnswer(other.coordinate(), QGeoCoordinate())

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  qreal QGeoPositionInfo::attribute(Attribute attribute) const
    self.assertAnswer(
        one.attribute(QGeoPositionInfo.Attribute.GroundSpeed), float('nan'))
    self.assertAnswer(
        other.attribute(QGeoPositionInfo.Attribute.DirectionAccuracy),
        float('nan'))

  def test_has_attribute(self) -> None:
    """What 'hasAttribute' answers."""
    one, other = self.one, self.other
    #  bool QGeoPositionInfo::hasAttribute(Attribute attribute) const
    self.assertAnswer(
        one.hasAttribute(QGeoPositionInfo.Attribute.GroundSpeed), False)
    self.assertAnswer(
        other.hasAttribute(QGeoPositionInfo.Attribute.DirectionAccuracy),
        False)
    self.assertAnswer(
        one.hasAttribute(QGeoPositionInfo.Attribute.HorizontalAccuracy),
        False)
    self.assertAnswer(
        other.hasAttribute(QGeoPositionInfo.Attribute.MagneticVariation),
        False)

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QGeoPositionInfo::setTimestamp(const QDateTime &timestamp)
    one.setTimestamp(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.timestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setTimestamp(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.timestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_coordinate(self) -> None:
    """What 'setCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoPositionInfo::setCoordinate(const QGeoCoordinate &coordinate)
    one.setCoordinate(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.coordinate(), QGeoCoordinate(1.5, 0.25, 3.0))
    other.setCoordinate(QGeoCoordinate())

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QGeoPositionInfo::setAttribute(Attribute attribute, qreal value)
    one.setAttribute(QGeoPositionInfo.Attribute.GroundSpeed, 1.5)
    other.setAttribute(QGeoPositionInfo.Attribute.DirectionAccuracy, 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoPositionInfo &lhs, const QGeoPositionInfo
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoPositionInfo(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoPositionInfo &lhs, const QGeoPositionInfo
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoPositionInfo(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QGeoPositionInfo &info)
    self.assertAnswer(
        self.debugged(one),
        'QGeoPositionInfo(QDateTime(Invalid), QGeoCoordinate(?, ?)) ')
    self.assertAnswer(
        self.debugged(other),
        'QGeoPositionInfo(QDateTime(Invalid), QGeoCoordinate(?, ?)) ')
    #  QDataStream &operator<<(QDataStream &stream, const QGeoPositionInfo
    #      &info)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x80\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\xff\x00\x7f\xf8'
            b'\x00\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f'
            b'\xf8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x80\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\xff\x00\x7f\xf8'
            b'\x00\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f'
            b'\xf8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QGeoPositionInfo answers."""
    one, other = self.one, self.other
    #  QGeoPositionInfo::QGeoPositionInfo()
    made = QGeoPositionInfo()
    #  QGeoPositionInfo::QGeoPositionInfo(const QGeoCoordinate &coordinate,
    #      const QDateTime &updateTime)
    made = QGeoPositionInfo(
        QGeoCoordinate(1.5, 0.25, 3.0),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.timestamp(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.coordinate(), QGeoCoordinate(1.5, 0.25, 3.0))
    made = QGeoPositionInfo(
        QGeoCoordinate(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        made.timestamp(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    #  QGeoPositionInfo::QGeoPositionInfo(const QGeoPositionInfo &other)
    made = QGeoPositionInfo(other)
    made = QGeoPositionInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoPositionInfo::swap(QGeoPositionInfo &other)
    one.swap(other)
    other.swap(one)

  def test_remove_attribute(self) -> None:
    """What 'removeAttribute' answers."""
    one, other = self.one, self.other
    #  void QGeoPositionInfo::removeAttribute(Attribute attribute)
    one.removeAttribute(QGeoPositionInfo.Attribute.GroundSpeed)
    other.removeAttribute(QGeoPositionInfo.Attribute.DirectionAccuracy)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QGeoPositionInfo::detach()
    one.detach()
    other.detach()
