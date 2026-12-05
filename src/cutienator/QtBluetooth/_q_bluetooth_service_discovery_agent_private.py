"""
QBluetoothServiceDiscoveryAgentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothservicediscoveryagent_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QBluetoothServiceDiscoveryAgentPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QBluetoothDeviceDiscoveryAgent, QBluetoothServiceDiscoveryAgent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QBluetoothDeviceInfo, QBluetoothServiceInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBluetoothDeviceInfo = WAIT['QBluetoothDeviceInfo']
  QBluetoothServiceInfo = WAIT['QBluetoothServiceInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBluetoothServiceDiscoveryAgentPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBluetoothServiceDiscoveryAgentPrivate: a plain
  Python object standing in front of one C++
  QBluetoothServiceDiscoveryAgentPrivate.

  What exists
  -----------

  Every function of Qt's QBluetoothServiceDiscoveryAgentPrivate that has a
  ritual and that Python can call so far, 9 names in all: 'q_func',
  'stopDeviceDiscovery', 'setDiscoveryState', 'discoveryState',
  'setDiscoveryMode', 'DiscoveryMode', '_q_deviceDiscovered',
  '_q_deviceDiscoveryError', 'isDuplicatedService'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QBluetoothServiceDiscoveryAgentPrivate that Python can read are attributes,
  15 in all: 'error', 'errorString', 'deviceAddress', 'discoveredServices',
  'discoveredDevices', 'm_deviceAdapterAddress', 'state', 'uuidFilter',
  'deviceDiscoveryAgent', 'mode', 'singleDevice', 'foundHostAdapterPath',
  'manager', 'sdpScannerProcess', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBluetoothServiceDiscoveryAgent
    *QBluetoothServiceDiscoveryAgentPrivate::q_func() const': takes in Python
    what 'QBluetoothServiceDiscoveryAgent
    *QBluetoothServiceDiscoveryAgentPrivate::q_func()' takes.

  What has no ritual
  ------------------

  17 of the 28 functions Qt declares: 6 leans on
  'QBluetoothServiceDiscoveryAgentPrivate; 5 Qt's library has no name for it,
  and its code in Qt's source does not compile apart from its file; 4 cannot
  be called and cannot be called through the meta-object and cannot be
  copied; 2 not a gap.

  What to expect
  --------------

  - The C++ QBluetoothServiceDiscoveryAgentPrivate is created at the first
    use, not by 'QBluetoothServiceDiscoveryAgentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBluetoothServiceDiscoveryAgentPrivate.
  - Each name of Qt's QBluetoothServiceDiscoveryAgentPrivate that has no cute
    function yet, '_q_deviceDiscoveryFinished', '_q_finishSdpScan',
    '_q_sdpScannerDone', '_q_serviceDiscoveryFinished', 'parseServiceXml',
    'performMinimalServiceDiscovery', 'readAttributeValue',
    'runExternalSdpScan', 'start', 'startDeviceDiscovery',
    'startServiceDiscovery', 'stop', 'stopServiceDiscovery', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QBluetoothServiceDiscoveryAgentPrivate, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class DiscoveryState(CuteNum):
    """
    The enum 'QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState' of Qt,
    with the 3 names Qt gives in it.
    """

    Inactive = Kee[int](0)
    DeviceDiscovery = Kee[int](1)
    ServiceDiscovery = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBluetoothServiceDiscoveryAgentPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBluetoothServiceDiscoveryAgentPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  error = Field()
  errorString = Field()
  deviceAddress = Field()
  discoveredServices = Field()
  discoveredDevices = Field()
  m_deviceAdapterAddress = Field()
  state = Field()
  uuidFilter = Field()
  deviceDiscoveryAgent = Field()
  mode = Field()
  singleDevice = Field()
  foundHostAdapterPath = Field()
  manager = Field()
  sdpScannerProcess = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QBluetoothServiceDiscoveryAgent.Error:
    """
    Reads Qt's data member 'QBluetoothServiceDiscoveryAgent::Error
    QBluetoothServiceDiscoveryAgentPrivate::error'.
    """
    #  reads the data member QBluetoothServiceDiscoveryAgent::Error
    #      QBluetoothServiceDiscoveryAgentPrivate::error
    return QBluetoothServiceDiscoveryAgent.Error(self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QBluetoothServiceDiscoveryAgentPrivate::errorString'.
    """
    #  reads the data member QString
    #      QBluetoothServiceDiscoveryAgentPrivate::errorString
    return self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate11errorString',
    )

  @deviceAddress.GET
  def _getDeviceAddress(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QBluetoothServiceDiscoveryAgentPrivate::deviceAddress' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBluetoothServiceDiscoveryAgentPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBluetoothAddress
    #      QBluetoothServiceDiscoveryAgentPrivate::deviceAddress
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate13deviceAddress',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @discoveredServices.GET
  def _getDiscoveredServices(self) -> QList[QBluetoothServiceInfo]:
    """
    Reads Qt's data member 'QList<QBluetoothServiceInfo>
    QBluetoothServiceDiscoveryAgentPrivate::discoveredServices' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBluetoothServiceDiscoveryAgentPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QBluetoothServiceInfo>
    #      QBluetoothServiceDiscoveryAgentPrivate::discoveredServices
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate18discoveredSer'
        'vices',
    )
    from . import QBluetoothServiceInfo
    return QList[QBluetoothServiceInfo]._cuteInside(address, self)

  @discoveredDevices.GET
  def _getDiscoveredDevices(self) -> QList[QBluetoothDeviceInfo]:
    """
    Reads Qt's data member 'QList<QBluetoothDeviceInfo>
    QBluetoothServiceDiscoveryAgentPrivate::discoveredDevices' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QBluetoothServiceDiscoveryAgentPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QBluetoothDeviceInfo>
    #      QBluetoothServiceDiscoveryAgentPrivate::discoveredDevices
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate17discoveredDev'
        'ices',
    )
    from . import QBluetoothDeviceInfo
    return QList[QBluetoothDeviceInfo]._cuteInside(address, self)

  @m_deviceAdapterAddress.GET
  def _getM_deviceAdapterAddress(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QBluetoothServiceDiscoveryAgentPrivate::m_deviceAdapterAddress' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBluetoothServiceDiscoveryAgentPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QBluetoothAddress
    #      QBluetoothServiceDiscoveryAgentPrivate::m_deviceAdapterAddress
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate22m_deviceAdapt'
        'erAddress',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @state.GET
  def _getState(self) -> DiscoveryState:
    """
    Reads Qt's data member
    'QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState
    QBluetoothServiceDiscoveryAgentPrivate::state'.
    """
    #  reads the data member DiscoveryState
    #      QBluetoothServiceDiscoveryAgentPrivate::state
    return QBluetoothServiceDiscoveryAgentPrivate.DiscoveryState(
        self.uglySide.call(
            'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate5state',
        ))

  @uuidFilter.GET
  def _getUuidFilter(self) -> QList[QBluetoothUuid]:
    """
    Reads Qt's data member 'QList<QBluetoothUuid>
    QBluetoothServiceDiscoveryAgentPrivate::uuidFilter' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBluetoothServiceDiscoveryAgentPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QBluetoothUuid>
    #      QBluetoothServiceDiscoveryAgentPrivate::uuidFilter
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate10uuidFilter',
    )
    from . import QBluetoothUuid
    return QList[QBluetoothUuid]._cuteInside(address, self)

  @deviceDiscoveryAgent.GET
  def _getDeviceDiscoveryAgent(
      self,
  ) -> Optional[QBluetoothDeviceDiscoveryAgent]:
    """
    Reads Qt's data member 'QBluetoothDeviceDiscoveryAgent *
    QBluetoothServiceDiscoveryAgentPrivate::deviceDiscoveryAgent'.
    """
    #  reads the data member QBluetoothDeviceDiscoveryAgent *
    #      QBluetoothServiceDiscoveryAgentPrivate::deviceDiscoveryAgent
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate20deviceDiscove'
        'ryAgent',
    )
    return QBluetoothDeviceDiscoveryAgent._cuteAt(address)

  @mode.GET
  def _getMode(self) -> QBluetoothServiceDiscoveryAgent.DiscoveryMode:
    """
    Reads Qt's data member 'QBluetoothServiceDiscoveryAgent::DiscoveryMode
    QBluetoothServiceDiscoveryAgentPrivate::mode'.
    """
    #  reads the data member QBluetoothServiceDiscoveryAgent::DiscoveryMode
    #      QBluetoothServiceDiscoveryAgentPrivate::mode
    return QBluetoothServiceDiscoveryAgent.DiscoveryMode(self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate4mode',
    ))

  @singleDevice.GET
  def _getSingleDevice(self) -> bool:
    """
    Reads Qt's data member 'bool
    QBluetoothServiceDiscoveryAgentPrivate::singleDevice'.
    """
    #  reads the data member bool
    #      QBluetoothServiceDiscoveryAgentPrivate::singleDevice
    return self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate12singleDevice',
    )

  @foundHostAdapterPath.GET
  def _getFoundHostAdapterPath(self) -> str:
    """
    Reads Qt's data member 'QString
    QBluetoothServiceDiscoveryAgentPrivate::foundHostAdapterPath'.
    """
    #  reads the data member QString
    #      QBluetoothServiceDiscoveryAgentPrivate::foundHostAdapterPath
    return self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate20foundHostAdap'
        'terPath',
    )

  @manager.GET
  def _getManager(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    QBluetoothServiceDiscoveryAgentPrivate::manager'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    #      QBluetoothServiceDiscoveryAgentPrivate::manager
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate7manager',
    )
    return QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface._cuteAt(address)

  @sdpScannerProcess.GET
  def _getSdpScannerProcess(self) -> Optional[QProcess]:
    """
    Reads Qt's data member 'QProcess *
    QBluetoothServiceDiscoveryAgentPrivate::sdpScannerProcess'.
    """
    #  reads the data member QProcess *
    #      QBluetoothServiceDiscoveryAgentPrivate::sdpScannerProcess
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate17sdpScannerPro'
        'cess',
    )
    from ..QtCore import QProcess
    return QProcess._cuteAt(address)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QBluetoothServiceDiscoveryAgent]:
    """
    Reads Qt's data member 'QBluetoothServiceDiscoveryAgent *
    QBluetoothServiceDiscoveryAgentPrivate::q_ptr'.
    """
    #  reads the data member QBluetoothServiceDiscoveryAgent *
    #      QBluetoothServiceDiscoveryAgentPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_38QBluetoothServiceDiscoveryAgentPrivate5q_ptr',
    )
    return QBluetoothServiceDiscoveryAgent._cuteAt(address)

  @overload(QBluetoothServiceInfo)
  def isDuplicatedService(self, serviceInfo: QBluetoothServiceInfo) -> bool:
    """
    Calls Qt's 'bool
    QBluetoothServiceDiscoveryAgentPrivate::isDuplicatedService(const
    QBluetoothServiceInfo &serviceInfo) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Parameters
    ----------

    serviceInfo : QBluetoothServiceInfo
      Passed on as a value: Qt reads the C++ QBluetoothServiceInfo, which
      stays Python's own.
    """
    #  bool QBluetoothServiceDiscoveryAgentPrivate::isDuplicatedService(const
    #      QBluetoothServiceInfo &serviceInfo) const
    return self.uglySide.call(
        'ritual_ZNK38QBluetoothServiceDiscoveryAgentPrivate19isDuplicatedSe'
        'rviceERK21QBluetoothServiceInfo',
        self._valueOf(serviceInfo),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QBluetoothServiceDiscoveryAgent.Error) -> None:
    """
    Writes Qt's data member 'QBluetoothServiceDiscoveryAgent::Error
    QBluetoothServiceDiscoveryAgentPrivate::error'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothServiceDiscoveryAgent.Error):
      raise TypeException(
          'error', value, QBluetoothServiceDiscoveryAgent.Error)
    #  writes the data member QBluetoothServiceDiscoveryAgent::Error
    #      QBluetoothServiceDiscoveryAgentPrivate::error
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate5error',
        value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QBluetoothServiceDiscoveryAgentPrivate::errorString'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString
    #      QBluetoothServiceDiscoveryAgentPrivate::errorString
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate11errorString',
        value,
    )

  @deviceAddress.SET
  def _setDeviceAddress(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QBluetoothServiceDiscoveryAgentPrivate::deviceAddress'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('deviceAddress', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QBluetoothServiceDiscoveryAgentPrivate::deviceAddress
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate13deviceAddress',
        self._valueOf(value),
    )

  @discoveredServices.SET
  def _setDiscoveredServices(
      self,
      value: QList[QBluetoothServiceInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QBluetoothServiceInfo>
    QBluetoothServiceDiscoveryAgentPrivate::discoveredServices'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBluetoothServiceInfo
    if isinstance(value, (list, tuple)):
      value = QList[QBluetoothServiceInfo](value)
    if not isinstance(value, QList[QBluetoothServiceInfo]):
      raise TypeException(
          'discoveredServices', value, QList[QBluetoothServiceInfo])
    #  writes the data member QList<QBluetoothServiceInfo>
    #      QBluetoothServiceDiscoveryAgentPrivate::discoveredServices
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate18discoveredSer'
        'vices',
        self._valueOf(value),
    )

  @discoveredDevices.SET
  def _setDiscoveredDevices(
      self,
      value: QList[QBluetoothDeviceInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QBluetoothDeviceInfo>
    QBluetoothServiceDiscoveryAgentPrivate::discoveredDevices'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBluetoothDeviceInfo
    if isinstance(value, (list, tuple)):
      value = QList[QBluetoothDeviceInfo](value)
    if not isinstance(value, QList[QBluetoothDeviceInfo]):
      raise TypeException(
          'discoveredDevices', value, QList[QBluetoothDeviceInfo])
    #  writes the data member QList<QBluetoothDeviceInfo>
    #      QBluetoothServiceDiscoveryAgentPrivate::discoveredDevices
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate17discoveredDev'
        'ices',
        self._valueOf(value),
    )

  @m_deviceAdapterAddress.SET
  def _setM_deviceAdapterAddress(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QBluetoothServiceDiscoveryAgentPrivate::m_deviceAdapterAddress'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('m_deviceAdapterAddress', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QBluetoothServiceDiscoveryAgentPrivate::m_deviceAdapterAddress
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate22m_deviceAdapt'
        'erAddress',
        self._valueOf(value),
    )

  @state.SET
  def _setState(self, value: DiscoveryState) -> None:
    """
    Writes Qt's data member
    'QBluetoothServiceDiscoveryAgentPrivate::DiscoveryState
    QBluetoothServiceDiscoveryAgentPrivate::state'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothServiceDiscoveryAgentPrivate.DiscoveryState):
      raise TypeException(
          'state', value, QBluetoothServiceDiscoveryAgentPrivate.DiscoveryState)
    #  writes the data member DiscoveryState
    #      QBluetoothServiceDiscoveryAgentPrivate::state
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate5state',
        value.value,
    )

  @uuidFilter.SET
  def _setUuidFilter(self, value: QList[QBluetoothUuid]) -> None:
    """
    Writes Qt's data member 'QList<QBluetoothUuid>
    QBluetoothServiceDiscoveryAgentPrivate::uuidFilter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QBluetoothUuid
    if isinstance(value, (list, tuple)):
      value = QList[QBluetoothUuid](value)
    if not isinstance(value, QList[QBluetoothUuid]):
      raise TypeException('uuidFilter', value, QList[QBluetoothUuid])
    #  writes the data member QList<QBluetoothUuid>
    #      QBluetoothServiceDiscoveryAgentPrivate::uuidFilter
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate10uuidFilter',
        self._valueOf(value),
    )

  @deviceDiscoveryAgent.SET
  def _setDeviceDiscoveryAgent(
      self,
      value: QBluetoothDeviceDiscoveryAgent,
  ) -> None:
    """
    Writes Qt's data member 'QBluetoothDeviceDiscoveryAgent *
    QBluetoothServiceDiscoveryAgentPrivate::deviceDiscoveryAgent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QBluetoothDeviceDiscoveryAgent, NoneType)):
      raise TypeException(
          'deviceDiscoveryAgent', value, QBluetoothDeviceDiscoveryAgent, NoneType)
    #  writes the data member QBluetoothDeviceDiscoveryAgent *
    #      QBluetoothServiceDiscoveryAgentPrivate::deviceDiscoveryAgent
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate20deviceDiscove'
        'ryAgent',
        self._addressOf(value),
    )

  @mode.SET
  def _setMode(
      self,
      value: QBluetoothServiceDiscoveryAgent.DiscoveryMode,
  ) -> None:
    """
    Writes Qt's data member 'QBluetoothServiceDiscoveryAgent::DiscoveryMode
    QBluetoothServiceDiscoveryAgentPrivate::mode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothServiceDiscoveryAgent.DiscoveryMode):
      raise TypeException(
          'mode', value, QBluetoothServiceDiscoveryAgent.DiscoveryMode)
    #  writes the data member QBluetoothServiceDiscoveryAgent::DiscoveryMode
    #      QBluetoothServiceDiscoveryAgentPrivate::mode
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate4mode',
        value.value,
    )

  @singleDevice.SET
  def _setSingleDevice(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBluetoothServiceDiscoveryAgentPrivate::singleDevice'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleDevice', value, bool)
    #  writes the data member bool
    #      QBluetoothServiceDiscoveryAgentPrivate::singleDevice
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate12singleDevice',
        value,
    )

  @foundHostAdapterPath.SET
  def _setFoundHostAdapterPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QBluetoothServiceDiscoveryAgentPrivate::foundHostAdapterPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('foundHostAdapterPath', value, str)
    #  writes the data member QString
    #      QBluetoothServiceDiscoveryAgentPrivate::foundHostAdapterPath
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate20foundHostAdap'
        'terPath',
        value,
    )

  @manager.SET
  def _setManager(
      self,
      value: QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    QBluetoothServiceDiscoveryAgentPrivate::manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface, NoneType)):
      raise TypeException(
          'manager', value, QtBluetoothPrivate.OrgFreedesktopDBusObjectManagerInterface, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgFreedesktopDBusObjectManagerInterface *
    #      QBluetoothServiceDiscoveryAgentPrivate::manager
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate7manager',
        self._addressOf(value),
    )

  @sdpScannerProcess.SET
  def _setSdpScannerProcess(self, value: QProcess) -> None:
    """
    Writes Qt's data member 'QProcess *
    QBluetoothServiceDiscoveryAgentPrivate::sdpScannerProcess'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QProcess
    if not isinstance(value, (QProcess, NoneType)):
      raise TypeException('sdpScannerProcess', value, QProcess, NoneType)
    #  writes the data member QProcess *
    #      QBluetoothServiceDiscoveryAgentPrivate::sdpScannerProcess
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate17sdpScannerPro'
        'cess',
        self._addressOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QBluetoothServiceDiscoveryAgent) -> None:
    """
    Writes Qt's data member 'QBluetoothServiceDiscoveryAgent *
    QBluetoothServiceDiscoveryAgentPrivate::q_ptr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QBluetoothServiceDiscoveryAgent, NoneType)):
      raise TypeException(
          'q_ptr', value, QBluetoothServiceDiscoveryAgent, NoneType)
    #  writes the data member QBluetoothServiceDiscoveryAgent *
    #      QBluetoothServiceDiscoveryAgentPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_38QBluetoothServiceDiscoveryAgentPrivate5q_ptr',
        self._addressOf(value),
    )

  @overload(DiscoveryState)
  def setDiscoveryState(self, s: DiscoveryState) -> None:
    """
    Calls Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::setDiscoveryState(DiscoveryState
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Parameters
    ----------

    s : DiscoveryState
      Passed on as its number.
    """
    #  void QBluetoothServiceDiscoveryAgentPrivate::setDiscoveryState(
    #      DiscoveryState s)
    self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate17setDiscoverySta'
        'teENS_14DiscoveryStateE',
        s.value,
    )

  @overload(QBluetoothServiceDiscoveryAgent.DiscoveryMode)
  def setDiscoveryMode(
      self,
      m: QBluetoothServiceDiscoveryAgent.DiscoveryMode,
  ) -> None:
    """
    Calls Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::setDiscoveryMode(
    QBluetoothServiceDiscoveryAgent::DiscoveryMode m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Parameters
    ----------

    m : QBluetoothServiceDiscoveryAgent.DiscoveryMode
      Passed on as its number.
    """
    #  void QBluetoothServiceDiscoveryAgentPrivate::setDiscoveryMode(
    #      QBluetoothServiceDiscoveryAgent::DiscoveryMode m)
    self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate16setDiscoveryMod'
        'eEN31QBluetoothServiceDiscoveryAgent13DiscoveryModeE',
        m.value,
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

  @overload(THIS)
  def __init__(self, other: QBluetoothServiceDiscoveryAgentPrivate) -> None:
    """
    Notes what was given, for Qt's 'QBluetoothServiceDiscoveryAgentPrivate::
    QBluetoothServiceDiscoveryAgentPrivate(const
    QBluetoothServiceDiscoveryAgentPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Parameters
    ----------

    other : QBluetoothServiceDiscoveryAgentPrivate
      Passed on as a value: Qt reads the C++
      QBluetoothServiceDiscoveryAgentPrivate, which stays Python's own.
    """
    #  QBluetoothServiceDiscoveryAgentPrivate::
    #      QBluetoothServiceDiscoveryAgentPrivate(const
    #      QBluetoothServiceDiscoveryAgentPrivate &other)
    self._noteCreation(
        QBluetoothServiceDiscoveryAgentPrivate, lambda: Rituals.callFrom(
            'QtBluetooth',
            'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivateC1ERKS_',
            self._valueOf(other),
        ))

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

  def q_func(self) -> Optional[QBluetoothServiceDiscoveryAgent]:
    """
    Calls Qt's 'QBluetoothServiceDiscoveryAgent
    *QBluetoothServiceDiscoveryAgentPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html#q_func

    Returns
    -------

    Optional[QBluetoothServiceDiscoveryAgent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBluetoothServiceDiscoveryAgent
    #      *QBluetoothServiceDiscoveryAgentPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate6q_funcEv',
    )
    return QBluetoothServiceDiscoveryAgent._cuteAt(address)

  def stopDeviceDiscovery(self) -> None:
    """
    Calls Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::stopDeviceDiscovery()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html
    """
    #  void QBluetoothServiceDiscoveryAgentPrivate::stopDeviceDiscovery()
    self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate19stopDeviceDisco'
        'veryEv',
    )

  def discoveryState(self) -> DiscoveryState:
    """
    Calls Qt's 'DiscoveryState
    QBluetoothServiceDiscoveryAgentPrivate::discoveryState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Returns
    -------

    DiscoveryState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'DiscoveryState(number)'
      gives.
    """
    #  DiscoveryState
    #      QBluetoothServiceDiscoveryAgentPrivate::discoveryState()
    return QBluetoothServiceDiscoveryAgentPrivate.DiscoveryState(
        self.uglySide.call(
            'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate14discoverySt'
            'ateEv',
        ))

  def DiscoveryMode(self) -> QBluetoothServiceDiscoveryAgent.DiscoveryMode:
    """
    Calls Qt's 'QBluetoothServiceDiscoveryAgent::DiscoveryMode
    QBluetoothServiceDiscoveryAgentPrivate::DiscoveryMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Returns
    -------

    QBluetoothServiceDiscoveryAgent.DiscoveryMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QBluetoothServiceDiscoveryAgent.DiscoveryMode(number)' gives.
    """
    #  QBluetoothServiceDiscoveryAgent::DiscoveryMode
    #      QBluetoothServiceDiscoveryAgentPrivate::DiscoveryMode()
    return QBluetoothServiceDiscoveryAgent.DiscoveryMode(self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate13DiscoveryModeEv',
    ))

  @overload(QBluetoothDeviceInfo)
  def _q_deviceDiscovered(self, info: QBluetoothDeviceInfo) -> None:
    """
    Calls Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscovered(const
    QBluetoothDeviceInfo &info)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Parameters
    ----------

    info : QBluetoothDeviceInfo
      Passed on as a value: Qt reads the C++ QBluetoothDeviceInfo, which
      stays Python's own.
    """
    #  void QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscovered(const
    #      QBluetoothDeviceInfo &info)
    self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate19_q_deviceDiscov'
        'eredERK20QBluetoothDeviceInfo',
        self._valueOf(info),
    )

  @overload(QBluetoothDeviceDiscoveryAgent.Error)
  def _q_deviceDiscoveryError(
      self,
      newError: QBluetoothDeviceDiscoveryAgent.Error,
  ) -> None:
    """
    Calls Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscoveryError(
    QBluetoothDeviceDiscoveryAgent::Error a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothservicediscoveryagentprivate.html

    Parameters
    ----------

    newError : QBluetoothDeviceDiscoveryAgent.Error
      Passed on as its number.
    """
    #  void QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscoveryError(
    #      QBluetoothDeviceDiscoveryAgent::Error a0)
    self.uglySide.call(
        'ritual_ZN38QBluetoothServiceDiscoveryAgentPrivate23_q_deviceDiscov'
        'eryErrorEN30QBluetoothDeviceDiscoveryAgent5ErrorE',
        newError.value,
    )

  @staticmethod
  def _q_deviceDiscoveryFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscoveryFinished()':
    leans on 'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate._q_deviceDiscoveryFinished'"
        " has no cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::_q_deviceDiscoveryFinished("
        ")': leans on "
        "'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def _q_finishSdpScan(*__, **_) -> Never:
    """
    Qt's 'void QBluetoothServiceDiscoveryAgentPrivate::_q_finishSdpScan(
    QBluetoothServiceDiscoveryAgent::Error errorCode, const QString
    &errorDescription, const QStringList &xmlRecords)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate._q_finishSdpScan' has no "
        "cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::_q_finishSdpScan(QBluetooth"
        "ServiceDiscoveryAgent::Error errorCode, const QString "
        "&errorDescription, const QStringList &xmlRecords)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def _q_sdpScannerDone(*__, **_) -> Never:
    """
    Qt's 'void QBluetoothServiceDiscoveryAgentPrivate::_q_sdpScannerDone(int
    exitCode, QProcess::ExitStatus status)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate._q_sdpScannerDone' has no "
        "cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::_q_sdpScannerDone(int "
        "exitCode, QProcess::ExitStatus status)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def _q_serviceDiscoveryFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::_q_serviceDiscoveryFinished()':
    leans on 'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate._q_serviceDiscoveryFinished"
        "' has no cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::_q_serviceDiscoveryFinished"
        "()': leans on "
        "'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def parseServiceXml(*__, **_) -> Never:
    """
    Qt's 'QBluetoothServiceInfo
    QBluetoothServiceDiscoveryAgentPrivate::parseServiceXml(const QString
    &xml)': leans on
    'QBluetoothServiceDiscoveryAgentPrivate::readAttributeValue(
    QXmlStreamReader&, int)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.parseServiceXml' has no "
        "cute function yet. Qt's 'QBluetoothServiceInfo "
        "QBluetoothServiceDiscoveryAgentPrivate::parseServiceXml(const "
        "QString &xml)': leans on "
        "'QBluetoothServiceDiscoveryAgentPrivate::readAttributeValue(QXmlStr"
        "eamReader&, int)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def performMinimalServiceDiscovery(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::performMinimalServiceDiscovery(
    const QBluetoothAddress &deviceAddress)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'ManagedObjectList'.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.performMinimalServiceDiscov"
        "ery' has no cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::performMinimalServiceDiscov"
        "ery(const QBluetoothAddress &deviceAddress)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'ManagedObjectList'.")

  @staticmethod
  def readAttributeValue(*__, **_) -> Never:
    """
    Qt's 'QVariant
    QBluetoothServiceDiscoveryAgentPrivate::readAttributeValue(
    QXmlStreamReader &xml, int depth)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.readAttributeValue' has no "
        "cute function yet. Qt's 'QVariant "
        "QBluetoothServiceDiscoveryAgentPrivate::readAttributeValue(QXmlStre"
        "amReader &xml, int depth)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def runExternalSdpScan(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::runExternalSdpScan(const
    QBluetoothAddress &remoteAddress, const QBluetoothAddress
    &localAddress)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.runExternalSdpScan' has no "
        "cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::runExternalSdpScan(const "
        "QBluetoothAddress &remoteAddress, const QBluetoothAddress "
        "&localAddress)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def start(*__, **_) -> Never:
    """
    Qt's 'void QBluetoothServiceDiscoveryAgentPrivate::start(const
    QBluetoothAddress &address)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.start' has no cute "
        "function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::start(const "
        "QBluetoothAddress &address)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def startDeviceDiscovery(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::startDeviceDiscovery()': leans on
    'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.startDeviceDiscovery' has "
        "no cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::startDeviceDiscovery()': "
        "leans on "
        "'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def startServiceDiscovery(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::startServiceDiscovery()': leans
    on 'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.startServiceDiscovery' has "
        "no cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::startServiceDiscovery()': "
        "leans on "
        "'QBluetoothServiceDiscoveryAgentPrivate::start(QBluetoothAddress "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def stop(*__, **_) -> Never:
    """
    Qt's 'void QBluetoothServiceDiscoveryAgentPrivate::stop()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.stop' has no cute function "
        "yet. Qt's 'void QBluetoothServiceDiscoveryAgentPrivate::stop()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def stopServiceDiscovery(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServiceDiscoveryAgentPrivate::stopServiceDiscovery()': leans on
    'QBluetoothServiceDiscoveryAgentPrivate::stop()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServiceDiscoveryAgentPrivate.stopServiceDiscovery' has "
        "no cute function yet. Qt's 'void "
        "QBluetoothServiceDiscoveryAgentPrivate::stopServiceDiscovery()': "
        "leans on 'QBluetoothServiceDiscoveryAgentPrivate::stop()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
