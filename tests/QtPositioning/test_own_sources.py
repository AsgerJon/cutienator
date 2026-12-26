"""
TestOwnSources has a program tell where it is, which satellites it sees and
which area it enters. By hand: Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QDateTime, QList, QMap
from cutienator.QtCore import QVariant

from tests.kept_test import KeptTest


class TestOwnSources(KeptTest):
  """QGeoPositionInfoSource and its two like it."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    if 'QtPositioning' not in Rituals.getInstalledParts():
      raise SkipTest('QtPositioning is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def place(north: float) -> Any:
    """Gives where one is now."""
    from cutienator.QtPositioning import QGeoCoordinate, QGeoPositionInfo
    return QGeoPositionInfo(
        QGeoCoordinate(north, 12.5), QDateTime.currentDateTimeUtc())

  def test_position(self) -> None:
    """Where one is."""
    from cutienator.QtPositioning import QGeoPositionInfoSource
    place, ways = self.place, QGeoPositionInfoSource.PositioningMethod
    errors = QGeoPositionInfoSource.Error

    class Own(QGeoPositionInfoSource):
      """Is always at one place."""

      asked = ()

      def lastKnownPosition(self, fromSatellites: bool = False) -> Any:
        """The place."""
        self.asked += (('last', fromSatellites),)
        return place(55.5)

      def supportedPositioningMethods(self) -> Any:
        """Satellites."""
        return ways.SatellitePositioningMethods

      def minimumUpdateInterval(self) -> int:
        """Not oftener than that."""
        return 100

      def error(self) -> Any:
        """None."""
        return errors.NoError

      def startUpdates(self) -> None:
        """Tells of it."""
        self.positionUpdated.emit(place(55.5))

      def stopUpdates(self) -> None:
        """Stops."""
        self.asked += ('stop',)

      def requestUpdate(self, timeout: int = 0) -> None:
        """Too late."""
        self.asked += (('request', timeout),)
        self.errorOccurred.emit(errors.UpdateTimeoutError)

    one, told = Own(None), []
    one.positionUpdated.connect(
        lambda info: told.append(info.coordinate().latitude()))
    one.errorOccurred.connect(told.append)
    one.startUpdates()
    one.requestUpdate(50)
    one.stopUpdates()
    self.assertEqual(told, [55.5, errors.UpdateTimeoutError])
    self.assertEqual(one.asked, (('request', 50), 'stop'))
    self.assertEqual(
        one.lastKnownPosition(True).coordinate().longitude(), 12.5)
    #  Qt keeps these two itself.
    one.setUpdateInterval(250)
    self.assertEqual(one.updateInterval(), 250)
    one.setPreferredPositioningMethods(ways.SatellitePositioningMethods)
    self.assertEqual(one.preferredPositioningMethods(),
                     ways.SatellitePositioningMethods)
    self.assertEqual(one.sourceName(), '')
    self.assertFalse(one.setBackendProperty('none', QVariant(1)))
    self.assertFalse(one.backendProperty('none').isValid())

  def test_satellites(self) -> None:
    """What one sees above."""
    from cutienator.QtPositioning import QGeoSatelliteInfo
    from cutienator.QtPositioning import QGeoSatelliteInfoSource
    errors = QGeoSatelliteInfoSource.Error
    star = QGeoSatelliteInfo()
    star.setSatelliteIdentifier(7)
    star.setSignalStrength(33)

    class Own(QGeoSatelliteInfoSource):
      """Sees one."""

      def minimumUpdateInterval(self) -> int:
        """Not oftener than that."""
        return 100

      def error(self) -> Any:
        """None."""
        return errors.NoError

      def startUpdates(self) -> None:
        """Tells of it."""
        stars = QList[QGeoSatelliteInfo]([star])
        self.satellitesInViewUpdated.emit(stars)
        self.satellitesInUseUpdated.emit(QList[QGeoSatelliteInfo]())

      def stopUpdates(self) -> None:
        """Stops."""

      def requestUpdate(self, timeout: int = 0) -> None:
        """Too late."""
        self.errorOccurred.emit(errors.UpdateTimeoutError)

    one, told = Own(None), []
    one.satellitesInViewUpdated.connect(lambda stars: told.append(
        [each.satelliteIdentifier() for each in stars]))
    one.satellitesInUseUpdated.connect(lambda stars: told.append(len(stars)))
    one.errorOccurred.connect(told.append)
    one.startUpdates()
    one.requestUpdate()
    one.stopUpdates()
    self.assertEqual(told, [[7], 0, errors.UpdateTimeoutError])
    one.setUpdateInterval(300)
    self.assertEqual(one.updateInterval(), 300)
    self.assertEqual(one.sourceName(), '')
    self.assertFalse(one.setBackendProperty('none', QVariant(1)))
    self.assertFalse(one.backendProperty('none').isValid())

  def test_area(self) -> None:
    """Which area one comes into, and leaves."""
    from cutienator.QtPositioning import QGeoAreaMonitorInfo, QGeoCircle
    from cutienator.QtPositioning import QGeoAreaMonitorSource, QGeoShape
    kinds, errors = QGeoAreaMonitorSource.AreaMonitorFeature, (
        QGeoAreaMonitorSource.Error)

    class Own(QGeoAreaMonitorSource):
      """Keeps what it is to watch."""

      held = ()

      def error(self) -> Any:
        """None."""
        return errors.NoError

      def supportedAreaMonitorFeatures(self) -> Any:
        """All."""
        return kinds.AnyAreaMonitorFeature

      def startMonitoring(self, monitor: Any) -> bool:
        """Watches one more."""
        self.held += (monitor,)
        return True

      def stopMonitoring(self, monitor: Any) -> bool:
        """Watches one less."""
        self.held = (*(each for each in self.held if each != monitor),)
        return True

      def requestUpdate(self, monitor: Any, signal: str) -> bool:
        """Cannot."""
        return False

      def activeMonitors(self, *shape: QGeoShape) -> List[Any]:
        """Those it watches."""
        return [*self.held]

    one, told = Own(None), []
    home = QGeoAreaMonitorInfo('home')
    home.setArea(QGeoCircle(self.place(55.5).coordinate(), 50.0))
    one.areaEntered.connect(
        lambda area, at: told.append((area.name(), at.isValid())))
    one.areaExited.connect(lambda area, at: told.append(area.name()))
    one.monitorExpired.connect(lambda area: told.append(('late', area)))
    one.errorOccurred.connect(told.append)
    self.assertTrue(one.startMonitoring(home))
    self.assertEqual(
        [each.name() for each in one.activeMonitors()], ['home'])
    one.areaEntered.emit(home, self.place(55.5))
    one.areaExited.emit(home, self.place(56.0))
    one.monitorExpired.emit(home)
    one.errorOccurred.emit(errors.AccessError)
    self.assertEqual(told, [
        ('home', True), 'home', ('late', home), errors.AccessError])
    self.assertFalse(one.requestUpdate(home, None))
    self.assertTrue(one.stopMonitoring(home))
    self.assertEqual([*one.activeMonitors()], [])
    self.assertEqual(one.sourceName(), '')
    self.assertFalse(one.setBackendProperty('none', QVariant(1)))
    self.assertFalse(one.backendProperty('none').isValid())

  def test_sources_of_qt(self) -> None:
    """What Qt has, by its names; none of another name."""
    from cutienator.QtPositioning import QGeoAreaMonitorSource
    from cutienator.QtPositioning import QGeoPositionInfoSource
    from cutienator.QtPositioning import QGeoSatelliteInfoSource
    for kind in (QGeoPositionInfoSource, QGeoSatelliteInfoSource,
                 QGeoAreaMonitorSource):
      with self.subTest(kind=kind.__name__):
        names = [*kind.availableSources()]
        self.assertTrue(all(isinstance(each, str) for each in names))
        self.assertIsNone(kind.createSource('no such one', None))
    given = QMap[str, QVariant]()
    for kind in (QGeoPositionInfoSource, QGeoSatelliteInfoSource):
      self.assertIsNone(kind.createSource('no such one', given, None))
