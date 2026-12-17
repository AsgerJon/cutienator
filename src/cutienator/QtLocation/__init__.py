"""
The 'cutienator.QtLocation' package provides the cute classes of the
part of Qt named QtLocation, under the name PySide6 has for it.

  from cutienator.QtLocation import QPlaceAttribute, QPlaceContactDetail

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
    'QPlaceAttribute',
    'QPlaceContactDetail',
    'QPlaceRatings',
    'QPlaceReply',
    'QPlaceUser',
    'QGeoManeuver',
    'QPlaceIdReply',
    'QPlaceSearchSuggestionReply',
    'QGeoRouteSegment',
    'QGeoCodeReply',
    'QGeoRouteRequest',
    'QPlaceIcon',
    'QPlaceCategory',
    'QPlaceSupplier',
    'QPlaceContent',
    'QPlace',
    'QPlaceContentRequest',
    'QPlaceSearchRequest',
    'QPlaceMatchRequest',
    'QPlaceManagerEngine',
    'QPlaceManager',
    'QPlaceSearchResult',
    'QGeoCodingManagerEngine',
    'QGeoRoute',
    'QPlaceContentReply',
    'QPlaceDetailsReply',
    'QPlaceMatchReply',
    'QPlaceProposedSearchResult',
    'QPlaceResult',
    'QPlaceSearchReply',
    'QGeoCodingManager',
    'QGeoRouteReply',
    'QGeoRoutingManagerEngine',
    'QGeoRoutingManager',
    'QGeoServiceProvider',
    'QGeoServiceProviderFactory',
    'QGeoCameraCapabilities',
    'QGeoCameraData',
    'QGeoMapType',
    'QGeoMappingManager',
    'QGeoMap',
    'QGeoProjection',
    'QLocation',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_place_attribute import QPlaceAttribute
  from ._q_place_contact_detail import QPlaceContactDetail
  from ._q_place_ratings import QPlaceRatings
  from ._q_place_reply import QPlaceReply
  from ._q_place_user import QPlaceUser
  from ._q_geo_maneuver import QGeoManeuver
  from ._q_place_id_reply import QPlaceIdReply
  from ._q_place_search_suggestion_reply import QPlaceSearchSuggestionReply
  from ._q_geo_route_segment import QGeoRouteSegment
  from ._q_geo_code_reply import QGeoCodeReply
  from ._q_geo_route_request import QGeoRouteRequest
  from ._q_place_icon import QPlaceIcon
  from ._q_place_category import QPlaceCategory
  from ._q_place_supplier import QPlaceSupplier
  from ._q_place_content import QPlaceContent
  from ._q_place import QPlace
  from ._q_place_content_request import QPlaceContentRequest
  from ._q_place_search_request import QPlaceSearchRequest
  from ._q_place_match_request import QPlaceMatchRequest
  from ._q_place_manager_engine import QPlaceManagerEngine
  from ._q_place_manager import QPlaceManager
  from ._q_place_search_result import QPlaceSearchResult
  from ._q_geo_coding_manager_engine import QGeoCodingManagerEngine
  from ._q_geo_route import QGeoRoute
  from ._q_place_content_reply import QPlaceContentReply
  from ._q_place_details_reply import QPlaceDetailsReply
  from ._q_place_match_reply import QPlaceMatchReply
  from ._q_place_proposed_search_result import QPlaceProposedSearchResult
  from ._q_place_result import QPlaceResult
  from ._q_place_search_reply import QPlaceSearchReply
  from ._q_geo_coding_manager import QGeoCodingManager
  from ._q_geo_route_reply import QGeoRouteReply
  from ._q_geo_routing_manager_engine import QGeoRoutingManagerEngine
  from ._q_geo_routing_manager import QGeoRoutingManager
  from ._q_geo_service_provider import QGeoServiceProvider
  from ._q_geo_service_provider_factory import QGeoServiceProviderFactory
  from ._q_geo_camera_capabilities import QGeoCameraCapabilities
  from ._q_geo_camera_data import QGeoCameraData
  from ._q_geo_map_type import QGeoMapType
  from ._q_geo_mapping_manager import QGeoMappingManager
  from ._q_geo_map import QGeoMap
  from ._q_geo_projection import QGeoProjection
  from . import QLocation
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QPlaceAttribute': '_q_place_attribute',
      'QPlaceContactDetail': '_q_place_contact_detail',
      'QPlaceRatings': '_q_place_ratings',
      'QPlaceReply': '_q_place_reply',
      'QPlaceUser': '_q_place_user',
      'QGeoManeuver': '_q_geo_maneuver',
      'QPlaceIdReply': '_q_place_id_reply',
      'QPlaceSearchSuggestionReply': '_q_place_search_suggestion_reply',
      'QGeoRouteSegment': '_q_geo_route_segment',
      'QGeoCodeReply': '_q_geo_code_reply',
      'QGeoRouteRequest': '_q_geo_route_request',
      'QPlaceIcon': '_q_place_icon',
      'QPlaceCategory': '_q_place_category',
      'QPlaceSupplier': '_q_place_supplier',
      'QPlaceContent': '_q_place_content',
      'QPlace': '_q_place',
      'QPlaceContentRequest': '_q_place_content_request',
      'QPlaceSearchRequest': '_q_place_search_request',
      'QPlaceMatchRequest': '_q_place_match_request',
      'QPlaceManagerEngine': '_q_place_manager_engine',
      'QPlaceManager': '_q_place_manager',
      'QPlaceSearchResult': '_q_place_search_result',
      'QGeoCodingManagerEngine': '_q_geo_coding_manager_engine',
      'QGeoRoute': '_q_geo_route',
      'QPlaceContentReply': '_q_place_content_reply',
      'QPlaceDetailsReply': '_q_place_details_reply',
      'QPlaceMatchReply': '_q_place_match_reply',
      'QPlaceProposedSearchResult': '_q_place_proposed_search_result',
      'QPlaceResult': '_q_place_result',
      'QPlaceSearchReply': '_q_place_search_reply',
      'QGeoCodingManager': '_q_geo_coding_manager',
      'QGeoRouteReply': '_q_geo_route_reply',
      'QGeoRoutingManagerEngine': '_q_geo_routing_manager_engine',
      'QGeoRoutingManager': '_q_geo_routing_manager',
      'QGeoServiceProvider': '_q_geo_service_provider',
      'QGeoServiceProviderFactory': '_q_geo_service_provider_factory',
      'QGeoCameraCapabilities': '_q_geo_camera_capabilities',
      'QGeoCameraData': '_q_geo_camera_data',
      'QGeoMapType': '_q_geo_map_type',
      'QGeoMappingManager': '_q_geo_mapping_manager',
      'QGeoMap': '_q_geo_map',
      'QGeoProjection': '_q_geo_projection',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QLocation',
  )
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
    'from cutienator.QtLocation import QPlaceAttribute'. Python calls this
    for a name the package does not hold yet. A class is brought in with its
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
