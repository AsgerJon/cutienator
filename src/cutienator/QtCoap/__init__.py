"""
The 'cutienator.QtCoap' package provides the cute classes of the part of
Qt named QtCoap, under the name PySide6 has for it.

  from cutienator.QtCoap import QCoapPrivateKey, QCoapOption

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
    'Error',
    'Method',
    'MulticastGroup',
    'Port',
    'ResponseCode',
    'SecurityMode',
    'DefaultPort',
    'DefaultSecurePort',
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
  from ._error import Error
  from ._method import Method
  from ._multicast_group import MulticastGroup
  from ._port import Port
  from ._response_code import ResponseCode
  from ._security_mode import SecurityMode

  DefaultPort = Port.DefaultPort
  DefaultSecurePort = Port.DefaultSecurePort
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtCoap'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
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
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'Error': '_error',
      'Method': '_method',
      'MulticastGroup': '_multicast_group',
      'Port': '_port',
      'ResponseCode': '_response_code',
      'SecurityMode': '_security_mode',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'DefaultPort': 'Port',
      'DefaultSecurePort': 'Port',
  }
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
    'from cutienator.QtCoap import QCoapPrivateKey'. Python calls this for a
    name the package does not hold yet. A class is brought in with its file,
    which brings in the files that class needs and no others. A namespace is
    a package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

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
