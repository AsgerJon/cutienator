"""
The 'cutienator.QtRemoteObjects' package provides the cute classes of
the part of Qt named QtRemoteObjects, under the name PySide6 has for it.

  from cutienator.QtRemoteObjects import ModelInfo, SourceApiMap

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
    'ModelInfo',
    'SourceApiMap',
    'QRemoteObjectSourceLocationInfo',
    'QConnectionAbstractServer',
    'QQnxNativeServer',
    'QtROClientFactory',
    'QtROServerFactory',
    'QRemoteObjectAbstractPersistedStore',
    'QtROIoDeviceBase',
    'QRemoteObjectSettingsStore',
    'QtROServerIoDevice',
    'QRemoteObjectNode',
    'QRemoteObjectReplica',
    'QRemoteObjectPendingCall',
    'QRemoteObjectRegistry',
    'QtROClientIoDevice',
    'QIOQnxSource',
    'QQnxNativeIo',
    'QRemoteObjectDynamicReplica',
    'QRemoteObjectHostBase',
    'QRemoteObjectPendingCallWatcher',
    'QAbstractItemModelReplica',
    'QRemoteObjectHost',
    'QRemoteObjectRegistryHost',
    'QRemoteObjectSourceLocations',
    'InitialAction',
    'QRemoteObjectPacketTypeEnum',
    'FetchRootSize',
    'PrefetchData',
    'Invalid',
    'Handshake',
    'InitPacket',
    'InitDynamicPacket',
    'AddObject',
    'RemoveObject',
    'InvokePacket',
    'InvokeReplyPacket',
    'PropertyChangePacket',
    'ObjectList',
    'Ping',
    'Pong',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._model_info import ModelInfo
  from ._source_api_map import SourceApiMap
  from ._q_remote_object_source_location_info import (
      QRemoteObjectSourceLocationInfo)
  from ._q_connection_abstract_server import QConnectionAbstractServer
  from ._q_qnx_native_server import QQnxNativeServer
  from ._qt_r_o_client_factory import QtROClientFactory
  from ._qt_r_o_server_factory import QtROServerFactory
  from ._q_remote_object_abstract_persisted_store import (
      QRemoteObjectAbstractPersistedStore)
  from ._qt_r_o_io_device_base import QtROIoDeviceBase
  from ._q_remote_object_settings_store import QRemoteObjectSettingsStore
  from ._qt_r_o_server_io_device import QtROServerIoDevice
  from ._q_remote_object_node import QRemoteObjectNode
  from ._q_remote_object_replica import QRemoteObjectReplica
  from ._q_remote_object_pending_call import QRemoteObjectPendingCall
  from ._q_remote_object_registry import QRemoteObjectRegistry
  from ._qt_r_o_client_io_device import QtROClientIoDevice
  from ._q_i_o_qnx_source import QIOQnxSource
  from ._q_qnx_native_io import QQnxNativeIo
  from ._q_remote_object_dynamic_replica import QRemoteObjectDynamicReplica
  from ._q_remote_object_host_base import QRemoteObjectHostBase
  from ._q_remote_object_pending_call_watcher import (
      QRemoteObjectPendingCallWatcher)
  from ._q_abstract_item_model_replica import QAbstractItemModelReplica
  from ._q_remote_object_host import QRemoteObjectHost
  from ._q_remote_object_registry_host import QRemoteObjectRegistryHost
  from ._q_remote_object_source_location_info import (
      QRemoteObjectSourceLocations)
  from ._initial_action import InitialAction
  from ._q_remote_object_packet_type_enum import QRemoteObjectPacketTypeEnum

  FetchRootSize = InitialAction.FetchRootSize
  PrefetchData = InitialAction.PrefetchData
  Invalid = QRemoteObjectPacketTypeEnum.Invalid
  Handshake = QRemoteObjectPacketTypeEnum.Handshake
  InitPacket = QRemoteObjectPacketTypeEnum.InitPacket
  InitDynamicPacket = QRemoteObjectPacketTypeEnum.InitDynamicPacket
  AddObject = QRemoteObjectPacketTypeEnum.AddObject
  RemoveObject = QRemoteObjectPacketTypeEnum.RemoveObject
  InvokePacket = QRemoteObjectPacketTypeEnum.InvokePacket
  InvokeReplyPacket = QRemoteObjectPacketTypeEnum.InvokeReplyPacket
  PropertyChangePacket = QRemoteObjectPacketTypeEnum.PropertyChangePacket
  ObjectList = QRemoteObjectPacketTypeEnum.ObjectList
  Ping = QRemoteObjectPacketTypeEnum.Ping
  Pong = QRemoteObjectPacketTypeEnum.Pong
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtRemoteObjects'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'ModelInfo': '_model_info',
      'SourceApiMap': '_source_api_map',
      'QRemoteObjectSourceLocationInfo':
          '_q_remote_object_source_location_info',
      'QConnectionAbstractServer': '_q_connection_abstract_server',
      'QQnxNativeServer': '_q_qnx_native_server',
      'QtROClientFactory': '_qt_r_o_client_factory',
      'QtROServerFactory': '_qt_r_o_server_factory',
      'QRemoteObjectAbstractPersistedStore':
          '_q_remote_object_abstract_persisted_store',
      'QtROIoDeviceBase': '_qt_r_o_io_device_base',
      'QRemoteObjectSettingsStore': '_q_remote_object_settings_store',
      'QtROServerIoDevice': '_qt_r_o_server_io_device',
      'QRemoteObjectNode': '_q_remote_object_node',
      'QRemoteObjectReplica': '_q_remote_object_replica',
      'QRemoteObjectPendingCall': '_q_remote_object_pending_call',
      'QRemoteObjectRegistry': '_q_remote_object_registry',
      'QtROClientIoDevice': '_qt_r_o_client_io_device',
      'QIOQnxSource': '_q_i_o_qnx_source',
      'QQnxNativeIo': '_q_qnx_native_io',
      'QRemoteObjectDynamicReplica': '_q_remote_object_dynamic_replica',
      'QRemoteObjectHostBase': '_q_remote_object_host_base',
      'QRemoteObjectPendingCallWatcher':
          '_q_remote_object_pending_call_watcher',
      'QAbstractItemModelReplica': '_q_abstract_item_model_replica',
      'QRemoteObjectHost': '_q_remote_object_host',
      'QRemoteObjectRegistryHost': '_q_remote_object_registry_host',
      'QRemoteObjectSourceLocations':
          '_q_remote_object_source_location_info',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'InitialAction': '_initial_action',
      'QRemoteObjectPacketTypeEnum': '_q_remote_object_packet_type_enum',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'FetchRootSize': 'InitialAction',
      'PrefetchData': 'InitialAction',
      'Invalid': 'QRemoteObjectPacketTypeEnum',
      'Handshake': 'QRemoteObjectPacketTypeEnum',
      'InitPacket': 'QRemoteObjectPacketTypeEnum',
      'InitDynamicPacket': 'QRemoteObjectPacketTypeEnum',
      'AddObject': 'QRemoteObjectPacketTypeEnum',
      'RemoveObject': 'QRemoteObjectPacketTypeEnum',
      'InvokePacket': 'QRemoteObjectPacketTypeEnum',
      'InvokeReplyPacket': 'QRemoteObjectPacketTypeEnum',
      'PropertyChangePacket': 'QRemoteObjectPacketTypeEnum',
      'ObjectList': 'QRemoteObjectPacketTypeEnum',
      'Ping': 'QRemoteObjectPacketTypeEnum',
      'Pong': 'QRemoteObjectPacketTypeEnum',
  }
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
    'from cutienator.QtRemoteObjects import ModelInfo'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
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
