"""
TestQGeoRoute asks each function of QGeoRoute what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QMap, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoRoute, QGeoRouteRequest
from cutienator.QtLocation import QGeoRouteSegment
from cutienator.QtPositioning import QGeoCoordinate, QGeoRectangle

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

  def test_bounds(self) -> None:
    """What 'bounds' answers."""
    one, other = self.one, self.other
    #  QGeoRectangle QGeoRoute::bounds() const
    given = one.bounds()
    self.assertIs(type(given), QGeoRectangle)
    given = other.bounds()
    self.assertIs(type(given), QGeoRectangle)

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

  def test_segments(self) -> None:
    """What 'segments' answers."""
    one, other = self.one, self.other
    #  QList<QGeoRouteSegment> QGeoRoute::segments() const
    self.assertEqual(len(one.segments()), 0)
    self.assertEqual(len(other.segments()), 0)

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

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QList<QGeoCoordinate> QGeoRoute::path() const
    self.assertAnswer(one.path(), QList[QGeoCoordinate]([]))
    self.assertAnswer(other.path(), QList[QGeoCoordinate]([]))

  def test_route_legs(self) -> None:
    """What 'routeLegs' answers."""
    one, other = self.one, self.other
    #  QList<QGeoRoute> QGeoRoute::routeLegs() const
    self.assertEqual(len(one.routeLegs()), 0)
    self.assertEqual(len(other.routeLegs()), 0)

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

  def test_set_request(self) -> None:
    """What 'setRequest' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setRequest(const QGeoRouteRequest &request)
    one.setRequest(QGeoRouteRequest())
    other.setRequest(QGeoRouteRequest())

  def test_set_bounds(self) -> None:
    """What 'setBounds' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setBounds(const QGeoRectangle &bounds)
    one.setBounds(QGeoRectangle())
    other.setBounds(QGeoRectangle())

  def test_set_first_route_segment(self) -> None:
    """What 'setFirstRouteSegment' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setFirstRouteSegment(const QGeoRouteSegment
    #      &routeSegment)
    one.setFirstRouteSegment(QGeoRouteSegment())
    other.setFirstRouteSegment(QGeoRouteSegment())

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

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setPath(const QList<QGeoCoordinate> &path)
    one.setPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]))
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
    self.assertAnswer(
        other.path(),
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate()]))

  def test_set_route_legs(self) -> None:
    """What 'setRouteLegs' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setRouteLegs(const QList<QGeoRoute> &legs)
    one.setRouteLegs(
        QList[QGeoRoute](
            [
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute()]))
    self.assertEqual(len(one.routeLegs()), 8)
    other.setRouteLegs(
        QList[QGeoRoute](
            [
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute()]))
    self.assertEqual(len(other.routeLegs()), 8)

  def test_set_extended_attributes(self) -> None:
    """What 'setExtendedAttributes' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::setExtendedAttributes(const QVariantMap
    #      &extendedAttributes)
    one.setExtendedAttributes(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.extendedAttributes(),
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.setExtendedAttributes(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.extendedAttributes(),
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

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

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoRoute &lhs, const QGeoRoute &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoRoute(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoRoute &lhs, const QGeoRoute &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoRoute(), False)

  def test_made(self) -> None:
    """What a new QGeoRoute answers."""
    one, other = self.one, self.other
    #  QGeoRoute::QGeoRoute()
    made = QGeoRoute()
    #  QGeoRoute::QGeoRoute(const QGeoRoute &other)
    made = QGeoRoute(other)
    made = QGeoRoute(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoRoute::swap(QGeoRoute &other)
    one.swap(other)
    other.swap(one)
