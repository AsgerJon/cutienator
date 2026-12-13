"""
The 'cutienator.QtDBus' package provides the cute classes of the part of
Qt named QtDBus, under the name PySide6 has for it.

  from cutienator.QtDBus import QDBusReply, DBusFault

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

Beside Qt's classes, cutienator's own of D-Bus a program uses, written
by hand: 'DBusFault', the error a call of another program raises;
'DBusTyped', a value sent as exactly a type of D-Bus; 'DBusTranslator'
and 'DBusTranslators', to have a service of D-Bus spoken for where no
D-Bus runs, as on Windows and macOS; see 'DBusTranslators'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QDBusReply',
    'DBusFault',
    'DBusTyped',
    'DBusTranslator',
    'DBusTranslators',
    'QDBusUnixFileDescriptor',
    'QDBusObjectPath',
    'QDBusSignature',
    'QDBusAbstractAdaptor',
    'QDBusConnection',
    'QDBusMessage',
    'QDBusError',
    'QDBusServer',
    'QDBusServiceWatcher',
    'QDBusAbstractInterfaceBase',
    'QDBusAbstractInterface',
    'QDBusVirtualObject',
    'QDBusVariant',
    'QDBusArgument',
    'QDBusConnectionInterface',
    'QDBusContext',
    'QDBusPendingCall',
    'QDBusInterface',
    'QDBusMetaType',
    'QDBusPendingCallWatcher',
    'QDBusPendingReplyBase',
    'QDBus',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_d_bus_reply import QDBusReply
  from ._d_bus_fault import DBusFault
  from ._d_bus_typed import DBusTyped
  from ._d_bus_translator import DBusTranslator
  from ._d_bus_translators import DBusTranslators
  from ._q_d_bus_unix_file_descriptor import QDBusUnixFileDescriptor
  from ._q_d_bus_object_path import QDBusObjectPath
  from ._q_d_bus_signature import QDBusSignature
  from ._q_d_bus_abstract_adaptor import QDBusAbstractAdaptor
  from ._q_d_bus_connection import QDBusConnection
  from ._q_d_bus_message import QDBusMessage
  from ._q_d_bus_error import QDBusError
  from ._q_d_bus_server import QDBusServer
  from ._q_d_bus_service_watcher import QDBusServiceWatcher
  from ._q_d_bus_abstract_interface_base import QDBusAbstractInterfaceBase
  from ._q_d_bus_abstract_interface import QDBusAbstractInterface
  from ._q_d_bus_virtual_object import QDBusVirtualObject
  from ._q_d_bus_variant import QDBusVariant
  from ._q_d_bus_argument import QDBusArgument
  from ._q_d_bus_connection_interface import QDBusConnectionInterface
  from ._q_d_bus_context import QDBusContext
  from ._q_d_bus_pending_call import QDBusPendingCall
  from ._q_d_bus_interface import QDBusInterface
  from ._q_d_bus_meta_type import QDBusMetaType
  from ._q_d_bus_pending_call_watcher import QDBusPendingCallWatcher
  from ._q_d_bus_pending_reply_base import QDBusPendingReplyBase
  from . import QDBus
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QDBusReply': '_q_d_bus_reply',
      'DBusFault': '_d_bus_fault',
      'DBusTyped': '_d_bus_typed',
      'DBusTranslator': '_d_bus_translator',
      'DBusTranslators': '_d_bus_translators',
      'QDBusUnixFileDescriptor': '_q_d_bus_unix_file_descriptor',
      'QDBusObjectPath': '_q_d_bus_object_path',
      'QDBusSignature': '_q_d_bus_signature',
      'QDBusAbstractAdaptor': '_q_d_bus_abstract_adaptor',
      'QDBusConnection': '_q_d_bus_connection',
      'QDBusMessage': '_q_d_bus_message',
      'QDBusError': '_q_d_bus_error',
      'QDBusServer': '_q_d_bus_server',
      'QDBusServiceWatcher': '_q_d_bus_service_watcher',
      'QDBusAbstractInterfaceBase': '_q_d_bus_abstract_interface_base',
      'QDBusAbstractInterface': '_q_d_bus_abstract_interface',
      'QDBusVirtualObject': '_q_d_bus_virtual_object',
      'QDBusVariant': '_q_d_bus_variant',
      'QDBusArgument': '_q_d_bus_argument',
      'QDBusConnectionInterface': '_q_d_bus_connection_interface',
      'QDBusContext': '_q_d_bus_context',
      'QDBusPendingCall': '_q_d_bus_pending_call',
      'QDBusInterface': '_q_d_bus_interface',
      'QDBusMetaType': '_q_d_bus_meta_type',
      'QDBusPendingCallWatcher': '_q_d_bus_pending_call_watcher',
      'QDBusPendingReplyBase': '_q_d_bus_pending_reply_base',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QDBus',
  )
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
    'from cutienator.QtDBus import QDBusReply'. Python calls this for a name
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
