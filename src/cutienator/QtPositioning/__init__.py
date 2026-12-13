"""
The 'cutienator.QtPositioning' package provides the cute classes of the
part of Qt named QtPositioning, under the name PySide6 has for it.

  from cutienator.QtPositioning import QGeoAddress, QGeoCoordinate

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
  from ._q_geo_position_info_source_factory import (
      QGeoPositionInfoSourceFactory)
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
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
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
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtPositioning import QGeoAddress'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
