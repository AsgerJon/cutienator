"""
TestOwnEngines has a program answer for places and for ways itself, and asks
the providers Qt has. By hand: Charon leaves what reads from the network to
it, and nothing goes out of this machine here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QCoreApplication, QLocale, QMap, QSize
from cutienator.QtCore import QStringList, QVariant
from cutienator.QtLocation import QGeoRoute, QGeoRouteReply, QGeoRouteRequest
from cutienator.QtLocation import QGeoRoutingManagerEngine
from cutienator.QtLocation import QGeoServiceProvider, QPlace, QPlaceCategory
from cutienator.QtLocation import QPlaceContentRequest, QPlaceManagerEngine
from cutienator.QtLocation import QPlaceMatchRequest, QPlaceReply
from cutienator.QtLocation import QPlaceSearchRequest
from cutienator.QtNetwork import QNetworkProxy
from cutienator.QtPositioning import QGeoCoordinate

from tests.kept_test import KeptTest

NOTHING = QMap[str, QVariant]()


class Ways(QGeoRoutingManagerEngine):
  """Knows one way to everywhere: straight on."""

  def calculateRoute(self, request: QGeoRouteRequest) -> QGeoRouteReply:
    """Gives it."""
    reply, route = QGeoRouteReply(request, self), QGeoRoute()
    route.setPath([*request.waypoints()])
    reply.setRoutes([route])
    reply.addRoutes([route])
    reply.setFinished(True)
    return reply


class Places(QPlaceManagerEngine):
  """Knows two categories, one in the other."""

  def parentCategoryId(self, number: str) -> str:
    """Which one it is in."""
    return 'food' if number == 'cake' else ''

  def childCategoryIds(self, number: str) -> QStringList:
    """Which are in it."""
    return QStringList({'': ['food'], 'food': ['cake']}.get(number, []))

  def category(self, number: str) -> QPlaceCategory:
    """Gives one."""
    out = QPlaceCategory()
    out.setCategoryId(number)
    out.setName(number.title())
    return out

  def childCategories(self, number: str) -> List[QPlaceCategory]:
    """Gives those in it."""
    return [self.category(each) for each in self.childCategoryIds(number)]


class TestOwnEngines(KeptTest):
  """QGeoRoutingManagerEngine, QPlaceManagerEngine, QGeoServiceProvider."""

  @classmethod
  def setUpClass(cls) -> None:
    """They need an application; all is sent to a port nobody listens at."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    before = QNetworkProxy.applicationProxy()
    cls.addClassCleanup(QNetworkProxy.setApplicationProxy, before)
    QNetworkProxy.setApplicationProxy(QNetworkProxy(
        QNetworkProxy.ProxyType.HttpProxy, '127.0.0.1', 9))

  def test_ways(self) -> None:
    """The way of a program, and what it says it can."""
    one, asks = Ways(NOTHING), QGeoRouteRequest
    points = [QGeoCoordinate(1.0, 2.0), QGeoCoordinate(3.0, 4.0)]
    reply = one.calculateRoute(QGeoRouteRequest(points))
    self.assertTrue(reply.isFinished())
    self.assertEqual(len(reply.routes()), 2)
    self.assertEqual([*reply.routes()[0].path()], points)
    self.assertEqual([*reply.request().waypoints()], points)
    for name, value in (
        ('TravelModes', asks.TravelModes.CarTravel),
        ('FeatureTypes', asks.FeatureTypes.TollFeature),
        ('FeatureWeights', asks.FeatureWeights.AvoidFeatureWeight),
        ('RouteOptimizations', asks.RouteOptimizations.ShortestRoute),
        ('SegmentDetails', asks.SegmentDetails.BasicSegmentData),
        ('ManeuverDetails', asks.ManeuverDetails.BasicManeuvers)):
      getattr(one, 'setSupported' + name)(value)
      self.assertEqual(getattr(one, 'supported' + name)(), value, name)
    one.setLocale(QLocale(QLocale.Language.Danish))
    self.assertEqual(one.locale().language(), QLocale.Language.Danish)
    one.setMeasurementSystem(QLocale.MeasurementSystem.ImperialUKSystem)
    self.assertEqual(one.measurementSystem(),
                     QLocale.MeasurementSystem.ImperialUKSystem)
    #  Qt's own can take no way up again, and gives none.
    again = one.updateRoute(QGeoRoute(), points[0])
    self.assertEqual(
        again.error(), QGeoRouteReply.Error.UnsupportedOptionError)

  def test_places(self) -> None:
    """What the engine of a program does not write, Qt answers for it: that
    it is not to be had."""
    one = Places(NOTHING)
    self.assertEqual([*one.childCategoryIds('food')], ['cake'])
    self.assertEqual(one.childCategories('food')[0].name(), 'Cake')
    self.assertEqual(one.parentCategoryId('cake'), 'food')
    self.assertIsNone(one.manager())
    self.assertFalse(one.constructIconUrl(
        QPlace().icon(), QSize(4, 4)).isValid())
    place, request = QPlace(), QPlaceSearchRequest()
    request.setSearchTerm('hay')
    calls = (
        ('getPlaceDetails', ('a',)),
        ('getPlaceContent', (QPlaceContentRequest(),)),
        ('search', (request,)), ('searchSuggestions', (request,)),
        ('savePlace', (place,)), ('removePlace', ('a',)),
        ('saveCategory', (QPlaceCategory(), 'food')),
        ('removeCategory', ('food',)), ('initializeCategories', ()),
        ('matchingPlaces', (QPlaceMatchRequest(),)))
    heard = []  # type: List[Any]
    one.finished.connect(lambda reply: heard.append(reply))
    for name, args in calls:
      with self.subTest(name=name):
        reply, done = getattr(one, name)(*args), []
        reply.finished.connect(lambda: done.append(1))
        self.until(lambda: done or reply.isFinished())
        self.assertEqual(
            reply.error(), QPlaceReply.Error.UnsupportedError)
        self.assertNotEqual(reply.errorString(), '')
    one.setLocales([QLocale(QLocale.Language.Danish)])
    self.assertIsInstance([*one.locales()], list)
    self.assertEqual(one.compatiblePlace(place), QPlace())

  def provider(self) -> QGeoServiceProvider:
    """Gives one that Qt has here."""
    if 'osm' not in [*QGeoServiceProvider.availableServiceProviders()]:
      self.skipTest('the provider is not here')
    given = QMap[str, QVariant]({
        'osm.useragent': QVariant('charon'),
        'osm.mapping.providersrepository.disabled': QVariant(True)})
    return QGeoServiceProvider('osm', given)

  def test_provider(self) -> None:
    """What it can, and who does it."""
    one, none = self.provider(), QGeoServiceProvider.Error.NoError
    kinds = QGeoServiceProvider
    self.assertEqual((one.error(), one.errorString()), (none, ''))
    self.assertTrue(
        one.routingFeatures() & kinds.RoutingFeature.OnlineRoutingFeature)
    self.assertTrue(one.geocodingFeatures()
                    & kinds.GeocodingFeature.OnlineGeocodingFeature)
    self.assertTrue(one.placesFeatures()
                    & kinds.PlacesFeature.OnlinePlacesFeature)
    self.assertTrue(one.mappingFeatures()
                    & kinds.MappingFeature.OnlineMappingFeature)
    nothing = kinds.NavigationFeature.NoNavigationFeatures
    self.assertEqual(one.navigationFeatures(), nothing)
    one.setLocale(QLocale(QLocale.Language.Danish))
    for name in ('routing', 'geocoding', 'place'):
      manager = getattr(one, name + 'Manager')()
      self.assertIsNotNone(manager, name)
      self.assertEqual(manager.managerName(), 'osm')
      self.assertGreaterEqual(manager.managerVersion(), 0)
      word = 'places' if name == 'place' else name
      self.assertEqual(getattr(one, word + 'Error')(), none)
      self.assertEqual(getattr(one, word + 'ErrorString')(), '')
    self.assertEqual(one.navigationError(), none)
    self.assertIsInstance(one.navigationErrorString(), str)

  def test_no_provider(self) -> None:
    """One that is not there says so."""
    one = QGeoServiceProvider('no such one')
    self.assertEqual(
        one.error(), QGeoServiceProvider.Error.NotSupportedError)
    self.assertNotEqual(one.errorString(), '')
    self.assertIsNone(one.routingManager())
    self.assertEqual(
        one.routingError(), QGeoServiceProvider.Error.NotSupportedError)
    self.assertNotEqual(one.routingErrorString(), '')

  def test_manager_of_places(self) -> None:
    """The manager Qt has, with nobody to answer."""
    held = self.provider()
    one = held.placeManager()
    danish = QLocale(QLocale.Language.Danish)
    one.setLocale(danish)
    self.assertEqual([*one.locales()], [danish])
    one.setLocales([danish, QLocale(QLocale.Language.German)])
    self.assertEqual(len(one.locales()), 2)
    self.assertEqual([*one.childCategoryIds()], [])
    self.assertEqual([*one.childCategories()], [])
    self.assertEqual(one.parentCategoryId('a'), '')
    self.assertTrue(one.category('a').isEmpty())
    self.assertEqual(one.compatiblePlace(QPlace()), QPlace())
    request = QPlaceSearchRequest()
    request.setSearchTerm('hay')
    for name, args in (
        ('getPlaceDetails', ('a',)),
        ('getPlaceContent', (QPlaceContentRequest(),)),
        ('search', (request,)), ('searchSuggestions', (request,)),
        ('savePlace', (QPlace(),)), ('removePlace', ('a',)),
        ('saveCategory', (QPlaceCategory(),)), ('removeCategory', ('a',)),
        ('initializeCategories', ()),
        ('matchingPlaces', (QPlaceMatchRequest(),))):
      with self.subTest(name=name):
        reply = getattr(one, name)(*args)
        self.until(reply.isFinished)
        self.assertNotEqual(reply.error(), QPlaceReply.Error.NoError)
