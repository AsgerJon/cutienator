"""
The namespace 'QRemoteObjectInternalTypes' of Qt, a package of 'cutienator.QtRemoteObjects':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtRemoteObjects import QRemoteObjectInternalTypes
  QRemoteObjectInternalTypes.ClassData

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
    'ClassData',
    'ClassProperty',
    'ClassSignal',
    'ClassSlot',
    'EnumData',
    'EnumPair',
    'GadgetData',
    'GadgetProperty',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._q_remote_object_internal_types__class_data import ClassData
  from .._q_remote_object_internal_types__class_property import ClassProperty
  from .._q_remote_object_internal_types__class_signal import ClassSignal
  from .._q_remote_object_internal_types__class_slot import ClassSlot
  from .._q_remote_object_internal_types__enum_data import EnumData
  from .._q_remote_object_internal_types__enum_pair import EnumPair
  from .._q_remote_object_internal_types__gadget_data import GadgetData
  from .._q_remote_object_internal_types__gadget_property import GadgetProperty
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'ClassData': '_q_remote_object_internal_types__class_data',
      'ClassProperty': '_q_remote_object_internal_types__class_property',
      'ClassSignal': '_q_remote_object_internal_types__class_signal',
      'ClassSlot': '_q_remote_object_internal_types__class_slot',
      'EnumData': '_q_remote_object_internal_types__enum_data',
      'EnumPair': '_q_remote_object_internal_types__enum_pair',
      'GadgetData': '_q_remote_object_internal_types__gadget_data',
      'GadgetProperty': '_q_remote_object_internal_types__gadget_property',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QRemoteObjectInternalTypes.ClassData'. Python calls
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
