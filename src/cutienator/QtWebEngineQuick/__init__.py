"""
The 'cutienator.QtWebEngineQuick' package provides the cute classes of
the part of Qt named QtWebEngineQuick, under the name PySide6 has for
it.

  from cutienator.QtWebEngineQuick import QQuickWebEngineDownloadRequest

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

Qt's namespace 'QtWebEngineQuick' is this package: its one function,
'initialize', which belongs to no class, is brought in the same way.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QQuickWebEngineAction',
    'QQuickWebEngineAuthenticationDialogRequest',
    'QQuickWebEngineClientCertificateOption',
    'QQuickWebEngineClientCertificateSelection',
    'QQuickWebEngineColorDialogRequest',
    'QQuickWebEngineDownloadRequest',
    'QQuickWebEngineFileDialogRequest',
    'QQuickWebEngineFrame',
    'QQuickWebEngineJavaScriptDialogRequest',
    'QQuickWebEngineNewWindowRequest',
    'QQuickWebEngineProfile',
    'QQuickWebEngineScriptCollection',
    'QQuickWebEngineSettings',
    'QQuickWebEngineTooltipRequest',
    'QQuickWebEngineTouchSelectionMenuRequest',
    'QQuickWebEngineView',
    'initialize',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._initialize_function import initialize
  from ._q_quick_web_engine_action import QQuickWebEngineAction
  from ._q_quick_web_engine_authentication_dialog_request import (
      QQuickWebEngineAuthenticationDialogRequest)
  from ._q_quick_web_engine_client_certificate_option import (
      QQuickWebEngineClientCertificateOption)
  from ._q_quick_web_engine_client_certificate_selection import (
      QQuickWebEngineClientCertificateSelection)
  from ._q_quick_web_engine_color_dialog_request import (
      QQuickWebEngineColorDialogRequest)
  from ._q_quick_web_engine_download_request import (
      QQuickWebEngineDownloadRequest)
  from ._q_quick_web_engine_file_dialog_request import (
      QQuickWebEngineFileDialogRequest)
  from ._q_quick_web_engine_frame import QQuickWebEngineFrame
  from ._q_quick_web_engine_java_script_dialog_request import (
      QQuickWebEngineJavaScriptDialogRequest)
  from ._q_quick_web_engine_new_window_request import (
      QQuickWebEngineNewWindowRequest)
  from ._q_quick_web_engine_profile import QQuickWebEngineProfile
  from ._q_quick_web_engine_script_collection import (
      QQuickWebEngineScriptCollection)
  from ._q_quick_web_engine_settings import QQuickWebEngineSettings
  from ._q_quick_web_engine_tooltip_request import (
      QQuickWebEngineTooltipRequest)
  from ._q_quick_web_engine_touch_selection_menu_request import (
      QQuickWebEngineTouchSelectionMenuRequest)
  from ._q_quick_web_engine_view import QQuickWebEngineView
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtWebEngineQuick'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QQuickWebEngineAction': '_q_quick_web_engine_action',
      'QQuickWebEngineAuthenticationDialogRequest':
          '_q_quick_web_engine_authentication_dialog_request',
      'QQuickWebEngineClientCertificateOption':
          '_q_quick_web_engine_client_certificate_option',
      'QQuickWebEngineClientCertificateSelection':
          '_q_quick_web_engine_client_certificate_selection',
      'QQuickWebEngineColorDialogRequest':
          '_q_quick_web_engine_color_dialog_request',
      'QQuickWebEngineDownloadRequest':
          '_q_quick_web_engine_download_request',
      'QQuickWebEngineFileDialogRequest':
          '_q_quick_web_engine_file_dialog_request',
      'QQuickWebEngineFrame': '_q_quick_web_engine_frame',
      'QQuickWebEngineJavaScriptDialogRequest':
          '_q_quick_web_engine_java_script_dialog_request',
      'QQuickWebEngineNewWindowRequest':
          '_q_quick_web_engine_new_window_request',
      'QQuickWebEngineProfile': '_q_quick_web_engine_profile',
      'QQuickWebEngineScriptCollection':
          '_q_quick_web_engine_script_collection',
      'QQuickWebEngineSettings': '_q_quick_web_engine_settings',
      'QQuickWebEngineTooltipRequest': '_q_quick_web_engine_tooltip_request',
      'QQuickWebEngineTouchSelectionMenuRequest':
          '_q_quick_web_engine_touch_selection_menu_request',
      'QQuickWebEngineView': '_q_quick_web_engine_view',
      'initialize': '_initialize_function',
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
    'from cutienator.QtWebEngineQuick import QQuickWebEngineDownloadRequest'.
    Python calls this for a name the package does not hold yet. A class is
    brought in with its file, which brings in the files that class needs and
    no others. A namespace is a package of its own. A member of an
    enumerating class is taken from that class: C++ has it as a name of the
    package itself. What this gives is kept here for the next time.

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
