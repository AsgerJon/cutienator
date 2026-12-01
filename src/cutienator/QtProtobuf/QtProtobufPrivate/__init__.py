"""
The namespace 'QtProtobufPrivate' of Qt, a package of 'cutienator.QtProtobuf':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtProtobuf import QtProtobufPrivate
  QtProtobufPrivate.QProtobufFieldInfo

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from .._qt_protobuf_private import QtProtobufPrivate as _Enums

#  The enums of the namespace, and the names of their
#  members, as names of the package itself, where C++ has
#  them: 'Qt.AlignLeft'.
globals().update({
    name: value for name, value in _Enums.__dict__.items()
    if not name.startswith('_')})

__all__ = (
    'QProtobufFieldInfo',
    'QProtobufPropertyOrdering',
    'SerializationHandler',
    'QProtobufPropertyOrderingBuilder',
    'QProtobufOneof',
    'QProtobufLazyMessagePointerBase',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt_protobuf_private__q_protobuf_field_info import QProtobufFieldInfo
  from .._qt_protobuf_private__q_protobuf_property_ordering import QProtobufPropertyOrdering
  from .._qt_protobuf_private__serialization_handler import SerializationHandler
  from .._qt_protobuf_private__q_protobuf_property_ordering_builder import QProtobufPropertyOrderingBuilder
  from .._qt_protobuf_private__q_protobuf_oneof import QProtobufOneof
  from .._qt_protobuf_private__q_protobuf_lazy_message_pointer_base import QProtobufLazyMessagePointerBase
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QProtobufFieldInfo': '_qt_protobuf_private__q_protobuf_field_info',
      'QProtobufPropertyOrdering': '_qt_protobuf_private__q_protobuf_property_ordering',
      'SerializationHandler': '_qt_protobuf_private__serialization_handler',
      'QProtobufPropertyOrderingBuilder': '_qt_protobuf_private__q_protobuf_property_ordering_builder',
      'QProtobufOneof': '_qt_protobuf_private__q_protobuf_oneof',
      'QProtobufLazyMessagePointerBase': '_qt_protobuf_private__q_protobuf_lazy_message_pointer_base',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QtProtobufPrivate.QProtobufFieldInfo'. Python calls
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
    return [*__all__, *(
        name for name in _Enums.__dict__ if not name.startswith('_'))]
