"""
The namespace 'QRangeModelDetails' of Qt, a package of
'cutienator.QtCore': what Qt writes inside it, under the names C++ has
for it.

  from cutienator.QtCore import QRangeModelDetails
  QRangeModelDetails.ConnectionStorage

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
    'ConnectionStorage',
    'DroppedEntryCell',
    'PropertyCache',
    'AutoConnectContext',
    'Mutable',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._connection_storage import ConnectionStorage
  from ._dropped_entry_cell import DroppedEntryCell
  from ._property_cache import PropertyCache
  from ._auto_connect_context import AutoConnectContext
  from ._mutable import Mutable
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QRangeModelDetails'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'ConnectionStorage': '_connection_storage',
      'DroppedEntryCell': '_dropped_entry_cell',
      'PropertyCache': '_property_cache',
      'AutoConnectContext': '_auto_connect_context',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'Mutable': '_mutable',
  }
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
  __late_names__ = {
      ('_auto_connect_context',
       'AutoConnectContext'):
          'QRangeModelDetails.AutoConnectContext',
      ('_connection_storage',
       'ConnectionStorage'):
          'QRangeModelDetails.ConnectionStorage',
      ('_connection_storage',
       'ConnectionStorage.Connection'):
          'QRangeModelDetails.ConnectionStorage.Connection',
      ('_dropped_entry_cell',
       'DroppedEntryCell'):
          'QRangeModelDetails.DroppedEntryCell',
      ('_property_cache',
       'PropertyCache'):
          'QRangeModelDetails.PropertyCache',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtCore.QRangeModelDetails import ConnectionStorage'.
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
