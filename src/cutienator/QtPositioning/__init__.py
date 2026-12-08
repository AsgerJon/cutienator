"""
The 'cutienator.QtPositioning' package provides the cute classes of the
part of Qt named QtPositioning, under the name PySide6 has for it.

  from cutienator.QtPositioning import QPendingGeoPositionInfo, SatelliteInfo

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QGeoAddress',
    'QGeoCoordinate',
    'QGeoPositionInfoSourceFactory',
    'QGeoSatelliteInfo',
    'QGeoPositionInfo',
    'QGeoSatelliteInfoSource',
    'QGeoShape',
    'QGeoAreaMonitorInfo',
    'QGeoCircle',
    'QGeoLocation',
    'QGeoPath',
    'QGeoPolygon',
    'QGeoPositionInfoSource',
    'QGeoRectangle',
    'QNmeaSatelliteInfoSource',
    'QGeoAreaMonitorSource',
    'QNmeaPositionInfoSource',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_geo_address import QGeoAddress
  from ._q_geo_coordinate import QGeoCoordinate
  from ._q_geo_position_info_source_factory import QGeoPositionInfoSourceFactory
  from ._q_geo_satellite_info import QGeoSatelliteInfo
  from ._q_geo_position_info import QGeoPositionInfo
  from ._q_geo_satellite_info_source import QGeoSatelliteInfoSource
  from ._q_geo_shape import QGeoShape
  from ._q_geo_area_monitor_info import QGeoAreaMonitorInfo
  from ._q_geo_circle import QGeoCircle
  from ._q_geo_location import QGeoLocation
  from ._q_geo_path import QGeoPath
  from ._q_geo_polygon import QGeoPolygon
  from ._q_geo_position_info_source import QGeoPositionInfoSource
  from ._q_geo_rectangle import QGeoRectangle
  from ._q_nmea_satellite_info_source import QNmeaSatelliteInfoSource
  from ._q_geo_area_monitor_source import QGeoAreaMonitorSource
  from ._q_nmea_position_info_source import QNmeaPositionInfoSource
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QGeoAddress': '_q_geo_address',
      'QGeoCoordinate': '_q_geo_coordinate',
      'QGeoPositionInfoSourceFactory': '_q_geo_position_info_source_factory',
      'QGeoSatelliteInfo': '_q_geo_satellite_info',
      'QGeoPositionInfo': '_q_geo_position_info',
      'QGeoSatelliteInfoSource': '_q_geo_satellite_info_source',
      'QGeoShape': '_q_geo_shape',
      'QGeoAreaMonitorInfo': '_q_geo_area_monitor_info',
      'QGeoCircle': '_q_geo_circle',
      'QGeoLocation': '_q_geo_location',
      'QGeoPath': '_q_geo_path',
      'QGeoPolygon': '_q_geo_polygon',
      'QGeoPositionInfoSource': '_q_geo_position_info_source',
      'QGeoRectangle': '_q_geo_rectangle',
      'QNmeaSatelliteInfoSource': '_q_nmea_satellite_info_source',
      'QGeoAreaMonitorSource': '_q_geo_area_monitor_source',
      'QNmeaPositionInfoSource': '_q_nmea_position_info_source',
  }
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtPositioning import QNmeaPositionInfoSource'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
