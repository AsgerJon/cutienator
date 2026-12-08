"""
The 'cutienator.QtCoap' package provides the cute classes of the part of
Qt named QtCoap, under the name PySide6 has for it.

  from cutienator.QtCoap import CoapExchangeData, QCoapResourcePrivate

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
    'QCoapPrivateKey',
    'QCoapOption',
    'QCoapMessage',
    'QCoapRequest',
    'QCoapResource',
    'QCoapReply',
    'QCoapSecurityConfiguration',
    'QCoapResourceDiscoveryReply',
    'QCoapClient',
    'QtCoap',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_coap_private_key import QCoapPrivateKey
  from ._q_coap_option import QCoapOption
  from ._q_coap_message import QCoapMessage
  from ._q_coap_request import QCoapRequest
  from ._q_coap_resource import QCoapResource
  from ._q_coap_reply import QCoapReply
  from ._q_coap_security_configuration import QCoapSecurityConfiguration
  from ._q_coap_resource_discovery_reply import QCoapResourceDiscoveryReply
  from ._q_coap_client import QCoapClient
  from . import QtCoap
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QCoapPrivateKey': '_q_coap_private_key',
      'QCoapOption': '_q_coap_option',
      'QCoapMessage': '_q_coap_message',
      'QCoapRequest': '_q_coap_request',
      'QCoapResource': '_q_coap_resource',
      'QCoapReply': '_q_coap_reply',
      'QCoapSecurityConfiguration': '_q_coap_security_configuration',
      'QCoapResourceDiscoveryReply': '_q_coap_resource_discovery_reply',
      'QCoapClient': '_q_coap_client',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QtCoap',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtCoap import QCoapClient'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
      globals()[name] = value
      return value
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
