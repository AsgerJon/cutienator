"""
QGeoProjection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGeoProjection in
#  'QtLocation/private/qgeoprojection_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple

  from ..QtCore import QPointF
  from ..QtGui import QMatrix4x4, QTransform
  from ..QtPositioning import QGeoCoordinate, QGeoShape
  from . import QGeoCameraData, QGeoMap
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QGeoCameraData = WAIT['QGeoCameraData']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QPointF = WAIT['QPointF']


class QGeoProjection(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoProjection: what turns a place on the earth into
  a position in the viewport of a map, and back. 'QGeoMap.geoProjection()'
  gives that of a map:

    projection = geoMap.geoProjection()
    place = projection.itemPositionToCoordinate(QPointF(200, 150))
    position = projection.coordinateToItemPosition(place)

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QGeoMap.geoProjection()'.

  What exists
  -----------

  Every function that only asks, as C++ lets a program call no other on the
  projection of a map, 16 names in all, and the enumerating classes
  'ProjectionGroup', 'Datum' and 'ProjectionType'.

  What is left out, and why
  -------------------------

  - 'setVisibleArea', 'setViewportSize', 'setCameraData', 'setBearing' and
    'setItemToWindowTransform': they change the projection, and the map hands
    it out as one that cannot be changed ('const'). The functions of QGeoMap
    of the same names change both.

  What to expect
  --------------

  - It follows its map: what it gives changes as the map is moved.
  - It is the map's own and goes with it. Every call then raises
    'RuntimeError', and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enums Qt writes inside QGeoProjection, each a class in here as in
  #  C++.


  class ProjectionGroup(CuteNum):
    """
    The enum 'QGeoProjection::ProjectionGroup' of Qt, with the 7 names Qt
    gives in it: how the round earth is made flat.
    """

    ProjectionOther = Kee[int](0)
    ProjectionCylindrical = Kee[int](1)
    ProjectionPseudocylindrical = Kee[int](2)
    ProjectionAzimuthal = Kee[int](3)
    ProjectionPseudoazimuthal = Kee[int](4)
    ProjectionConic = Kee[int](5)
    ProjectionPseudoconic = Kee[int](6)

  class Datum(CuteNum):
    """
    The enum 'QGeoProjection::Datum' of Qt, with the 3 names Qt gives in it:
    the shape the earth is taken to have.
    """

    DatumUnknown = Kee[int](0)
    DatumWGS84 = Kee[int](1)
    DatumSphere = Kee[int](2)

  class ProjectionType(CuteNum):
    """
    The enum 'QGeoProjection::ProjectionType' of Qt, with the 3 names Qt
    gives in it: which projection it is.
    """

    ProjectionUnknown = Kee[int](0)
    ProjectionGeneralPerspective = Kee[int](1)
    ProjectionWebMercator = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoProjection'
  #  A program may use a QGeoProjection and may not make one: a map has its
  #  own. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def cameraData(self) -> QGeoCameraData:
    """
    Calls Qt's 'QGeoCameraData QGeoProjection::cameraData() const': from
    where the map is looked at now, a copy.
    """
    #  QGeoCameraData QGeoProjection::cameraData() const
    address = self.uglySide.call('ritual_cute_geo_projection_camera_data')
    from . import QGeoCameraData
    return QGeoCameraData._cuteOwning(address)

  def minimumZoom(self) -> float:
    """
    Calls Qt's 'double QGeoProjection::minimumZoom() const': see
    'QGeoMap.minimumZoom'.
    """
    #  double QGeoProjection::minimumZoom() const
    return self.uglySide.call('ritual_cute_geo_projection_minimum_zoom')

  @overload(QGeoCameraData)
  def maximumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double QGeoProjection::maximumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const': see
    'QGeoMap.maximumCenterLatitudeAtZoom'.
    """
    #  double QGeoProjection::maximumCenterLatitudeAtZoom(const
    #      QGeoCameraData &cameraData) const
    return self.uglySide.call(
        'ritual_cute_geo_projection_maximum_center_latitude_at_zoom',
        self._valueOf(cameraData),
    )

  @overload(QGeoCameraData)
  def minimumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double QGeoProjection::minimumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const': see
    'QGeoMap.minimumCenterLatitudeAtZoom'.
    """
    #  double QGeoProjection::minimumCenterLatitudeAtZoom(const
    #      QGeoCameraData &cameraData) const
    return self.uglySide.call(
        'ritual_cute_geo_projection_minimum_center_latitude_at_zoom',
        self._valueOf(cameraData),
    )

  @overload(QPointF)
  @overload(QPointF, bool)
  def itemPositionToCoordinate(
      self,
      pos: QPointF,
      clipToViewport: bool = True,
  ) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoProjection::itemPositionToCoordinate(const
    QDoubleVector2D &pos, bool clipToViewport) const': the place on the earth
    at a position in the viewport.

    Parameters
    ----------

    pos : QPointF
      In pixels from the upper left corner. Qt has its class of two numbers
      of double precision for it, which the ritual makes of the QPointF, as
      Qt's 'Map' of QML does.

    clipToViewport : bool
      Whether a position outside of the viewport counts as none. May be left
      out, as in Qt: it is then True.

    Returns
    -------

    QGeoCoordinate
      A new cute object around the copy Qt gave back, which Python owns. One
      that is not valid ('isValid()') where there is no place at the
      position.
    """
    #  QGeoCoordinate QGeoProjection::itemPositionToCoordinate(const
    #      QDoubleVector2D &pos, bool clipToViewport) const
    address = self.uglySide.call(
        'ritual_cute_geo_projection_item_position_to_coordinate',
        self._valueOf(pos), clipToViewport,
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(QGeoCoordinate)
  @overload(QGeoCoordinate, bool)
  def coordinateToItemPosition(
      self,
      coordinate: QGeoCoordinate,
      clipToViewport: bool = True,
  ) -> QPointF:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjection::coordinateToItemPosition(const QGeoCoordinate
    &coordinate, bool clipToViewport) const': the position in the viewport of
    a place on the earth.

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    clipToViewport : bool
      Whether a position outside of the viewport counts as none. May be left
      out, as in Qt: it is then True.

    Returns
    -------

    QPointF
      A new QPointF, in pixels from the upper left corner, which Python owns.
      Both its numbers are 'nan' where the place has no position.
    """
    #  QDoubleVector2D QGeoProjection::coordinateToItemPosition(const
    #      QGeoCoordinate &coordinate, bool clipToViewport) const
    address = self.uglySide.call(
        'ritual_cute_geo_projection_coordinate_to_item_position',
        self._valueOf(coordinate), clipToViewport,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def projectionGroup(self) -> ProjectionGroup:
    """
    Calls Qt's 'QGeoProjection::ProjectionGroup
    QGeoProjection::projectionGroup() const': how the round earth is made
    flat.
    """
    #  QGeoProjection::ProjectionGroup QGeoProjection::projectionGroup()
    #      const
    return QGeoProjection.ProjectionGroup(self.uglySide.call(
        'ritual_cute_geo_projection_projection_group'))

  def datum(self) -> Datum:
    """
    Calls Qt's 'QGeoProjection::Datum QGeoProjection::datum() const': the
    shape the earth is taken to have.
    """
    #  QGeoProjection::Datum QGeoProjection::datum() const
    return QGeoProjection.Datum(self.uglySide.call(
        'ritual_cute_geo_projection_datum'))

  def projectionType(self) -> ProjectionType:
    """
    Calls Qt's 'QGeoProjection::ProjectionType
    QGeoProjection::projectionType() const': which projection it is.
    'ProjectionWebMercator' for every map Qt itself makes.
    """
    #  QGeoProjection::ProjectionType QGeoProjection::projectionType() const
    return QGeoProjection.ProjectionType(self.uglySide.call(
        'ritual_cute_geo_projection_projection_type'))

  @overload(QGeoCoordinate, QPointF)
  def anchorCoordinateToPoint(
      self,
      coordinate: QGeoCoordinate,
      anchorPoint: QPointF,
  ) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoProjection::anchorCoordinateToPoint(const
    QGeoCoordinate &coordinate, const QPointF &anchorPoint) const': where the
    middle of the map has to be for a place to lie at a point of the
    viewport. It moves nothing; 'QGeoMap.anchorCoordinateToPoint' does.

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.

    anchorPoint : QPointF
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  QGeoCoordinate QGeoProjection::anchorCoordinateToPoint(const
    #      QGeoCoordinate &coordinate, const QPointF &anchorPoint) const
    address = self.uglySide.call(
        'ritual_cute_geo_projection_anchor_coordinate_to_point',
        self._valueOf(coordinate), self._valueOf(anchorPoint),
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def visibleRegion(self) -> QGeoShape:
    """
    Calls Qt's 'QGeoShape QGeoProjection::visibleRegion() const': the part of
    the earth that is seen, a copy.
    """
    #  QGeoShape QGeoProjection::visibleRegion() const
    address = self.uglySide.call('ritual_cute_geo_projection_visible_region')
    from ..QtPositioning import QGeoShape
    return QGeoShape._cuteOwning(address)

  def projectionTransformation(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QGeoProjection::projectionTransformation() const':
    the matrix that turns a place, as the two numbers of 'centerMercator' are
    counted, into a position in the viewport, a copy.
    """
    #  QMatrix4x4 QGeoProjection::projectionTransformation() const
    address = self.uglySide.call(
        'ritual_cute_geo_projection_projection_transformation')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def projectionTransformation_centered(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4
    QGeoProjection::projectionTransformation_centered() const': as
    'projectionTransformation', for places counted from the middle of the
    map.
    """
    #  QMatrix4x4 QGeoProjection::projectionTransformation_centered() const
    address = self.uglySide.call(
        'ritual_cute_geo_projection_projection_transformation_centered')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def qsgTransform(self) -> QMatrix4x4:
    """
    Calls Qt's 'const QMatrix4x4 &QGeoProjection::qsgTransform() const': the
    matrix Qt Quick draws the map by: 'projectionTransformation_centered' and
    then 'itemToWindowTransform', a copy.
    """
    #  const QMatrix4x4 &QGeoProjection::qsgTransform() const
    address = self.uglySide.call('ritual_cute_geo_projection_qsg_transform')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def itemToWindowTransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QGeoProjection::itemToWindowTransform() const':
    how a position on the map lies in its window, a copy. See
    'QGeoMap.setItemToWindowTransform'.
    """
    #  QTransform QGeoProjection::itemToWindowTransform() const
    address = self.uglySide.call(
        'ritual_cute_geo_projection_item_to_window_transform')
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def centerMercator(self) -> Tuple[float, float, float]:
    """
    Calls Qt's 'QDoubleVector3D QGeoProjection::centerMercator() const': the
    middle of the map in the projection named after Mercator, where the whole
    earth is 1 wide and 1 high.

    Returns
    -------

    Tuple[float, float, float]
      From west to east, from north to south, and the height, which is 0.
    """
    #  QDoubleVector3D QGeoProjection::centerMercator() const
    out = (ctypes.c_double * 3)()
    self.uglySide.call(
        'ritual_cute_geo_projection_center_mercator', ctypes.addressof(out))
    return out[0], out[1], out[2]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(cls, address: int, geoMap: QGeoMap) -> QGeoProjection:
    """
    Gives the cute object standing for the projection of a map. It is found
    by the map, which notes the one made for it, and never by its address
    alone: Qt says nothing when it removes one.

    Parameters
    ----------

    address : int
      What 'geoProjection' of the map gave back.

    geoMap : QGeoMap
      The map asked, which the cute object holds.

    Returns
    -------

    QGeoProjection
      The cute object.
    """
    noted = geoMap.__projection_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is None:
      cuteSide = cls._cuteInside(address, geoMap)
      geoMap.__projection_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the map has said that it is there.

    Raises
    ------

    RuntimeError
      Qt has removed the map, and the projection with it.
    """
    ugly = super()._getUglySide(**kwargs)
    if self.__held_inside__.uglySide.isGone():
      infoSpec = """Qt has removed the QGeoMap this QGeoProjection was the
      projection of, and the projection with it."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return ugly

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
