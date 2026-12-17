"""
QGeoCameraData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGeoCameraData in
#  'QtLocation/private/qgeocameradata_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtPositioning import QGeoCoordinate
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QGeoCoordinate = WAIT['QGeoCoordinate']


class QGeoCameraData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCameraData: from where a map is looked at: the
  place in the middle, the zoom level, the direction at the top and the
  angle. 'QGeoMap.cameraData()' gives that of a map, and its signal
  'cameraDataChanged' hands it over as the map is moved.

  A program makes one, as in C++: 'QGeoCameraData()'. C++ hands one around as
  a copy, so every C++ object behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QGeoCameraData, 12 names in all, with '==' and '!='.

  What to expect
  --------------

  - What is set here is kept as it is: Qt does not look whether a map can be
    shown that way, and changing the copy a map gave moves no map.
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
  __qt_class__ = 'QGeoCameraData'
  #  Qt's destructor of the class. Naming it makes this a value class:
  #  Python owns every C++ object behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_cute_geo_camera_data_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def center(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoCameraData::center() const': the place on
    the earth in the middle of the map, a copy. 0 degrees north and 0 degrees
    east until it is set.
    """
    #  QGeoCoordinate QGeoCameraData::center() const
    address = self.uglySide.call('ritual_cute_geo_camera_data_center')
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def bearing(self) -> float:
    """
    Calls Qt's 'double QGeoCameraData::bearing() const': the direction at the
    top of the map, in degrees from north. 0 until it is set.
    """
    #  double QGeoCameraData::bearing() const
    return self.uglySide.call('ritual_cute_geo_camera_data_bearing')

  def tilt(self) -> float:
    """
    Calls Qt's 'double QGeoCameraData::tilt() const': the angle the camera
    looks at the map at, in degrees. 0, straight down, until it is set.
    """
    #  double QGeoCameraData::tilt() const
    return self.uglySide.call('ritual_cute_geo_camera_data_tilt')

  def roll(self) -> float:
    """
    Calls Qt's 'double QGeoCameraData::roll() const': how far the camera is
    rolled to its side, in degrees. 0 until it is set.
    """
    #  double QGeoCameraData::roll() const
    return self.uglySide.call('ritual_cute_geo_camera_data_roll')

  def fieldOfView(self) -> float:
    """
    Calls Qt's 'double QGeoCameraData::fieldOfView() const': the angle the
    camera sees, in degrees. 45 until it is set.
    """
    #  double QGeoCameraData::fieldOfView() const
    return self.uglySide.call('ritual_cute_geo_camera_data_field_of_view')

  def zoomLevel(self) -> float:
    """
    Calls Qt's 'double QGeoCameraData::zoomLevel() const': how near the map
    is looked at. The whole earth is 256 pixels wide at 0, until it is set,
    and twice as wide with each whole number.
    """
    #  double QGeoCameraData::zoomLevel() const
    return self.uglySide.call('ritual_cute_geo_camera_data_zoom_level')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QGeoCoordinate)
  def setCenter(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoCameraData::setCenter(const QGeoCoordinate
    &coordinate)'.

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: the camera keeps a copy of the C++ object, which
      stays Python's own.
    """
    #  void QGeoCameraData::setCenter(const QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_cute_geo_camera_data_set_center',
        self._valueOf(coordinate),
    )

  @overload(float)
  def setBearing(self, bearing: float) -> None:
    """Calls Qt's 'void QGeoCameraData::setBearing(double bearing)'."""
    #  void QGeoCameraData::setBearing(double bearing)
    self.uglySide.call('ritual_cute_geo_camera_data_set_bearing', bearing)

  @overload(float)
  def setTilt(self, tilt: float) -> None:
    """Calls Qt's 'void QGeoCameraData::setTilt(double tilt)'."""
    #  void QGeoCameraData::setTilt(double tilt)
    self.uglySide.call('ritual_cute_geo_camera_data_set_tilt', tilt)

  @overload(float)
  def setRoll(self, roll: float) -> None:
    """Calls Qt's 'void QGeoCameraData::setRoll(double roll)'."""
    #  void QGeoCameraData::setRoll(double roll)
    self.uglySide.call('ritual_cute_geo_camera_data_set_roll', roll)

  @overload(float)
  def setFieldOfView(self, fieldOfView: float) -> None:
    """
    Calls Qt's 'void QGeoCameraData::setFieldOfView(double fieldOfView)'.
    """
    #  void QGeoCameraData::setFieldOfView(double fieldOfView)
    self.uglySide.call(
        'ritual_cute_geo_camera_data_set_field_of_view',
        fieldOfView,
    )

  @overload(float)
  def setZoomLevel(self, zoomLevel: float) -> None:
    """Calls Qt's 'void QGeoCameraData::setZoomLevel(double zoomLevel)'."""
    #  void QGeoCameraData::setZoomLevel(double zoomLevel)
    self.uglySide.call(
        'ritual_cute_geo_camera_data_set_zoom_level',
        zoomLevel,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoCameraData:
    """
    Gives a new QGeoCameraData made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
    """
    return QGeoCameraData(self)

  def __deepcopy__(self, memo: dict) -> QGeoCameraData:
    """As '__copy__': C++ copies a QGeoCameraData whole."""
    return QGeoCameraData(self)

  @overload(THIS)
  def __eq__(self, rhs: QGeoCameraData) -> bool:
    """
    Calls Qt's 'bool operator==(const QGeoCameraData &a, const QGeoCameraData
    &b)': whether the two look at the same place in the same way.
    """
    #  bool operator==(const QGeoCameraData &a, const QGeoCameraData &b)
    return Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_data_equal',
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
  def __ne__(self, rhs: QGeoCameraData) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGeoCameraData &a, const QGeoCameraData
    &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QGeoCameraData &a, const QGeoCameraData &b)
    return not Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_data_equal',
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
    Notes what was given, for Qt's 'QGeoCameraData::QGeoCameraData()', which
    is called at the first use: straight down on 0 degrees north and 0
    degrees east, at zoom level 0.
    """
    #  QGeoCameraData::QGeoCameraData()
    self._noteCreation(QGeoCameraData, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_data_new',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoCameraData) -> None:
    """
    Calls C++'s copy constructor of QGeoCameraData at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QGeoCameraData
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QGeoCameraData::QGeoCameraData(const QGeoCameraData &other)
    self._noteCreation(QGeoCameraData, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_camera_data_copy',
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
