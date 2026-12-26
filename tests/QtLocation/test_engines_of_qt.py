"""
TestEnginesOfQt asks the managers and the engines of a provider that Qt has,
with nobody at the other end, and tells their signals. By hand: Charon
leaves what reads from the network to it, and nothing goes out of this
machine here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QLocale, QMap, QSize, QUrl
from cutienator.QtCore import QVariant
from cutienator.QtNetwork import QNetworkProxy, QNetworkReply

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest

DANISH = QLocale(QLocale.Language.Danish)


class TestEnginesOfQt(HeardTest):
  """QPlaceManager, QGeoRoutingManager, QGeoCodingManager, their engines,
  and what a place holds."""

  @classmethod
  def setUpClass(cls) -> None:
    """They need an application; all is sent to a port nobody listens at."""
    super().setUpClass()
    for part in ('QtLocation', 'QtPositioning'):
      if part not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % part)
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.before = QNetworkProxy.applicationProxy()
    QNetworkProxy.setApplicationProxy(QNetworkProxy(
        QNetworkProxy.ProxyType.HttpProxy, '127.0.0.1', 9))

  @classmethod
  def tearDownClass(cls) -> None:
    """What was sent through before is sent there again."""
    QNetworkProxy.setApplicationProxy(cls.before)
    super().tearDownClass()

  def provider(self) -> Any:
    """Gives one that Qt has here, which asks a port nobody listens at."""
    from cutienator.QtLocation import QGeoServiceProvider
    if 'osm' not in [*QGeoServiceProvider.availableServiceProviders()]:
      self.skipTest('the provider is not here')
    dead = QVariant('http://127.0.0.1:9/')
    given = QMap[str, QVariant]({
        'osm.useragent': QVariant('test'), 'osm.routing.host': dead,
        'osm.geocoding.host': dead, 'osm.places.host': dead,
        'osm.mapping.providersrepository.disabled': QVariant(True)})
    one = QGeoServiceProvider('osm', given)
    self.addCleanup(lambda: one)
    return one

  def assertRefused(self, reply: Any, error: Any, manager: Any,
                    told: List[tuple]) -> None:
    """
    Waits for a reply, and asserts that it says why there is none, and that
    the manager told of it.

    Parameters
    ----------

    reply : Any
      The reply.

    error : Any
      What it is to say.

    manager : Any
      Who made it.

    told : List[tuple]
      What the manager said of errors.
    """
    self.until(lambda: reply.isFinished() and told)
    self.assertEqual(reply.error(), error)
    self.assertNotEqual(reply.errorString(), '')
    self.assertIs(told[-1][0], reply)
    self.assertEqual(told[-1][1], error)
    self.assertEqual(told[-1][2], reply.errorString())

  @staticmethod
  def asked(engine: Any) -> str:
    """Gives the address an engine has asked for last."""
    return engine.findChildren(QNetworkReply)[-1].url().toString()

  def test_ways(self) -> None:
    """The manager of ways, and the engine behind it."""
    from cutienator.QtLocation import QGeoRoute, QGeoRouteReply
    from cutienator.QtLocation import QGeoRouteRequest
    from cutienator.QtLocation import QGeoRoutingManagerEngine
    from cutienator.QtPositioning import QGeoCoordinate
    one = self.provider().routingManager()
    points = [QGeoCoordinate(1., 2.), QGeoCoordinate(3., 4.)]
    asked, errors = QGeoRouteRequest(points), QGeoRouteReply.Error
    told, ended = self.listen(one.errorOccurred), self.listen(one.finished)
    reply = one.calculateRoute(asked)
    engine = reply.parent()
    self.assertEqual([*reply.request().waypoints()], points)
    #  How far east comes first in what this provider is asked.
    self.assertIn('/2.0000000,1.0000000;4.0000000,3.0000000?',
                  self.asked(engine))
    self.assertRefused(reply, errors.CommunicationError, one, told)
    self.assertIsInstance(engine, QGeoRoutingManagerEngine)
    self.assertEqual(engine.managerName(), 'osm')
    self.assertEqual(engine.managerVersion(), one.managerVersion())
    del told[:]
    reply = engine.calculateRoute(asked)
    self.assertRefused(reply, errors.CommunicationError, one, told)
    for each in (one, engine):
      reply = each.updateRoute(QGeoRoute(), points[0])
      self.assertTrue(reply.isFinished())
      self.assertEqual(reply.error(), errors.UnsupportedOptionError)
      self.assertIs(reply.parent(), engine)
    #  What the engine says of itself, the manager says.
    asks = QGeoRouteRequest
    for name, value in (
        ('TravelModes', asks.TravelModes(asks.TravelMode.CarTravel)),
        ('FeatureTypes', asks.FeatureTypes(asks.FeatureType.TollFeature)),
        ('FeatureWeights',
         asks.FeatureWeights(asks.FeatureWeight.AvoidFeatureWeight)),
        ('RouteOptimizations',
         asks.RouteOptimizations(asks.RouteOptimization.ShortestRoute)),
        ('SegmentDetails',
         asks.SegmentDetails(asks.SegmentDetail.BasicSegmentData)),
        ('ManeuverDetails',
         asks.ManeuverDetails(asks.ManeuverDetail.BasicManeuvers))):
      with self.subTest(name=name):
        ask = getattr(one, 'supported' + name)
        self.assertNotEqual(ask(), value)
        getattr(engine, 'setSupported' + name)(value)
        self.assertEqual(ask(), value)
    one.setLocale(DANISH)
    self.assertEqual((one.locale(), engine.locale()), (DANISH, DANISH))
    for value in (QLocale.MeasurementSystem.ImperialUKSystem,
                  QLocale.MeasurementSystem.MetricSystem):
      one.setMeasurementSystem(value)
      self.assertEqual(one.measurementSystem(), value)
      self.assertEqual(engine.measurementSystem(), value)
    del ended[:], told[:]
    engine.finished.emit(reply)
    self.assertEqual(ended, [(reply,)])
    engine.errorOccurred.emit(reply, errors.ParseError, 'words')
    self.assertEqual(told, [(reply, errors.ParseError, 'words')])
    for each in (one, engine):
      self.assertHeard(each, 'finished', reply)
      self.assertHeard(
          each, 'errorOccurred', (reply, errors.UnknownError, 'more'))

  def test_addresses(self) -> None:
    """The manager of addresses, and the engine behind it."""
    from cutienator.QtLocation import QGeoCodeReply
    from cutienator.QtPositioning import QGeoAddress, QGeoCircle
    from cutienator.QtPositioning import QGeoCoordinate
    one, errors = self.provider().geocodingManager(), QGeoCodeReply.Error
    at, home = QGeoCoordinate(1., 2.), QGeoAddress()
    home.setCity('Nowhere')
    around = QGeoCircle(at, 100.)
    told, ended = self.listen(one.errorOccurred), self.listen(one.finished)
    engine = one.geocode('').parent()
    self.until(lambda: told)
    #  What is asked for has all that was given: the words, how many of them
    #  at most, and where. Where one is, this provider needs no area.
    for asks, name, args, words in (
        (one, 'geocode', (home,), 'Nowhere'),
        (one, 'geocode', (home, around), 'Nowhere'),
        (one, 'geocode', ('hay', 5, 0, around), 'q=hay&'),
        (one, 'geocode', ('hay',), 'q=hay&'),
        (one, 'reverseGeocode', (at,), 'lat=1&lon=2&'),
        (one, 'reverseGeocode', (at, around), 'lat=1&lon=2&'),
        (engine, 'geocode', (home, around), 'Nowhere'),
        (engine, 'geocode', ('hay', 5, 0, around), 'q=hay&'),
        (engine, 'reverseGeocode', (at, around), 'lat=1&lon=2&')):
      with self.subTest(asks=type(asks).__name__, name=name, args=len(args)):
        del told[:]
        reply = getattr(asks, name)(*args)
        address = self.asked(engine)
        self.assertIn(words, address)
        self.assertEqual('limit=5' in address, 5 in args)
        self.assertEqual('viewbox=1.99' in address,
                         name == 'geocode' and around in args)
        self.assertFalse(reply.isFinished())
        self.assertRefused(reply, errors.CommunicationError, one, told)
    self.assertEqual(engine.managerName(), 'osm')
    self.assertEqual(engine.managerVersion(), one.managerVersion())
    one.setLocale(DANISH)
    self.assertEqual(one.locale(), DANISH)
    self.assertEqual(engine.locale(), DANISH)
    del ended[:]
    reply.parent().finished.emit(reply)
    self.assertEqual(ended, [(reply,)])
    self.assertHeard(one, 'finished', reply)
    self.assertHeard(
        one, 'errorOccurred', (reply, errors.UnknownError, 'more'))

  def test_addresses_of_a_program(self) -> None:
    """What the engine of a program does not write, Qt answers for it: that
    it is not to be had."""
    from cutienator.QtLocation import QGeoCodeReply, QGeoCodingManagerEngine
    from cutienator.QtPositioning import QGeoAddress, QGeoCoordinate
    from cutienator.QtPositioning import QGeoShape
    own = HandedOn.handingOn(
        QGeoCodingManagerEngine, 'geocode', 'reverseGeocode')
    one, where = own(QMap[str, QVariant]()), QGeoShape()
    self.assertEqual((one.managerName(), one.managerVersion()), ('', -1))
    said = []  # type: List[str]
    for name, args in (
        ('geocode', (QGeoAddress(), where)), ('geocode', ('a', 1, 0, where)),
        ('reverseGeocode', (QGeoCoordinate(), where))):
      with self.subTest(name=name, args=len(args)):
        reply = getattr(one, name)(*args)
        self.assertTrue(reply.isFinished())
        self.assertEqual(
            reply.error(), QGeoCodeReply.Error.UnsupportedOptionError)
        self.assertIs(reply.parent(), one)
        said.append(reply.errorString())
    #  Each says something else, so each is a function of its own.
    self.assertEqual(len({*said}), 3)
    self.assertEqual(own.taken, ['geocode', 'geocode', 'reverseGeocode'])

  def test_places(self) -> None:
    """The engine of places that Qt made: what it has, asks for, and
    cannot do."""
    from cutienator.QtLocation import QPlace, QPlaceCategory
    from cutienator.QtLocation import QPlaceContentRequest, QPlaceIcon
    from cutienator.QtLocation import QPlaceManagerEngine
    from cutienator.QtLocation import QPlaceMatchRequest, QPlaceReply
    from cutienator.QtLocation import QPlaceSearchRequest
    one, errors = self.provider().placeManager(), QPlaceReply.Error
    engine = one.getPlaceDetails('a').parent()
    self.assertIsInstance(engine, QPlaceManagerEngine)
    self.assertIs(engine.manager(), one)
    self.assertEqual(engine.managerName(), 'osm')
    self.assertEqual(engine.managerVersion(), one.managerVersion())
    self.assertEqual(engine.parentCategoryId('a'), '')
    self.assertEqual([*engine.childCategoryIds('a')], [])
    self.assertEqual([*engine.childCategories('a')], [])
    self.assertTrue(engine.category('a').isEmpty())
    self.assertEqual(
        engine.constructIconUrl(QPlaceIcon(), QSize(4, 4)), QUrl())
    self.assertEqual(engine.compatiblePlace(QPlace()), QPlace())
    request = QPlaceSearchRequest()
    request.setSearchTerm('hay')
    told = self.listen(one.errorOccurred)
    ended = self.listen(one.finished)
    for name, args, wanted in (
        ('getPlaceDetails', ('a',), errors.UnsupportedError),
        ('getPlaceContent', (QPlaceContentRequest(),),
         errors.UnsupportedError),
        ('search', (request,), errors.CommunicationError),
        ('searchSuggestions', (request,), errors.UnsupportedError),
        ('savePlace', (QPlace(),), errors.UnsupportedError),
        ('removePlace', ('a',), errors.UnsupportedError),
        ('saveCategory', (QPlaceCategory(), 'a'), errors.UnsupportedError),
        ('removeCategory', ('a',), errors.UnsupportedError),
        ('initializeCategories', (), errors.CommunicationError),
        ('matchingPlaces', (QPlaceMatchRequest(),),
         errors.UnsupportedError)):
      with self.subTest(name=name):
        del told[:], ended[:]
        reply = getattr(engine, name)(*args)
        self.assertIs(reply.parent(), engine)
        if name == 'search':
          self.assertIn('q=hay&', self.asked(engine))
        self.until(lambda: reply in [each[0] for each in ended])
        self.assertEqual(reply.error(), wanted)
        self.assertIn(reply, [each[0] for each in told])

  def test_places_of_a_program(self) -> None:
    """An engine of a program that knows no category hands on what it is
    asked, and Qt knows none either."""
    from cutienator.QtLocation import QPlaceCategory, QPlaceManagerEngine
    names = ('parentCategoryId', 'childCategoryIds', 'category',
             'childCategories')
    own = HandedOn.handingOn(QPlaceManagerEngine, *names)
    one = own(QMap[str, QVariant]())
    self.assertEqual(one.parentCategoryId('a'), '')
    self.assertEqual([*one.childCategoryIds('a')], [])
    self.assertEqual(one.category('a'), QPlaceCategory())
    self.assertEqual([*one.childCategories('a')], [])
    self.assertEqual(own.taken, [*names])
    self.assertEqual((one.managerName(), one.managerVersion()), ('', -1))

  def test_told_of_places(self) -> None:
    """What the engine tells, the manager tells on: some at once, some a
    little later."""
    from cutienator.QtLocation import QPlaceCategory, QPlaceReply
    one, food = self.provider().placeManager(), QPlaceCategory()
    food.setCategoryId('food')
    food.setName('Food')
    reply = one.getPlaceDetails('a')
    engine, error = reply.parent(), QPlaceReply.Error.ParseError
    self.until(reply.isFinished)
    self.app.processEvents()
    for name, args in (
        ('finished', (reply,)), ('errorOccurred', (reply, error, 'words')),
        ('placeAdded', ('a',)), ('placeUpdated', ('b',)),
        ('placeRemoved', ('c',)), ('categoryAdded', (food, 'top')),
        ('categoryUpdated', (food, 'under')),
        ('categoryRemoved', ('food', 'top')), ('dataChanged', ())):
      with self.subTest(name=name):
        self.assertHeard(engine, name, args)
        self.app.processEvents()
        told = self.listen(getattr(one, name))
        getattr(engine, name).emit(*args)
        self.until(lambda: told)
        self.assertEqual(told, [args])
        self.assertHeard(one, name, args)

  def test_icon(self) -> None:
    """The address of an icon is that of its manager."""
    from cutienator.QtLocation import QPlaceIcon
    one, icon = self.provider().placeManager(), QPlaceIcon()
    self.assertIsNone(icon.manager())
    icon.setManager(one)
    self.assertIs(icon.manager(), one)
    #  The provider of this test has no icons.
    self.assertEqual(icon.url(QSize(4, 4)), QUrl())
    icon.setManager(None)
    self.assertIsNone(icon.manager())

  def test_what_a_place_holds(self) -> None:
    """Pictures and words by their number, attributes and numbers to
    call."""
    from cutienator.QtLocation import QPlace, QPlaceAttribute
    from cutienator.QtLocation import QPlaceContactDetail, QPlaceContent
    from cutienator.QtLocation import QPlaceContentReply
    kinds, tags = QPlaceContent.Type, QPlaceContent.DataTag

    def held(**words: str) -> Any:
      """Gives words by their numbers."""
      out = QMap[int, QPlaceContent]()
      for number, text in words.items():
        one = QPlaceContent(kinds.ReviewType)
        one.setValue(tags.ReviewText, QVariant(text))
        out[int(number[1:])] = one
      return out

    def read(given: Any) -> Any:
      """Gives the same back."""
      return {number: given[number].value(tags.ReviewText).toString()
              for number in given}

    place, reply = QPlace(), QPlaceContentReply()
    place.setContent(kinds.ReviewType, held(n0='good', n1='bad'))
    self.assertEqual(
        read(place.content(kinds.ReviewType)), {0: 'good', 1: 'bad'})
    self.assertEqual(read(place.content(kinds.ImageType)), {})
    place.insertContent(kinds.ReviewType, held(n1='worse', n4='best'))
    self.assertEqual(read(place.content(kinds.ReviewType)),
                     {0: 'good', 1: 'worse', 4: 'best'})
    place.setContent(kinds.ReviewType, held(n7='new'))
    self.assertEqual(read(place.content(kinds.ReviewType)), {7: 'new'})
    self.assertEqual(read(reply.content()), {})
    reply.setContent(held(n2='good', n3='bad'))
    self.assertEqual(read(reply.content()), {2: 'good', 3: 'bad'})
    for name in ('open', 'pay'):
      one = QPlaceAttribute()
      one.setText(name)
      place.setExtendedAttribute(name, one)
    place.removeExtendedAttribute('open')
    self.assertEqual([*place.extendedAttributeTypes()], ['pay'])
    self.assertEqual(place.extendedAttribute('pay').text(), 'pay')
    for name in ('Phone', 'Email'):
      one = QPlaceContactDetail()
      one.setValue(name)
      place.appendContactDetail(name, one)
    place.removeContactDetails('Phone')
    self.assertEqual([*place.contactTypes()], ['Email'])
    self.assertEqual(place.contactDetails('Email')[0].value(), 'Email')

  def test_factory_of_a_program(self) -> None:
    """A factory of a program is handed the engine of QML, and hands it
    on."""
    from cutienator.QtLocation import QGeoServiceProviderFactory
    from cutienator.QtQml import QQmlEngine
    given = []  # type: List[Any]

    class Own(QGeoServiceProviderFactory):
      """Notes the engine."""

      def setQmlEngine(self, engine: Any) -> None:
        """Takes it."""
        given.append(engine)
        super().setQmlEngine(engine)

    one, engine = Own(), QQmlEngine()
    one.setQmlEngine(engine)
    self.assertEqual(given, [engine])
    #  A copy is of Qt's own class, which makes nothing.
    copy = QGeoServiceProviderFactory(one)
    copy.setQmlEngine(engine)
    self.assertEqual(len(given), 1)
    for name in ('Geocoding', 'Routing', 'Place'):
      self.assertIsNone(getattr(copy, 'create%sManagerEngine' % name)(
          QMap[str, QVariant](), None, None))
