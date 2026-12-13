"""
The 'cutienator.QtProtobuf' package provides the cute classes of the
part of Qt named QtProtobuf, under the name PySide6 has for it.

  from cutienator.QtProtobuf import QProtobufRepeatedIterator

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
    'QProtobufRepeatedIterator',
    'QAbstractProtobufSerializer',
    'QProtobufMessage',
    'QProtobufJsonSerializer',
    'QProtobufMapEntryBase',
    'QProtobufMessageDeleter',
    'QProtobufSerializer',
    'ProtoTypeRegistrar',
    'WireTypes',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_protobuf_repeated_iterator import QProtobufRepeatedIterator
  from ._q_abstract_protobuf_serializer import QAbstractProtobufSerializer
  from ._q_protobuf_message import QProtobufMessage
  from ._q_protobuf_json_serializer import QProtobufJsonSerializer
  from ._q_protobuf_map_entry_base import QProtobufMapEntryBase
  from ._q_protobuf_message_deleter import QProtobufMessageDeleter
  from ._q_protobuf_serializer import QProtobufSerializer
  from ._proto_type_registrar import ProtoTypeRegistrar
  from ._wire_types import WireTypes
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtProtobuf'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QProtobufRepeatedIterator': '_q_protobuf_repeated_iterator',
      'QAbstractProtobufSerializer': '_q_abstract_protobuf_serializer',
      'QProtobufMessage': '_q_protobuf_message',
      'QProtobufJsonSerializer': '_q_protobuf_json_serializer',
      'QProtobufMapEntryBase': '_q_protobuf_map_entry_base',
      'QProtobufMessageDeleter': '_q_protobuf_message_deleter',
      'QProtobufSerializer': '_q_protobuf_serializer',
      'ProtoTypeRegistrar': '_proto_type_registrar',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'WireTypes': '_wire_types',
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
      ('_proto_type_registrar',
       'ProtoTypeRegistrar'):
          'QtProtobuf.ProtoTypeRegistrar',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtProtobuf import QProtobufRepeatedIterator'. Python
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
