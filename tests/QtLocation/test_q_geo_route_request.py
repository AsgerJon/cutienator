"""
TestQGeoRouteRequest asks each function of QGeoRouteRequest what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QList, QTime, QTimeZone
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoRouteRequest

from tests.charon_test import CharonTest


class TestQGeoRouteRequest(CharonTest):
  """The functions of QGeoRouteRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoRouteRequest()
    self.other = QGeoRouteRequest()

  def test_number_alternative_routes(self) -> None:
    """What 'numberAlternativeRoutes' answers."""
    one, other = self.one, self.other
    #  int QGeoRouteRequest::numberAlternativeRoutes() const
    self.assertAnswer(one.numberAlternativeRoutes(), 0)
    self.assertAnswer(other.numberAlternativeRoutes(), 0)

  def test_travel_modes(self) -> None:
    """What 'travelModes' answers."""
    one, other = self.one, self.other
    #  TravelModes QGeoRouteRequest::travelModes() const
    self.assertAnswer(
        one.travelModes(), QGeoRouteRequest.TravelModes.CarTravel)
    self.assertAnswer(
        other.travelModes(), QGeoRouteRequest.TravelModes.CarTravel)

  def test_feature_weight(self) -> None:
    """What 'featureWeight' answers."""
    one, other = self.one, self.other
    #  FeatureWeight QGeoRouteRequest::featureWeight(FeatureType featureType)
    #      const
    self.assertAnswer(
        one.featureWeight(QGeoRouteRequest.FeatureType.TollFeature),
        QGeoRouteRequest.FeatureWeight.NeutralFeatureWeight)
    self.assertAnswer(
        other.featureWeight(QGeoRouteRequest.FeatureType.TrafficFeature),
        QGeoRouteRequest.FeatureWeight.NeutralFeatureWeight)

  def test_feature_types(self) -> None:
    """What 'featureTypes' answers."""
    one, other = self.one, self.other
    #  QList<FeatureType> QGeoRouteRequest::featureTypes() const
    self.assertAnswer(
        one.featureTypes(), QList[QGeoRouteRequest.FeatureType]([]))
    self.assertAnswer(
        other.featureTypes(), QList[QGeoRouteRequest.FeatureType]([]))

  def test_route_optimization(self) -> None:
    """What 'routeOptimization' answers."""
    one, other = self.one, self.other
    #  RouteOptimizations QGeoRouteRequest::routeOptimization() const
    self.assertAnswer(
        one.routeOptimization(),
        QGeoRouteRequest.RouteOptimizations.FastestRoute)
    self.assertAnswer(
        other.routeOptimization(),
        QGeoRouteRequest.RouteOptimizations.FastestRoute)

  def test_segment_detail(self) -> None:
    """What 'segmentDetail' answers."""
    one, other = self.one, self.other
    #  SegmentDetail QGeoRouteRequest::segmentDetail() const
    self.assertAnswer(
        one.segmentDetail(), QGeoRouteRequest.SegmentDetail.BasicSegmentData)
    self.assertAnswer(
        other.segmentDetail(),
        QGeoRouteRequest.SegmentDetail.BasicSegmentData)

  def test_maneuver_detail(self) -> None:
    """What 'maneuverDetail' answers."""
    one, other = self.one, self.other
    #  ManeuverDetail QGeoRouteRequest::maneuverDetail() const
    self.assertAnswer(
        one.maneuverDetail(), QGeoRouteRequest.ManeuverDetail.BasicManeuvers)
    self.assertAnswer(
        other.maneuverDetail(),
        QGeoRouteRequest.ManeuverDetail.BasicManeuvers)

  def test_departure_time(self) -> None:
    """What 'departureTime' answers."""
    one, other = self.one, self.other
    #  QDateTime QGeoRouteRequest::departureTime() const
    self.assertAnswer(one.departureTime(), QDateTime())
    self.assertAnswer(other.departureTime(), QDateTime())

  def test_set_number_alternative_routes(self) -> None:
    """What 'setNumberAlternativeRoutes' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setNumberAlternativeRoutes(int alternatives)
    one.setNumberAlternativeRoutes(2)
    self.assertAnswer(one.numberAlternativeRoutes(), 2)
    other.setNumberAlternativeRoutes(3)
    self.assertAnswer(other.numberAlternativeRoutes(), 3)

  def test_set_travel_modes(self) -> None:
    """What 'setTravelModes' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setTravelModes(TravelModes travelModes)
    one.setTravelModes(QGeoRouteRequest.TravelModes.CarTravel)
    other.setTravelModes(QGeoRouteRequest.TravelModes.TruckTravel)
    self.assertAnswer(
        other.travelModes(), QGeoRouteRequest.TravelModes.TruckTravel)

  def test_set_feature_weight(self) -> None:
    """What 'setFeatureWeight' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setFeatureWeight(FeatureType featureType,
    #      FeatureWeight featureWeight)
    one.setFeatureWeight(
        QGeoRouteRequest.FeatureType.TollFeature,
        QGeoRouteRequest.FeatureWeight.PreferFeatureWeight)
    other.setFeatureWeight(
        QGeoRouteRequest.FeatureType.TrafficFeature,
        QGeoRouteRequest.FeatureWeight.DisallowFeatureWeight)

  def test_set_route_optimization(self) -> None:
    """What 'setRouteOptimization' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setRouteOptimization(RouteOptimizations
    #      optimization)
    one.setRouteOptimization(
        QGeoRouteRequest.RouteOptimizations.ShortestRoute)
    self.assertAnswer(
        one.routeOptimization(),
        QGeoRouteRequest.RouteOptimizations.ShortestRoute)
    other.setRouteOptimization(
        QGeoRouteRequest.RouteOptimizations.MostScenicRoute)
    self.assertAnswer(
        other.routeOptimization(),
        QGeoRouteRequest.RouteOptimizations.MostScenicRoute)

  def test_set_segment_detail(self) -> None:
    """What 'setSegmentDetail' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setSegmentDetail(SegmentDetail segmentDetail)
    one.setSegmentDetail(QGeoRouteRequest.SegmentDetail.BasicSegmentData)
    other.setSegmentDetail(QGeoRouteRequest.SegmentDetail.BasicSegmentData)

  def test_set_maneuver_detail(self) -> None:
    """What 'setManeuverDetail' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setManeuverDetail(ManeuverDetail
    #      maneuverDetail)
    one.setManeuverDetail(QGeoRouteRequest.ManeuverDetail.BasicManeuvers)
    other.setManeuverDetail(QGeoRouteRequest.ManeuverDetail.BasicManeuvers)

  def test_set_departure_time(self) -> None:
    """What 'setDepartureTime' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteRequest::setDepartureTime(const QDateTime
    #      &departureTime)
    one.setDepartureTime(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.departureTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setDepartureTime(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.departureTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_made(self) -> None:
    """What a new QGeoRouteRequest answers."""
    one, other = self.one, self.other
    #  QGeoRouteRequest::QGeoRouteRequest(const QGeoRouteRequest &other)
    made = QGeoRouteRequest(other)
    made = QGeoRouteRequest(one)
