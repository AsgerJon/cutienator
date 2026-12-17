"""
TestLedgerEldritchMapping tests what Qt hands a program of the maps of a map
service: the QGeoMappingManager 'QGeoServiceProvider.mappingManager' gives,
the QGeoMapType, QGeoCameraCapabilities and QGeoCameraData it speaks of, the
QGeoMap it makes and the QGeoProjection of that. They were written by hand on
2026-12-17 (the ledger's P95). What each test expects was first seen with Qt
6.12.0. The plugin is 'itemsoverlay' everywhere, an empty map that asks
nothing of the network; 'osm' asks a server as it is made.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import math
import sys
import weakref
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QList, QLocale
from cutienator.QtCore import QMargins, QObject, QPointF, QRectF, QSize
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication, QImage, QTransform
from cutienator.QtLocation import QGeoCameraCapabilities, QGeoCameraData
from cutienator.QtLocation import QGeoMap, QGeoMappingManager, QGeoMapType
from cutienator.QtLocation import QGeoProjection, QGeoServiceProvider
from cutienator.QtPositioning import QGeoCoordinate, QGeoRectangle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple

MapStyle = QGeoMapType.MapStyle


class TestLedgerEldritchMapping(BaseTest):
  """Tests of the mapping manager and what it hands out."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, and a look for the plugin."""
    if 'QtLocation' not in Rituals.getInstalledParts():
      raise SkipTest('QtLocation is not installed here')
    cls.app = QCoreApplication.instance() or QGuiApplication(sys.argv[:1])
    if 'itemsoverlay' not in (
        *QGeoServiceProvider.availableServiceProviders(),):
      raise SkipTest("Qt's plugin 'itemsoverlay' is not installed here")

  @staticmethod
  def _start() -> Tuple[QGeoServiceProvider, QGeoMappingManager]:
    """A service and its maps."""
    provider = QGeoServiceProvider('itemsoverlay')
    return provider, provider.mappingManager()

  def _map(self, width: int = 400, height: int = 300) -> QGeoMap:
    """A map of a size, whose service the test holds."""
    provider, manager = self._start()
    self.addCleanup(lambda kept=provider: None)
    geoMap = manager.createMap(None)
    geoMap.setViewportSize(QSize(width, height))
    return geoMap

  @staticmethod
  def _settle() -> None:
    """Has Python let go of what nothing holds, and Qt remove it."""
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _type(number: int = 3, *metadata: Any) -> QGeoMapType:
    """A type of map of the test's own."""
    capabilities = QGeoCameraCapabilities()
    capabilities.setMaximumZoomLevel(7)
    return QGeoMapType(
        MapStyle.CustomMap, 'own', 'made here', True, False, number,
        b'itemsoverlay', capabilities, *metadata)

  def _assertPlace(self, place: QPointF, x: float, y: float) -> None:
    """A position, to a thousandth of a pixel."""
    self.assertAlmostEqual(place.x(), x, 3)
    self.assertAlmostEqual(place.y(), y, 3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE MANAGER  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_manager(self) -> None:
    """The manager says what the plugin is; asked again, it is the same."""
    provider, manager = self._start()
    self.assertIs(type(manager), QGeoMappingManager)
    self.assertIs(provider.mappingManager(), manager)
    self.assertEqual(manager.managerName(), 'itemsoverlay')
    self.assertGreater(manager.managerVersion(), 0)
    self.assertIs(manager.isInitialized(), True)
    self.assertIs(provider.mappingError(), QGeoServiceProvider.Error.NoError)
    manager.setLocale(QLocale('da_DK'))
    self.assertEqual(manager.locale().name(), 'da_DK')

  def test_types_of_the_plugin(self) -> None:
    """The plugin has one type, an empty map, and says how it is seen."""
    provider, manager = self._start()
    types = manager.supportedMapTypes()
    self.assertIsInstance(types, QList[QGeoMapType])
    self.assertEqual(len(types), 1)
    self.assertIs(types[0].style(), MapStyle.NoMap)
    self.assertEqual(types[0].name(), 'Empty Map')
    self.assertEqual(types[0].mapId(), 1)
    self.assertEqual(bytes(types[0].pluginName()), b'itemsoverlay')
    self.assertEqual(len(types[0].metadata()), 0)
    capabilities = types[0].cameraCapabilities()
    self.assertEqual(capabilities.maximumZoomLevel(), 30.0)
    self.assertIs(capabilities.supportsTilting(), True)
    self.assertIs(capabilities.supportsRolling(), False)
    del provider, manager
    self._settle()
    self.assertEqual(types[0].name(), 'Empty Map')

  def test_no_service(self) -> None:
    """A service Qt has no plugin for gives None, and says why."""
    provider = QGeoServiceProvider('there is none')
    self.assertIsNone(provider.mappingManager())
    self.assertIs(
        provider.mappingError(),
        QGeoServiceProvider.Error.NotSupportedError)
    self.assertTrue(provider.mappingErrorString())

  def test_signals_of_the_manager(self) -> None:
    """Both signals reach a function and can be sent by a program."""
    provider, manager = self._start()
    got = []
    manager.initialized.connect(lambda: got.append('initialized'))
    manager.supportedMapTypesChanged.connect(lambda: got.append('types'))
    QCoreApplication.processEvents()
    self.assertEqual(got, [])
    manager.initialized.emit()
    manager.supportedMapTypesChanged.emit()
    self.assertEqual(got, ['initialized', 'types'])
    self.assertIsNotNone(provider)

  def test_parent_handed_over(self) -> None:
    """Qt takes no notice of the parent, and it stays the program's."""
    _, manager = kept = self._start()
    parent = QObject()
    geoMap = manager.createMap(parent)
    self.assertIsNot(geoMap.parent(), parent)
    self.assertEqual(len(parent.children()), 0)
    held = weakref.ref(parent)
    del parent
    self._settle()
    self.assertIsNone(held())
    self.assertEqual(geoMap.mapWidth(), 256.0)
    self.assertIsNotNone(kept)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE VALUES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_capabilities(self) -> None:
    """Each thing set is given back, as Qt holds it."""
    one = QGeoCameraCapabilities()
    self.assertIs(one.isValid(), False)
    one.setTileSize(512)
    one.setTileSize(0)
    self.assertEqual(one.tileSize(), 512)
    self.assertIs(one.isValid(), False)
    one.setMinimumZoomLevel(1)
    one.setMaximumZoomLevel(20.5)
    self.assertIs(one.isValid(), True)
    self.assertEqual(one.minimumZoomLevel(), 1.0)
    self.assertEqual(one.maximumZoomLevel(), 20.5)
    self.assertAlmostEqual(one.minimumZoomLevelAt256(), 2.0)
    self.assertAlmostEqual(one.maximumZoomLevelAt256(), 21.5)
    one.setMinimumTilt(3)
    one.setMaximumTilt(80)
    self.assertEqual((one.minimumTilt(), one.maximumTilt()), (3.0, 80.0))
    self.assertEqual(one.minimumFieldOfView(), 45.0)
    one.setMinimumFieldOfView(-5)
    one.setMaximumFieldOfView(500)
    self.assertEqual(one.minimumFieldOfView(), 1.0)
    self.assertEqual(one.maximumFieldOfView(), 179.0)
    for name in ('supportsBearing', 'supportsRolling', 'supportsTilting',
                 'overzoomEnabled'):
      with self.subTest(name=name):
        self.assertIs(getattr(one, name)(), False)
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(True)
        self.assertIs(getattr(one, name)(), True)

  def test_camera_data(self) -> None:
    """Each thing set is given back, and the center is a copy."""
    one = QGeoCameraData()
    self.assertEqual(one.fieldOfView(), 45.0)
    self.assertEqual(one.center().latitude(), 0.0)
    for name in ('bearing', 'tilt', 'roll', 'fieldOfView', 'zoomLevel'):
      with self.subTest(name=name):
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(7.5)
        self.assertEqual(getattr(one, name)(), 7.5)
    one.setCenter(QGeoCoordinate(1, 2))
    one.center().setLatitude(80)
    self.assertEqual(one.center().latitude(), 1.0)

  def test_copies(self) -> None:
    """A copy equals what it is made of, and goes its own way after."""
    capabilities, data = QGeoCameraCapabilities(), QGeoCameraData()
    for one, name in ((capabilities, 'setTileSize'), (data, 'setTilt')):
      cls = type(one)
      with self.subTest(cls=cls.__name__):
        for other in (cls(one), copy.copy(one), copy.deepcopy(one)):
          self.assertIsNot(other, one)
          self.assertTrue(other == one)
          self.assertFalse(other != one)
        getattr(other, name)(64)
        self.assertFalse(other == one)
        self.assertTrue(other != one)
        self.assertFalse(one == 3)
        self.assertFalse(one == None)  # noqa: E711

  def test_map_type_made(self) -> None:
    """A type made with everything says everything again."""
    one = self._type(3, {'a': QVariant(1)})
    self.assertIs(one.style(), MapStyle.CustomMap)
    self.assertEqual((one.name(), one.description()), ('own', 'made here'))
    self.assertEqual((one.mobile(), one.night()), (True, False))
    self.assertEqual(one.mapId(), 3)
    self.assertEqual(one.cameraCapabilities().maximumZoomLevel(), 7.0)
    self.assertEqual(one.metadata()['a'].value(), 1)
    self.assertEqual(len(self._type(3).metadata()), 0)
    self.assertTrue(one == copy.copy(one))
    self.assertTrue(one != self._type(3))
    empty = QGeoMapType()
    self.assertIs(empty.style(), MapStyle.NoMap)
    self.assertEqual((empty.name(), empty.mapId()), ('', 0))

  def test_map_type_refused(self) -> None:
    """A number below 0 ended the program as a map was given the type."""
    for number in (-1, -2 ** 31):
      with self.subTest(number=number):
        with self.assertRaises(ValueError) as caught:
          self._type(number)
        self.assertIn('%d' % number, str(caught.exception))
    with self.assertRaises(DispatchException):
      QGeoMapType(MapStyle.StreetMap, 'a', 'b', True, True, 1, b'', None)

  def test_list_of_types(self) -> None:
    """A list of Python is made into Qt's, whose elements are copies."""
    many = QList[QGeoMapType]([self._type(1), self._type(2)])
    many.append(self._type(5))
    del many[0]
    self.assertEqual([one.mapId() for one in many], [2, 5])
    self.assertTrue(self._type(5) in many)
    self.assertFalse(self._type(1) in many)

  def test_members(self) -> None:
    """The numbers of the members are those of Qt."""
    self.assertEqual(len(MapStyle), 12)
    self.assertEqual(MapStyle.CycleMap.value, 10)
    self.assertEqual(MapStyle.CustomMap.value, 100)
    self.assertEqual(QGeoMap.ItemType.CustomMapItem.value, 0x8000)
    self.assertEqual(QGeoMap.Capability.SupportsVisibleArea.value, 0x10)
    self.assertIs(QGeoMap.Capabilities, QGeoMap.Capability)
    self.assertIs(QGeoMap.ItemTypes, QGeoMap.ItemType)
    self.assertEqual(QGeoProjection.Datum.DatumSphere.value, 2)
    self.assertEqual(
        QGeoProjection.ProjectionGroup.ProjectionPseudoconic.value, 6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE MAP  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_map(self) -> None:
    """A map says what size it has, what it can do and how it is seen."""
    geoMap = self._map()
    self.assertIs(type(geoMap), QGeoMap)
    self.assertEqual(geoMap.viewportSize(), QSize(400, 300))
    self.assertEqual(geoMap.viewportWidth(), 400)
    self.assertEqual(geoMap.viewportHeight(), 300)
    self.assertAlmostEqual(geoMap.minimumZoom(), math.log2(400 / 256))
    self.assertEqual((geoMap.mapWidth(), geoMap.mapHeight()), (256.0, 256.0))
    can = QGeoMap.Capability
    self.assertIn(can.SupportsSetBearing, geoMap.capabilities())
    self.assertNotIn(can.SupportsVisibleArea, geoMap.capabilities())
    self.assertIs(
        geoMap.supportedMapItemTypes(), QGeoMap.ItemType.NoItem)
    self.assertIn('copyright', geoMap.copyrightsStyleSheet())
    self.assertEqual(geoMap.cameraData().zoomLevel(), 0.0)
    self.assertEqual(geoMap.cameraCapabilities().maximumTilt(), 89.0)
    self.assertIs(geoMap.visibleRegion().isValid(), True)
    self.assertIs(geoMap.handleEvent(QEvent(QEvent.Type.User)), False)
    self.assertIs(geoMap.fitViewportToGeoRectangle(
        QGeoRectangle(QGeoCoordinate(57, 8), QGeoCoordinate(54, 13)),
        QMargins(1, 1, 1, 1)), False)
    geoMap.setAcceptedGestures(True, True, False, False, True)
    geoMap.setCopyrightVisible(False)
    geoMap.prefetchData()
    geoMap.clearData()

  def test_active_map_type(self) -> None:
    """A map takes a type of the plugin and one of the program."""
    geoMap = self._map()
    self.assertEqual(geoMap.activeMapType().mapId(), 0)
    for number in (1, 0, 2, 2 ** 31 - 1):
      with self.subTest(number=number):
        geoMap.setActiveMapType(self._type(number))
        self.assertEqual(geoMap.activeMapType().mapId(), number)
        self.assertEqual(
            geoMap.cameraCapabilities().maximumZoomLevel(), 30.0)

  def test_map_moved(self) -> None:
    """A place is put at a point, within the latitudes last asked for."""
    geoMap, middle = self._map(), QPointF(200, 150)
    place = QGeoCoordinate(55.7, 12.6)
    self.assertIs(geoMap.anchorCoordinateToPoint(place, middle), True)
    self.assertAlmostEqual(geoMap.cameraData().center().longitude(), 12.6)
    self.assertAlmostEqual(geoMap.cameraData().center().latitude(), 0.0)
    self.assertIs(geoMap.anchorCoordinateToPoint(place, middle), False)
    data = geoMap.cameraData()
    data.setZoomLevel(4)
    north = geoMap.maximumCenterLatitudeAtZoom(data)
    self.assertAlmostEqual(
        geoMap.minimumCenterLatitudeAtZoom(data), -north)
    self.assertTrue(80 < north < 90)
    self.assertIs(geoMap.anchorCoordinateToPoint(place, middle), True)
    self.assertAlmostEqual(geoMap.cameraData().center().latitude(), 55.7)

  def test_map_turned(self) -> None:
    """The map turns around a place, which stays where it is."""
    geoMap, place = self._map(), QGeoCoordinate(20, 30)
    before = geoMap.geoProjection().coordinateToItemPosition(place)
    self.assertIs(geoMap.setBearing(90, place), True)
    self.assertEqual(geoMap.cameraData().bearing(), 90.0)
    after = geoMap.geoProjection().coordinateToItemPosition(place)
    self._assertPlace(after, before.x(), before.y())

  def test_visible_area(self) -> None:
    """The middle of the map is the middle of the part nothing covers."""
    geoMap = self._map()
    self.assertIs(geoMap.visibleArea().isEmpty(), True)
    geoMap.setVisibleArea(QRectF(100, 0, 900, 300))
    self.assertEqual(geoMap.visibleArea(), QRectF(100, 0, 300, 300))
    at = geoMap.geoProjection().coordinateToItemPosition(
        geoMap.cameraData().center())
    self.assertTrue(249 < at.x() < 251)

  def test_signals_of_the_map(self) -> None:
    """Each change is told, and a program can send each signal."""
    geoMap, got = self._map(), []
    for name in ('cameraDataChanged', 'sgNodeChanged',
                 'activeMapTypeChanged', 'cameraCapabilitiesChanged',
                 'copyrightsImageChanged', 'copyrightsChanged',
                 'copyrightsStyleSheetChanged', 'visibleAreaChanged'):
      getattr(geoMap, name).connect(
          lambda *args, name=name: got.append((name, *args)))
    geoMap.setActiveMapType(self._type(2))
    geoMap.setVisibleArea(QRectF(10, 0, 100, 300))
    self.assertEqual([name for name, *_ in got], [
        'activeMapTypeChanged', 'sgNodeChanged', 'visibleAreaChanged'])
    got.clear()
    geoMap.anchorCoordinateToPoint(QGeoCoordinate(0, 9), QPointF(200, 150))
    name, data = got.pop()
    self.assertEqual(name, 'cameraDataChanged')
    self.assertIsInstance(data, QGeoCameraData)
    self.assertTrue(data == geoMap.cameraData())
    image = QImage(4, 3, QImage.Format.Format_RGB32)
    for name, given in (
        ('copyrightsChanged', '<b>mine</b>'),
        ('copyrightsStyleSheetChanged', 'a {}'),
        ('copyrightsImageChanged', image),
        ('cameraCapabilitiesChanged', QGeoCameraCapabilities()),
        ('cameraDataChanged', data)):
      with self.subTest(name=name):
        getattr(geoMap, name).emit(given)
        self.assertEqual(got[-1][0], name)
        self.assertIs(type(got[-1][1]), type(given))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE PROJECTION # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_projection(self) -> None:
    """A place is turned into a position, and back."""
    geoMap = self._map()
    one = geoMap.geoProjection()
    self.assertIs(geoMap.geoProjection(), one)
    kinds = QGeoProjection
    self.assertIs(
        one.projectionType(), kinds.ProjectionType.ProjectionWebMercator)
    self.assertIs(one.datum(), kinds.Datum.DatumWGS84)
    self.assertIs(
        one.projectionGroup(), kinds.ProjectionGroup.ProjectionCylindrical)
    self.assertAlmostEqual(one.minimumZoom(), geoMap.minimumZoom())
    self.assertTrue(one.cameraData() == geoMap.cameraData())
    self.assertTrue(one.visibleRegion() == geoMap.visibleRegion())
    data = geoMap.cameraData()
    self.assertEqual(one.maximumCenterLatitudeAtZoom(data),
                     geoMap.maximumCenterLatitudeAtZoom(data))
    self.assertEqual(one.minimumCenterLatitudeAtZoom(data),
                     geoMap.minimumCenterLatitudeAtZoom(data))
    self._assertPlace(
        one.coordinateToItemPosition(QGeoCoordinate(0, 0)), 200, 150)
    place = QGeoCoordinate(55.7, 12.6)
    back = one.itemPositionToCoordinate(one.coordinateToItemPosition(place))
    self.assertAlmostEqual(back.latitude(), 55.7)
    self.assertAlmostEqual(back.longitude(), 12.6)
    middle = one.anchorCoordinateToPoint(place, QPointF(200, 150))
    self.assertAlmostEqual(middle.longitude(), 12.6)
    self.assertAlmostEqual(geoMap.cameraData().center().longitude(), 0.0)

  def test_outside_of_the_viewport(self) -> None:
    """What is not seen has no position, unless it is asked for."""
    one = self._map().geoProjection()
    outside = QPointF(-50, 10)
    self.assertIs(one.itemPositionToCoordinate(outside).isValid(), False)
    self.assertIs(
        one.itemPositionToCoordinate(outside, False).isValid(), True)
    for place in (QGeoCoordinate(), QGeoCoordinate(-89, 0)):
      with self.subTest(valid=place.isValid()):
        at = one.coordinateToItemPosition(place)
        self.assertTrue(math.isnan(at.x()) and math.isnan(at.y()))
    at = one.coordinateToItemPosition(QGeoCoordinate(-89, 0), False)
    self.assertFalse(math.isnan(at.x()))

  def test_matrices(self) -> None:
    """The matrices turn places, as Mercator counts them, into positions."""
    geoMap = self._map()
    one = geoMap.geoProjection()
    east, south, height = one.centerMercator()
    self.assertEqual((east, south, height), (0.5, 0.5, 0.0))
    self._assertPlace(
        one.projectionTransformation().map(QPointF(0.5, 0.5)), 200, 150)
    self._assertPlace(one.projectionTransformation_centered().map(
        QPointF(0.1, 0)), 225.6, 150)
    geoMap.setItemToWindowTransform(QTransform.fromTranslate(5, 7))
    self.assertEqual(one.itemToWindowTransform().dx(), 5.0)
    self._assertPlace(one.qsgTransform().map(QPointF(0.1, 0)), 230.6, 157)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS REFUSED  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_eldritch(self) -> None:
    """A program makes none of the three, and removes no manager."""
    for cls in (QGeoMappingManager, QGeoMap, QGeoProjection):
      with self.subTest(cls=cls.__name__):
        self.assertRaises(EldritchError, cls)
    _, manager = kept = self._start()
    self.assertRaises(RuntimeError, manager.deleteLater)
    self.assertRaises(RuntimeError, manager.setParent, QObject())
    self.assertIsNotNone(kept)

  def test_none_refused(self) -> None:
    """None is taken where Qt does not look at it, and nowhere else."""
    _, manager = kept = self._start()
    geoMap = manager.createMap(None)
    one = geoMap.geoProjection()
    for owner, name in (
        (manager, 'setLocale'), (geoMap, 'setViewportSize'),
        (geoMap, 'setActiveMapType'), (geoMap, 'setVisibleArea'),
        (geoMap, 'setItemToWindowTransform'), (geoMap, 'handleEvent'),
        (geoMap, 'maximumCenterLatitudeAtZoom'),
        (one, 'itemPositionToCoordinate'),
        (one, 'coordinateToItemPosition'),
        (one, 'minimumCenterLatitudeAtZoom')):
      with self.subTest(name=name):
        self.assertRaises(DispatchException, getattr(owner, name), None)
    self.assertIsNotNone(kept)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHO HOLDS WHAT # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_gone_with_the_service(self) -> None:
    """All goes as the service does, and as its settings change."""
    for how in ('let go of', 'setParameters', 'setAllowExperimental'):
      with self.subTest(how=how):
        provider, manager = self._start()
        geoMap = manager.createMap(None)
        one, types = geoMap.geoProjection(), manager.supportedMapTypes()
        if how == 'let go of':
          del provider
        elif how == 'setParameters':
          provider.setParameters({})
        else:
          provider.setAllowExperimental(True)
        self._settle()
        self.assertRaises(RuntimeError, manager.managerName)
        self.assertRaises(RuntimeError, manager.createMap, None)
        self.assertRaises(RuntimeError, geoMap.mapWidth)
        self.assertRaises(RuntimeError, geoMap.setActiveMapType, types[0])
        self.assertRaises(RuntimeError, one.minimumZoom)
        if how != 'let go of':
          self.assertIsNot(provider.mappingManager(), manager)
          self.assertEqual(
              provider.mappingManager().managerName(), 'itemsoverlay')

  def test_map_removed_alone(self) -> None:
    """A program may remove a map, and the manager makes another."""
    _, manager = kept = self._start()
    geoMap = manager.createMap(None)
    one = geoMap.geoProjection()
    geoMap.deleteLater()
    self._settle()
    self.assertRaises(RuntimeError, geoMap.mapWidth)
    self.assertRaises(RuntimeError, one.datum)
    self.assertEqual(manager.createMap(None).mapWidth(), 256.0)
    self.assertIsNotNone(kept)

  def test_map_kept_by_the_plugin(self) -> None:
    """The plugin holds its map, and the cute side is found again."""
    provider, manager = self._start()
    geoMap = manager.createMap(None)
    plugin, held = geoMap.parent(), weakref.ref(geoMap)
    del geoMap
    gc.collect()
    self.assertIs(plugin.children()[0], held())
    self.assertIsNotNone(provider)

  def test_map_without_a_parent(self) -> None:
    """A map the plugin does not hold, as one of 'osm', is Python's own."""
    _, manager = kept = self._start()
    geoMap, gone = manager.createMap(None), []
    geoMap.destroyed.connect(lambda *_: gone.append(True))
    geoMap.setParent(None)
    #  What 'createMap' does where the map comes without a parent.
    address = geoMap.uglySide.getAddress()
    geoMap.uglySide._endKeeping()
    self.assertIs(QGeoMap._cuteOf(address, manager), geoMap)
    self._settle()
    self.assertEqual((gone, geoMap.mapWidth()), ([], 256.0))
    del geoMap
    self._settle()
    self.assertEqual(gone, [True])
    self.assertIsNotNone(kept)

  def test_map_outliving_its_service(self) -> None:
    """The one call that asks the plugin is refused: it ended the
    program."""
    provider, manager = self._start()
    geoMap, types = manager.createMap(None), manager.supportedMapTypes()
    geoMap.setParent(None)
    del provider
    self._settle()
    self.assertEqual(geoMap.mapWidth(), 256.0)
    self.assertEqual(geoMap.geoProjection().centerMercator()[0], 0.5)
    with self.assertRaises(RuntimeError) as caught:
      geoMap.setActiveMapType(types[0])
    self.assertIn('QGeoMappingManager', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QML  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_map_of_qml(self) -> None:
    """A 'Map' of QML gives its types, and takes one of the program."""
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(b"""import QtQuick
import QtLocation
Map {
  width: 400; height: 300; plugin: Plugin { name: "itemsoverlay" }
}""", '')
    if component.isError() and 'not installed' in component.errorString():
      self.skipTest("the QML module 'QtLocation' is not installed here")
    item = component.create()
    self.assertEqual(item.activeMapType.name(), 'Empty Map')
    self.assertEqual(
        [one.name() for one in item.supportedMapTypes], ['Empty Map'])
    self.assertIsInstance(
        item.property('activeMapType').value(), QGeoMapType)
    item.activeMapType = self._type(2)
    self.assertEqual(item.activeMapType.name(), 'own')
