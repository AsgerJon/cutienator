"""
The 'cutienator.QtHttpServer' package provides the cute classes of the
part of Qt named QtHttpServer, under the name PySide6 has for it.

  from cutienator.QtHttpServer import QHttpServerHttp2Data, QHttpServerHttp2Queue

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
    'QHttpServerWebSocketUpgradeResponse',
    'QHttpServerConfiguration',
    'QHttpServerResponse',
    'QHttpServerResponder',
    'QHttpServerRequest',
    'QAbstractHttpServer',
    'QHttpServerRouterRule',
    'QHttpServer',
    'QHttpServerRouter',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_http_server_web_socket_upgrade_response import QHttpServerWebSocketUpgradeResponse
  from ._q_http_server_configuration import QHttpServerConfiguration
  from ._q_http_server_response import QHttpServerResponse
  from ._q_http_server_responder import QHttpServerResponder
  from ._q_http_server_request import QHttpServerRequest
  from ._q_abstract_http_server import QAbstractHttpServer
  from ._q_http_server_router_rule import QHttpServerRouterRule
  from ._q_http_server import QHttpServer
  from ._q_http_server_router import QHttpServerRouter
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QHttpServerWebSocketUpgradeResponse': '_q_http_server_web_socket_upgrade_response',
      'QHttpServerConfiguration': '_q_http_server_configuration',
      'QHttpServerResponse': '_q_http_server_response',
      'QHttpServerResponder': '_q_http_server_responder',
      'QHttpServerRequest': '_q_http_server_request',
      'QAbstractHttpServer': '_q_abstract_http_server',
      'QHttpServerRouterRule': '_q_http_server_router_rule',
      'QHttpServer': '_q_http_server',
      'QHttpServerRouter': '_q_http_server_router',
  }
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtHttpServer import QHttpServerRouter'. Python calls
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
