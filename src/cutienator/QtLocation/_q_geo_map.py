"""
QGeoMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGeoMap in
#  'QtLocation/private/qgeomap_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteFlags, WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMargins, QPointF, QRectF, QSize
  from ..QtGui import QImage, QTransform
  from ..QtPositioning import QGeoCoordinate, QGeoRectangle, QGeoShape
  from . import (
      QGeoCameraCapabilities, QGeoCameraData, QGeoMapType,
      QGeoMappingManager, QGeoProjection
  )
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QEvent = WAIT['QEvent']
  QGeoCameraCapabilities = WAIT['QGeoCameraCapabilities']
  QGeoCameraData = WAIT['QGeoCameraData']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoMapType = WAIT['QGeoMapType']
  QGeoRectangle = WAIT['QGeoRectangle']
  QImage = WAIT['QImage']
  QMargins = WAIT['QMargins']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']
  QTransform = WAIT['QTransform']


class QGeoMap(QObject):
  """
  The cute side of Qt's QGeoMap: one map of a plugin: which type of map it
  shows, where on the earth, how near, in a viewport of which size.
  'QGeoMappingManager.createMap' makes one:

    provider = QGeoServiceProvider('itemsoverlay')
    manager = provider.mappingManager()
    geoMap = manager.createMap(None)
    geoMap.setViewportSize(QSize(400, 300))
    geoMap.setActiveMapType(manager.supportedMapTypes()[0])
    position = geoMap.geoProjection().coordinateToItemPosition(
        QGeoCoordinate(55.7, 12.6))

  It is built on the cute 'QObject', as Qt's QGeoMap is built on Qt's
  QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QGeoMappingManager.createMap'.

  What exists
  -----------

  The functions Qt's QGeoMap offers a program, 37 names in all: 29 functions,
  8 signals, and the enumerating classes 'ItemType' and 'Capability'.

  What is left out, and why
  -------------------------

  - 'addMapItem', 'removeMapItem' and 'clearMapItems': they are for a plugin
    that draws the items of a map by itself, and neither 'itemsoverlay' nor
    'osm' does ('supportedMapItemTypes'). Items are put on a 'Map' of QML,
    with the functions 'addMapItem' and 'removeMapItem' it has.
  - 'setCameraData', 'setCameraCapabilities' and 'updateSceneGraph':
    protected in Qt, which calls them for its 'Map' of QML. So a map made
    here is moved by 'anchorCoordinateToPoint', turned by 'setBearing', and
    draws nothing by itself.

  What to expect
  --------------

  - Hold the QGeoServiceProvider as long as the map: the map asks its plugin.
    With 'itemsoverlay' the map goes with it, and every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - 'deleteLater' removes the map before that.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enums Qt writes inside QGeoMap, each a class in here as in C++, and
  #  the names Qt has for the combinations of them.


  class ItemType(CuteFlags):
    """
    The flags enum 'QGeoMap::ItemType' of Qt, with the 7 names Qt gives in
    it: the types of items on a map. Qt names the type of its combinations
    'QGeoMap::ItemTypes'.
    """

    NoItem = 0x0
    MapRectangle = 0x1
    MapCircle = 0x2
    MapPolyline = 0x4
    MapPolygon = 0x8
    MapQuickItem = 0x10
    CustomMapItem = 0x8000

  ItemTypes = ItemType

  class Capability(CuteFlags):
    """
    The flags enum 'QGeoMap::Capability' of Qt, with the 6 names Qt gives in
    it: what the plugin's map can do. Qt names the type of its combinations
    'QGeoMap::Capabilities'.
    """

    SupportsNothing = 0x0
    SupportsVisibleRegion = 0x1
    SupportsSetBearing = 0x2
    SupportsAnchoringCoordinate = 0x4
    SupportsFittingViewportToGeoRectangle = 0x8
    SupportsVisibleArea = 0x10

  Capabilities = Capability

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMap'
  #  The signals Qt declares in QGeoMap, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'cameraDataChanged', 'sgNodeChanged', 'activeMapTypeChanged',
      'cameraCapabilitiesChanged', 'copyrightsImageChanged',
      'copyrightsChanged', 'copyrightsStyleSheetChanged',
      'visibleAreaChanged',
  )

  #  A program may use a QGeoMap and may not make one: the plugin of a map
  #  service alone makes them. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  The cute side of the QGeoMappingManager that made the map; see
  #  '_cuteOf' and 'setActiveMapType'.
  __map_manager__ = None
  #  The cute side of the map's projection, held weakly; see
  #  'QGeoProjection._cuteOf'.
  __projection_side__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def viewportSize(self) -> QSize:
    """
    Calls Qt's 'QSize QGeoMap::viewportSize() const': the size the map is
    shown in, in pixels, a copy.
    """
    #  QSize QGeoMap::viewportSize() const
    address = self.uglySide.call('ritual_cute_geo_map_viewport_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def viewportWidth(self) -> int:
    """
    Calls Qt's 'int QGeoMap::viewportWidth() const': the width of
    'viewportSize'.
    """
    #  int QGeoMap::viewportWidth() const
    return self.uglySide.call('ritual_cute_geo_map_viewport_width')

  def viewportHeight(self) -> int:
    """
    Calls Qt's 'int QGeoMap::viewportHeight() const': the height of
    'viewportSize'.
    """
    #  int QGeoMap::viewportHeight() const
    return self.uglySide.call('ritual_cute_geo_map_viewport_height')

  def cameraData(self) -> QGeoCameraData:
    """
    Calls Qt's 'const QGeoCameraData &QGeoMap::cameraData() const': from
    where the map is looked at now, a copy: changing it moves nothing.
    """
    #  const QGeoCameraData &QGeoMap::cameraData() const
    address = self.uglySide.call('ritual_cute_geo_map_camera_data')
    from . import QGeoCameraData
    return QGeoCameraData._cuteOwning(address)

  def cameraCapabilities(self) -> QGeoCameraCapabilities:
    """
    Calls Qt's 'QGeoCameraCapabilities QGeoMap::cameraCapabilities() const':
    how near, how far and at which angles the map can be looked at, a copy.
    """
    #  QGeoCameraCapabilities QGeoMap::cameraCapabilities() const
    address = self.uglySide.call('ritual_cute_geo_map_camera_capabilities')
    from . import QGeoCameraCapabilities
    return QGeoCameraCapabilities._cuteOwning(address)

  def capabilities(self) -> Capabilities:
    """
    Calls Qt's 'QGeoMap::Capabilities QGeoMap::capabilities() const': which
    of the functions here the plugin's map does anything in.
    """
    #  QGeoMap::Capabilities QGeoMap::capabilities() const
    return QGeoMap.Capabilities(self.uglySide.call(
        'ritual_cute_geo_map_capabilities'))

  def activeMapType(self) -> QGeoMapType:
    """
    Calls Qt's 'QGeoMapType QGeoMap::activeMapType() const': the type of map
    that is shown, a copy. A 'QGeoMapType()' until one is set.
    """
    #  QGeoMapType QGeoMap::activeMapType() const
    address = self.uglySide.call('ritual_cute_geo_map_active_map_type')
    from . import QGeoMapType
    return QGeoMapType._cuteOwning(address)

  def minimumZoom(self) -> float:
    """
    Calls Qt's 'double QGeoMap::minimumZoom() const': the zoom level at which
    the whole earth is as wide, or as high, as the longer side of the
    viewport. Below 0 where the viewport is smaller than 256 pixels.
    """
    #  double QGeoMap::minimumZoom() const
    return self.uglySide.call('ritual_cute_geo_map_minimum_zoom')

  @overload(QGeoCameraData)
  def maximumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double QGeoMap::maximumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const': how far north the middle of the map
    can be so that nothing beyond the upper edge of the earth's map is seen.

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the zoom level alone.

    Returns
    -------

    float
      The latitude in degrees.
    """
    #  double QGeoMap::maximumCenterLatitudeAtZoom(const QGeoCameraData
    #      &cameraData) const
    return self.uglySide.call(
        'ritual_cute_geo_map_maximum_center_latitude_at_zoom',
        self._valueOf(cameraData),
    )

  @overload(QGeoCameraData)
  def minimumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double QGeoMap::minimumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const': how far south the middle of the map
    can be; see 'maximumCenterLatitudeAtZoom'.

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the zoom level alone.

    Returns
    -------

    float
      The latitude in degrees, below 0 in the south.
    """
    #  double QGeoMap::minimumCenterLatitudeAtZoom(const QGeoCameraData
    #      &cameraData) const
    return self.uglySide.call(
        'ritual_cute_geo_map_minimum_center_latitude_at_zoom',
        self._valueOf(cameraData),
    )

  def mapWidth(self) -> float:
    """
    Calls Qt's 'double QGeoMap::mapWidth() const': how wide the map of the
    whole earth is at the zoom level there is now, in pixels: 256 at 0.
    """
    #  double QGeoMap::mapWidth() const
    return self.uglySide.call('ritual_cute_geo_map_map_width')

  def mapHeight(self) -> float:
    """
    Calls Qt's 'double QGeoMap::mapHeight() const': how high it is; see
    'mapWidth'.
    """
    #  double QGeoMap::mapHeight() const
    return self.uglySide.call('ritual_cute_geo_map_map_height')

  def supportedMapItemTypes(self) -> ItemTypes:
    """
    Calls Qt's 'QGeoMap::ItemTypes QGeoMap::supportedMapItemTypes() const':
    the types of items the plugin draws by itself. 'NoItem' for the plugins
    'itemsoverlay' and 'osm': there Qt Quick draws them.
    """
    #  QGeoMap::ItemTypes QGeoMap::supportedMapItemTypes() const
    return QGeoMap.ItemTypes(self.uglySide.call(
        'ritual_cute_geo_map_supported_map_item_types'))

  def copyrightsStyleSheet(self) -> str:
    """
    Calls Qt's 'QString QGeoMap::copyrightsStyleSheet() const': the style
    sheet, in CSS, the copyright notice of the map is to be shown with.
    """
    #  QString QGeoMap::copyrightsStyleSheet() const
    return self.uglySide.call('ritual_cute_geo_map_copyrights_style_sheet')

  def visibleRegion(self) -> QGeoShape:
    """
    Calls Qt's 'QGeoShape QGeoMap::visibleRegion() const': the part of the
    earth that is seen, a copy.
    """
    #  QGeoShape QGeoMap::visibleRegion() const
    address = self.uglySide.call('ritual_cute_geo_map_visible_region')
    from ..QtPositioning import QGeoShape
    return QGeoShape._cuteOwning(address)

  def visibleArea(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGeoMap::visibleArea() const': the part of the
    viewport set by 'setVisibleArea', a copy. An empty one until it is set.
    """
    #  QRectF QGeoMap::visibleArea() const
    address = self.uglySide.call('ritual_cute_geo_map_visible_area')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def geoProjection(self) -> QGeoProjection:
    """
    Calls Qt's 'const QGeoProjection &QGeoMap::geoProjection() const': what
    turns a place on the earth into a position in the viewport, and back.

    Returns
    -------

    QGeoProjection
      The cute object standing for the map's own projection, which goes with
      the map. It holds the cute map.
    """
    #  const QGeoProjection &QGeoMap::geoProjection() const
    address = self.uglySide.call('ritual_cute_geo_map_geo_projection')
    from . import QGeoProjection
    return QGeoProjection._cuteOf(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize)
  def setViewportSize(self, viewportSize: QSize) -> None:
    """
    Calls Qt's 'void QGeoMap::setViewportSize(const QSize &viewportSize)':
    the size the map is shown in, in pixels.

    Parameters
    ----------

    viewportSize : QSize
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QGeoMap::setViewportSize(const QSize &viewportSize)
    self.uglySide.call(
        'ritual_cute_geo_map_set_viewport_size',
        self._valueOf(viewportSize),
    )

  @overload(QGeoMapType)
  def setActiveMapType(self, mapType: QGeoMapType) -> None:
    """
    Calls Qt's 'void QGeoMap::setActiveMapType(const QGeoMapType &mapType)':
    the type of map to show. Qt looks the camera capabilities up by its
    'mapId()': those of the plugin's type of that number, and the plugin's
    general ones for 0 and for a number above the last.

    Parameters
    ----------

    mapType : QGeoMapType
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      The QGeoMappingManager that made the map is gone, or Qt has removed the
      map itself. Qt would ask the plugin without looking.
    """
    #  void QGeoMap::setActiveMapType(const QGeoMapType &mapType)
    manager = self.__map_manager__
    if manager is not None and manager.uglySide.isGone():
      infoSpec = """Qt has removed the QGeoMappingManager that made this
      map, and asks it for the camera capabilities of a type. Hold its
      QGeoServiceProvider as long as the map."""
      raise RuntimeError(' '.join(infoSpec.split()))
    self.uglySide.call(
        'ritual_cute_geo_map_set_active_map_type',
        self._valueOf(mapType),
    )

  @overload(bool, bool, bool, bool, bool)
  def setAcceptedGestures(
      self,
      pan: bool,
      flick: bool,
      pinch: bool,
      rotate: bool,
      tilt: bool,
  ) -> None:
    """
    Calls Qt's 'void QGeoMap::setAcceptedGestures(bool pan, bool flick, bool
    pinch, bool rotate, bool tilt)': the gestures of the user the map is to
    follow. No plugin Qt 6.12.0 comes with does anything with it.
    """
    #  void QGeoMap::setAcceptedGestures(bool pan, bool flick, bool pinch,
    #      bool rotate, bool tilt)
    self.uglySide.call(
        'ritual_cute_geo_map_set_accepted_gestures',
        pan, flick, pinch, rotate, tilt,
    )

  @overload(bool)
  def setCopyrightVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QGeoMap::setCopyrightVisible(bool visible)': whether the
    copyright notice of the map is to be shown.
    """
    #  void QGeoMap::setCopyrightVisible(bool visible)
    self.uglySide.call('ritual_cute_geo_map_set_copyright_visible', visible)

  @overload(QTransform)
  def setItemToWindowTransform(
      self,
      itemToWindowTransform: QTransform,
  ) -> None:
    """
    Calls Qt's 'void QGeoMap::setItemToWindowTransform(const QTransform
    &itemToWindowTransform)': how a position on the map lies in its window,
    which Qt Quick draws the map by.

    Parameters
    ----------

    itemToWindowTransform : QTransform
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QGeoMap::setItemToWindowTransform(const QTransform
    #      &itemToWindowTransform)
    self.uglySide.call(
        'ritual_cute_geo_map_set_item_to_window_transform',
        self._valueOf(itemToWindowTransform),
    )

  @overload(QRectF)
  def setVisibleArea(self, visibleArea: QRectF) -> None:
    """
    Calls Qt's 'void QGeoMap::setVisibleArea(const QRectF &visibleArea)': the
    part of the viewport nothing lies over, as a panel at its side. The
    middle of the map is then the middle of that part. Qt cuts off what is
    outside of the viewport.

    Parameters
    ----------

    visibleArea : QRectF
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QGeoMap::setVisibleArea(const QRectF &visibleArea)
    self.uglySide.call(
        'ritual_cute_geo_map_set_visible_area',
        self._valueOf(visibleArea),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(
      cls,
      address: Optional[int],
      manager: QGeoMappingManager,
  ) -> Optional[QGeoMap]:
    """
    Gives the cute object standing for a map 'QGeoMappingManager.createMap'
    has just made. It holds the cute side of the manager, which says later
    whether the plugin the map asks is still there. Where the plugin is the
    map's parent, the cute object stays as long as the map, so that it is
    this one that is found again; a map with no parent is Python's own.

    Parameters
    ----------

    address : Optional[int]
      What 'createMap' gave back: an address, or None.

    manager : QGeoMappingManager
      The manager that made the map.

    Returns
    -------

    Optional[QGeoMap]
      The cute object, or None.
    """
    geoMap = cls._cuteTaken(address)
    if geoMap is None:
      return None
    geoMap.__map_manager__ = manager
    if geoMap.uglySide.hasParent():
      geoMap.uglySide.keepCuteSide()
    return geoMap

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def prefetchData(self) -> None:
    """
    Calls Qt's 'void QGeoMap::prefetchData()': has the plugin fetch pictures
    of the map before they are needed. 'itemsoverlay' has none.
    """
    #  void QGeoMap::prefetchData()
    self.uglySide.call('ritual_cute_geo_map_prefetch_data')

  def clearData(self) -> None:
    """
    Calls Qt's 'void QGeoMap::clearData()': has the plugin forget the
    pictures of the map it has fetched. 'itemsoverlay' has none.
    """
    #  void QGeoMap::clearData()
    self.uglySide.call('ritual_cute_geo_map_clear_data')

  @overload(float, QGeoCoordinate)
  def setBearing(self, bearing: float, coordinate: QGeoCoordinate) -> bool:
    """
    Calls Qt's 'bool QGeoMap::setBearing(qreal bearing, const QGeoCoordinate
    &coordinate)': turns the map around a place, which stays where it is in
    the viewport.

    Parameters
    ----------

    bearing : float
      The direction at the top of the map, in degrees from north.

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    Returns
    -------

    bool
      Whether the map was turned. Only a tilted map refuses, where the place
      is behind the camera.
    """
    #  bool QGeoMap::setBearing(qreal bearing, const QGeoCoordinate
    #      &coordinate)
    return self.uglySide.call(
        'ritual_cute_geo_map_set_bearing',
        bearing, self._valueOf(coordinate),
    )

  @overload(QGeoCoordinate, QPointF)
  def anchorCoordinateToPoint(
      self,
      coordinate: QGeoCoordinate,
      anchorPoint: QPointF,
  ) -> bool:
    """
    Calls Qt's 'bool QGeoMap::anchorCoordinateToPoint(const QGeoCoordinate
    &coordinate, const QPointF &anchorPoint)': moves the map so that a place
    lies at a point of the viewport. Qt holds the latitude of the middle
    between what 'minimumCenterLatitudeAtZoom' and
    'maximumCenterLatitudeAtZoom' gave last, and at 0 where they were never
    asked: ask both first, and again after the viewport or the zoom level has
    changed.

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    anchorPoint : QPointF
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    Returns
    -------

    bool
      Whether the middle of the map has changed.
    """
    #  bool QGeoMap::anchorCoordinateToPoint(const QGeoCoordinate
    #      &coordinate, const QPointF &anchorPoint)
    return self.uglySide.call(
        'ritual_cute_geo_map_anchor_coordinate_to_point',
        self._valueOf(coordinate), self._valueOf(anchorPoint),
    )

  @overload(QGeoRectangle, QMargins)
  def fitViewportToGeoRectangle(
      self,
      rectangle: QGeoRectangle,
      borders: QMargins,
  ) -> bool:
    """
    Calls Qt's 'bool QGeoMap::fitViewportToGeoRectangle(const QGeoRectangle
    &rectangle, const QMargins &borders)': moves and zooms the map so that a
    part of the earth fills the viewport. The plugins 'itemsoverlay' and
    'osm' do nothing.

    Parameters
    ----------

    rectangle : QGeoRectangle
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    borders : QMargins
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    Returns
    -------

    bool
      False where the plugin does nothing.
    """
    #  bool QGeoMap::fitViewportToGeoRectangle(const QGeoRectangle
    #      &rectangle, const QMargins &borders)
    return self.uglySide.call(
        'ritual_cute_geo_map_fit_viewport_to_geo_rectangle',
        self._valueOf(rectangle), self._valueOf(borders),
    )

  @overload(QEvent)
  def handleEvent(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QGeoMap::handleEvent(QEvent *event)': offers the map an
    event of the user. No plugin Qt 6.12.0 comes with takes one.

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object, which Qt reads for the call
      alone.

    Returns
    -------

    bool
      Whether the plugin took the event.
    """
    #  bool QGeoMap::handleEvent(QEvent *event)
    return self.uglySide.call(
        'ritual_cute_geo_map_handle_event', self._lentAddressOf(event))

  @overload(QGeoCameraData)
  def cameraDataChanged(self, cameraData: QGeoCameraData) -> None:
    """
    Calls Qt's 'void QGeoMap::cameraDataChanged(const QGeoCameraData
    &cameraData)': the signal sent as the map is moved, turned or zoomed.
    """
    #  void QGeoMap::cameraDataChanged(const QGeoCameraData &cameraData)
    self.uglySide.call(
        'ritual_cute_geo_map_camera_data_changed',
        self._valueOf(cameraData),
    )

  def sgNodeChanged(self) -> None:
    """
    Calls Qt's 'void QGeoMap::sgNodeChanged()': the signal sent as the map
    wants to be drawn again.
    """
    #  void QGeoMap::sgNodeChanged()
    self.uglySide.call('ritual_cute_geo_map_sg_node_changed')

  def activeMapTypeChanged(self) -> None:
    """
    Calls Qt's 'void QGeoMap::activeMapTypeChanged()': the signal sent as
    another type of map is shown.
    """
    #  void QGeoMap::activeMapTypeChanged()
    self.uglySide.call('ritual_cute_geo_map_active_map_type_changed')

  @overload(QGeoCameraCapabilities)
  def cameraCapabilitiesChanged(
      self,
      oldCameraCapabilities: QGeoCameraCapabilities,
  ) -> None:
    """
    Calls Qt's 'void QGeoMap::cameraCapabilitiesChanged(const
    QGeoCameraCapabilities &oldCameraCapabilities)': the signal sent as the
    map can be looked at in other ways. It hands over those there were
    before; 'cameraCapabilities' gives the new ones.
    """
    #  void QGeoMap::cameraCapabilitiesChanged(const QGeoCameraCapabilities
    #      &oldCameraCapabilities)
    self.uglySide.call(
        'ritual_cute_geo_map_camera_capabilities_changed',
        self._valueOf(oldCameraCapabilities),
    )

  @overload(QImage)
  def copyrightsImageChanged(self, copyrightsImage: QImage) -> None:
    """
    Calls Qt's 'void QGeoMap::copyrightsImageChanged(const QImage
    &copyrightsImage)': the signal sent by a plugin that has its copyright
    notice as a picture.
    """
    #  void QGeoMap::copyrightsImageChanged(const QImage &copyrightsImage)
    self.uglySide.call(
        'ritual_cute_geo_map_copyrights_image_changed',
        self._valueOf(copyrightsImage),
    )

  @overload(str)
  def copyrightsChanged(self, copyrightsHtml: str) -> None:
    """
    Calls Qt's 'void QGeoMap::copyrightsChanged(const QString
    &copyrightsHtml)': the signal sent by a plugin that has its copyright
    notice as a text, in HTML.
    """
    #  void QGeoMap::copyrightsChanged(const QString &copyrightsHtml)
    self.uglySide.call(
        'ritual_cute_geo_map_copyrights_changed',
        copyrightsHtml,
    )

  @overload(str)
  def copyrightsStyleSheetChanged(self, styleSheet: str) -> None:
    """
    Calls Qt's 'void QGeoMap::copyrightsStyleSheetChanged(const QString
    &styleSheet)': the signal sent as 'copyrightsStyleSheet' changes.
    """
    #  void QGeoMap::copyrightsStyleSheetChanged(const QString &styleSheet)
    self.uglySide.call(
        'ritual_cute_geo_map_copyrights_style_sheet_changed',
        styleSheet,
    )

  def visibleAreaChanged(self) -> None:
    """
    Calls Qt's 'void QGeoMap::visibleAreaChanged()': the signal sent as
    'visibleArea' changes.
    """
    #  void QGeoMap::visibleAreaChanged()
    self.uglySide.call('ritual_cute_geo_map_visible_area_changed')
