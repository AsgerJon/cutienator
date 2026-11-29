"""
QLowEnergyControllerPrivateBluezDBus binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qlowenergycontroller_bluezdbus_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QLowEnergyControllerPrivateBluezDBus to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QLowEnergyControllerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QBluetoothAddress
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBluetoothAddress = WAIT['QBluetoothAddress']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLowEnergyControllerPrivateBluezDBus(QLowEnergyControllerPrivate):
  """
  The cute side of Qt's QLowEnergyControllerPrivateBluezDBus: a plain Python
  object standing in front of one C++ QLowEnergyControllerPrivateBluezDBus.

  It is built on the cute 'QLowEnergyControllerPrivate', as Qt's
  QLowEnergyControllerPrivateBluezDBus is built on Qt's
  QLowEnergyControllerPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLowEnergyControllerPrivateBluezDBus that has a
  ritual and that Python can call so far, 2 names in all: 'mtu',
  'handlePeripheralRemoteDeviceChanged'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QLowEnergyControllerPrivateBluezDBus that Python can read
  are attributes, 13 in all: 'adapter', 'device', 'managerBluez',
  'deviceMonitor', 'adapterPathWithPeripheralSupport', 'remoteMtu',
  'peripheralApplication', 'peripheralConnectionManager', 'advertiser',
  'pendingConnect', 'disconnectSignalRequired', 'runningHandle',
  'jobPending'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  40 of the 42 functions Qt declares: 22 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 12 leans on
  'QLowEnergyControllerPrivateBluezDBus; 2 not a gap; 1 leans on 'vtable for
  QLowEnergyControllerPrivateBluezDBus', which Qt's source does not mark for
  use from outside Qt and has no code for that could be taken; 1 leans on
  'QLowEnergyServicePrivate; 1 leans on 'QLeDBusAdvertiser; 1 leans on
  'QLowEnergyControllerPrivate.

  What to expect
  --------------

  - The C++ QLowEnergyControllerPrivateBluezDBus is created at the first use,
    not by 'QLowEnergyControllerPrivateBluezDBus(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLowEnergyControllerPrivateBluezDBus.
  - Qt tells when it has removed the C++
    QLowEnergyControllerPrivateBluezDBus. Every call on the cute object, and
    every use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++.
  - Each name of Qt's QLowEnergyControllerPrivateBluezDBus that has no cute
    function yet, '__init__', 'characteristicPropertiesChanged',
    'connectToDeviceHelper', 'devicePropertiesChanged',
    'discoverBatteryServiceDetails', 'executeClose',
    'handleAdvertisingError', 'handlePeripheralApplicationError',
    'handlePeripheralApplicationRegistered',
    'handlePeripheralCharacteristicValueUpdate',
    'handlePeripheralConnectivityChanged',
    'handlePeripheralDescriptorValueUpdate', 'interfacesRemoved',
    'onCharReadFinished', 'onCharWriteFinished', 'onDescReadFinished',
    'onDescWriteFinished', 'prepareNextJob', 'resetController',
    'scheduleNextJob', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLowEnergyControllerPrivateBluezDBus'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLowEnergyControllerPrivateBluezDBus, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  adapter = Field()
  device = Field()
  managerBluez = Field()
  deviceMonitor = Field()
  adapterPathWithPeripheralSupport = Field()
  remoteMtu = Field()
  peripheralApplication = Field()
  peripheralConnectionManager = Field()
  advertiser = Field()
  pendingConnect = Field()
  disconnectSignalRequired = Field()
  runningHandle = Field()
  jobPending = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @adapter.GET
  def _getAdapter(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezAdapter1Interface]:
    """
    Reads Qt's data member 'QtBluetoothPrivate::OrgBluezAdapter1Interface *
    QLowEnergyControllerPrivateBluezDBus::adapter'.
    """
    #  reads the data member QtBluetoothPrivate::OrgBluezAdapter1Interface *
    #      QLowEnergyControllerPrivateBluezDBus::adapter
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus7adapter',
    )
    return QtBluetoothPrivate.OrgBluezAdapter1Interface._cuteAt(address)

  @device.GET
  def _getDevice(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezDevice1Interface]:
    """
    Reads Qt's data member 'QtBluetoothPrivate::OrgBluezDevice1Interface *
    QLowEnergyControllerPrivateBluezDBus::device'.
    """
    #  reads the data member QtBluetoothPrivate::OrgBluezDevice1Interface *
    #      QLowEnergyControllerPrivateBluezDBus::device
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus6device',
    )
    return QtBluetoothPrivate.OrgBluezDevice1Interface._cuteAt(address)

  @managerBluez.GET
  def _getManagerBluez(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    QLowEnergyControllerPrivateBluezDBus::managerBluez'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    #      QLowEnergyControllerPrivateBluezDBus::managerBluez
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus12managerBluez',
    )
    return QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface._cuteAt(address)

  @deviceMonitor.GET
  def _getDeviceMonitor(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgFreedesktopDBusPropertiesInterface]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *
    QLowEnergyControllerPrivateBluezDBus::deviceMonitor'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *
    #      QLowEnergyControllerPrivateBluezDBus::deviceMonitor
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus13deviceMonitor',
    )
    return QtBluetoothPrivate.OrgFreedesktopDBusPropertiesInterface._cuteAt(address)

  @adapterPathWithPeripheralSupport.GET
  def _getAdapterPathWithPeripheralSupport(self) -> str:
    """
    Reads Qt's data member 'QString
    QLowEnergyControllerPrivateBluezDBus::adapterPathWithPeripheralSupport'.
    """
    #  reads the data member QString QLowEnergyControllerPrivateBluezDBus::
    #      adapterPathWithPeripheralSupport
    return self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus32adapterPathWith'
        'PeripheralSupport',
    )

  @remoteMtu.GET
  def _getRemoteMtu(self) -> int:
    """
    Reads Qt's data member 'int
    QLowEnergyControllerPrivateBluezDBus::remoteMtu'.
    """
    #  reads the data member int
    #      QLowEnergyControllerPrivateBluezDBus::remoteMtu
    return self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus9remoteMtu',
    )

  @peripheralApplication.GET
  def _getPeripheralApplication(
      self,
  ) -> Optional[QtBluezPeripheralApplication]:
    """
    Reads Qt's data member 'QtBluezPeripheralApplication *
    QLowEnergyControllerPrivateBluezDBus::peripheralApplication'.
    """
    #  reads the data member QtBluezPeripheralApplication *
    #      QLowEnergyControllerPrivateBluezDBus::peripheralApplication
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus21peripheralAppli'
        'cation',
    )
    from . import QtBluezPeripheralApplication
    return QtBluezPeripheralApplication._cuteAt(address)

  @peripheralConnectionManager.GET
  def _getPeripheralConnectionManager(
      self,
  ) -> Optional[QtBluezPeripheralConnectionManager]:
    """
    Reads Qt's data member 'QtBluezPeripheralConnectionManager *
    QLowEnergyControllerPrivateBluezDBus::peripheralConnectionManager'.
    """
    #  reads the data member QtBluezPeripheralConnectionManager *
    #      QLowEnergyControllerPrivateBluezDBus::peripheralConnectionManager
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus27peripheralConne'
        'ctionManager',
    )
    from . import QtBluezPeripheralConnectionManager
    return QtBluezPeripheralConnectionManager._cuteAt(address)

  @advertiser.GET
  def _getAdvertiser(self) -> Optional[QLeDBusAdvertiser]:
    """
    Reads Qt's data member 'QLeDBusAdvertiser *
    QLowEnergyControllerPrivateBluezDBus::advertiser'.
    """
    #  reads the data member QLeDBusAdvertiser *
    #      QLowEnergyControllerPrivateBluezDBus::advertiser
    address = self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus10advertiser',
    )
    from . import QLeDBusAdvertiser
    return QLeDBusAdvertiser._cuteAt(address)

  @pendingConnect.GET
  def _getPendingConnect(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLowEnergyControllerPrivateBluezDBus::pendingConnect'.
    """
    #  reads the data member bool
    #      QLowEnergyControllerPrivateBluezDBus::pendingConnect
    return self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus14pendingConnect',
    )

  @disconnectSignalRequired.GET
  def _getDisconnectSignalRequired(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLowEnergyControllerPrivateBluezDBus::disconnectSignalRequired'.
    """
    #  reads the data member bool
    #      QLowEnergyControllerPrivateBluezDBus::disconnectSignalRequired
    return self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus24disconnectSigna'
        'lRequired',
    )

  @runningHandle.GET
  def _getRunningHandle(self) -> int:
    """
    Reads Qt's data member 'QLowEnergyHandle
    QLowEnergyControllerPrivateBluezDBus::runningHandle'.
    """
    #  reads the data member QLowEnergyHandle
    #      QLowEnergyControllerPrivateBluezDBus::runningHandle
    return self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus13runningHandle',
    )

  @jobPending.GET
  def _getJobPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLowEnergyControllerPrivateBluezDBus::jobPending'.
    """
    #  reads the data member bool
    #      QLowEnergyControllerPrivateBluezDBus::jobPending
    return self.uglySide.call(
        'ritual_get_36QLowEnergyControllerPrivateBluezDBus10jobPending',
    )

  def mtu(self) -> int:
    """
    Calls Qt's 'int QLowEnergyControllerPrivateBluezDBus::mtu() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivatebluezdbus.html#mtu
    """
    #  int QLowEnergyControllerPrivateBluezDBus::mtu() const
    return self.uglySide.call(
        'ritual_ZNK36QLowEnergyControllerPrivateBluezDBus3mtuEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @adapter.SET
  def _setAdapter(
      self,
      value: QtBluetoothPrivate.OrgBluezAdapter1Interface,
  ) -> None:
    """
    Writes Qt's data member 'QtBluetoothPrivate::OrgBluezAdapter1Interface *
    QLowEnergyControllerPrivateBluezDBus::adapter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezAdapter1Interface, NoneType)):
      raise TypeException(
          'adapter', value, QtBluetoothPrivate.OrgBluezAdapter1Interface, NoneType)
    #  writes the data member QtBluetoothPrivate::OrgBluezAdapter1Interface *
    #      QLowEnergyControllerPrivateBluezDBus::adapter
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus7adapter',
        self._addressOf(value),
    )

  @device.SET
  def _setDevice(
      self,
      value: QtBluetoothPrivate.OrgBluezDevice1Interface,
  ) -> None:
    """
    Writes Qt's data member 'QtBluetoothPrivate::OrgBluezDevice1Interface *
    QLowEnergyControllerPrivateBluezDBus::device'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezDevice1Interface, NoneType)):
      raise TypeException(
          'device', value, QtBluetoothPrivate.OrgBluezDevice1Interface, NoneType)
    #  writes the data member QtBluetoothPrivate::OrgBluezDevice1Interface *
    #      QLowEnergyControllerPrivateBluezDBus::device
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus6device',
        self._addressOf(value),
    )

  @managerBluez.SET
  def _setManagerBluez(
      self,
      value: QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    QLowEnergyControllerPrivateBluezDBus::managerBluez'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface, NoneType)):
      raise TypeException(
          'managerBluez', value, QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    #      QLowEnergyControllerPrivateBluezDBus::managerBluez
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus12managerBluez',
        self._addressOf(value),
    )

  @deviceMonitor.SET
  def _setDeviceMonitor(
      self,
      value: QtBluetoothPrivate.OrgFreedesktopDBusPropertiesInterface,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *
    QLowEnergyControllerPrivateBluezDBus::deviceMonitor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgFreedesktopDBusPropertiesInterface, NoneType)):
      raise TypeException(
          'deviceMonitor', value, QtBluetoothPrivate.OrgFreedesktopDBusPropertiesInterface, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusPropertiesInterface *
    #      QLowEnergyControllerPrivateBluezDBus::deviceMonitor
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus13deviceMonitor',
        self._addressOf(value),
    )

  @adapterPathWithPeripheralSupport.SET
  def _setAdapterPathWithPeripheralSupport(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QLowEnergyControllerPrivateBluezDBus::adapterPathWithPeripheralSupport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('adapterPathWithPeripheralSupport', value, str)
    #  writes the data member QString QLowEnergyControllerPrivateBluezDBus::
    #      adapterPathWithPeripheralSupport
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus32adapterPathWith'
        'PeripheralSupport',
        value,
    )

  @remoteMtu.SET
  def _setRemoteMtu(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QLowEnergyControllerPrivateBluezDBus::remoteMtu'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('remoteMtu', value, int)
    #  writes the data member int
    #      QLowEnergyControllerPrivateBluezDBus::remoteMtu
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus9remoteMtu', value,
    )

  @peripheralApplication.SET
  def _setPeripheralApplication(
      self,
      value: QtBluezPeripheralApplication,
  ) -> None:
    """
    Writes Qt's data member 'QtBluezPeripheralApplication *
    QLowEnergyControllerPrivateBluezDBus::peripheralApplication'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QtBluezPeripheralApplication
    if not isinstance(value, (QtBluezPeripheralApplication, NoneType)):
      raise TypeException(
          'peripheralApplication', value, QtBluezPeripheralApplication, NoneType)
    #  writes the data member QtBluezPeripheralApplication *
    #      QLowEnergyControllerPrivateBluezDBus::peripheralApplication
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus21peripheralAppli'
        'cation',
        self._addressOf(value),
    )

  @peripheralConnectionManager.SET
  def _setPeripheralConnectionManager(
      self,
      value: QtBluezPeripheralConnectionManager,
  ) -> None:
    """
    Writes Qt's data member 'QtBluezPeripheralConnectionManager *
    QLowEnergyControllerPrivateBluezDBus::peripheralConnectionManager'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QtBluezPeripheralConnectionManager
    if not isinstance(value, (QtBluezPeripheralConnectionManager, NoneType)):
      raise TypeException(
          'peripheralConnectionManager', value, QtBluezPeripheralConnectionManager, NoneType)
    #  writes the data member QtBluezPeripheralConnectionManager *
    #      QLowEnergyControllerPrivateBluezDBus::peripheralConnectionManager
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus27peripheralConne'
        'ctionManager',
        self._addressOf(value),
    )

  @advertiser.SET
  def _setAdvertiser(self, value: QLeDBusAdvertiser) -> None:
    """
    Writes Qt's data member 'QLeDBusAdvertiser *
    QLowEnergyControllerPrivateBluezDBus::advertiser'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QLeDBusAdvertiser
    if not isinstance(value, (QLeDBusAdvertiser, NoneType)):
      raise TypeException('advertiser', value, QLeDBusAdvertiser, NoneType)
    #  writes the data member QLeDBusAdvertiser *
    #      QLowEnergyControllerPrivateBluezDBus::advertiser
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus10advertiser',
        self._addressOf(value),
    )

  @pendingConnect.SET
  def _setPendingConnect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLowEnergyControllerPrivateBluezDBus::pendingConnect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pendingConnect', value, bool)
    #  writes the data member bool
    #      QLowEnergyControllerPrivateBluezDBus::pendingConnect
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus14pendingConnect',
        value,
    )

  @disconnectSignalRequired.SET
  def _setDisconnectSignalRequired(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLowEnergyControllerPrivateBluezDBus::disconnectSignalRequired'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('disconnectSignalRequired', value, bool)
    #  writes the data member bool
    #      QLowEnergyControllerPrivateBluezDBus::disconnectSignalRequired
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus24disconnectSigna'
        'lRequired',
        value,
    )

  @runningHandle.SET
  def _setRunningHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'QLowEnergyHandle
    QLowEnergyControllerPrivateBluezDBus::runningHandle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('runningHandle', value, int)
    #  writes the data member QLowEnergyHandle
    #      QLowEnergyControllerPrivateBluezDBus::runningHandle
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus13runningHandle',
        value,
    )

  @jobPending.SET
  def _setJobPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLowEnergyControllerPrivateBluezDBus::jobPending'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('jobPending', value, bool)
    #  writes the data member bool
    #      QLowEnergyControllerPrivateBluezDBus::jobPending
    self.uglySide.call(
        'ritual_set_36QLowEnergyControllerPrivateBluezDBus10jobPending',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QLowEnergyControllerPrivateBluezDBus::
    QLowEnergyControllerPrivateBluezDBus(const QString
    &adapterPathWithPeripheralSupport)': leans on 'vtable for
    QLowEnergyControllerPrivateBluezDBus', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.__init__' has no cute "
        "function yet. Qt's "
        "'QLowEnergyControllerPrivateBluezDBus::QLowEnergyControllerPrivateB"
        "luezDBus(const QString &adapterPathWithPeripheralSupport)': leans "
        "on 'vtable for QLowEnergyControllerPrivateBluezDBus', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBluetoothAddress, str, int)
  def handlePeripheralRemoteDeviceChanged(
      self,
      address: QBluetoothAddress,
      name: str,
      mtu: int,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyControllerPrivateBluezDBus::
    handlePeripheralRemoteDeviceChanged(const QBluetoothAddress &address,
    const QString &name, quint16 mtu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivatebluezdbus.html

    Parameters
    ----------

    address : QBluetoothAddress
      Passed on as a value: Qt reads the C++ QBluetoothAddress, which stays
      Python's own.

    name : str
      Passed on as it is: a QString is made of it for the call.

    mtu : int
      Passed on as it is.
    """
    #  void QLowEnergyControllerPrivateBluezDBus::
    #      handlePeripheralRemoteDeviceChanged(const QBluetoothAddress
    #      &address, const QString &name, quint16 mtu)
    self.uglySide.call(
        'ritual_ZN36QLowEnergyControllerPrivateBluezDBus35handlePeripheralR'
        'emoteDeviceChangedERK17QBluetoothAddressRK7QStringt',
        self._valueOf(address), name, mtu,
    )

  @staticmethod
  def characteristicPropertiesChanged(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyControllerPrivateBluezDBus::characteristicPropertiesChanged(
    QLowEnergyHandle charHandle, const QString &interface, const QVariantMap
    &changedProperties, const QStringList &invalidatedProperties)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.characteristicPropertiesChang"
        "ed' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::characteristicPropertiesChang"
        "ed(QLowEnergyHandle charHandle, const QString &interface, const "
        "QVariantMap &changedProperties, const QStringList "
        "&invalidatedProperties)': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def connectToDeviceHelper(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyControllerPrivateBluezDBus::connectToDeviceHelper()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'findAdapterForAddress'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.connectToDeviceHelper' has "
        "no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::connectToDeviceHelper()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'findAdapterForAddress'.")

  @staticmethod
  def devicePropertiesChanged(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyControllerPrivateBluezDBus::devicePropertiesChanged(const
    QString &interface, const QVariantMap &changedProperties, const
    QStringList &invalidatedProperties)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.devicePropertiesChanged' has "
        "no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::devicePropertiesChanged(const"
        " QString &interface, const QVariantMap &changedProperties, const "
        "QStringList &invalidatedProperties)': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def discoverBatteryServiceDetails(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyControllerPrivateBluezDBus::discoverBatteryServiceDetails(
    GattService &dbusData, QSharedPointer<QLowEnergyServicePrivate>
    serviceData)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'OrgBluezBattery1Interface'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.discoverBatteryServiceDetails"
        "' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::discoverBatteryServiceDetails"
        "(GattService &dbusData, QSharedPointer<QLowEnergyServicePrivate> "
        "serviceData)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'OrgBluezBattery1Interface'.")

  @staticmethod
  def executeClose(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::executeClose(
    QLowEnergyController::Error newError)': leans on
    'QLowEnergyControllerPrivate::setState(QLowEnergyController::
    ControllerState)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.executeClose' has no cute "
        "function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::executeClose(QLowEnergyContro"
        "ller::Error newError)': leans on "
        "'QLowEnergyControllerPrivate::setState(QLowEnergyController::Contro"
        "llerState)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def handleAdvertisingError(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyControllerPrivateBluezDBus::handleAdvertisingError()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.handleAdvertisingError' has "
        "no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::handleAdvertisingError()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_BT_BLUEZ'.")

  @staticmethod
  def handlePeripheralApplicationError(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyControllerPrivateBluezDBus::handlePeripheralApplicationError(
    )': Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.handlePeripheralApplicationEr"
        "ror' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::handlePeripheralApplicationEr"
        "ror()': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def handlePeripheralApplicationRegistered(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::
    handlePeripheralApplicationRegistered()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'QtBluezPeripheralApplication'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.handlePeripheralApplicationRe"
        "gistered' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::handlePeripheralApplicationRe"
        "gistered()': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QtBluezPeripheralApplication'.")

  @staticmethod
  def handlePeripheralCharacteristicValueUpdate(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::
    handlePeripheralCharacteristicValueUpdate(QLowEnergyHandle handle, const
    QByteArray &value)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.handlePeripheralCharacteristi"
        "cValueUpdate' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::handlePeripheralCharacteristi"
        "cValueUpdate(QLowEnergyHandle handle, const QByteArray &value)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_BT_BLUEZ'.")

  @staticmethod
  def handlePeripheralConnectivityChanged(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::
    handlePeripheralConnectivityChanged(bool connected)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.handlePeripheralConnectivityC"
        "hanged' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::handlePeripheralConnectivityC"
        "hanged(bool connected)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def handlePeripheralDescriptorValueUpdate(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::
    handlePeripheralDescriptorValueUpdate(QLowEnergyHandle
    characteristicHandle, QLowEnergyHandle descriptorHandle, const QByteArray
    &value)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.handlePeripheralDescriptorVal"
        "ueUpdate' has no cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::handlePeripheralDescriptorVal"
        "ueUpdate(QLowEnergyHandle characteristicHandle, QLowEnergyHandle "
        "descriptorHandle, const QByteArray &value)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def interfacesRemoved(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::interfacesRemoved(const
    QDBusObjectPath &objectPath, const QStringList &interfaces)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.interfacesRemoved' has no "
        "cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::interfacesRemoved(const "
        "QDBusObjectPath &objectPath, const QStringList &interfaces)': "
        "leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def onCharReadFinished(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::onCharReadFinished(
    QDBusPendingCallWatcher *call)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.onCharReadFinished' has no "
        "cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::onCharReadFinished(QDBusPendi"
        "ngCallWatcher *call)': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def onCharWriteFinished(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::onCharWriteFinished(
    QDBusPendingCallWatcher *call)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.onCharWriteFinished' has no "
        "cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::onCharWriteFinished(QDBusPend"
        "ingCallWatcher *call)': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def onDescReadFinished(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::onDescReadFinished(
    QDBusPendingCallWatcher *call)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.onDescReadFinished' has no "
        "cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::onDescReadFinished(QDBusPendi"
        "ngCallWatcher *call)': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def onDescWriteFinished(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::onDescWriteFinished(
    QDBusPendingCallWatcher *call)': leans on
    'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.onDescWriteFinished' has no "
        "cute function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::onDescWriteFinished(QDBusPend"
        "ingCallWatcher *call)': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def prepareNextJob(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::prepareNextJob()': leans
    on 'QLowEnergyControllerPrivateBluezDBus::scheduleNextJob()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.prepareNextJob' has no cute "
        "function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::prepareNextJob()': leans on "
        "'QLowEnergyControllerPrivateBluezDBus::scheduleNextJob()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def resetController(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::resetController()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QtBluezPeripheralApplication'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.resetController' has no cute "
        "function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::resetController()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QtBluezPeripheralApplication'.")

  @staticmethod
  def scheduleNextJob(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivateBluezDBus::scheduleNextJob()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivateBluezDBus.scheduleNextJob' has no cute "
        "function yet. Qt's 'void "
        "QLowEnergyControllerPrivateBluezDBus::scheduleNextJob()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QT_BT_BLUEZ'.")
