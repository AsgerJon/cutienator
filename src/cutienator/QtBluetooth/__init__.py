"""
The 'cutienator.QtBluetooth' package provides the cute classes of the
part of Qt named QtBluetooth, under the name PySide6 has for it.

  from cutienator.QtBluetooth import AclData, L2CapHeader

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
    'QLowEnergyAdvertisingParameters',
    'QLowEnergyConnectionParameters',
    'QBluetoothUuid',
    'QBluetoothAddress',
    'QLowEnergyAdvertisingData',
    'QLowEnergyDescriptorData',
    'QBluetoothDeviceInfo',
    'QBluetoothHostInfo',
    'QBluetoothLocalDevice',
    'QBluetoothDeviceDiscoveryAgent',
    'QBluetoothServiceInfo',
    'QLowEnergyCharacteristic',
    'QLowEnergyCharacteristicData',
    'QLowEnergyDescriptor',
    'QLowEnergyService',
    'QLowEnergyServiceData',
    'QLowEnergyController',
    'QBluetoothServer',
    'QBluetoothServiceDiscoveryAgent',
    'QBluetoothSocket',
    'QBluetooth',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_low_energy_advertising_parameters import QLowEnergyAdvertisingParameters
  from ._q_low_energy_connection_parameters import QLowEnergyConnectionParameters
  from ._q_bluetooth_uuid import QBluetoothUuid
  from ._q_bluetooth_address import QBluetoothAddress
  from ._q_low_energy_advertising_data import QLowEnergyAdvertisingData
  from ._q_low_energy_descriptor_data import QLowEnergyDescriptorData
  from ._q_bluetooth_device_info import QBluetoothDeviceInfo
  from ._q_bluetooth_host_info import QBluetoothHostInfo
  from ._q_bluetooth_local_device import QBluetoothLocalDevice
  from ._q_bluetooth_device_discovery_agent import QBluetoothDeviceDiscoveryAgent
  from ._q_bluetooth_service_info import QBluetoothServiceInfo
  from ._q_low_energy_characteristic import QLowEnergyCharacteristic
  from ._q_low_energy_characteristic_data import QLowEnergyCharacteristicData
  from ._q_low_energy_descriptor import QLowEnergyDescriptor
  from ._q_low_energy_service import QLowEnergyService
  from ._q_low_energy_service_data import QLowEnergyServiceData
  from ._q_low_energy_controller import QLowEnergyController
  from ._q_bluetooth_server import QBluetoothServer
  from ._q_bluetooth_service_discovery_agent import QBluetoothServiceDiscoveryAgent
  from ._q_bluetooth_socket import QBluetoothSocket
  from . import QBluetooth
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QLowEnergyAdvertisingParameters': '_q_low_energy_advertising_parameters',
      'QLowEnergyConnectionParameters': '_q_low_energy_connection_parameters',
      'QBluetoothUuid': '_q_bluetooth_uuid',
      'QBluetoothAddress': '_q_bluetooth_address',
      'QLowEnergyAdvertisingData': '_q_low_energy_advertising_data',
      'QLowEnergyDescriptorData': '_q_low_energy_descriptor_data',
      'QBluetoothDeviceInfo': '_q_bluetooth_device_info',
      'QBluetoothHostInfo': '_q_bluetooth_host_info',
      'QBluetoothLocalDevice': '_q_bluetooth_local_device',
      'QBluetoothDeviceDiscoveryAgent': '_q_bluetooth_device_discovery_agent',
      'QBluetoothServiceInfo': '_q_bluetooth_service_info',
      'QLowEnergyCharacteristic': '_q_low_energy_characteristic',
      'QLowEnergyCharacteristicData': '_q_low_energy_characteristic_data',
      'QLowEnergyDescriptor': '_q_low_energy_descriptor',
      'QLowEnergyService': '_q_low_energy_service',
      'QLowEnergyServiceData': '_q_low_energy_service_data',
      'QLowEnergyController': '_q_low_energy_controller',
      'QBluetoothServer': '_q_bluetooth_server',
      'QBluetoothServiceDiscoveryAgent': '_q_bluetooth_service_discovery_agent',
      'QBluetoothSocket': '_q_bluetooth_socket',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QBluetooth',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_bluetooth_service_info',
       'QBluetoothServiceInfo.Alternative'):
          'QBluetoothServiceInfo.Alternative',
      ('_q_bluetooth_service_info',
       'QBluetoothServiceInfo.Sequence'):
          'QBluetoothServiceInfo.Sequence',
      ('_q_low_energy_advertising_parameters',
       'QLowEnergyAdvertisingParameters.AddressInfo'):
          'QLowEnergyAdvertisingParameters.AddressInfo',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtBluetooth import QBluetoothSocket'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
      globals()[name] = value
      return value
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
