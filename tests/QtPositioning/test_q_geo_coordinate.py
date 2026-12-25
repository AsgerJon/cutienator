"""
TestQGeoCoordinate asks each function of QGeoCoordinate what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtPositioning import QGeoCoordinate

from tests.charon_test import CharonTest


class TestQGeoCoordinate(CharonTest):
  """The functions of QGeoCoordinate."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoCoordinate()
    self.other = QGeoCoordinate()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoCoordinate::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  CoordinateType QGeoCoordinate::type() const
    self.assertAnswer(
        one.type(), QGeoCoordinate.CoordinateType.InvalidCoordinate)
    self.assertAnswer(
        other.type(), QGeoCoordinate.CoordinateType.InvalidCoordinate)

  def test_latitude(self) -> None:
    """What 'latitude' answers."""
    one, other = self.one, self.other
    #  double QGeoCoordinate::latitude() const
    self.assertAnswer(one.latitude(), float('nan'))
    self.assertAnswer(other.latitude(), float('nan'))

  def test_longitude(self) -> None:
    """What 'longitude' answers."""
    one, other = self.one, self.other
    #  double QGeoCoordinate::longitude() const
    self.assertAnswer(one.longitude(), float('nan'))
    self.assertAnswer(other.longitude(), float('nan'))

  def test_altitude(self) -> None:
    """What 'altitude' answers."""
    one, other = self.one, self.other
    #  double QGeoCoordinate::altitude() const
    self.assertAnswer(one.altitude(), float('nan'))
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
    given = one.atDistanceAndAzimuth(1.5, 0.25, 3.0)
    self.assertIs(type(given), QGeoCoordinate)
    given = other.atDistanceAndAzimuth(0.25, 3.0, -2.5)
    self.assertIs(type(given), QGeoCoordinate)
    given = one.atDistanceAndAzimuth(1.5, 0.25)
    self.assertIs(type(given), QGeoCoordinate)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoCoordinate::toString(CoordinateFormat format) const
    self.assertAnswer(
        one.toString(QGeoCoordinate.CoordinateFormat.DegreesWithHemisphere),
        '')
    self.assertAnswer(
        other.toString(
            QGeoCoordinate.CoordinateFormat
            .DegreesMinutesSecondsWithHemisphere),
        '')
    self.assertAnswer(one.toString(), '')

  def test_set_latitude(self) -> None:
    """What 'setLatitude' answers."""
    one, other = self.one, self.other
    #  void QGeoCoordinate::setLatitude(double latitude)
    one.setLatitude(1.5)
    self.assertAnswer(one.latitude(), 1.5)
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

  def test_made(self) -> None:
    """What a new QGeoCoordinate answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate::QGeoCoordinate()
    made = QGeoCoordinate()
    #  QGeoCoordinate::QGeoCoordinate(double latitude, double longitude)
    made = QGeoCoordinate(1.5, 0.25)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.Coordinate2D)
    self.assertAnswer(made.latitude(), 1.5)
    self.assertAnswer(made.longitude(), 0.25)
    made = QGeoCoordinate(0.25, 3.0)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.Coordinate2D)
    self.assertAnswer(made.latitude(), 0.25)
    self.assertAnswer(made.longitude(), 3.0)
    #  QGeoCoordinate::QGeoCoordinate(double latitude, double longitude,
    #      double altitude)
    made = QGeoCoordinate(1.5, 0.25, 3.0)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.Coordinate3D)
    self.assertAnswer(made.latitude(), 1.5)
    self.assertAnswer(made.longitude(), 0.25)
    self.assertAnswer(made.altitude(), 3.0)
    made = QGeoCoordinate(0.25, 3.0, -2.5)
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(
        made.type(), QGeoCoordinate.CoordinateType.Coordinate3D)
    self.assertAnswer(made.latitude(), 0.25)
    self.assertAnswer(made.longitude(), 3.0)
    self.assertAnswer(made.altitude(), -2.5)
    #  QGeoCoordinate::QGeoCoordinate(const QGeoCoordinate &other)
    made = QGeoCoordinate(other)
    made = QGeoCoordinate(one)
