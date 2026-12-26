"""
TestQGeoRouteSegment asks each function of QGeoRouteSegment what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoManeuver, QGeoRouteSegment
from cutienator.QtPositioning import QGeoCoordinate

from tests.charon_test import CharonTest


class TestQGeoRouteSegment(CharonTest):
  """The functions of QGeoRouteSegment."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoRouteSegment()
    self.other = QGeoRouteSegment()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoRouteSegment::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_leg_last_segment(self) -> None:
    """What 'isLegLastSegment' answers."""
    one, other = self.one, self.other
    #  bool QGeoRouteSegment::isLegLastSegment() const
    self.assertAnswer(one.isLegLastSegment(), False)
    self.assertAnswer(other.isLegLastSegment(), False)

  def test_next_route_segment(self) -> None:
    """What 'nextRouteSegment' answers."""
    one, other = self.one, self.other
    #  QGeoRouteSegment QGeoRouteSegment::nextRouteSegment() const
    given = one.nextRouteSegment()
    self.assertIs(type(given), QGeoRouteSegment)
    given = other.nextRouteSegment()
    self.assertIs(type(given), QGeoRouteSegment)

  def test_travel_time(self) -> None:
    """What 'travelTime' answers."""
    one, other = self.one, self.other
    #  int QGeoRouteSegment::travelTime() const
    self.assertAnswer(one.travelTime(), 0)
    self.assertAnswer(other.travelTime(), 0)

  def test_distance(self) -> None:
    """What 'distance' answers."""
    one, other = self.one, self.other
    #  qreal QGeoRouteSegment::distance() const
    self.assertAnswer(one.distance(), 0.0)
    self.assertAnswer(other.distance(), 0.0)

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QList<QGeoCoordinate> QGeoRouteSegment::path() const
    self.assertAnswer(one.path(), QList[QGeoCoordinate]([]))
    self.assertAnswer(other.path(), QList[QGeoCoordinate]([]))

  def test_maneuver(self) -> None:
    """What 'maneuver' answers."""
    one, other = self.one, self.other
    #  QGeoManeuver QGeoRouteSegment::maneuver() const
    given = one.maneuver()
    self.assertIs(type(given), QGeoManeuver)
    given = other.maneuver()
    self.assertIs(type(given), QGeoManeuver)

  def test_set_next_route_segment(self) -> None:
    """What 'setNextRouteSegment' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteSegment::setNextRouteSegment(const QGeoRouteSegment
    #      &routeSegment)
    one.setNextRouteSegment(other)
    self.assertAnswer(one.isValid(), True)
    other.setNextRouteSegment(one)
    self.assertAnswer(other.isValid(), True)

  def test_set_travel_time(self) -> None:
    """What 'setTravelTime' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteSegment::setTravelTime(int secs)
    one.setTravelTime(2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isLegLastSegment(), True)
    self.assertAnswer(one.travelTime(), 2)
    other.setTravelTime(3)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.isLegLastSegment(), True)
    self.assertAnswer(other.travelTime(), 3)

  def test_set_distance(self) -> None:
    """What 'setDistance' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteSegment::setDistance(qreal distance)
    one.setDistance(1.5)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isLegLastSegment(), True)
    self.assertAnswer(one.distance(), 1.5)
    other.setDistance(0.25)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.isLegLastSegment(), True)
    self.assertAnswer(other.distance(), 0.25)

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteSegment::setPath(const QList<QGeoCoordinate> &path)
    one.setPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]))
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isLegLastSegment(), True)
    self.assertAnswer(
        one.path(),
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]))
    other.setPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate()]))
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.isLegLastSegment(), True)
    self.assertAnswer(
        other.path(),
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate()]))

  def test_set_maneuver(self) -> None:
    """What 'setManeuver' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteSegment::setManeuver(const QGeoManeuver &maneuver)
    one.setManeuver(QGeoManeuver())
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isLegLastSegment(), True)
    other.setManeuver(QGeoManeuver())
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.isLegLastSegment(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoRouteSegment &lhs, const QGeoRouteSegment
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoRouteSegment(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoRouteSegment &lhs, const QGeoRouteSegment
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoRouteSegment(), False)

  def test_made(self) -> None:
    """What a new QGeoRouteSegment answers."""
    one, other = self.one, self.other
    #  QGeoRouteSegment::QGeoRouteSegment()
    made = QGeoRouteSegment()
    #  QGeoRouteSegment::QGeoRouteSegment(const QGeoRouteSegment &other)
    made = QGeoRouteSegment(other)
    made = QGeoRouteSegment(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteSegment::swap(QGeoRouteSegment &other)
    one.swap(other)
    other.swap(one)
