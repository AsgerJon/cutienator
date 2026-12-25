"""
TestFromALog reads places from the lines a receiver of satellites has
written, and asks no receiver of the machine. By hand: Charon leaves what
works on devices to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBuffer, QCoreApplication, QDateTime
from cutienator.QtCore import QEventLoop, QIODevice, Qt, QTimer
from cutienator.QtPositioning import QGeoPositionInfo
from cutienator.QtPositioning import QGeoPositionInfoSource
from cutienator.QtPositioning import QGeoSatelliteInfo
from cutienator.QtPositioning import QNmeaPositionInfoSource
from cutienator.QtPositioning import QNmeaSatelliteInfoSource


def line(words: str) -> bytes:
  """Gives a line of a receiver, with the sum that ends it."""
  total = 0
  for each in words.encode():
    total ^= each
  return b'$%s*%02X\r\n' % (words.encode(), total)


PLACES = [
    line('GPRMC,12000%d.000,A,5609.000%d,N,01012.0000,E,1.0,90.0,251226,,,A'
         % (at, at)) for at in range(3)]


class TestFromALog(BaseTest):
  """QNmeaPositionInfoSource, QNmeaSatelliteInfoSource and
  QGeoPositionInfoSource."""

  @classmethod
  def setUpClass(cls) -> None:
    """The lines are read with a timer, which needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def device(lines: List[bytes]) -> QBuffer:
    """Gives a device that has these lines."""
    one = QBuffer()
    one.setData(b''.join(lines))
    one.open(QIODevice.OpenModeFlag.ReadOnly)
    return one

  def test_places(self) -> None:
    """One after another, each with its time."""
    mode = QNmeaPositionInfoSource.UpdateMode.SimulationMode
    one, got, loop = QNmeaPositionInfoSource(mode), [], QEventLoop()
    self.assertEqual(one.updateMode(), mode)
    device = self.device(PLACES)
    one.setDevice(device)
    self.assertIs(one.device(), device)
    self.assertFalse(one.lastKnownPosition().isValid())
    self.assertEqual(
        one.supportedPositioningMethods(),
        QGeoPositionInfoSource.PositioningMethod.SatellitePositioningMethods)

    def take(info: QGeoPositionInfo) -> None:
      """Notes a place."""
      got.append(info)
      if len(got) == 3:
        loop.quit()

    one.positionUpdated.connect(take)
    QTimer.singleShot(30000, loop.quit)
    one.startUpdates()
    loop.exec()
    one.stopUpdates()
    self.assertEqual(len(got), 3)
    for at, info in enumerate(got):
      place = info.coordinate()
      self.assertAlmostEqual(place.latitude(), 56.15 + at / 600000, 9)
      self.assertAlmostEqual(place.longitude(), 10.2, 9)
      self.assertEqual(
          info.timestamp().toString(Qt.DateFormat.ISODate),
          '2026-12-25T12:00:0%dZ' % at)
      kind = QGeoPositionInfo.Attribute
      self.assertEqual(info.attribute(kind.Direction), 90.0)
      self.assertAlmostEqual(info.attribute(kind.GroundSpeed), .5144, 3)
    self.assertEqual(one.lastKnownPosition().coordinate(),
                     got[-1].coordinate())
    self.assertIsInstance(got[0].timestamp(), QDateTime)

  def test_what_is_set(self) -> None:
    """How often, and how exact."""
    one = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.RealTimeMode)
    one.setUserEquivalentRangeError(5.0)
    self.assertEqual(one.userEquivalentRangeError(), 5.0)
    one.setUpdateInterval(1500)
    self.assertEqual(one.updateInterval(), 1500)
    self.assertGreater(one.minimumUpdateInterval(), 0)
    #  So in C++ too, as long as it has read nothing.
    self.assertEqual(
        one.error(), QGeoPositionInfoSource.Error.UnknownSourceError)

  def test_sources_there_are(self) -> None:
    """By name, and a name nobody has."""
    names = [*QGeoPositionInfoSource.availableSources()]
    self.assertEqual(len({*names}), len(names))
    self.assertIsNone(QGeoPositionInfoSource.createSource('hay', None))

  def test_satellites(self) -> None:
    """Which are seen, and how strong."""
    mode = QNmeaSatelliteInfoSource.UpdateMode.SimulationMode
    one, got, loop = QNmeaSatelliteInfoSource(mode), [], QEventLoop()
    device = self.device([
        line('GPGSV,1,1,02,03,45,120,40,07,10,300,25'), *PLACES])
    one.setDevice(device)

    def take(found: list) -> None:
      """Notes what is seen."""
      if len(found):
        got.append(found)
        loop.quit()

    one.satellitesInViewUpdated.connect(take)
    QTimer.singleShot(30000, loop.quit)
    one.startUpdates()
    loop.exec()
    one.stopUpdates()
    seen = {each.satelliteIdentifier(): each for each in got[0]}
    self.assertEqual(sorted(seen), [3, 7])
    self.assertEqual(seen[3].signalStrength(), 40)
    self.assertEqual(
        seen[3].attribute(QGeoSatelliteInfo.Attribute.Elevation), 45.0)
    self.assertEqual(
        seen[7].attribute(QGeoSatelliteInfo.Attribute.Azimuth), 300.0)
    self.assertEqual(seen[7].satelliteSystem(),
                     QGeoSatelliteInfo.SatelliteSystem.GPS)
