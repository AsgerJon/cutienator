"""
The 'cutienator.QtWebEngineCore' package provides the cute classes of
the part of Qt named QtWebEngineCore, under the name PySide6 has for it.

  from cutienator.QtWebEngineCore import QWebEngineHistoryItem

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

Qt's functions that belong to no class, as 'qWebEngineVersion', are
written by hand on 2026-12-16, each in a file of its own, and brought in
as a class is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QWebEngineHistoryItem',
    'QWebEngineSettings',
    'QWebEngineHttpRequest',
    'QWebEngineUrlRequestInfo',
    'QWebEngineCertificateError',
    'QWebEngineClientHints',
    'QWebEngineContextMenuRequest',
    'QWebEngineDesktopMediaRequest',
    'QWebEngineDownloadRequest',
    'QWebEngineExtensionInfo',
    'QWebEngineFileSystemAccessRequest',
    'QWebEngineFindTextResult',
    'QWebEngineFullScreenRequest',
    'QWebEngineHistory',
    'QWebEngineLoadingInfo',
    'QWebEngineNavigationRequest',
    'QWebEngineNotification',
    'QWebEnginePermission',
    'QWebEngineQuotaRequest',
    'QWebEngineRegisterProtocolHandlerRequest',
    'QWebEngineScript',
    'QWebEngineUrlRequestInterceptor',
    'QWebEngineUrlRequestJob',
    'QWebEngineUrlScheme',
    'QWebEngineWebAuthPinRequest',
    'QWebEngineWebAuthUxRequest',
    'QWebEngineCookieStore',
    'QWebEngineExtensionManager',
    'QWebEngineHistoryModel',
    'QWebEngineScriptCollection',
    'QWebEngineUrlSchemeHandler',
    'QWebEngineClientCertificateSelection',
    'QWebEngineClientCertificateStore',
    'QWebEngineProfile',
    'QWebEngineFrame',
    'QWebEngineProfileBuilder',
    'QWebEngineNewWindowRequest',
    'QWebEnginePage',
    'qWebEngineVersion',
    'qWebEngineChromiumVersion',
    'qWebEngineChromiumSecurityPatchVersion',
    'qWebEngineProcessName',
    'qWebEngineGetDomainAndRegistry',
    'ReferrerPolicy',
    'QWebEngineGlobalSettings',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_web_engine_history_item import QWebEngineHistoryItem
  from ._q_web_engine_settings import QWebEngineSettings
  from ._q_web_engine_http_request import QWebEngineHttpRequest
  from ._q_web_engine_url_request_info import QWebEngineUrlRequestInfo
  from ._q_web_engine_certificate_error import QWebEngineCertificateError
  from ._q_web_engine_client_hints import QWebEngineClientHints
  from ._q_web_engine_context_menu_request import (
      QWebEngineContextMenuRequest)
  from ._q_web_engine_desktop_media_request import (
      QWebEngineDesktopMediaRequest)
  from ._q_web_engine_download_request import QWebEngineDownloadRequest
  from ._q_web_engine_extension_info import QWebEngineExtensionInfo
  from ._q_web_engine_file_system_access_request import (
      QWebEngineFileSystemAccessRequest)
  from ._q_web_engine_find_text_result import QWebEngineFindTextResult
  from ._q_web_engine_full_screen_request import QWebEngineFullScreenRequest
  from ._q_web_engine_history import QWebEngineHistory
  from ._q_web_engine_loading_info import QWebEngineLoadingInfo
  from ._q_web_engine_navigation_request import QWebEngineNavigationRequest
  from ._q_web_engine_notification import QWebEngineNotification
  from ._q_web_engine_permission import QWebEnginePermission
  from ._q_web_engine_quota_request import QWebEngineQuotaRequest
  from ._q_web_engine_register_protocol_handler_request import (
      QWebEngineRegisterProtocolHandlerRequest)
  from ._q_web_engine_script import QWebEngineScript
  from ._q_web_engine_url_request_interceptor import (
      QWebEngineUrlRequestInterceptor)
  from ._q_web_engine_url_request_job import QWebEngineUrlRequestJob
  from ._q_web_engine_url_scheme import QWebEngineUrlScheme
  from ._q_web_engine_web_auth_pin_request import QWebEngineWebAuthPinRequest
  from ._q_web_engine_web_auth_ux_request import QWebEngineWebAuthUxRequest
  from ._q_web_engine_cookie_store import QWebEngineCookieStore
  from ._q_web_engine_extension_manager import QWebEngineExtensionManager
  from ._q_web_engine_history_model import QWebEngineHistoryModel
  from ._q_web_engine_script_collection import QWebEngineScriptCollection
  from ._q_web_engine_url_scheme_handler import QWebEngineUrlSchemeHandler
  from ._q_web_engine_client_certificate_selection import (
      QWebEngineClientCertificateSelection)
  from ._q_web_engine_client_certificate_store import (
      QWebEngineClientCertificateStore)
  from ._q_web_engine_profile import QWebEngineProfile
  from ._q_web_engine_frame import QWebEngineFrame
  from ._q_web_engine_profile_builder import QWebEngineProfileBuilder
  from ._q_web_engine_new_window_request import QWebEngineNewWindowRequest
  from ._q_web_engine_page import QWebEnginePage
  from ._q_web_engine_version import qWebEngineVersion
  from ._q_web_engine_chromium_version import qWebEngineChromiumVersion
  from ._q_web_engine_chromium_security_patch_version import (
      qWebEngineChromiumSecurityPatchVersion)
  from ._q_web_engine_process_name import qWebEngineProcessName
  from ._q_web_engine_get_domain_and_registry import (
      qWebEngineGetDomainAndRegistry)
  from ._referrer_policy import ReferrerPolicy
  from . import QWebEngineGlobalSettings
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtWebEngineCore'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QWebEngineHistoryItem': '_q_web_engine_history_item',
      'QWebEngineSettings': '_q_web_engine_settings',
      'QWebEngineHttpRequest': '_q_web_engine_http_request',
      'QWebEngineUrlRequestInfo': '_q_web_engine_url_request_info',
      'QWebEngineCertificateError': '_q_web_engine_certificate_error',
      'QWebEngineClientHints': '_q_web_engine_client_hints',
      'QWebEngineContextMenuRequest': '_q_web_engine_context_menu_request',
      'QWebEngineDesktopMediaRequest': '_q_web_engine_desktop_media_request',
      'QWebEngineDownloadRequest': '_q_web_engine_download_request',
      'QWebEngineExtensionInfo': '_q_web_engine_extension_info',
      'QWebEngineFileSystemAccessRequest':
          '_q_web_engine_file_system_access_request',
      'QWebEngineFindTextResult': '_q_web_engine_find_text_result',
      'QWebEngineFullScreenRequest': '_q_web_engine_full_screen_request',
      'QWebEngineHistory': '_q_web_engine_history',
      'QWebEngineLoadingInfo': '_q_web_engine_loading_info',
      'QWebEngineNavigationRequest': '_q_web_engine_navigation_request',
      'QWebEngineNotification': '_q_web_engine_notification',
      'QWebEnginePermission': '_q_web_engine_permission',
      'QWebEngineQuotaRequest': '_q_web_engine_quota_request',
      'QWebEngineRegisterProtocolHandlerRequest':
          '_q_web_engine_register_protocol_handler_request',
      'QWebEngineScript': '_q_web_engine_script',
      'QWebEngineUrlRequestInterceptor':
          '_q_web_engine_url_request_interceptor',
      'QWebEngineUrlRequestJob': '_q_web_engine_url_request_job',
      'QWebEngineUrlScheme': '_q_web_engine_url_scheme',
      'QWebEngineWebAuthPinRequest': '_q_web_engine_web_auth_pin_request',
      'QWebEngineWebAuthUxRequest': '_q_web_engine_web_auth_ux_request',
      'QWebEngineCookieStore': '_q_web_engine_cookie_store',
      'QWebEngineExtensionManager': '_q_web_engine_extension_manager',
      'QWebEngineHistoryModel': '_q_web_engine_history_model',
      'QWebEngineScriptCollection': '_q_web_engine_script_collection',
      'QWebEngineUrlSchemeHandler': '_q_web_engine_url_scheme_handler',
      'QWebEngineClientCertificateSelection':
          '_q_web_engine_client_certificate_selection',
      'QWebEngineClientCertificateStore':
          '_q_web_engine_client_certificate_store',
      'QWebEngineProfile': '_q_web_engine_profile',
      'QWebEngineFrame': '_q_web_engine_frame',
      'QWebEngineProfileBuilder': '_q_web_engine_profile_builder',
      'QWebEngineNewWindowRequest': '_q_web_engine_new_window_request',
      'QWebEnginePage': '_q_web_engine_page',
      'qWebEngineVersion': '_q_web_engine_version',
      'qWebEngineChromiumVersion': '_q_web_engine_chromium_version',
      'qWebEngineChromiumSecurityPatchVersion':
          '_q_web_engine_chromium_security_patch_version',
      'qWebEngineProcessName': '_q_web_engine_process_name',
      'qWebEngineGetDomainAndRegistry':
          '_q_web_engine_get_domain_and_registry',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'ReferrerPolicy': '_referrer_policy',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QWebEngineGlobalSettings',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_web_engine_cookie_store',
       'QWebEngineCookieStore.FilterRequest'):
          'QWebEngineCookieStore.FilterRequest',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtWebEngineCore import QWebEngineHistoryItem'. Python
    calls this for a name the package does not hold yet. A class is brought
    in with its file, which brings in the files that class needs and no
    others. A namespace is a package of its own. A member of an enumerating
    class is taken from that class: C++ has it as a name of the package
    itself. What this gives is kept here for the next time.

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
