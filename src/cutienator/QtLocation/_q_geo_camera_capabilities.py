"""
QGeoCameraCapabilities binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGeoCameraCapabilities in
#  'QtLocation/private/qgeocameracapabilities_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoCameraCapabilities(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCameraCapabilities: how near, how far and at
  which angles a map can be looked at. 'QGeoMapType.cameraCapabilities()'
  gives those of one type of map, and 'QGeoMap.cameraCapabilities()' those of
  the map as it is shown:

    for mapType in provider.mappingManager().supportedMapTypes():
      print(mapType.name(), mapType.cameraCapabilities().maximumZoomLevel())

  A program makes one, as in C++: 'QGeoCameraCapabilities()'. C++ hands one
  around as a copy, so every C++ object behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QGeoCameraCapabilities, 25 names in all, with '=='
  and '!='.

  What to expect
  --------------

  - It says what a map can do and changes no map: to set one is of use in a
    QGeoMapType of the program's own.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.

  What is left out, and why
  -------------------------

  - Qt's 'swap': Python has it, as 'a, b = b, a'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoCameraCapabilities'
  #  Qt's destructor of the class. Naming it makes this a value class:
  #  Python owns every C++ object behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_cute_geo_camera_capabilities_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def tileSize(self) -> int:
    """
    Calls Qt's 'int QGeoCameraCapabilities::tileSize() const': the width and
    the height of one tile of the map, in pixels. 256 until it is set.
    """
    #  int QGeoCameraCapabilities::tileSize() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_tile_size')

  def minimumZoomLevel(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::minimumZoomLevel() const': the
    smallest zoom level the map is shown at. 0 until it is set.
    """
    #  double QGeoCameraCapabilities::minimumZoomLevel() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_minimum_zoom_level')

  def minimumZoomLevelAt256(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::minimumZoomLevelAt256()
    const': the smallest zoom level as it is for tiles of 256 pixels, one
    more for each time 'tileSize' is doubled from there, and never below 0.
    """
    #  double QGeoCameraCapabilities::minimumZoomLevelAt256() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_minimum_zoom_level_at256')

  def maximumZoomLevel(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::maximumZoomLevel() const': the
    largest zoom level the map is shown at. 0 until it is set.
    """
    #  double QGeoCameraCapabilities::maximumZoomLevel() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_maximum_zoom_level')

  def maximumZoomLevelAt256(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::maximumZoomLevelAt256()
    const': the largest zoom level as it is for tiles of 256 pixels; see
    'minimumZoomLevelAt256'.
    """
    #  double QGeoCameraCapabilities::maximumZoomLevelAt256() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_maximum_zoom_level_at256')

  def supportsBearing(self) -> bool:
    """
    Calls Qt's 'bool QGeoCameraCapabilities::supportsBearing() const':
    whether the map can be turned, so that north is not at the top.
    """
    #  bool QGeoCameraCapabilities::supportsBearing() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_supports_bearing')

  def supportsRolling(self) -> bool:
    """
    Calls Qt's 'bool QGeoCameraCapabilities::supportsRolling() const':
    whether the camera over the map can be rolled to its side.
    """
    #  bool QGeoCameraCapabilities::supportsRolling() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_supports_rolling')

  def supportsTilting(self) -> bool:
    """
    Calls Qt's 'bool QGeoCameraCapabilities::supportsTilting() const':
    whether the camera can look at the map at an angle.
    """
    #  bool QGeoCameraCapabilities::supportsTilting() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_supports_tilting')

  def minimumTilt(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::minimumTilt() const': the
    smallest tilt of the camera, in degrees, where 0 looks straight down.
    """
    #  double QGeoCameraCapabilities::minimumTilt() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_minimum_tilt')

  def maximumTilt(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::maximumTilt() const': the
    largest tilt of the camera, in degrees.
    """
    #  double QGeoCameraCapabilities::maximumTilt() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_maximum_tilt')

  def minimumFieldOfView(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::minimumFieldOfView() const':
    the smallest field of view of the camera, in degrees. 45 until it is set.
    """
    #  double QGeoCameraCapabilities::minimumFieldOfView() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_minimum_field_of_view')

  def maximumFieldOfView(self) -> float:
    """
    Calls Qt's 'double QGeoCameraCapabilities::maximumFieldOfView() const':
    the largest field of view of the camera, in degrees. 45 until it is set.
    """
    #  double QGeoCameraCapabilities::maximumFieldOfView() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_maximum_field_of_view')

  def overzoomEnabled(self) -> bool:
    """
    Calls Qt's 'bool QGeoCameraCapabilities::overzoomEnabled() const':
    whether the map can be shown at a zoom level below the smallest or above
    the largest.
    """
    #  bool QGeoCameraCapabilities::overzoomEnabled() const
    return self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_overzoom_enabled')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QGeoCameraCapabilities::isValid() const': whether
    anything but the size of a tile was ever set, here or in the one this is
    a copy of.
    """
    #  bool QGeoCameraCapabilities::isValid() const
    return self.uglySide.call('ritual_cute_geo_camera_capabilities_is_valid')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setTileSize(self, tileSize: int) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setTileSize(int tileSize)'. A
    number below 1 changes nothing.
    """
    #  void QGeoCameraCapabilities::setTileSize(int tileSize)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_tile_size',
        tileSize,
    )

  @overload(float)
  def setMinimumZoomLevel(self, minimumZoomLevel: float) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setMinimumZoomLevel(double
    minimumZoomLevel)'.
    """
    #  void QGeoCameraCapabilities::setMinimumZoomLevel(double
    #      minimumZoomLevel)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_minimum_zoom_level',
        minimumZoomLevel,
    )

  @overload(float)
  def setMaximumZoomLevel(self, maximumZoomLevel: float) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setMaximumZoomLevel(double
    maximumZoomLevel)'.
    """
    #  void QGeoCameraCapabilities::setMaximumZoomLevel(double
    #      maximumZoomLevel)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_maximum_zoom_level',
        maximumZoomLevel,
    )

  @overload(bool)
  def setSupportsBearing(self, supportsBearing: bool) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setSupportsBearing(bool
    supportsBearing)'.
    """
    #  void QGeoCameraCapabilities::setSupportsBearing(bool supportsBearing)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_supports_bearing',
        supportsBearing,
    )

  @overload(bool)
  def setSupportsRolling(self, supportsRolling: bool) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setSupportsRolling(bool
    supportsRolling)'.
    """
    #  void QGeoCameraCapabilities::setSupportsRolling(bool supportsRolling)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_supports_rolling',
        supportsRolling,
    )

  @overload(bool)
  def setSupportsTilting(self, supportsTilting: bool) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setSupportsTilting(bool
    supportsTilting)'.
    """
    #  void QGeoCameraCapabilities::setSupportsTilting(bool supportsTilting)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_supports_tilting',
        supportsTilting,
    )

  @overload(float)
  def setMinimumTilt(self, minimumTilt: float) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setMinimumTilt(double
    minimumTilt)'.
    """
    #  void QGeoCameraCapabilities::setMinimumTilt(double minimumTilt)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_minimum_tilt',
        minimumTilt,
    )

  @overload(float)
  def setMaximumTilt(self, maximumTilt: float) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setMaximumTilt(double
    maximumTilt)'.
    """
    #  void QGeoCameraCapabilities::setMaximumTilt(double maximumTilt)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_maximum_tilt',
        maximumTilt,
    )

  @overload(float)
  def setMinimumFieldOfView(self, minimumFieldOfView: float) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setMinimumFieldOfView(double
    minimumFieldOfView)'. Qt holds it between 1 and 179.
    """
    #  void QGeoCameraCapabilities::setMinimumFieldOfView(double
    #      minimumFieldOfView)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_minimum_field_of_view',
        minimumFieldOfView,
    )

  @overload(float)
  def setMaximumFieldOfView(self, maximumFieldOfView: float) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setMaximumFieldOfView(double
    maximumFieldOfView)'. Qt holds it between 1 and 179.
    """
    #  void QGeoCameraCapabilities::setMaximumFieldOfView(double
    #      maximumFieldOfView)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_maximum_field_of_view',
        maximumFieldOfView,
    )

  @overload(bool)
  def setOverzoomEnabled(self, overzoomEnabled: bool) -> None:
    """
    Calls Qt's 'void QGeoCameraCapabilities::setOverzoomEnabled(bool
    overzoomEnabled)'.
    """
    #  void QGeoCameraCapabilities::setOverzoomEnabled(bool overzoomEnabled)
    self.uglySide.call(
        'ritual_cute_geo_camera_capabilities_set_overzoom_enabled',
        overzoomEnabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoCameraCapabilities:
    """
    Gives a new QGeoCameraCapabilities made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QGeoCameraCapabilities(self)

  def __deepcopy__(self, memo: dict) -> QGeoCameraCapabilities:
    """As '__copy__': C++ copies a QGeoCameraCapabilities whole."""
    return QGeoCameraCapabilities(self)

  @overload(THIS)
  def __eq__(self, rhs: QGeoCameraCapabilities) -> bool:
    """
    Calls Qt's 'bool operator==(const QGeoCameraCapabilities &a, const
    QGeoCameraCapabilities &b)': whether everything set in the two is the
    same.
    """
    #  bool operator==(const QGeoCameraCapabilities &a, const
    #      QGeoCameraCapabilities &b)
    return Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_capabilities_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QGeoCameraCapabilities) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGeoCameraCapabilities &a, const
    QGeoCameraCapabilities &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QGeoCameraCapabilities &a, const
    #      QGeoCameraCapabilities &b)
    return not Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_capabilities_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCameraCapabilities::QGeoCameraCapabilities()', which is called at
    the first use: nothing set, tiles of 256 pixels, a field of view of 45
    degrees.
    """
    #  QGeoCameraCapabilities::QGeoCameraCapabilities()
    self._noteCreation(QGeoCameraCapabilities, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_capabilities_new',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoCameraCapabilities) -> None:
    """
    Calls C++'s copy constructor of QGeoCameraCapabilities at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QGeoCameraCapabilities
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QGeoCameraCapabilities::QGeoCameraCapabilities(const
    #      QGeoCameraCapabilities &other)
    self._noteCreation(QGeoCameraCapabilities, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_capabilities_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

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
