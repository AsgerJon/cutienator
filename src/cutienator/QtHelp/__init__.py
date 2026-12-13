"""
The 'cutienator.QtHelp' package provides the cute classes of the part of
Qt named QtHelp, under the name PySide6 has for it.

  from cutienator.QtHelp import QHelpLink, QHelpSearchQuery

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
    'QHelpLink',
    'QHelpSearchQuery',
    'QCompressedHelpInfo',
    'QHelpGlobal',
    'QHelpContentItem',
    'QHelpFilterData',
    'QHelpSearchResult',
    'QHelpEngineCore',
    'QHelpContentModel',
    'QHelpEngine',
    'QHelpSearchEngine',
    'QHelpSearchEngineCore',
    'QHelpIndexModel',
    'QHelpFilterEngine',
    'QHelpFilterSettingsWidget',
    'QHelpSearchQueryWidget',
    'QHelpSearchResultWidget',
    'QHelpIndexWidget',
    'QHelpContentWidget',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_help_link import QHelpLink
  from ._q_help_search_query import QHelpSearchQuery
  from ._q_compressed_help_info import QCompressedHelpInfo
  from ._q_help_global import QHelpGlobal
  from ._q_help_content_item import QHelpContentItem
  from ._q_help_filter_data import QHelpFilterData
  from ._q_help_search_result import QHelpSearchResult
  from ._q_help_engine_core import QHelpEngineCore
  from ._q_help_content_model import QHelpContentModel
  from ._q_help_engine import QHelpEngine
  from ._q_help_search_engine import QHelpSearchEngine
  from ._q_help_search_engine_core import QHelpSearchEngineCore
  from ._q_help_index_model import QHelpIndexModel
  from ._q_help_filter_engine import QHelpFilterEngine
  from ._q_help_filter_settings_widget import QHelpFilterSettingsWidget
  from ._q_help_search_query_widget import QHelpSearchQueryWidget
  from ._q_help_search_result_widget import QHelpSearchResultWidget
  from ._q_help_index_widget import QHelpIndexWidget
  from ._q_help_content_widget import QHelpContentWidget
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QHelpLink': '_q_help_link',
      'QHelpSearchQuery': '_q_help_search_query',
      'QCompressedHelpInfo': '_q_compressed_help_info',
      'QHelpGlobal': '_q_help_global',
      'QHelpContentItem': '_q_help_content_item',
      'QHelpFilterData': '_q_help_filter_data',
      'QHelpSearchResult': '_q_help_search_result',
      'QHelpEngineCore': '_q_help_engine_core',
      'QHelpContentModel': '_q_help_content_model',
      'QHelpEngine': '_q_help_engine',
      'QHelpSearchEngine': '_q_help_search_engine',
      'QHelpSearchEngineCore': '_q_help_search_engine_core',
      'QHelpIndexModel': '_q_help_index_model',
      'QHelpFilterEngine': '_q_help_filter_engine',
      'QHelpFilterSettingsWidget': '_q_help_filter_settings_widget',
      'QHelpSearchQueryWidget': '_q_help_search_query_widget',
      'QHelpSearchResultWidget': '_q_help_search_result_widget',
      'QHelpIndexWidget': '_q_help_index_widget',
      'QHelpContentWidget': '_q_help_content_widget',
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
    'from cutienator.QtHelp import QHelpLink'. Python calls this for a name
    the package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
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
