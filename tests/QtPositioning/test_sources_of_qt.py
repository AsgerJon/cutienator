"""
TestSourcesOfQt asks the sources of places, of satellites and of areas that
Qt itself makes, from the lines of a receiver in a file, and writes places
into lines and streams. By hand: Charon leaves what works on devices and
files to it, and has no stream to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QByteArrayView
from cutienator.QtCore import QCoreApplication, QDataStream, QDate, QDateTime
from cutienator.QtCore import QDebug, QIODevice, QList, QMap, QObject
from cutienator.QtCore import QTime, QTimeZone, QUrl, QVariant

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest
from tests.in_folder import InFolder


def line(words: str) -> bytes:
  """Gives a line of a receiver, with the sum that ends it."""
  total = 0
  for each in words.encode():
    total ^= each
  return b'$%s*%02X\r\n' % (words.encode(), total)


PLACES = [
    line('GPRMC,12000%d.000,A,5609.000%d,N,01012.0000,E,1.0,90.0,251226,,,A'
         % (at, at)) for at in range(3)]
SEEN = line('GPGSV,1,1,02,03,45,120,40,07,10,300,25')
USED = line('GPGSA,A,3,03,07,,,,,,,,,,,2.0,1.0,1.7')


class TestSourcesOfQt(HeardTest, InFolder):
  """What 'createSource' gives, and the operators '<<'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The lines are read with a timer, which needs an application."""
    super().setUpClass()
    if 'QtPositioning' not in Rituals.getInstalledParts():
      raise SkipTest('QtPositioning is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def written(self, *lines: bytes, name: str = 'log.txt') -> Any:
    """Writes a file with these lines, and gives the words by which Qt
    finds it."""
    self.write(name, b''.join(lines))
    return QMap[str, QVariant]({
        'nmea.source': QVariant(QUrl.fromLocalFile(
            '%s/%s' % (self.folder, name)).toString())})

  def source(self, kind: type, *lines: bytes, name: str = 'log.txt') -> Any:
    """Gives the source that Qt makes for a file with these lines."""
    if 'nmea' not in [*kind.availableSources()]:
      self.skipTest('the reader of lines is not here')
    given = self.written(*lines, name=name)
    keeper = QObject()
    self.addCleanup(lambda: keeper)
    one = kind.createSource('nmea', given, keeper)
    self.assertIs(one.parent(), keeper)
    self.assertEqual(one.sourceName(), 'nmea')
    return one

  def test_places(self) -> None:
    """A source Qt made: how often it tells, and each place."""
    from cutienator.QtPositioning import QGeoPositionInfo
    from cutienator.QtPositioning import QGeoPositionInfoSource
    base, errors = QGeoPositionInfoSource, QGeoPositionInfoSource.Error
    ways = base.PositioningMethod
    one = self.source(base, *PLACES)
    told, wrong = self.listen(one.positionUpdated), self.listen(
        one.errorOccurred)
    self.assertFalse(one.lastKnownPosition().isValid())
    self.assertFalse(base.lastKnownPosition(one, True).isValid())
    for ask in (type(one), base):
      with self.subTest(ask=ask.__name__):
        self.assertEqual(ask.supportedPositioningMethods(one),
                         ways.SatellitePositioningMethods)
        self.assertEqual(ask.minimumUpdateInterval(one), 2)
        self.assertEqual(ask.error(one), errors.UnknownSourceError)
        #  Not oftener than it can.
        ask.setUpdateInterval(one, 1)
        self.assertEqual(one.updateInterval(), 2)
        ask.setUpdateInterval(one, 0)
        self.assertEqual(one.updateInterval(), 0)
    base.setPreferredPositioningMethods(
        one, ways.SatellitePositioningMethods)
    self.assertEqual(one.preferredPositioningMethods(),
                     ways.SatellitePositioningMethods)
    self.assertFalse(base.setBackendProperty(one, 'none', QVariant(1)))
    self.assertFalse(base.backendProperty(one, 'none').isValid())
    one.startUpdates()
    self.until(lambda: told)
    self.assertEqual(one.error(), errors.NoError)
    one.stopUpdates()
    count = len(told)
    first = told[0][0].coordinate()
    self.assertAlmostEqual(first.latitude(), 56.15, 6)
    self.assertAlmostEqual(first.longitude(), 10.2, 6)
    self.assertEqual(one.lastKnownPosition(False).coordinate(),
                     told[-1][0].coordinate())
    base.startUpdates(one)
    self.until(lambda: len(told) > count)
    base.stopUpdates(one)
    info = QGeoPositionInfo()
    self.assertEqual(
        one.parsePosInfoFromNmeaData(PLACES[1], info), (True, True))
    self.assertAlmostEqual(
        info.coordinate().latitude(), 56.15 + 1 / 600000, 9)
    #  Less than it needs is too late before it began.
    del wrong[:]
    one.requestUpdate(1)
    self.assertEqual(wrong, [(errors.UpdateTimeoutError,)])
    base.requestUpdate(one, 1)
    self.assertEqual(wrong, [(errors.UpdateTimeoutError,)] * 2)
    self.assertHeard(one, 'supportedPositioningMethodsChanged', ())

  def test_satellites(self) -> None:
    """The same of the satellites one sees."""
    from cutienator.QtPositioning import QGeoSatelliteInfoSource
    from cutienator.QtPositioning import QNmeaSatelliteInfoSource
    base, errors = QGeoSatelliteInfoSource, QGeoSatelliteInfoSource.Error
    name = QNmeaSatelliteInfoSource.SimulationUpdateInterval
    for at, ask in enumerate((QNmeaSatelliteInfoSource, base)):
      with self.subTest(ask=ask.__name__):
        one = self.source(base, SEEN, USED, *PLACES)
        self.assertIsInstance(one, QNmeaSatelliteInfoSource)
        self.assertEqual(one.updateMode(), one.UpdateMode.SimulationMode)
        told = self.listen(one.satellitesInViewUpdated)
        wrong = self.listen(one.errorOccurred)
        self.assertEqual(ask.minimumUpdateInterval(one), 2)
        self.assertEqual(ask.error(one), errors.NoError)
        ask.setUpdateInterval(one, 1)
        self.assertEqual(one.updateInterval(), 2)
        ask.setUpdateInterval(one, 0)
        self.assertEqual(one.updateInterval(), 0)
        self.assertTrue(ask.setBackendProperty(one, name, QVariant(5 + at)))
        self.assertEqual(
            ask.backendProperty(one, name).toInt()[0], 5 + at)
        self.assertFalse(ask.setBackendProperty(one, 'none', QVariant(1)))
        self.assertFalse(ask.backendProperty(one, 'none').isValid())
        del told[:]
        ask.startUpdates(one)
        self.until(lambda: any(len(each[0]) for each in told))
        ask.stopUpdates(one)
        seen = [each[0] for each in told if len(each[0])][0]
        self.assertEqual(
            sorted(each.satelliteIdentifier() for each in seen), [3, 7])
        del wrong[:]
        ask.requestUpdate(one, 1)
        self.assertEqual(wrong, [(errors.UpdateTimeoutError,)])
        self.assertEqual(ask.error(one), errors.UpdateTimeoutError)

  def test_stopped(self) -> None:
    """A source that is stopped tells no more, until it is started again.
    How long it is silent says another, that goes on meanwhile."""
    from cutienator.QtPositioning import QGeoPositionInfoSource
    from cutienator.QtPositioning import QGeoSatelliteInfoSource
    #  A place and what is seen from it, twenty times a second.
    lines = []  # type: List[bytes]
    for at in range(400):
      lines.extend((
          line('GPGSV,1,1,02,03,45,120,%02d,07,10,300,25' % (10 + at % 80)),
          USED, line('GPRMC,1200%02d.%03d,A,5609.0000,N,01012.0000,E,1.0,'
                     '90.0,251226,,,A' % (at // 20, at % 20 * 50))))
    for kind, name in (
        (QGeoPositionInfoSource, 'positionUpdated'),
        (QGeoSatelliteInfoSource, 'satellitesInViewUpdated')):
      both = [self.source(kind, *lines, name=each)
              for each in ('one.txt', 'other.txt')]
      one, other = both
      told, heard = [self.listen(getattr(each, name)) for each in both]
      other.startUpdates()
      for ask in (type(one), kind):
        with self.subTest(kind=kind.__name__, ask=ask.__name__):
          before = len(told)
          ask.startUpdates(one)
          self.until(lambda: len(told) > before + 1)
          ask.stopUpdates(one)
          before, after = len(told), len(heard) + 4
          self.until(lambda: len(heard) >= after)
          self.assertEqual(len(told), before)
      other.stopUpdates()

  def test_satellites_of_a_program(self) -> None:
    """A program's class of the reader hands on what Qt asks of it."""
    from cutienator.QtPositioning import QNmeaSatelliteInfoSource
    names = ('setUpdateInterval', 'minimumUpdateInterval',
             'setBackendProperty', 'backendProperty', 'requestUpdate')
    own = HandedOn.handingOn(QNmeaSatelliteInfoSource, *names)
    one = own(QNmeaSatelliteInfoSource.UpdateMode.SimulationMode)
    wrong = self.listen(one.errorOccurred)
    name = QNmeaSatelliteInfoSource.SimulationUpdateInterval
    one.setUpdateInterval(1)
    self.assertEqual(one.updateInterval(), 2)
    #  Qt asked the program for the least there may be.
    self.assertEqual(
        own.taken, ['setUpdateInterval', 'minimumUpdateInterval'])
    self.assertEqual(one.backendProperty(name).toInt()[0], 100)
    self.assertTrue(one.setBackendProperty(name, QVariant(7)))
    self.assertEqual(one.backendProperty(name).toInt()[0], 7)
    one.requestUpdate(1)
    self.assertEqual(wrong, [(one.Error.UpdateTimeoutError,)])
    self.assertEqual({*own.taken}, {*names})

  def test_lines(self) -> None:
    """One line read by itself."""
    from cutienator.QtPositioning import QGeoPositionInfo
    from cutienator.QtPositioning import QGeoSatelliteInfo
    from cutienator.QtPositioning import QNmeaPositionInfoSource
    from cutienator.QtPositioning import QNmeaSatelliteInfoSource
    names = 'parsePosInfoFromNmeaData', 'requestUpdate'
    own = HandedOn.handingOn(QNmeaPositionInfoSource, *names)
    one = own(QNmeaPositionInfoSource.UpdateMode.SimulationMode)
    for data in (PLACES[2], QByteArrayView(PLACES[2])):
      with self.subTest(data=type(data).__name__):
        info = QGeoPositionInfo()
        self.assertEqual(
            one.parsePosInfoFromNmeaData(data, info), (True, True))
        self.assertAlmostEqual(
            info.coordinate().latitude(), 56.15 + 2 / 600000, 9)
        self.assertEqual(
            one.parsePosInfoFromNmeaData(type(data)(b'no line'), info)[0],
            False)
    wrong = self.listen(one.errorOccurred)
    one.requestUpdate(1)
    self.assertEqual(wrong, [(one.Error.UpdateTimeoutError,)])
    self.assertEqual({*own.taken}, {*names})
    other = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.SimulationMode)
    system, used = other.parseSatellitesInUseFromNmea(
        QByteArrayView(USED), QList[int]())
    self.assertEqual((system, [*used]),
                     (QGeoSatelliteInfo.SatelliteSystem.GPS, [3, 7]))
    system, used = other.parseSatellitesInUseFromNmea(
        QByteArrayView(b'no line'), QList[int]([5]))
    self.assertEqual(system, QGeoSatelliteInfo.SatelliteSystem.Undefined)

  def test_default(self) -> None:
    """The source Qt would take by itself is one of those there are, or
    none; with a file to read there is one at least."""
    from cutienator.QtPositioning import QGeoPositionInfoSource
    from cutienator.QtPositioning import QGeoSatelliteInfoSource
    given = self.written(SEEN, USED, *PLACES)
    for kind in (QGeoPositionInfoSource, QGeoSatelliteInfoSource):
      for args in ((), (given,)):
        with self.subTest(kind=kind.__name__, args=len(args)):
          keeper = QObject()
          one = kind.createDefaultSource(*args, keeper)
          if args and 'nmea' in [*kind.availableSources()]:
            self.assertIsNotNone(one)
          if one is not None:
            self.assertIn(one.sourceName(), [*kind.availableSources()])
            self.assertIs(one.parent(), keeper)
            self.assertIsInstance(one, kind)

  def test_areas(self) -> None:
    """Qt's watcher of areas goes by a source of places, and tells of an
    area one came into."""
    from cutienator.QtPositioning import QGeoAreaMonitorInfo
    from cutienator.QtPositioning import QGeoAreaMonitorSource, QGeoCircle
    from cutienator.QtPositioning import QGeoCoordinate
    from cutienator.QtPositioning import QGeoPositionInfoSource
    if 'positionpoll' not in [*QGeoAreaMonitorSource.availableSources()]:
      self.skipTest('the watcher is not here')
    places = self.source(QGeoPositionInfoSource, *PLACES)
    one = QGeoAreaMonitorSource.createSource(
        'positionpoll', places.parent())
    one.setPositionInfoSource(places)
    self.assertIs(one.positionInfoSource(), places)
    self.assertEqual(one.supportedAreaMonitorFeatures(),
                     one.AreaMonitorFeatures(0))
    self.assertEqual([*one.activeMonitors()], [])
    self.assertFalse(one.startMonitoring(QGeoAreaMonitorInfo('no area')))
    home, away = QGeoAreaMonitorInfo('home'), QGeoAreaMonitorInfo('away')
    home.setArea(QGeoCircle(QGeoCoordinate(56.15, 10.2), 5000.))
    away.setArea(QGeoCircle(QGeoCoordinate(-30., 10.2), 5000.))
    self.assertNotEqual(home.identifier(), away.identifier())
    self.assertEqual(QGeoAreaMonitorInfo(home).identifier(),
                     home.identifier())
    self.assertEqual(len(home.identifier()), 38)
    self.assertTrue(one.startMonitoring(home))
    self.assertTrue(one.startMonitoring(away))
    self.assertEqual(one.error(), one.Error.NoError)
    self.assertEqual(sorted(each.name() for each in one.activeMonitors()),
                     ['away', 'home'])
    near = one.activeMonitors(
        QGeoCircle(QGeoCoordinate(56.15, 10.2), 1000.))
    self.assertEqual([each.name() for each in near], ['home'])
    self.assertFalse(one.setBackendProperty('none', QVariant(1)))
    self.assertFalse(one.backendProperty('none').isValid())
    entered = self.listen(one.areaEntered)
    self.until(lambda: entered)
    self.assertEqual(entered[0][0].name(), 'home')
    self.assertTrue(one.stopMonitoring(home))
    self.assertFalse(one.stopMonitoring(home))
    self.assertEqual([each.name() for each in one.activeMonitors()],
                     ['away'])

  def test_factory_of_a_program(self) -> None:
    """A factory of a program makes the sources of a program."""
    from cutienator.QtPositioning import QGeoPositionInfoSourceFactory
    from cutienator.QtPositioning import QNmeaPositionInfoSource

    class Own(QGeoPositionInfoSourceFactory):
      """Makes one of the three."""

      def positionInfoSource(self, parent: Any, given: Any) -> Any:
        """Reads lines."""
        out = QNmeaPositionInfoSource(
            QNmeaPositionInfoSource.UpdateMode.SimulationMode, parent)
        out.setUserEquivalentRangeError(given['error'].toDouble()[0])
        return out

      def satelliteInfoSource(self, parent: Any, given: Any) -> Any:
        """None."""
        return None

      def areaMonitor(self, parent: Any, given: Any) -> Any:
        """None."""
        return None

    one, keeper = Own(), QObject()
    given = QMap[str, QVariant]({'error': QVariant(2.5)})
    made = one.positionInfoSource(keeper, given)
    self.assertEqual(made.userEquivalentRangeError(), 2.5)
    self.assertIs(made.parent(), keeper)
    self.assertIsNone(one.satelliteInfoSource(keeper, given))
    self.assertIsNone(one.areaMonitor(keeper, given))

  def said(self, value: Any) -> str:
    """Gives what a value writes into a QDebug, which is the same where its
    own operator is asked as where the line finds it."""
    both = []
    for write in (lambda line: line << value, value.__rlshift__):
      data = QBuffer()
      data.open(QIODevice.OpenModeFlag.WriteOnly)
      out = QDebug(data)
      write(out)
      del out
      both.append(bytes(data.data()).decode())
    self.assertEqual(both[0], both[1])
    return both[0]

  def test_said(self) -> None:
    """What places say of themselves, word for word as Qt writes it."""
    from cutienator.QtPositioning import QGeoAreaMonitorInfo, QGeoCircle
    from cutienator.QtPositioning import QGeoCoordinate, QGeoPositionInfo
    from cutienator.QtPositioning import QGeoSatelliteInfo, QGeoShape
    at = QGeoCoordinate(56.15, 10.2, 7.)
    self.assertEqual(self.said(at).strip(), 'QGeoCoordinate(56.15, 10.2, 7)')
    self.assertEqual(
        self.said(QGeoCoordinate()).strip(), 'QGeoCoordinate(?, ?)')
    info = QGeoPositionInfo(at, self.time())
    info.setAttribute(info.Attribute.Direction, 90.)
    words = self.said(info)
    self.assertTrue(words.startswith('QGeoPositionInfo(QDateTime('))
    self.assertIn('QGeoCoordinate(56.15, 10.2, 7), Direction=90)', words)
    self.assertIn('QGeoSatelliteInfo(system=', self.said(self.star()))
    self.assertIn('satId=7, signal-strength=33, Elevation=45)',
                  self.said(self.star()))
    circle = QGeoCircle(at, 50.)
    self.assertEqual(self.said(QGeoShape()).strip(), 'QGeoShape(Unknown)')
    self.assertEqual(
        self.said(QGeoShape(circle)).strip(),
        'QGeoShape(Circle, center=(%s), radius=50)' % at.toString())
    home = QGeoAreaMonitorInfo('home')
    home.setArea(circle)
    self.assertTrue(self.said(home).startswith(
        'QGeoAreaMonitorInfo("home", QGeoShape(Circle, center=('))
    self.assertIn('persistent: false', self.said(home))
    self.assertIsInstance(QGeoSatelliteInfo(), QGeoSatelliteInfo)

  @staticmethod
  def time() -> QDateTime:
    """Gives a time."""
    return QDateTime(QDate(2026, 12, 25), QTime(12, 0, 1), QTimeZone.utc())

  @staticmethod
  def star() -> Any:
    """Gives a satellite."""
    from cutienator.QtPositioning import QGeoSatelliteInfo
    one = QGeoSatelliteInfo()
    one.setSatelliteSystem(one.SatelliteSystem.GPS)
    one.setSatelliteIdentifier(7)
    one.setSignalStrength(33)
    one.setAttribute(one.Attribute.Elevation, 45.)
    return one

  def test_streams(self) -> None:
    """Each kind of place goes into a stream, and comes out the same."""
    from cutienator.QtPositioning import QGeoAreaMonitorInfo, QGeoCircle
    from cutienator.QtPositioning import QGeoCoordinate, QGeoPath
    from cutienator.QtPositioning import QGeoPolygon, QGeoPositionInfo
    from cutienator.QtPositioning import QGeoRectangle, QGeoShape
    points = [QGeoCoordinate(1., 2.), QGeoCoordinate(3., 4.),
              QGeoCoordinate(5., 2.)]
    home = QGeoAreaMonitorInfo('home')
    home.setArea(QGeoCircle(points[0], 50.))
    values = [
        points[1], QGeoPositionInfo(points[2], self.time()), self.star(),
        QGeoShape(QGeoCircle(points[0], 9.)), QGeoCircle(points[1], 8.),
        QGeoRectangle(points[1], 2., 1.), QGeoPath(points, 3.),
        QGeoPolygon(points), home]  # type: List[Any]
    for value in values:
      kind = type(value)
      with self.subTest(kind=kind.__name__):
        data, again = QByteArray(), QByteArray()
        out = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
        self.assertIs(out << value, out)
        self.assertGreater(len(data), 0)
        #  The operator of the value itself writes the same.
        out = QDataStream(again, QIODevice.OpenModeFlag.WriteOnly)
        self.assertIs(value.__rlshift__(out), out)
        self.assertEqual(again, data)
        read, other = QDataStream(data), kind()
        self.assertNotEqual(other, value)
        read >> other
        self.assertTrue(read.atEnd())
        self.assertEqual(other, value)

  def test_holes(self) -> None:
    """A field with holes in it."""
    from cutienator.QtPositioning import QGeoCoordinate, QGeoPolygon
    outer = [QGeoCoordinate(*each) for each in
             ((0., 0.), (0., 9.), (9., 9.), (9., 0.))]
    holes = [[QGeoCoordinate(*each) for each in rows] for rows in (
        ((1., 1.), (1., 2.), (2., 2.)), ((5., 5.), (5., 6.), (6., 6.)))]
    one = QGeoPolygon(outer)
    for each in holes:
      one.addHole(QList[QGeoCoordinate](each))
    self.assertEqual(one.holesCount(), 2)
    for at, wanted in enumerate(holes):
      self.assertEqual([*one.holePath(at)], wanted)
      self.assertEqual(
          [each.value() for each in one.hole(at)], wanted)
