"""
QBluetoothSocketPrivateBluezDBus binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothsocket_bluezdbus_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QBluetoothSocketPrivateBluezDBus to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QIODeviceBase
from . import QBluetoothServiceInfo, QBluetoothSocket
from . import QBluetoothSocketBasePrivate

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


class QBluetoothSocketPrivateBluezDBus(QBluetoothSocketBasePrivate):
  """
  The cute side of Qt's QBluetoothSocketPrivateBluezDBus: a plain Python
  object standing in front of one C++ QBluetoothSocketPrivateBluezDBus.

  It is built on the cute 'QBluetoothSocketBasePrivate', as Qt's
  QBluetoothSocketPrivateBluezDBus is built on Qt's
  QBluetoothSocketBasePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBluetoothSocketPrivateBluezDBus that has a ritual
  and that Python can call so far, 10 names in all: 'connectToServiceHelper',
  'ensureNativeSocket', 'localPort', 'peerPort', 'writeData', 'readData',
  'setSocketDescriptor', 'bytesAvailable', 'canReadLine', 'bytesToWrite'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's
  QBluetoothSocketPrivateBluezDBus that Python can read are attributes, 6 in
  all: 'profileManager', 'profileContext', 'remoteDevicePath', 'profileUuid',
  'profilePath', 'localSocket'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  22 of the 32 functions Qt declares: 9 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 9 leans on
  'QBluetoothSocketPrivateBluezDBus; 2 not a gap; 1 leans on 'vtable for
  QBluetoothSocketPrivateBluezDBus', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken; 1 leans on 'vtable
  for QBluetoothSocketBasePrivate', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QBluetoothSocketPrivateBluezDBus is created at the first use, not
    by 'QBluetoothSocketPrivateBluezDBus(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBluetoothSocketPrivateBluezDBus.
  - Qt tells when it has removed the C++ QBluetoothSocketPrivateBluezDBus.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QBluetoothSocketPrivateBluezDBus that has no cute
    function yet, '__init__', 'clearSocket', 'connectToServiceReplyHandler',
    'remoteConnected', 'socketStateChanged', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBluetoothSocketPrivateBluezDBus'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBluetoothSocketPrivateBluezDBus, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  profileManager = Field()
  profileContext = Field()
  remoteDevicePath = Field()
  profileUuid = Field()
  profilePath = Field()
  localSocket = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profileManager.GET
  def _getProfileManager(
      self,
  ) -> Optional[QtBluetoothPrivate.OrgBluezProfileManager1Interface]:
    """
    Reads Qt's data member
    'QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    QBluetoothSocketPrivateBluezDBus::profileManager'.
    """
    #  reads the data member
    #      QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    #      QBluetoothSocketPrivateBluezDBus::profileManager
    address = self.uglySide.call(
        'ritual_get_32QBluetoothSocketPrivateBluezDBus14profileManager',
    )
    return QtBluetoothPrivate.OrgBluezProfileManager1Interface._cuteAt(address)

  @profileContext.GET
  def _getProfileContext(self) -> Optional[OrgBluezProfile1ContextInterface]:
    """
    Reads Qt's data member 'OrgBluezProfile1ContextInterface *
    QBluetoothSocketPrivateBluezDBus::profileContext'.
    """
    #  reads the data member OrgBluezProfile1ContextInterface *
    #      QBluetoothSocketPrivateBluezDBus::profileContext
    address = self.uglySide.call(
        'ritual_get_32QBluetoothSocketPrivateBluezDBus14profileContext',
    )
    from . import OrgBluezProfile1ContextInterface
    return OrgBluezProfile1ContextInterface._cuteAt(address)

  @remoteDevicePath.GET
  def _getRemoteDevicePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QBluetoothSocketPrivateBluezDBus::remoteDevicePath'.
    """
    #  reads the data member QString
    #      QBluetoothSocketPrivateBluezDBus::remoteDevicePath
    return self.uglySide.call(
        'ritual_get_32QBluetoothSocketPrivateBluezDBus16remoteDevicePath',
    )

  @profileUuid.GET
  def _getProfileUuid(self) -> str:
    """
    Reads Qt's data member 'QString
    QBluetoothSocketPrivateBluezDBus::profileUuid'.
    """
    #  reads the data member QString
    #      QBluetoothSocketPrivateBluezDBus::profileUuid
    return self.uglySide.call(
        'ritual_get_32QBluetoothSocketPrivateBluezDBus11profileUuid',
    )

  @profilePath.GET
  def _getProfilePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QBluetoothSocketPrivateBluezDBus::profilePath'.
    """
    #  reads the data member QString
    #      QBluetoothSocketPrivateBluezDBus::profilePath
    return self.uglySide.call(
        'ritual_get_32QBluetoothSocketPrivateBluezDBus11profilePath',
    )

  @localSocket.GET
  def _getLocalSocket(self) -> Optional[QLocalSocket]:
    """
    Reads Qt's data member 'QLocalSocket *
    QBluetoothSocketPrivateBluezDBus::localSocket'.
    """
    #  reads the data member QLocalSocket *
    #      QBluetoothSocketPrivateBluezDBus::localSocket
    address = self.uglySide.call(
        'ritual_get_32QBluetoothSocketPrivateBluezDBus11localSocket',
    )
    from ..QtNetwork import QLocalSocket
    return QLocalSocket._cuteAt(address)

  def localPort(self) -> int:
    """
    Calls Qt's 'quint16 QBluetoothSocketPrivateBluezDBus::localPort() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html#localPort
    """
    #  quint16 QBluetoothSocketPrivateBluezDBus::localPort() const
    return self.uglySide.call(
        'ritual_ZNK32QBluetoothSocketPrivateBluezDBus9localPortEv',
    )

  def peerPort(self) -> int:
    """
    Calls Qt's 'quint16 QBluetoothSocketPrivateBluezDBus::peerPort() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html#peerPort
    """
    #  quint16 QBluetoothSocketPrivateBluezDBus::peerPort() const
    return self.uglySide.call(
        'ritual_ZNK32QBluetoothSocketPrivateBluezDBus8peerPortEv',
    )

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QBluetoothSocketPrivateBluezDBus::bytesAvailable()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html
    """
    #  qint64 QBluetoothSocketPrivateBluezDBus::bytesAvailable() const
    return self.uglySide.call(
        'ritual_ZNK32QBluetoothSocketPrivateBluezDBus14bytesAvailableEv',
    )

  def canReadLine(self) -> bool:
    """
    Calls Qt's 'bool QBluetoothSocketPrivateBluezDBus::canReadLine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html#canReadLine
    """
    #  bool QBluetoothSocketPrivateBluezDBus::canReadLine() const
    return self.uglySide.call(
        'ritual_ZNK32QBluetoothSocketPrivateBluezDBus11canReadLineEv',
    )

  def bytesToWrite(self) -> int:
    """
    Calls Qt's 'qint64 QBluetoothSocketPrivateBluezDBus::bytesToWrite()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html#bytesToWrite
    """
    #  qint64 QBluetoothSocketPrivateBluezDBus::bytesToWrite() const
    return self.uglySide.call(
        'ritual_ZNK32QBluetoothSocketPrivateBluezDBus12bytesToWriteEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @profileManager.SET
  def _setProfileManager(
      self,
      value: QtBluetoothPrivate.OrgBluezProfileManager1Interface,
  ) -> None:
    """
    Writes Qt's data member
    'QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    QBluetoothSocketPrivateBluezDBus::profileManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtBluetoothPrivate.OrgBluezProfileManager1Interface, NoneType)):
      raise TypeException(
          'profileManager', value, QtBluetoothPrivate.OrgBluezProfileManager1Interface, NoneType)
    #  writes the data member
    #      QtBluetoothPrivate::OrgBluezProfileManager1Interface *
    #      QBluetoothSocketPrivateBluezDBus::profileManager
    self.uglySide.call(
        'ritual_set_32QBluetoothSocketPrivateBluezDBus14profileManager',
        self._addressOf(value),
    )

  @profileContext.SET
  def _setProfileContext(
      self,
      value: OrgBluezProfile1ContextInterface,
  ) -> None:
    """
    Writes Qt's data member 'OrgBluezProfile1ContextInterface *
    QBluetoothSocketPrivateBluezDBus::profileContext'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import OrgBluezProfile1ContextInterface
    if not isinstance(value, (OrgBluezProfile1ContextInterface, NoneType)):
      raise TypeException(
          'profileContext', value, OrgBluezProfile1ContextInterface, NoneType)
    #  writes the data member OrgBluezProfile1ContextInterface *
    #      QBluetoothSocketPrivateBluezDBus::profileContext
    self.uglySide.call(
        'ritual_set_32QBluetoothSocketPrivateBluezDBus14profileContext',
        self._addressOf(value),
    )

  @remoteDevicePath.SET
  def _setRemoteDevicePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QBluetoothSocketPrivateBluezDBus::remoteDevicePath'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('remoteDevicePath', value, str)
    #  writes the data member QString
    #      QBluetoothSocketPrivateBluezDBus::remoteDevicePath
    self.uglySide.call(
        'ritual_set_32QBluetoothSocketPrivateBluezDBus16remoteDevicePath',
        value,
    )

  @profileUuid.SET
  def _setProfileUuid(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QBluetoothSocketPrivateBluezDBus::profileUuid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('profileUuid', value, str)
    #  writes the data member QString
    #      QBluetoothSocketPrivateBluezDBus::profileUuid
    self.uglySide.call(
        'ritual_set_32QBluetoothSocketPrivateBluezDBus11profileUuid', value,
    )

  @profilePath.SET
  def _setProfilePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QBluetoothSocketPrivateBluezDBus::profilePath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('profilePath', value, str)
    #  writes the data member QString
    #      QBluetoothSocketPrivateBluezDBus::profilePath
    self.uglySide.call(
        'ritual_set_32QBluetoothSocketPrivateBluezDBus11profilePath', value,
    )

  @localSocket.SET
  def _setLocalSocket(self, value: QLocalSocket) -> None:
    """
    Writes Qt's data member 'QLocalSocket *
    QBluetoothSocketPrivateBluezDBus::localSocket'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QLocalSocket
    if not isinstance(value, (QLocalSocket, NoneType)):
      raise TypeException('localSocket', value, QLocalSocket, NoneType)
    #  writes the data member QLocalSocket *
    #      QBluetoothSocketPrivateBluezDBus::localSocket
    self.uglySide.call(
        'ritual_set_32QBluetoothSocketPrivateBluezDBus11localSocket',
        self._addressOf(value),
    )

  @overload(int, QBluetoothServiceInfo.Protocol)
  @overload(
      int, QBluetoothServiceInfo.Protocol, QBluetoothSocket.SocketState,
  )
  @overload(
      int, QBluetoothServiceInfo.Protocol, QBluetoothSocket.SocketState,
      QIODeviceBase.OpenMode,
  )
  def setSocketDescriptor(
      self,
      socketDescriptor: int,
      socketType: QBluetoothServiceInfo.Protocol,
      socketState: QBluetoothSocket.SocketState = (
          QBluetoothSocket.SocketState.ConnectedState),
      openMode: QIODeviceBase.OpenMode = QIODeviceBase.OpenMode.ReadWrite,
  ) -> bool:
    """
    Calls Qt's 'bool
    QBluetoothSocketPrivateBluezDBus::setSocketDescriptor(int
    socketDescriptor, QBluetoothServiceInfo::Protocol socketType,
    QBluetoothSocket::SocketState socketState, QBluetoothSocket::OpenMode
    openMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html

    Parameters
    ----------

    socketDescriptor : int
      Passed on as it is.

    socketType : QBluetoothServiceInfo.Protocol
      Passed on as its number.

    socketState : QBluetoothSocket.SocketState
      Passed on as its number. May be left out, as in Qt: it is then
      QBluetoothSocket.SocketState.ConnectedState.

    openMode : QIODeviceBase.OpenMode
      Passed on as its number. May be left out, as in Qt: it is then
      QIODeviceBase.OpenMode.ReadWrite.
    """
    #  bool QBluetoothSocketPrivateBluezDBus::setSocketDescriptor(int
    #      socketDescriptor, QBluetoothServiceInfo::Protocol socketType,
    #      QBluetoothSocket::SocketState socketState,
    #      QBluetoothSocket::OpenMode openMode)
    return self.uglySide.call(
        'ritual_ZN32QBluetoothSocketPrivateBluezDBus19setSocketDescriptorEi'
        'N21QBluetoothServiceInfo8ProtocolEN16QBluetoothSocket11SocketState'
        'E6QFlagsIN13QIODeviceBase12OpenModeFlagEE',
        socketDescriptor, socketType.value, socketState.value,
        openMode.value,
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
    Qt's
    'QBluetoothSocketPrivateBluezDBus::QBluetoothSocketPrivateBluezDBus()':
    leans on 'vtable for QBluetoothSocketPrivateBluezDBus', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QBluetoothSocketPrivateBluezDBus.__init__' has no cute function "
        "yet. Qt's "
        "'QBluetoothSocketPrivateBluezDBus::QBluetoothSocketPrivateBluezDBus"
        "()': leans on 'vtable for QBluetoothSocketPrivateBluezDBus', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  @overload(QBluetoothAddress, int, QIODeviceBase.OpenMode)
  def connectToServiceHelper(
      self,
      address: QBluetoothAddress,
      port: int,
      openMode: QIODeviceBase.OpenMode,
  ) -> None:
    """
    Calls Qt's 'void
    QBluetoothSocketPrivateBluezDBus::connectToServiceHelper(const
    QBluetoothAddress &address, quint16 port, QIODevice::OpenMode openMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html

    Parameters
    ----------

    address : QBluetoothAddress
      Passed on as a value: Qt reads the C++ QBluetoothAddress, which stays
      Python's own.

    port : int
      Passed on as it is.

    openMode : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  void QBluetoothSocketPrivateBluezDBus::connectToServiceHelper(const
    #      QBluetoothAddress &address, quint16 port, QIODevice::OpenMode
    #      openMode)
    self.uglySide.call(
        'ritual_ZN32QBluetoothSocketPrivateBluezDBus22connectToServiceHelpe'
        'rERK17QBluetoothAddresst6QFlagsIN13QIODeviceBase12OpenModeFlagEE',
        self._valueOf(address), port, openMode.value,
    )

  @overload(QBluetoothServiceInfo.Protocol)
  def ensureNativeSocket(self, type: QBluetoothServiceInfo.Protocol) -> bool:
    """
    Calls Qt's 'bool QBluetoothSocketPrivateBluezDBus::ensureNativeSocket(
    QBluetoothServiceInfo::Protocol type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html

    Parameters
    ----------

    type : QBluetoothServiceInfo.Protocol
      Passed on as its number.
    """
    #  bool QBluetoothSocketPrivateBluezDBus::ensureNativeSocket(
    #      QBluetoothServiceInfo::Protocol type)
    return self.uglySide.call(
        'ritual_ZN32QBluetoothSocketPrivateBluezDBus18ensureNativeSocketEN2'
        '1QBluetoothServiceInfo8ProtocolE',
        type.value,
    )

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QBluetoothSocketPrivateBluezDBus::writeData(const char
    *data, qint64 maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QBluetoothSocketPrivateBluezDBus::writeData(const char *data,
    #      qint64 maxSize)
    return self.uglySide.call(
        'ritual_ZN32QBluetoothSocketPrivateBluezDBus9writeDataEPKcx',
        data, len(data),
    )

  @overload(object, int)
  def readData(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QBluetoothSocketPrivateBluezDBus::readData(char *data,
    qint64 maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothsocketprivatebluezdbus.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qint64 QBluetoothSocketPrivateBluezDBus::readData(char *data, qint64
    #      maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN32QBluetoothSocketPrivateBluezDBus8readDataEPcx',
        data[0], maxSize,
    )

  @staticmethod
  def clearSocket(*__, **_) -> Never:
    """
    Qt's 'void QBluetoothSocketPrivateBluezDBus::clearSocket()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QBluetoothSocketPrivateBluezDBus.clearSocket' has no cute "
        "function yet. Qt's 'void "
        "QBluetoothSocketPrivateBluezDBus::clearSocket()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def connectToServiceReplyHandler(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothSocketPrivateBluezDBus::connectToServiceReplyHandler(
    QDBusPendingCallWatcher *a0)': leans on
    'QBluetoothSocketPrivateBluezDBus::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothSocketPrivateBluezDBus.connectToServiceReplyHandler' "
        "has no cute function yet. Qt's 'void "
        "QBluetoothSocketPrivateBluezDBus::connectToServiceReplyHandler(QDBu"
        "sPendingCallWatcher *a0)': leans on "
        "'QBluetoothSocketPrivateBluezDBus::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def remoteConnected(*__, **_) -> Never:
    """
    Qt's 'void QBluetoothSocketPrivateBluezDBus::remoteConnected(const
    QDBusUnixFileDescriptor &fd)': leans on
    'QBluetoothSocketPrivateBluezDBus::clearSocket()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothSocketPrivateBluezDBus.remoteConnected' has no cute "
        "function yet. Qt's 'void "
        "QBluetoothSocketPrivateBluezDBus::remoteConnected(const "
        "QDBusUnixFileDescriptor &fd)': leans on "
        "'QBluetoothSocketPrivateBluezDBus::clearSocket()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def socketStateChanged(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothSocketPrivateBluezDBus::socketStateChanged(QLocalSocket::
    LocalSocketState newState)': leans on
    'QBluetoothSocketPrivateBluezDBus::clearSocket()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothSocketPrivateBluezDBus.socketStateChanged' has no cute "
        "function yet. Qt's 'void "
        "QBluetoothSocketPrivateBluezDBus::socketStateChanged(QLocalSocket::"
        "LocalSocketState newState)': leans on "
        "'QBluetoothSocketPrivateBluezDBus::clearSocket()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
