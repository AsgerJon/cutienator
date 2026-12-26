"""
TestQGeoCoordinate asks each function of QGeoCoordinate what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtPositioning import QGeoCoordinate

from tests.charon_test import CharonTest


class TestQGeoCoordinate(CharonTest):
  """The functions of QGeoCoordinate."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoCoordinate(1.5, 0.25, 3.0)
    self.other = QGeoCoordinate()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoCoordinate::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  CoordinateType QGeoCoordinate::type() const
    self.assertAnswer(one.type(), QGeoCoordinate.CoordinateType.Coordinate3D)
    self.assertAnswer(
        other.type(), QGeoCoordinate.CoordinateType.InvalidCoordinate)

  def test_latitude(self) -> None:
    """What 'latitude' answers."""
    one, other = self.one, self.other
    #  double QGeoCoordinate::latitude() const
    self.assertAnswer(one.latitude(), 1.5)
    self.assertAnswer(other.latitude(), float('nan'))

  def test_longitude(self) -> None:
    """What 'longitude' answers."""
    one, other = self.one, self.other
    #  double QGeoCoordinate::longitude() const
    self.assertAnswer(one.longitude(), 0.25)
    self.assertAnswer(other.longitude(), float('nan'))

  def test_altitude(self) -> None:
    """What 'altitude' answers."""
    one, other = self.one, self.other
    #  double QGeoCoordinate::altitude() const
    self.assertAnswer(one.altitude(), 3.0)
    self.assertAnswer(other.altitude(), float('nan'))

  def test_distance_to(self) -> None:
    """What 'distanceTo' answers."""
    one, other = self.one, self.other
    #  qreal QGeoCoordinate::distanceTo(const QGeoCoordinate &other) const
    self.assertAnswer(one.distanceTo(other), 0.0)
    self.assertAnswer(other.distanceTo(one), 0.0)

  def test_azimuth_to(self) -> None:
    """What 'azimuthTo' answers."""
    one, other = self.one, self.other
    #  qreal QGeoCoordinate::azimuthTo(const QGeoCoordinate &other) const
    self.assertAnswer(one.azimuthTo(other), 0.0)
    self.assertAnswer(other.azimuthTo(one), 0.0)

  def test_at_distance_and_azimuth(self) -> None:
    """What 'atDistanceAndAzimuth' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoCoordinate::atDistanceAndAzimuth(qreal distance,
    #      qreal azimuth, qreal distanceUp) const
    self.assertAnswer(
        one.atDistanceAndAzimuth(1.5, 0.25, 3.0),
        QGeoCoordinate(1.5000134896804305, 0.2500000588803854, 6.0))
    self.assertAnswer(
        other.atDistanceAndAzimuth(0.25, 3.0, -2.5), QGeoCoordinate())
    self.assertAnswer(
        one.atDistanceAndAzimuth(1.5, 0.25),
        QGeoCoordinate(1.5000134896804305, 0.2500000588803854, 3.0))

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoCoordinate::toString(CoordinateFormat format) const
    self.assertAnswer(
        one.toString(QGeoCoordinate.CoordinateFormat.DegreesWithHemisphere),
        '1.50000° N, 0.25000° E, 3m')
    self.assertAnswer(
        other.toString(
            QGeoCoordinate.CoordinateFormat
            .DegreesMinutesSecondsWithHemisphere),
        '')
    self.assertAnswer(one.toString(), '1° 30\' 0.0" N, 0° 15\' 0.0" E, 3m')

  def test_set_latitude(self) -> None:
    """What 'setLatitude' answers."""
    one, other = self.one, self.other
    #  void QGeoCoordinate::setLatitude(double latitude)
    one.setLatitude(1.5)
    other.setLatitude(0.25)
    self.assertAnswer(other.latitude(), 0.25)

  def test_set_longitude(self) -> None:
    """What 'setLongitude' answers."""
    one, other = self.one, self.other
    #  void QGeoCoordinate::setLongitude(double longitude)
    one.setLongitude(1.5)
    self.assertAnswer(one.longitude(), 1.5)
    other.setLongitude(0.25)
    self.assertAnswer(other.longitude(), 0.25)

  def test_set_altitude(self) -> None:
    """What 'setAltitude' answers."""
    one, other = self.one, self.other
    #  void QGeoCoordinate::setAltitude(double altitude)
    one.setAltitude(1.5)
    self.assertAnswer(one.altitude(), 1.5)
    other.setAltitude(0.25)
    self.assertAnswer(other.altitude(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoCoordinate &lhs, const QGeoCoordinate &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoCoordinate(1.5, 0.25, 3.0), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoCoordinate &lhs, const QGeoCoordinate &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoCoordinate(1.5, 0.25, 3.0), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QGeoCoordinate &coord)
    self.assertAnswer(self.debugged(one), 'QGeoCoordinate(1.5, 0.25, 3) ')
    self.assertAnswer(self.debugged(other), 'QGeoCoordinate(?, ?) ')
    #  QDataStream &operator<<(QDataStream &stream, const QGeoCoordinate
    #      &coordinate)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'?\xf8\x00\x00\x00\x00\x00\x00?\xd0\x00\x00\x00\x00\x00\x00@'
            b'\x08\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00'
            b'\x00\x7f\xf8\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QGeoCoordinate answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate::QGeoCoordinate()
    made = QGeoCoordinate()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.InvalidCoordinate)
    self.assertAnswer(made.latitude(), float('nan'))
    self.assertAnswer(made.longitude(), float('nan'))
    self.assertAnswer(made.altitude(), float('nan'))
    #  QGeoCoordinate::QGeoCoordinate(double latitude, double longitude)
    made = QGeoCoordinate(1.5, 0.25)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.Coordinate2D)
    self.assertAnswer(made.altitude(), float('nan'))
    made = QGeoCoordinate(0.25, 3.0)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.Coordinate2D)
    self.assertAnswer(made.latitude(), 0.25)
    self.assertAnswer(made.longitude(), 3.0)
    self.assertAnswer(made.altitude(), float('nan'))
    #  QGeoCoordinate::QGeoCoordinate(double latitude, double longitude,
    #      double altitude)
    made = QGeoCoordinate(1.5, 0.25, 3.0)
    made = QGeoCoordinate(0.25, 3.0, -2.5)
    self.assertAnswer(made.latitude(), 0.25)
    self.assertAnswer(made.longitude(), 3.0)
    self.assertAnswer(made.altitude(), -2.5)
    #  QGeoCoordinate::QGeoCoordinate(const QGeoCoordinate &other)
    made = QGeoCoordinate(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.InvalidCoordinate)
    self.assertAnswer(made.latitude(), float('nan'))
    self.assertAnswer(made.longitude(), float('nan'))
    self.assertAnswer(made.altitude(), float('nan'))
    made = QGeoCoordinate(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoCoordinate::swap(QGeoCoordinate &other)
    one.swap(other)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(
        one.type(), QGeoCoordinate.CoordinateType.InvalidCoordinate)
    self.assertAnswer(one.latitude(), float('nan'))
    self.assertAnswer(one.longitude(), float('nan'))
    self.assertAnswer(one.altitude(), float('nan'))
    other.swap(one)
