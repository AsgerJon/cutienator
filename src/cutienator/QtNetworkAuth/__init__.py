"""
The 'cutienator.QtNetworkAuth' package provides the cute classes of the
part of Qt named QtNetworkAuth, under the name PySide6 has for it.

  from cutienator.QtNetworkAuth import QOAuth1Signature, QAbstractOAuth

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
    'QOAuth1Signature',
    'QAbstractOAuth',
    'QAbstractOAuthReplyHandler',
    'QOAuth1',
    'QOAuthOobReplyHandler',
    'QAbstractOAuth2',
    'QOAuthHttpServerReplyHandler',
    'QOAuthUriSchemeReplyHandler',
    'QOAuth2AuthorizationCodeFlow',
    'QOAuth2DeviceAuthorizationFlow',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_o_auth1_signature import QOAuth1Signature
  from ._q_abstract_o_auth import QAbstractOAuth
  from ._q_abstract_o_auth_reply_handler import QAbstractOAuthReplyHandler
  from ._q_o_auth1 import QOAuth1
  from ._q_o_auth_oob_reply_handler import QOAuthOobReplyHandler
  from ._q_abstract_o_auth2 import QAbstractOAuth2
  from ._q_o_auth_http_server_reply_handler import (
      QOAuthHttpServerReplyHandler)
  from ._q_o_auth_uri_scheme_reply_handler import QOAuthUriSchemeReplyHandler
  from ._q_o_auth2_authorization_code_flow import (
      QOAuth2AuthorizationCodeFlow)
  from ._q_o_auth2_device_authorization_flow import (
      QOAuth2DeviceAuthorizationFlow)
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QOAuth1Signature': '_q_o_auth1_signature',
      'QAbstractOAuth': '_q_abstract_o_auth',
      'QAbstractOAuthReplyHandler': '_q_abstract_o_auth_reply_handler',
      'QOAuth1': '_q_o_auth1',
      'QOAuthOobReplyHandler': '_q_o_auth_oob_reply_handler',
      'QAbstractOAuth2': '_q_abstract_o_auth2',
      'QOAuthHttpServerReplyHandler': '_q_o_auth_http_server_reply_handler',
      'QOAuthUriSchemeReplyHandler': '_q_o_auth_uri_scheme_reply_handler',
      'QOAuth2AuthorizationCodeFlow': '_q_o_auth2_authorization_code_flow',
      'QOAuth2DeviceAuthorizationFlow':
          '_q_o_auth2_device_authorization_flow',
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
    'from cutienator.QtNetworkAuth import QOAuth1Signature'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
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
