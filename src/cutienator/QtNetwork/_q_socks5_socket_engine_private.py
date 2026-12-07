"""
QSocks5SocketEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsocks5socketengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSocks5SocketEnginePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QAbstractSocketEnginePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSocks5SocketEngine


class QSocks5SocketEnginePrivate(QAbstractSocketEnginePrivate):
  """
  The cute side of Qt's QSocks5SocketEnginePrivate: a plain Python object
  standing in front of one C++ QSocks5SocketEnginePrivate.

  It is built on the cute 'QAbstractSocketEnginePrivate', as Qt's
  QSocks5SocketEnginePrivate is built on Qt's QAbstractSocketEnginePrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSocks5SocketEnginePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSocks5SocketEnginePrivate that Python can read are attributes, 18 in all:
  'socks5State', 'mode', 'proxyInfo', 'readNotificationEnabled',
  'writeNotificationEnabled', 'exceptNotificationEnabled',
  'socketDescriptor', 'data', 'connectData', 'udpData', 'bindData',
  'peerName', 'receivedHeaderFragment', 'readNotificationActivated',
  'writeNotificationActivated', 'readNotificationPending',
  'writeNotificationPending', 'connectionNotificationPending'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSocks5SocketEngine *QSocks5SocketEnginePrivate::q_func()
    const': takes in Python what 'QSocks5SocketEngine
    *QSocks5SocketEnginePrivate::q_func()' takes.
  - Qt's 'QSocks5SocketEnginePrivate::~QSocks5SocketEnginePrivate()': the
    destructor: Python never removes a C++ QSocks5SocketEnginePrivate.
  - Qt's 'writes the data member QSocks5Data *
    QSocks5SocketEnginePrivate::data': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QSocks5ConnectData *
    QSocks5SocketEnginePrivate::connectData': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QSocks5UdpAssociateData *
    QSocks5SocketEnginePrivate::udpData': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QSocks5BindData *
    QSocks5SocketEnginePrivate::bindData': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  23 of the 27 functions Qt declares: 18 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 3 leans on
  'QSocks5SocketEngine; 1 cannot be called and cannot be called through the
  meta-object and cannot be copied; 1 leans on 'QSocks5SocketEnginePrivate.

  What to expect
  --------------

  - The C++ QSocks5SocketEnginePrivate is created at the first use, not by
    'QSocks5SocketEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSocks5SocketEnginePrivate.
  - Each name of Qt's QSocks5SocketEnginePrivate that has no cute function
    yet, '_q_controlSocketBytesWritten', '_q_controlSocketConnected',
    '_q_controlSocketDisconnected', '_q_controlSocketErrorOccurred',
    '_q_controlSocketReadNotification', '_q_controlSocketStateChanged',
    '_q_emitPendingConnectionNotification', '_q_emitPendingReadNotification',
    '_q_emitPendingWriteNotification', '_q_udpSocketReadNotification',
    'emitConnectionNotification', 'emitReadNotification',
    'emitWriteNotification', 'initialize', 'parseAuthenticatingReply',
    'parseAuthenticationMethodReply', 'parseNewConnection',
    'parseRequestMethodReply', 'reauthenticate', 'sendRequestMethod',
    'setErrorState', 'waitForConnected', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSocks5SocketEnginePrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Socks5Error(CuteNum):
    """
    The enum 'QSocks5SocketEnginePrivate::Socks5Error' of Qt, with the 10
    names Qt gives in it.
    """

    SocksFailure = Kee[int](1)
    ConnectionNotAllowed = Kee[int](2)
    NetworkUnreachable = Kee[int](3)
    HostUnreachable = Kee[int](4)
    ConnectionRefused = Kee[int](5)
    TTLExpired = Kee[int](6)
    CommandNotSupported = Kee[int](7)
    AddressTypeNotSupported = Kee[int](8)
    LastKnownError = Kee[int](8)
    UnknownError = Kee[int](9)

  class Socks5Mode(CuteNum):
    """
    The enum 'QSocks5SocketEnginePrivate::Socks5Mode' of Qt, with the 4 names
    Qt gives in it.
    """

    NoMode = Kee[int](0)
    ConnectMode = Kee[int](1)
    BindMode = Kee[int](2)
    UdpAssociateMode = Kee[int](3)

  class Socks5State(CuteNum):
    """
    The enum 'QSocks5SocketEnginePrivate::Socks5State' of Qt, with the 13
    names Qt gives in it.
    """

    Uninitialized = Kee[int](0)
    ConnectError = Kee[int](1)
    AuthenticationMethodsSent = Kee[int](2)
    Authenticating = Kee[int](3)
    AuthenticatingError = Kee[int](4)
    RequestMethodSent = Kee[int](5)
    RequestError = Kee[int](6)
    Connected = Kee[int](7)
    UdpAssociateSuccess = Kee[int](8)
    BindSuccess = Kee[int](9)
    ControlSocketError = Kee[int](10)
    SocksError = Kee[int](11)
    HostNameLookupError = Kee[int](12)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSocks5SocketEnginePrivate'

  #  A C++ QSocks5SocketEnginePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSocks5SocketEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSocks5SocketEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  socks5State = Field()
  mode = Field()
  proxyInfo = Field()
  readNotificationEnabled = Field()
  writeNotificationEnabled = Field()
  exceptNotificationEnabled = Field()
  socketDescriptor = Field()
  data = Field()
  connectData = Field()
  udpData = Field()
  bindData = Field()
  peerName = Field()
  receivedHeaderFragment = Field()
  readNotificationActivated = Field()
  writeNotificationActivated = Field()
  readNotificationPending = Field()
  writeNotificationPending = Field()
  connectionNotificationPending = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socks5State.GET
  def _getSocks5State(self) -> Socks5State:
    """
    Reads Qt's data member 'QSocks5SocketEnginePrivate::Socks5State
    QSocks5SocketEnginePrivate::socks5State'.
    """
    #  reads the data member Socks5State
    #      QSocks5SocketEnginePrivate::socks5State
    return QSocks5SocketEnginePrivate.Socks5State(self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate11socks5State',
    ))

  @mode.GET
  def _getMode(self) -> Socks5Mode:
    """
    Reads Qt's data member 'QSocks5SocketEnginePrivate::Socks5Mode
    QSocks5SocketEnginePrivate::mode'.
    """
    #  reads the data member Socks5Mode QSocks5SocketEnginePrivate::mode
    return QSocks5SocketEnginePrivate.Socks5Mode(self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate4mode',
    ))

  @proxyInfo.GET
  def _getProxyInfo(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QSocks5SocketEnginePrivate::proxyInfo' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSocks5SocketEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QNetworkProxy
    #      QSocks5SocketEnginePrivate::proxyInfo
    address = self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate9proxyInfo',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @readNotificationEnabled.GET
  def _getReadNotificationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::readNotificationEnabled'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::readNotificationEnabled
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate23readNotificationEnabled',
    )

  @writeNotificationEnabled.GET
  def _getWriteNotificationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::writeNotificationEnabled'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::writeNotificationEnabled
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate24writeNotificationEnabled',
    )

  @exceptNotificationEnabled.GET
  def _getExceptNotificationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::exceptNotificationEnabled'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::exceptNotificationEnabled
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate25exceptNotificationEnabled',
    )

  @socketDescriptor.GET
  def _getSocketDescriptor(self) -> int:
    """
    Reads Qt's data member 'qintptr
    QSocks5SocketEnginePrivate::socketDescriptor'.
    """
    #  reads the data member qintptr
    #      QSocks5SocketEnginePrivate::socketDescriptor
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate16socketDescriptor',
    )

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSocks5Data * QSocks5SocketEnginePrivate::data'.
    """
    #  reads the data member QSocks5Data * QSocks5SocketEnginePrivate::data
    return self.uglySide.call('ritual_get_26QSocks5SocketEnginePrivate4data')

  @connectData.GET
  def _getConnectData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSocks5ConnectData *
    QSocks5SocketEnginePrivate::connectData'.
    """
    #  reads the data member QSocks5ConnectData *
    #      QSocks5SocketEnginePrivate::connectData
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate11connectData',
    )

  @udpData.GET
  def _getUdpData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSocks5UdpAssociateData *
    QSocks5SocketEnginePrivate::udpData'.
    """
    #  reads the data member QSocks5UdpAssociateData *
    #      QSocks5SocketEnginePrivate::udpData
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate7udpData',
    )

  @bindData.GET
  def _getBindData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSocks5BindData *
    QSocks5SocketEnginePrivate::bindData'.
    """
    #  reads the data member QSocks5BindData *
    #      QSocks5SocketEnginePrivate::bindData
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate8bindData',
    )

  @peerName.GET
  def _getPeerName(self) -> str:
    """
    Reads Qt's data member 'QString QSocks5SocketEnginePrivate::peerName'.
    """
    #  reads the data member QString QSocks5SocketEnginePrivate::peerName
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate8peerName',
    )

  @receivedHeaderFragment.GET
  def _getReceivedHeaderFragment(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSocks5SocketEnginePrivate::receivedHeaderFragment' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSocks5SocketEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSocks5SocketEnginePrivate::receivedHeaderFragment
    address = self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate22receivedHeaderFragment',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @readNotificationActivated.GET
  def _getReadNotificationActivated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::readNotificationActivated'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::readNotificationActivated
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate25readNotificationActivated',
    )

  @writeNotificationActivated.GET
  def _getWriteNotificationActivated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::writeNotificationActivated'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::writeNotificationActivated
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate26writeNotificationActivate'
        'd',
    )

  @readNotificationPending.GET
  def _getReadNotificationPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::readNotificationPending'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::readNotificationPending
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate23readNotificationPending',
    )

  @writeNotificationPending.GET
  def _getWriteNotificationPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::writeNotificationPending'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::writeNotificationPending
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate24writeNotificationPending',
    )

  @connectionNotificationPending.GET
  def _getConnectionNotificationPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSocks5SocketEnginePrivate::connectionNotificationPending'.
    """
    #  reads the data member bool
    #      QSocks5SocketEnginePrivate::connectionNotificationPending
    return self.uglySide.call(
        'ritual_get_26QSocks5SocketEnginePrivate29connectionNotificationPen'
        'ding',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socks5State.SET
  def _setSocks5State(self, value: Socks5State) -> None:
    """
    Writes Qt's data member 'QSocks5SocketEnginePrivate::Socks5State
    QSocks5SocketEnginePrivate::socks5State'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSocks5SocketEnginePrivate.Socks5State):
      raise TypeException(
          'socks5State', value, QSocks5SocketEnginePrivate.Socks5State)
    #  writes the data member Socks5State
    #      QSocks5SocketEnginePrivate::socks5State
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate11socks5State', value.value,
    )

  @mode.SET
  def _setMode(self, value: Socks5Mode) -> None:
    """
    Writes Qt's data member 'QSocks5SocketEnginePrivate::Socks5Mode
    QSocks5SocketEnginePrivate::mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSocks5SocketEnginePrivate.Socks5Mode):
      raise TypeException(
          'mode', value, QSocks5SocketEnginePrivate.Socks5Mode)
    #  writes the data member Socks5Mode QSocks5SocketEnginePrivate::mode
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate4mode', value.value,
    )

  @proxyInfo.SET
  def _setProxyInfo(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QSocks5SocketEnginePrivate::proxyInfo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxyInfo', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QSocks5SocketEnginePrivate::proxyInfo
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate9proxyInfo',
        self._valueOf(value),
    )

  @readNotificationEnabled.SET
  def _setReadNotificationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::readNotificationEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readNotificationEnabled', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::readNotificationEnabled
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate23readNotificationEnabled',
        value,
    )

  @writeNotificationEnabled.SET
  def _setWriteNotificationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::writeNotificationEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('writeNotificationEnabled', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::writeNotificationEnabled
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate24writeNotificationEnabled',
        value,
    )

  @exceptNotificationEnabled.SET
  def _setExceptNotificationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::exceptNotificationEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exceptNotificationEnabled', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::exceptNotificationEnabled
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate25exceptNotificationEnabled',
        value,
    )

  @socketDescriptor.SET
  def _setSocketDescriptor(self, value: int) -> None:
    """
    Writes Qt's data member 'qintptr
    QSocks5SocketEnginePrivate::socketDescriptor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('socketDescriptor', value, int)
    #  writes the data member qintptr
    #      QSocks5SocketEnginePrivate::socketDescriptor
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate16socketDescriptor', value,
    )

  @peerName.SET
  def _setPeerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSocks5SocketEnginePrivate::peerName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('peerName', value, str)
    #  writes the data member QString QSocks5SocketEnginePrivate::peerName
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate8peerName', value,
    )

  @receivedHeaderFragment.SET
  def _setReceivedHeaderFragment(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSocks5SocketEnginePrivate::receivedHeaderFragment'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('receivedHeaderFragment', value, QByteArray)
    #  writes the data member QByteArray
    #      QSocks5SocketEnginePrivate::receivedHeaderFragment
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate22receivedHeaderFragment',
        self._valueOf(value),
    )

  @readNotificationActivated.SET
  def _setReadNotificationActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::readNotificationActivated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readNotificationActivated', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::readNotificationActivated
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate25readNotificationActivated',
        value,
    )

  @writeNotificationActivated.SET
  def _setWriteNotificationActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::writeNotificationActivated'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('writeNotificationActivated', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::writeNotificationActivated
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate26writeNotificationActivate'
        'd',
        value,
    )

  @readNotificationPending.SET
  def _setReadNotificationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::readNotificationPending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readNotificationPending', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::readNotificationPending
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate23readNotificationPending',
        value,
    )

  @writeNotificationPending.SET
  def _setWriteNotificationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::writeNotificationPending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('writeNotificationPending', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::writeNotificationPending
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate24writeNotificationPending',
        value,
    )

  @connectionNotificationPending.SET
  def _setConnectionNotificationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSocks5SocketEnginePrivate::connectionNotificationPending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('connectionNotificationPending', value, bool)
    #  writes the data member bool
    #      QSocks5SocketEnginePrivate::connectionNotificationPending
    self.uglySide.call(
        'ritual_set_26QSocks5SocketEnginePrivate29connectionNotificationPen'
        'ding',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSocks5SocketEnginePrivate::QSocks5SocketEnginePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5socketengineprivate.html
    """
    #  QSocks5SocketEnginePrivate::QSocks5SocketEnginePrivate()
    self._noteCreation(QSocks5SocketEnginePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN26QSocks5SocketEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[QSocks5SocketEngine]:
    """
    Calls Qt's 'QSocks5SocketEngine *QSocks5SocketEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5socketengineprivate.html#q_func

    Returns
    -------

    Optional[QSocks5SocketEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSocks5SocketEngine *QSocks5SocketEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QSocks5SocketEnginePrivate6q_funcEv',
    )
    from . import QSocks5SocketEngine
    return QSocks5SocketEngine._cuteAt(address)

  @staticmethod
  def _q_controlSocketBytesWritten(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_controlSocketBytesWritten()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QSOCKS5_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_controlSocketBytesWritten' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_controlSocketBytesWritten()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_DEBUG'.")

  @staticmethod
  def _q_controlSocketConnected(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_controlSocketConnected()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_controlSocketConnected' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_controlSocketConnected()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_DEBUG'.")

  @staticmethod
  def _q_controlSocketDisconnected(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_controlSocketDisconnected()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_controlSocketDisconnected' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_controlSocketDisconnected()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_controlSocketErrorOccurred(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_controlSocketErrorOccurred(
    QAbstractSocket::SocketError a0)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_controlSocketErrorOccurred' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_controlSocketErrorOccurred(QAbstract"
        "Socket::SocketError a0)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_controlSocketReadNotification(*__, **_) -> Never:
    """
    Qt's 'void
    QSocks5SocketEnginePrivate::_q_controlSocketReadNotification()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_controlSocketReadNotification' has "
        "no cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_controlSocketReadNotification()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_controlSocketStateChanged(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_controlSocketStateChanged(
    QAbstractSocket::SocketState a0)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_controlSocketStateChanged' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_controlSocketStateChanged(QAbstractS"
        "ocket::SocketState a0)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_emitPendingConnectionNotification(*__, **_) -> Never:
    """
    Qt's 'void
    QSocks5SocketEnginePrivate::_q_emitPendingConnectionNotification()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_emitPendingConnectionNotification' "
        "has no cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_emitPendingConnectionNotification()'"
        ": Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_emitPendingReadNotification(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_emitPendingReadNotification()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_emitPendingReadNotification' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_emitPendingReadNotification()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_emitPendingWriteNotification(*__, **_) -> Never:
    """
    Qt's 'void
    QSocks5SocketEnginePrivate::_q_emitPendingWriteNotification()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_emitPendingWriteNotification' has "
        "no cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_emitPendingWriteNotification()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def _q_udpSocketReadNotification(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::_q_udpSocketReadNotification()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate._q_udpSocketReadNotification' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::_q_udpSocketReadNotification()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def emitConnectionNotification(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::emitConnectionNotification()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.emitConnectionNotification' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::emitConnectionNotification()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def emitReadNotification(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::emitReadNotification()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.emitReadNotification' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::emitReadNotification()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def emitWriteNotification(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::emitWriteNotification()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.emitWriteNotification' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::emitWriteNotification()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::initialize(Socks5Mode
    socks5Mode)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: incompatible pointer types
    assigning to 'QSocks5Data *' from 'QSocks5UdpAssociateData *'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.initialize' has no cute function yet. "
        "Qt's 'void QSocks5SocketEnginePrivate::initialize(Socks5Mode "
        "socks5Mode)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: incompatible "
        "pointer types assigning to 'QSocks5Data *' from "
        "'QSocks5UdpAssociateData *'.")

  @staticmethod
  def parseAuthenticatingReply(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::parseAuthenticatingReply()': leans
    on 'QSocks5SocketEnginePrivate::reauthenticate()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.parseAuthenticatingReply' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::parseAuthenticatingReply()': leans on "
        "'QSocks5SocketEnginePrivate::reauthenticate()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def parseAuthenticationMethodReply(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::parseAuthenticationMethodReply()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QSOCKS5_D_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.parseAuthenticationMethodReply' has no "
        "cute function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::parseAuthenticationMethodReply()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_D_DEBUG'.")

  @staticmethod
  def parseNewConnection(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::parseNewConnection()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.parseNewConnection' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::parseNewConnection()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def parseRequestMethodReply(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::parseRequestMethodReply()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QSOCKS5_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.parseRequestMethodReply' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::parseRequestMethodReply()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_DEBUG'.")

  @staticmethod
  def reauthenticate(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::reauthenticate()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QSOCKS5_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.reauthenticate' has no cute function "
        "yet. Qt's 'void QSocks5SocketEnginePrivate::reauthenticate()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QSOCKS5_DEBUG'.")

  @staticmethod
  def sendRequestMethod(*__, **_) -> Never:
    """
    Qt's 'void QSocks5SocketEnginePrivate::sendRequestMethod()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QSOCKS5_DEBUG'.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.sendRequestMethod' has no cute "
        "function yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::sendRequestMethod()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QSOCKS5_DEBUG'.")

  @staticmethod
  def setErrorState(*__, **_) -> Never:
    """
    - Qt's 'void QSocks5SocketEnginePrivate::setErrorState(Socks5State state,
      const QString &extraMessage)': leans on
      'QSocks5SocketEngine::staticMetaObject', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'void QSocks5SocketEnginePrivate::setErrorState(Socks5State state,
      Socks5Error socks5error)': leans on
      'QSocks5SocketEngine::staticMetaObject', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.setErrorState' has no cute function "
        "yet. Qt's 'void "
        "QSocks5SocketEnginePrivate::setErrorState(Socks5State state, const "
        "QString &extraMessage)': leans on "
        "'QSocks5SocketEngine::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'void "
        "QSocks5SocketEnginePrivate::setErrorState(Socks5State state, "
        "Socks5Error socks5error)': leans on "
        "'QSocks5SocketEngine::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def waitForConnected(*__, **_) -> Never:
    """
    Qt's 'bool QSocks5SocketEnginePrivate::waitForConnected(QDeadlineTimer
    deadline, bool *timedOut)': leans on
    'QSocks5SocketEngine::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSocks5SocketEnginePrivate.waitForConnected' has no cute function "
        "yet. Qt's 'bool "
        "QSocks5SocketEnginePrivate::waitForConnected(QDeadlineTimer "
        "deadline, bool *timedOut)': leans on "
        "'QSocks5SocketEngine::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
