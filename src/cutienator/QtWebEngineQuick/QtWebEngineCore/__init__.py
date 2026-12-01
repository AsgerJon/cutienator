"""
The namespace 'QtWebEngineCore' of Qt, a package of 'cutienator.QtWebEngineQuick':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtWebEngineQuick import QtWebEngineCore
  QtWebEngineCore.AutofillPopupEventFilter

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'AutofillPopupEventFilter',
    'RenderWidgetHostViewQtDelegateQuickAccessible',
    'UIDelegatesManager',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt_web_engine_core__autofill_popup_event_filter import AutofillPopupEventFilter
  from .._qt_web_engine_core__render_widget_host_view_qt_delegate_quick_accessible import RenderWidgetHostViewQtDelegateQuickAccessible
  from .._qt_web_engine_core__u_i_delegates_manager import UIDelegatesManager
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'AutofillPopupEventFilter': '_qt_web_engine_core__autofill_popup_event_filter',
      'RenderWidgetHostViewQtDelegateQuickAccessible': '_qt_web_engine_core__render_widget_host_view_qt_delegate_quick_accessible',
      'UIDelegatesManager': '_qt_web_engine_core__u_i_delegates_manager',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = (
      '...QtWebEngineWidgets.QtWebEngineCore',
  )


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QtWebEngineCore.AutofillPopupEventFilter'. Python calls
    this for a name the package does not hold yet, and what it gives is kept
    here for the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('..%s' % __class_files__[name], __name__)
      value = getattr(module, name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name))
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the namespace, brought in or not."""
    return [*__all__]
