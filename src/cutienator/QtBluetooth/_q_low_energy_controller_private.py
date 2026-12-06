"""
QLowEnergyControllerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qlowenergycontrollerbase_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QLowEnergyControllerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import QLowEnergyController, QLowEnergyService

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
  from . import QBluetoothUuid, QLowEnergyAdvertisingData
  from . import QLowEnergyAdvertisingParameters, QLowEnergyCharacteristic
  from . import QLowEnergyConnectionParameters, QLowEnergyDescriptor
  from . import QLowEnergyServiceData, QLowEnergyServicePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBluetoothUuid = WAIT['QBluetoothUuid']
  QByteArray = WAIT['QByteArray']
  QLowEnergyAdvertisingData = WAIT['QLowEnergyAdvertisingData']
  QLowEnergyAdvertisingParameters = WAIT['QLowEnergyAdvertisingParameters']
  QLowEnergyConnectionParameters = WAIT['QLowEnergyConnectionParameters']
  QLowEnergyServiceData = WAIT['QLowEnergyServiceData']
  QLowEnergyServicePrivate = WAIT['QLowEnergyServicePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLowEnergyControllerPrivate(QObject):
  """
  The cute side of Qt's QLowEnergyControllerPrivate: a plain Python object
  standing in front of one C++ QLowEnergyControllerPrivate.

  It is built on the cute 'QObject', as Qt's QLowEnergyControllerPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLowEnergyControllerPrivate that has a ritual and
  that Python can call so far, 25 names in all: 'metaObject', 'init',
  'connectToDevice', 'disconnectFromDevice', 'discoverServices',
  'discoverServiceDetails', 'readCharacteristic', 'readDescriptor',
  'writeCharacteristic', 'writeDescriptor', 'startAdvertising',
  'stopAdvertising', 'requestConnectionUpdate', 'addToGenericAttributeList',
  'mtu', 'readRssi', 'addServiceHelper', 'isValidLocalAdapter', 'setError',
  'serviceForHandle', 'characteristicForHandle', 'descriptorForHandle',
  'updateValueOfCharacteristic', 'updateValueOfDescriptor', 'q_func'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QLowEnergyControllerPrivate that
  Python can read are attributes, 11 in all: 'role', 'addressType', 'state',
  'error', 'errorString', 'remoteDevice', 'localAdapter', 'lastLocalHandle',
  'remoteName', 'deviceUuid', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QLowEnergyControllerPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QLowEnergyControllerPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QLowEnergyControllerPrivate::~QLowEnergyControllerPrivate()': the
    destructor: Python never removes a C++ QLowEnergyControllerPrivate.
  - Qt's 'const QLowEnergyController *QLowEnergyControllerPrivate::q_func()
    const': takes in Python what 'QLowEnergyController
    *QLowEnergyControllerPrivate::q_func()' takes.

  What has no ritual
  ------------------

  6 of the 35 functions Qt declares: 2 not a gap; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open; 1 Qt's library has no name for it, and its code in Qt's
  source does not compile apart from its file; 1 leans on
  'QLowEnergyControllerPrivate; 1 leans on 'QLowEnergyServicePrivate.

  What to expect
  --------------

  - The C++ QLowEnergyControllerPrivate is created at the first use, not by
    'QLowEnergyControllerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLowEnergyControllerPrivate.
  - Qt tells when it has removed the C++ QLowEnergyControllerPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QLowEnergyControllerPrivate that has no cute function
    yet, '__init__', 'invalidateServices', 'setState', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLowEnergyControllerPrivate'

  #  A C++ QLowEnergyControllerPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLowEnergyControllerPrivate'

  #  The functions Qt calls itself that QLowEnergyControllerPrivate is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'readCharacteristic': (
          'void QLowEnergyControllerPrivate::readCharacteristic(const '
          'QSharedPointer<QLowEnergyServicePrivate>, const '
          'QLowEnergyHandle)',
      ),
      'readDescriptor': (
          'void QLowEnergyControllerPrivate::readDescriptor(const '
          'QSharedPointer<QLowEnergyServicePrivate>, const '
          'QLowEnergyHandle, const QLowEnergyHandle)',
      ),
      'writeCharacteristic': (
          'void QLowEnergyControllerPrivate::writeCharacteristic(const '
          'QSharedPointer<QLowEnergyServicePrivate>, const '
          'QLowEnergyHandle, const QByteArray &, '
          'QLowEnergyService::WriteMode)',
      ),
      'writeDescriptor': (
          'void QLowEnergyControllerPrivate::writeDescriptor(const '
          'QSharedPointer<QLowEnergyServicePrivate>, const '
          'QLowEnergyHandle, const QLowEnergyHandle, const QByteArray &)',
      ),
  }

  #  The functions Qt calls itself that QLowEnergyControllerPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'init': (
          ('_ZN27QLowEnergyControllerPrivate4initEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'connectToDevice': (
          ('_ZN27QLowEnergyControllerPrivate15connectToDeviceEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'disconnectFromDevice': (
          ('_ZN27QLowEnergyControllerPrivate20disconnectFromDeviceEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'discoverServices': (
          ('_ZN27QLowEnergyControllerPrivate16discoverServicesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'discoverServiceDetails': (
          ('_ZN27QLowEnergyControllerPrivate22discoverServiceDetailsERK14QB'
           'luetoothUuidN17QLowEnergyService13DiscoveryModeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtBluetooth:QBluetoothUuid'),
               ('int', 'enum',
                'QtBluetooth:QLowEnergyService.DiscoveryMode'),
           )),
      ),
      'startAdvertising': (
          ('_ZN27QLowEnergyControllerPrivate16startAdvertisingERK31QLowEner'
           'gyAdvertisingParametersRK25QLowEnergyAdvertisingDataS5_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'QtBluetooth:QLowEnergyAdvertisingParameters'),
               ('address', 'value', 'QtBluetooth:QLowEnergyAdvertisingData'),
               ('address', 'value', 'QtBluetooth:QLowEnergyAdvertisingData'),
           )),
      ),
      'stopAdvertising': (
          ('_ZN27QLowEnergyControllerPrivate15stopAdvertisingEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'requestConnectionUpdate': (
          ('_ZN27QLowEnergyControllerPrivate23requestConnectionUpdateERK30Q'
           'LowEnergyConnectionParameters',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'QtBluetooth:QLowEnergyConnectionParameters'),
           )),
      ),
      'addToGenericAttributeList': (
          ('_ZN27QLowEnergyControllerPrivate25addToGenericAttributeListERK2'
           '1QLowEnergyServiceDatat',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtBluetooth:QLowEnergyServiceData'),
               ('unsigned short', 'number', ''),
           )),
      ),
      'mtu': (
          ('_ZNK27QLowEnergyControllerPrivate3mtuEv',
           ('int', 'number', ''),
           ()),
      ),
      'readRssi': (
          ('_ZN27QLowEnergyControllerPrivate8readRssiEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'addServiceHelper': (
          ('_ZN27QLowEnergyControllerPrivate16addServiceHelperERK21QLowEner'
           'gyServiceData',
           ('address', 'address', 'QtBluetooth:QLowEnergyService'),
           (
               ('address', 'value', 'QtBluetooth:QLowEnergyServiceData'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLowEnergyControllerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  role = Field()
  addressType = Field()
  state = Field()
  error = Field()
  errorString = Field()
  remoteDevice = Field()
  localAdapter = Field()
  lastLocalHandle = Field()
  remoteName = Field()
  deviceUuid = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @role.GET
  def _getRole(self) -> QLowEnergyController.Role:
    """
    Reads Qt's data member 'QLowEnergyController::Role
    QLowEnergyControllerPrivate::role'.
    """
    #  reads the data member QLowEnergyController::Role
    #      QLowEnergyControllerPrivate::role
    return QLowEnergyController.Role(self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate4role',
    ))

  @addressType.GET
  def _getAddressType(self) -> QLowEnergyController.RemoteAddressType:
    """
    Reads Qt's data member 'QLowEnergyController::RemoteAddressType
    QLowEnergyControllerPrivate::addressType'.
    """
    #  reads the data member QLowEnergyController::RemoteAddressType
    #      QLowEnergyControllerPrivate::addressType
    return QLowEnergyController.RemoteAddressType(self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate11addressType',
    ))

  @state.GET
  def _getState(self) -> QLowEnergyController.ControllerState:
    """
    Reads Qt's data member 'QLowEnergyController::ControllerState
    QLowEnergyControllerPrivate::state'.
    """
    #  reads the data member QLowEnergyController::ControllerState
    #      QLowEnergyControllerPrivate::state
    return QLowEnergyController.ControllerState(self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate5state',
    ))

  @error.GET
  def _getError(self) -> QLowEnergyController.Error:
    """
    Reads Qt's data member 'QLowEnergyController::Error
    QLowEnergyControllerPrivate::error'.
    """
    #  reads the data member QLowEnergyController::Error
    #      QLowEnergyControllerPrivate::error
    return QLowEnergyController.Error(self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QLowEnergyControllerPrivate::errorString'.
    """
    #  reads the data member QString QLowEnergyControllerPrivate::errorString
    return self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate11errorString',
    )

  @remoteDevice.GET
  def _getRemoteDevice(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QLowEnergyControllerPrivate::remoteDevice' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QLowEnergyControllerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBluetoothAddress
    #      QLowEnergyControllerPrivate::remoteDevice
    address = self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate12remoteDevice',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @localAdapter.GET
  def _getLocalAdapter(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QLowEnergyControllerPrivate::localAdapter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QLowEnergyControllerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBluetoothAddress
    #      QLowEnergyControllerPrivate::localAdapter
    address = self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate12localAdapter',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @lastLocalHandle.GET
  def _getLastLocalHandle(self) -> int:
    """
    Reads Qt's data member 'QLowEnergyHandle
    QLowEnergyControllerPrivate::lastLocalHandle'.
    """
    #  reads the data member QLowEnergyHandle
    #      QLowEnergyControllerPrivate::lastLocalHandle
    return self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate15lastLocalHandle',
    )

  @remoteName.GET
  def _getRemoteName(self) -> str:
    """
    Reads Qt's data member 'QString QLowEnergyControllerPrivate::remoteName'.
    """
    #  reads the data member QString QLowEnergyControllerPrivate::remoteName
    return self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate10remoteName',
    )

  @deviceUuid.GET
  def _getDeviceUuid(self) -> QBluetoothUuid:
    """
    Reads Qt's data member 'QBluetoothUuid
    QLowEnergyControllerPrivate::deviceUuid' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QLowEnergyControllerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBluetoothUuid
    #      QLowEnergyControllerPrivate::deviceUuid
    address = self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate10deviceUuid',
    )
    from . import QBluetoothUuid
    return QBluetoothUuid._cuteInside(address, self)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QLowEnergyController]:
    """
    Reads Qt's data member 'QLowEnergyController *
    QLowEnergyControllerPrivate::q_ptr'.
    """
    #  reads the data member QLowEnergyController *
    #      QLowEnergyControllerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_27QLowEnergyControllerPrivate5q_ptr',
    )
    return QLowEnergyController._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QLowEnergyControllerPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QLowEnergyControllerPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QLowEnergyControllerPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def mtu(self) -> int:
    """
    Qt's 'int QLowEnergyControllerPrivate::mtu() const', an abstract method:
    a class built on QLowEnergyControllerPrivate writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#mtu
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @role.SET
  def _setRole(self, value: QLowEnergyController.Role) -> None:
    """
    Writes Qt's data member 'QLowEnergyController::Role
    QLowEnergyControllerPrivate::role'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyController.Role):
      raise TypeException('role', value, QLowEnergyController.Role)
    #  writes the data member QLowEnergyController::Role
    #      QLowEnergyControllerPrivate::role
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate4role', value.value,
    )

  @addressType.SET
  def _setAddressType(
      self,
      value: QLowEnergyController.RemoteAddressType,
  ) -> None:
    """
    Writes Qt's data member 'QLowEnergyController::RemoteAddressType
    QLowEnergyControllerPrivate::addressType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyController.RemoteAddressType):
      raise TypeException(
          'addressType', value, QLowEnergyController.RemoteAddressType)
    #  writes the data member QLowEnergyController::RemoteAddressType
    #      QLowEnergyControllerPrivate::addressType
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate11addressType', value.value,
    )

  @state.SET
  def _setState(self, value: QLowEnergyController.ControllerState) -> None:
    """
    Writes Qt's data member 'QLowEnergyController::ControllerState
    QLowEnergyControllerPrivate::state'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyController.ControllerState):
      raise TypeException(
          'state', value, QLowEnergyController.ControllerState)
    #  writes the data member QLowEnergyController::ControllerState
    #      QLowEnergyControllerPrivate::state
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate5state', value.value,
    )

  @error.SET
  def _setError(self, value: QLowEnergyController.Error) -> None:
    """
    Writes Qt's data member 'QLowEnergyController::Error
    QLowEnergyControllerPrivate::error'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyController.Error):
      raise TypeException('error', value, QLowEnergyController.Error)
    #  writes the data member QLowEnergyController::Error
    #      QLowEnergyControllerPrivate::error
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QLowEnergyControllerPrivate::errorString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString
    #      QLowEnergyControllerPrivate::errorString
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate11errorString', value,
    )

  @remoteDevice.SET
  def _setRemoteDevice(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QLowEnergyControllerPrivate::remoteDevice'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('remoteDevice', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QLowEnergyControllerPrivate::remoteDevice
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate12remoteDevice',
        self._valueOf(value),
    )

  @localAdapter.SET
  def _setLocalAdapter(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QLowEnergyControllerPrivate::localAdapter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('localAdapter', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QLowEnergyControllerPrivate::localAdapter
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate12localAdapter',
        self._valueOf(value),
    )

  @lastLocalHandle.SET
  def _setLastLocalHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'QLowEnergyHandle
    QLowEnergyControllerPrivate::lastLocalHandle'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastLocalHandle', value, int)
    #  writes the data member QLowEnergyHandle
    #      QLowEnergyControllerPrivate::lastLocalHandle
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate15lastLocalHandle', value,
    )

  @remoteName.SET
  def _setRemoteName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QLowEnergyControllerPrivate::remoteName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('remoteName', value, str)
    #  writes the data member QString QLowEnergyControllerPrivate::remoteName
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate10remoteName', value,
    )

  @deviceUuid.SET
  def _setDeviceUuid(self, value: QBluetoothUuid) -> None:
    """
    Writes Qt's data member 'QBluetoothUuid
    QLowEnergyControllerPrivate::deviceUuid'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothUuid
    if not isinstance(value, QBluetoothUuid):
      raise TypeException('deviceUuid', value, QBluetoothUuid)
    #  writes the data member QBluetoothUuid
    #      QLowEnergyControllerPrivate::deviceUuid
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate10deviceUuid',
        self._valueOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QLowEnergyController) -> None:
    """
    Writes Qt's data member 'QLowEnergyController *
    QLowEnergyControllerPrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QLowEnergyController, NoneType)):
      raise TypeException('q_ptr', value, QLowEnergyController, NoneType)
    #  writes the data member QLowEnergyController *
    #      QLowEnergyControllerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_27QLowEnergyControllerPrivate5q_ptr',
        self._addressOf(value),
    )

  @overload(QLowEnergyController.Error)
  def setError(self, newError: QLowEnergyController.Error) -> None:
    """
    Calls Qt's 'void
    QLowEnergyControllerPrivate::setError(QLowEnergyController::Error
    newError)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#setError

    Parameters
    ----------

    newError : QLowEnergyController.Error
      Passed on as its number.
    """
    #  void QLowEnergyControllerPrivate::setError(QLowEnergyController::Error
    #      newError)
    self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate8setErrorEN20QLowEnergyContr'
        'oller5ErrorE',
        newError.value,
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
    Qt's 'QLowEnergyControllerPrivate::QLowEnergyControllerPrivate()': the
    class is abstract, so C++ cannot make one, and the Cute++ class does not
    fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivate.__init__' has no cute function yet. "
        "Qt's 'QLowEnergyControllerPrivate::QLowEnergyControllerPrivate()': "
        "the class is abstract, so C++ cannot make one, and the Cute++ "
        "class does not fill in every function it leaves open.")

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

  @abstract
  def init(self) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::init()', an abstract method: a
    class built on QLowEnergyControllerPrivate writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#init
    """

  @abstract
  def connectToDevice(self) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::connectToDevice()', an abstract
    method: a class built on QLowEnergyControllerPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#connectToDevice
    """

  @abstract
  def disconnectFromDevice(self) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::disconnectFromDevice()', an
    abstract method: a class built on QLowEnergyControllerPrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html
    """

  @abstract
  def discoverServices(self) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::discoverServices()', an abstract
    method: a class built on QLowEnergyControllerPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#discoverServices
    """

  @overload(QBluetoothUuid, QLowEnergyService.DiscoveryMode)
  @abstract
  def discoverServiceDetails(
      self,
      service: QBluetoothUuid,
      mode: QLowEnergyService.DiscoveryMode,
  ) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::discoverServiceDetails(const
    QBluetoothUuid &service, QLowEnergyService::DiscoveryMode mode)', an
    abstract method: a class built on QLowEnergyControllerPrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    service : QBluetoothUuid
      Passed on as a value: Qt reads the C++ QBluetoothUuid, which stays
      Python's own.

    mode : QLowEnergyService.DiscoveryMode
      Passed on as its number.
    """

  @overload(QLowEnergyServicePrivate, int)
  @overload(NoneType, int)
  def readCharacteristic(
      self,
      service: Optional[QLowEnergyServicePrivate],
      charHandle: int,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyControllerPrivate::readCharacteristic(const
    QSharedPointer<QLowEnergyServicePrivate> service, const QLowEnergyHandle
    charHandle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    service : Optional[QLowEnergyServicePrivate]
      Passed on as a QSharedPointer<QLowEnergyServicePrivate> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    charHandle : int
      Passed on as it is.
    """
    #  void QLowEnergyControllerPrivate::readCharacteristic(const
    #      QSharedPointer<QLowEnergyServicePrivate> service, const
    #      QLowEnergyHandle charHandle)
    self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate18readCharacteristicE14QShar'
        'edPointerI24QLowEnergyServicePrivateEt',
        self._sharedOf(service, 'QtBluetooth',
        'QLowEnergyControllerPrivate__qsp_QLowEnergyServicePrivate'),
        charHandle,
    )

  @overload(QLowEnergyServicePrivate, int, int)
  @overload(NoneType, int, int)
  def readDescriptor(
      self,
      service: Optional[QLowEnergyServicePrivate],
      charHandle: int,
      descriptorHandle: int,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyControllerPrivate::readDescriptor(const
    QSharedPointer<QLowEnergyServicePrivate> service, const QLowEnergyHandle
    charHandle, const QLowEnergyHandle descriptorHandle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#readDescriptor

    Parameters
    ----------

    service : Optional[QLowEnergyServicePrivate]
      Passed on as a QSharedPointer<QLowEnergyServicePrivate> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    charHandle : int
      Passed on as it is.

    descriptorHandle : int
      Passed on as it is.
    """
    #  void QLowEnergyControllerPrivate::readDescriptor(const
    #      QSharedPointer<QLowEnergyServicePrivate> service, const
    #      QLowEnergyHandle charHandle, const QLowEnergyHandle
    #      descriptorHandle)
    self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate14readDescriptorE14QSharedPo'
        'interI24QLowEnergyServicePrivateEtt',
        self._sharedOf(service, 'QtBluetooth',
        'QLowEnergyControllerPrivate__qsp_QLowEnergyServicePrivate'),
        charHandle, descriptorHandle,
    )

  @overload(
      QLowEnergyServicePrivate, int, QByteArray, QLowEnergyService.WriteMode,
  )
  @overload(NoneType, int, QByteArray, QLowEnergyService.WriteMode)
  def writeCharacteristic(
      self,
      service: Optional[QLowEnergyServicePrivate],
      charHandle: int,
      newValue: QByteArray,
      writeMode: QLowEnergyService.WriteMode,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyControllerPrivate::writeCharacteristic(const
    QSharedPointer<QLowEnergyServicePrivate> service, const QLowEnergyHandle
    charHandle, const QByteArray &newValue, QLowEnergyService::WriteMode
    writeMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    service : Optional[QLowEnergyServicePrivate]
      Passed on as a QSharedPointer<QLowEnergyServicePrivate> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    charHandle : int
      Passed on as it is.

    newValue : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    writeMode : QLowEnergyService.WriteMode
      Passed on as its number.
    """
    #  void QLowEnergyControllerPrivate::writeCharacteristic(const
    #      QSharedPointer<QLowEnergyServicePrivate> service, const
    #      QLowEnergyHandle charHandle, const QByteArray &newValue,
    #      QLowEnergyService::WriteMode writeMode)
    self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate19writeCharacteristicE14QSha'
        'redPointerI24QLowEnergyServicePrivateEtRK10QByteArrayN17QLowEnergy'
        'Service9WriteModeE',
        self._sharedOf(service, 'QtBluetooth',
        'QLowEnergyControllerPrivate__qsp_QLowEnergyServicePrivate'),
        charHandle, self._valueOf(newValue), writeMode.value,
    )

  @overload(QLowEnergyServicePrivate, int, int, QByteArray)
  @overload(NoneType, int, int, QByteArray)
  def writeDescriptor(
      self,
      service: Optional[QLowEnergyServicePrivate],
      charHandle: int,
      descriptorHandle: int,
      newValue: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyControllerPrivate::writeDescriptor(const
    QSharedPointer<QLowEnergyServicePrivate> service, const QLowEnergyHandle
    charHandle, const QLowEnergyHandle descriptorHandle, const QByteArray
    &newValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#writeDescriptor

    Parameters
    ----------

    service : Optional[QLowEnergyServicePrivate]
      Passed on as a QSharedPointer<QLowEnergyServicePrivate> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    charHandle : int
      Passed on as it is.

    descriptorHandle : int
      Passed on as it is.

    newValue : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QLowEnergyControllerPrivate::writeDescriptor(const
    #      QSharedPointer<QLowEnergyServicePrivate> service, const
    #      QLowEnergyHandle charHandle, const QLowEnergyHandle
    #      descriptorHandle, const QByteArray &newValue)
    self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate15writeDescriptorE14QSharedP'
        'ointerI24QLowEnergyServicePrivateEttRK10QByteArray',
        self._sharedOf(service, 'QtBluetooth',
        'QLowEnergyControllerPrivate__qsp_QLowEnergyServicePrivate'),
        charHandle, descriptorHandle, self._valueOf(newValue),
    )

  @overload(
      QLowEnergyAdvertisingParameters, QLowEnergyAdvertisingData,
      QLowEnergyAdvertisingData,
  )
  @abstract
  def startAdvertising(
      self,
      params: QLowEnergyAdvertisingParameters,
      advertisingData: QLowEnergyAdvertisingData,
      scanResponseData: QLowEnergyAdvertisingData,
  ) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::startAdvertising(const
    QLowEnergyAdvertisingParameters &params, const QLowEnergyAdvertisingData
    &advertisingData, const QLowEnergyAdvertisingData &scanResponseData)', an
    abstract method: a class built on QLowEnergyControllerPrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#startAdvertising

    Parameters
    ----------

    params : QLowEnergyAdvertisingParameters
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingParameters,
      which stays Python's own.

    advertisingData : QLowEnergyAdvertisingData
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingData, which
      stays Python's own.

    scanResponseData : QLowEnergyAdvertisingData
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingData, which
      stays Python's own.
    """

  @abstract
  def stopAdvertising(self) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::stopAdvertising()', an abstract
    method: a class built on QLowEnergyControllerPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#stopAdvertising
    """

  @overload(QLowEnergyConnectionParameters)
  @abstract
  def requestConnectionUpdate(
      self,
      params: QLowEnergyConnectionParameters,
  ) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::requestConnectionUpdate(const
    QLowEnergyConnectionParameters &params)', an abstract method: a class
    built on QLowEnergyControllerPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    params : QLowEnergyConnectionParameters
      Passed on as a value: Qt reads the C++ QLowEnergyConnectionParameters,
      which stays Python's own.
    """

  @overload(QLowEnergyServiceData, int)
  @abstract
  def addToGenericAttributeList(
      self,
      service: QLowEnergyServiceData,
      startHandle: int,
  ) -> None:
    """
    Qt's 'void QLowEnergyControllerPrivate::addToGenericAttributeList(const
    QLowEnergyServiceData &service, QLowEnergyHandle startHandle)', an
    abstract method: a class built on QLowEnergyControllerPrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    service : QLowEnergyServiceData
      Passed on as a value: Qt reads the C++ QLowEnergyServiceData, which
      stays Python's own.

    startHandle : int
      Passed on as it is.
    """

  def readRssi(self) -> None:
    """
    Calls Qt's 'void QLowEnergyControllerPrivate::readRssi()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#readRssi
    """
    #  void QLowEnergyControllerPrivate::readRssi()
    self.uglySide.call('ritual_ZN27QLowEnergyControllerPrivate8readRssiEv')

  @overload(QLowEnergyServiceData)
  def addServiceHelper(
      self,
      service: QLowEnergyServiceData,
  ) -> Optional[QLowEnergyService]:
    """
    Calls Qt's 'QLowEnergyService
    *QLowEnergyControllerPrivate::addServiceHelper(const
    QLowEnergyServiceData &service)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#addServiceHelper

    Parameters
    ----------

    service : QLowEnergyServiceData
      Passed on as a value: Qt reads the C++ QLowEnergyServiceData, which
      stays Python's own.

    Returns
    -------

    Optional[QLowEnergyService]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLowEnergyService *QLowEnergyControllerPrivate::addServiceHelper(const
    #      QLowEnergyServiceData &service)
    address = self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate16addServiceHelperERK21QLowE'
        'nergyServiceData',
        self._valueOf(service),
    )
    return QLowEnergyService._cuteAt(address)

  def isValidLocalAdapter(self) -> bool:
    """
    Calls Qt's 'bool QLowEnergyControllerPrivate::isValidLocalAdapter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html
    """
    #  bool QLowEnergyControllerPrivate::isValidLocalAdapter()
    return self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate19isValidLocalAdapterEv',
    )

  @overload(int)
  def serviceForHandle(
      self,
      handle: int,
  ) -> Optional[QLowEnergyServicePrivate]:
    """
    Calls Qt's 'QSharedPointer<QLowEnergyServicePrivate>
    QLowEnergyControllerPrivate::serviceForHandle(QLowEnergyHandle handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#serviceForHandle

    Parameters
    ----------

    handle : int
      Passed on as it is.

    Returns
    -------

    Optional[QLowEnergyServicePrivate]
      The cute object the QSharedPointer<QLowEnergyServicePrivate> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  QSharedPointer<QLowEnergyServicePrivate>
    #      QLowEnergyControllerPrivate::serviceForHandle(QLowEnergyHandle
    #      handle)
    address = self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate16serviceForHandleEt', handle,
    )
    from . import QLowEnergyServicePrivate
    return QLowEnergyServicePrivate._cuteShared(
        address,
        'QtBluetooth',
        'QLowEnergyControllerPrivate__qsp_QLowEnergyServicePrivate')

  @overload(int)
  def characteristicForHandle(self, handle: int) -> QLowEnergyCharacteristic:
    """
    Calls Qt's 'QLowEnergyCharacteristic
    QLowEnergyControllerPrivate::characteristicForHandle(QLowEnergyHandle
    handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    handle : int
      Passed on as it is.

    Returns
    -------

    QLowEnergyCharacteristic
      A new cute QLowEnergyCharacteristic around the copy Qt gave back.
      Python owns it.
    """
    #  QLowEnergyCharacteristic
    #      QLowEnergyControllerPrivate::characteristicForHandle(
    #      QLowEnergyHandle handle)
    address = self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate23characteristicForHandleEt',
        handle,
    )
    from . import QLowEnergyCharacteristic
    return QLowEnergyCharacteristic._cuteOwning(address)

  @overload(int)
  def descriptorForHandle(self, handle: int) -> QLowEnergyDescriptor:
    """
    Calls Qt's 'QLowEnergyDescriptor
    QLowEnergyControllerPrivate::descriptorForHandle(QLowEnergyHandle
    handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    handle : int
      Passed on as it is.

    Returns
    -------

    QLowEnergyDescriptor
      A new cute QLowEnergyDescriptor around the copy Qt gave back. Python
      owns it.
    """
    #  QLowEnergyDescriptor
    #      QLowEnergyControllerPrivate::descriptorForHandle(QLowEnergyHandle
    #      handle)
    address = self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate19descriptorForHandleEt',
        handle,
    )
    from . import QLowEnergyDescriptor
    return QLowEnergyDescriptor._cuteOwning(address)

  @overload(int, QByteArray, bool)
  def updateValueOfCharacteristic(
      self,
      charHandle: int,
      value: QByteArray,
      appendValue: bool,
  ) -> int:
    """
    Calls Qt's 'quint16
    QLowEnergyControllerPrivate::updateValueOfCharacteristic(QLowEnergyHandle
    charHandle, const QByteArray &value, bool appendValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    charHandle : int
      Passed on as it is.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    appendValue : bool
      Passed on as it is.
    """
    #  quint16 QLowEnergyControllerPrivate::updateValueOfCharacteristic(
    #      QLowEnergyHandle charHandle, const QByteArray &value, bool
    #      appendValue)
    return self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate27updateValueOfCharacteristi'
        'cEtRK10QByteArrayb',
        charHandle, self._valueOf(value), appendValue,
    )

  @overload(int, int, QByteArray, bool)
  def updateValueOfDescriptor(
      self,
      charHandle: int,
      descriptorHandle: int,
      value: QByteArray,
      appendValue: bool,
  ) -> int:
    """
    Calls Qt's 'quint16
    QLowEnergyControllerPrivate::updateValueOfDescriptor(QLowEnergyHandle
    charHandle, QLowEnergyHandle descriptorHandle, const QByteArray &value,
    bool appendValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html

    Parameters
    ----------

    charHandle : int
      Passed on as it is.

    descriptorHandle : int
      Passed on as it is.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    appendValue : bool
      Passed on as it is.
    """
    #  quint16 QLowEnergyControllerPrivate::updateValueOfDescriptor(
    #      QLowEnergyHandle charHandle, QLowEnergyHandle descriptorHandle,
    #      const QByteArray &value, bool appendValue)
    return self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate23updateValueOfDescriptorEtt'
        'RK10QByteArrayb',
        charHandle, descriptorHandle, self._valueOf(value), appendValue,
    )

  def q_func(self) -> Optional[QLowEnergyController]:
    """
    Calls Qt's 'QLowEnergyController *QLowEnergyControllerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergycontrollerprivate.html#q_func

    Returns
    -------

    Optional[QLowEnergyController]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLowEnergyController *QLowEnergyControllerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QLowEnergyControllerPrivate6q_funcEv',
    )
    return QLowEnergyController._cuteAt(address)

  @staticmethod
  def invalidateServices(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivate::invalidateServices()': leans on
    'QLowEnergyServicePrivate::stateChanged(QLowEnergyService::
    ServiceState)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivate.invalidateServices' has no cute "
        "function yet. Qt's 'void "
        "QLowEnergyControllerPrivate::invalidateServices()': leans on "
        "'QLowEnergyServicePrivate::stateChanged(QLowEnergyService::ServiceS"
        "tate)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setState(*__, **_) -> Never:
    """
    Qt's 'void QLowEnergyControllerPrivate::setState(QLowEnergyController::
    ControllerState newState)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'QT_BT'.
    """
    raise NotImplementedError(
        "'QLowEnergyControllerPrivate.setState' has no cute function yet. "
        "Qt's 'void "
        "QLowEnergyControllerPrivate::setState(QLowEnergyController::Control"
        "lerState newState)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QT_BT'.")
