"""
TestQGeoRoute asks each function of QGeoRoute what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoRoute, QGeoRouteRequest
from cutienator.QtLocation import QGeoRouteSegment

from tests.charon_test import CharonTest


class TestQGeoRoute(CharonTest):
  """The functions of QGeoRoute."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoRoute()
    self.other = QGeoRoute()

  def test_route_id(self) -> None:
    """What 'routeId' answers."""
    one, other = self.one, self.other
    #  QString QGeoRoute::routeId() const
    self.assertAnswer(one.routeId(), '')
    self.assertAnswer(other.routeId(), '')

  def test_request(self) -> None:
    """What 'request' answers."""
    one, other = self.one, self.other
    #  QGeoRouteRequest QGeoRoute::request() const
    given = one.request()
    self.assertIs(type(given), QGeoRouteRequest)
    given = other.request()
    self.assertIs(type(given), QGeoRouteRequest)

  def test_first_route_segment(self) -> None:
    """What 'firstRouteSegment' answers."""
    one, other = self.one, self.other
    #  QGeoRouteSegment QGeoRoute::firstRouteSegment() const
    given = one.firstRouteSegment()
    self.assertIs(type(given), QGeoRouteSegment)
    given = other.firstRouteSegment()
    self.assertIs(type(given), QGeoRouteSegment)

  def test_segments_count(self) -> None:
    """What 'segmentsCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QGeoRoute::segmentsCount() const
    self.assertAnswer(one.segmentsCount(), 0)
    self.assertAnswer(other.segmentsCount(), 0)

  def test_travel_time(self) -> None:
    """What 'travelTime' answers."""
    one, other = self.one, self.other
    #  int QGeoRoute::travelTime() const
    self.assertAnswer(one.travelTime(), 0)
    self.assertAnswer(other.travelTime(), 0)

  def test_distance(self) -> None:
    """What 'distance' answers."""
    one, other = self.one, self.other
    #  qreal QGeoRoute::distance() const
    self.assertAnswer(one.distance(), 0.0)
    self.assertAnswer(other.distance(), 0.0)

  def test_travel_mode(self) -> None:
    """What 'travelMode' answers."""
    one, other = self.one, self.other
    #  QGeoRouteRequest::TravelMode QGeoRoute::travelMode() const
    self.assertAnswer(one.travelMode(), QGeoRouteRequest.TravelMode(0))
    self.assertAnswer(other.travelMode(), QGeoRouteRequest.TravelMode(0))

  def test_extended_attributes(self) -> None:
    """What 'extendedAttributes' answers."""
    one, other = self.one, self.other
    #  QVariantMap QGeoRoute::extendedAttributes() const
    self.assertAnswer(one.extendedAttributes(), QMap[str, QVariant]({}))
    self.assertAnswer(other.extendedAttributes(), QMap[str, QVariant]({}))

  def test_leg_index(self) -> None:
    """What 'legIndex' answers."""
    one, other = self.one, self.other
    #  int QGeoRoute::legIndex() const
    self.assertAnswer(one.legIndex(), -1)
    self.assertAnswer(other.legIndex(), -1)

  def test_overall_route(self) -> None:
    """What 'overallRoute' answers."""
    one, other = self.one, self.other
    #  QGeoRoute QGeoRoute::overallRoute() const
    given = one.overallRoute()
    self.assertIs(type(given), QGeoRoute)
    given = other.overallRoute()
    self.assertIs(type(given), QGeoRoute)

  def test_set_route_id(self) -> None:
    """What 'setRouteId' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setRouteId(const QString &id)
    one.setRouteId('Hello World')
    self.assertAnswer(one.routeId(), 'Hello World')
    other.setRouteId('abcdefgh')
    self.assertAnswer(other.routeId(), 'abcdefgh')

  def test_set_travel_time(self) -> None:
    """What 'setTravelTime' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setTravelTime(int secs)
    one.setTravelTime(2)
    self.assertAnswer(one.travelTime(), 2)
    other.setTravelTime(3)
    self.assertAnswer(other.travelTime(), 3)

  def test_set_distance(self) -> None:
    """What 'setDistance' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setDistance(qreal distance)
    one.setDistance(1.5)
    self.assertAnswer(one.distance(), 1.5)
    other.setDistance(0.25)
    self.assertAnswer(other.distance(), 0.25)

  def test_set_travel_mode(self) -> None:
    """What 'setTravelMode' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setTravelMode(QGeoRouteRequest::TravelMode mode)
    one.setTravelMode(QGeoRouteRequest.TravelMode.CarTravel)
    self.assertAnswer(
        one.travelMode(), QGeoRouteRequest.TravelMode.CarTravel)
    other.setTravelMode(QGeoRouteRequest.TravelMode.TruckTravel)
    self.assertAnswer(
        other.travelMode(), QGeoRouteRequest.TravelMode.TruckTravel)

  def test_set_leg_index(self) -> None:
    """What 'setLegIndex' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setLegIndex(int idx)
    one.setLegIndex(2)
    self.assertAnswer(one.legIndex(), 2)
    other.setLegIndex(3)
    self.assertAnswer(other.legIndex(), 3)

  def test_set_overall_route(self) -> None:
    """What 'setOverallRoute' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setOverallRoute(const QGeoRoute &route)
    one.setOverallRoute(other)
    other.setOverallRoute(one)

  def test_made(self) -> None:
    """What a new QGeoRoute answers."""
    one, other = self.one, self.other
    #  QGeoRoute::QGeoRoute()
    made = QGeoRoute()
    #  QGeoRoute::QGeoRoute(const QGeoRoute &other)
    made = QGeoRoute(other)
    made = QGeoRoute(one)
