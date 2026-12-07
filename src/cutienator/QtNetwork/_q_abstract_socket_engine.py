"""
QAbstractSocketEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qabstractsocketengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractSocketEngine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum, WAIT
from ..QtCore import QObject
from . import QAbstractSocket

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QDeadlineTimer, QMetaObject
  from . import QAbstractSocketEnginePrivate, QAbstractSocketEngineReceiver
  from . import QAuthenticator, QHostAddress, QIpPacketHeader
  from . import QNetworkInterface, QNetworkProxy
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractSocketEngineReceiver = WAIT['QAbstractSocketEngineReceiver']
  QAuthenticator = WAIT['QAuthenticator']
  QDeadlineTimer = WAIT['QDeadlineTimer']
  QHostAddress = WAIT['QHostAddress']
  QIpPacketHeader = WAIT['QIpPacketHeader']
  QNetworkInterface = WAIT['QNetworkInterface']
  QNetworkProxy = WAIT['QNetworkProxy']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSocketEngine(QObject):
  """
  The cute side of Qt's QAbstractSocketEngine: a plain Python object standing
  in front of one C++ QAbstractSocketEngine.

  It is built on the cute 'QObject', as Qt's QAbstractSocketEngine is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractSocketEngine that has a ritual and that
  Python can call so far, 60 names in all: 'metaObject', 'initialize',
  'socketDescriptor', 'isValid', 'connectToHost', 'connectToHostByName',
  'bind', 'listen', 'accept', 'close', 'bytesAvailable', 'read', 'write',
  'joinMulticastGroup', 'leaveMulticastGroup', 'multicastInterface',
  'setMulticastInterface', 'hasPendingDatagrams', 'pendingDatagramSize',
  'readDatagram', 'writeDatagram', 'bytesToWrite', 'option', 'setOption',
  'waitForRead', 'waitForWrite', 'waitForReadOrWrite', 'error',
  'errorString', 'state', 'socketType', 'protocol', 'localAddress',
  'localPort', 'peerAddress', 'peerPort', 'inboundStreamCount',
  'outboundStreamCount', 'isReadNotificationEnabled',
  'setReadNotificationEnabled', 'isWriteNotificationEnabled',
  'setWriteNotificationEnabled', 'isExceptionNotificationEnabled',
  'setExceptionNotificationEnabled', 'readNotification', 'writeNotification',
  'closeNotification', 'exceptionNotification', 'connectionNotification',
  'proxyAuthenticationRequired', 'setReceiver', 'setError', 'setState',
  'setSocketType', 'setProtocol', 'setLocalAddress', 'setLocalPort',
  'setPeerAddress', 'setPeerPort', 'd_func'. None can be made from Python:
  one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractSocketEngine::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractSocketEngine::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QAbstractSocketEnginePrivate *QAbstractSocketEngine::d_func()
    const': takes in Python what 'QAbstractSocketEnginePrivate
    *QAbstractSocketEngine::d_func()' takes.

  What has no ritual
  ------------------

  11 of the 75 functions Qt declares: 4 forbidden; 2 not a gap; 2 the class
  is abstract, so C++ cannot make one, and the Cute++ class does not fill in
  every function it leaves open; 2 Qt's library has no name for it, and its
  code in Qt's source does not compile apart from its file; 1 leans on
  'QAbstractSocketEngine.

  What to expect
  --------------

  - The C++ QAbstractSocketEngine is created at the first use, not by
    'QAbstractSocketEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractSocketEngine.
  - Qt tells when it has removed the C++ QAbstractSocketEngine. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstractSocketEngine that has no cute function yet,
    '__init__', 'createSocketEngine', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - A class of a program built on QAbstractSocketEngine writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QAbstractSocketEngine, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class PacketHeaderOption(CuteFlags):
    """
    The flags enum 'QAbstractSocketEngine::PacketHeaderOption' of Qt, with
    the 7 names Qt gives in it. Qt names the type of its combinations
    'QAbstractSocketEngine::PacketHeaderOptions'.
    """

    WantNone = 0x0
    WantDatagramSender = 0x1
    WantDatagramDestination = 0x2
    WantDatagramHopLimit = 0x4
    WantStreamNumber = 0x8
    WantEndOfRecord = 0x10
    WantAll = 0xff

  PacketHeaderOptions = PacketHeaderOption

  class SocketOption(CuteNum):
    """
    The enum 'QAbstractSocketEngine::SocketOption' of Qt, with the 20 names
    Qt gives in it.
    """

    NonBlockingSocketOption = Kee[int](0)
    BroadcastSocketOption = Kee[int](1)
    ReceiveBufferSocketOption = Kee[int](2)
    SendBufferSocketOption = Kee[int](3)
    AddressReusable = Kee[int](4)
    BindExclusively = Kee[int](5)
    ReceiveOutOfBandData = Kee[int](6)
    LowDelayOption = Kee[int](7)
    KeepAliveOption = Kee[int](8)
    MulticastTtlOption = Kee[int](9)
    MulticastLoopbackOption = Kee[int](10)
    TypeOfServiceOption = Kee[int](11)
    ReceivePacketInformation = Kee[int](12)
    ReceiveHopLimit = Kee[int](13)
    MaxStreamsSocketOption = Kee[int](14)
    PathMtuInformation = Kee[int](15)
    BindInterfaceIndex = Kee[int](16)
    KeepAliveIdleOption = Kee[int](17)
    KeepAliveIntervalOption = Kee[int](18)
    KeepAliveCountOption = Kee[int](19)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractSocketEngine'

  #  The functions Qt calls itself that QAbstractSocketEngine is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initialize': (
          ('_ZN21QAbstractSocketEngine10initializeEN15QAbstractSocket10Sock'
           'etTypeENS0_20NetworkLayerProtocolE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtNetwork:QAbstractSocket.SocketType'),
               ('int', 'enum',
                'QtNetwork:QAbstractSocket.NetworkLayerProtocol'),
           )),
          ('_ZN21QAbstractSocketEngine10initializeExN15QAbstractSocket11Soc'
           'ketStateE',
           ('bool', 'number', ''),
           (
               ('long long', 'number', ''),
               ('int', 'enum', 'QtNetwork:QAbstractSocket.SocketState'),
           )),
      ),
      'socketDescriptor': (
          ('_ZNK21QAbstractSocketEngine16socketDescriptorEv',
           ('long long', 'number', ''),
           ()),
      ),
      'isValid': (
          ('_ZNK21QAbstractSocketEngine7isValidEv',
           ('bool', 'number', ''),
           ()),
      ),
      'connectToHost': (
          ('_ZN21QAbstractSocketEngine13connectToHostERK12QHostAddresst',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('unsigned short', 'number', ''),
           )),
      ),
      'connectToHostByName': (
          ('_ZN21QAbstractSocketEngine19connectToHostByNameERK7QStringt',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('unsigned short', 'number', ''),
           )),
      ),
      'bind': (
          ('_ZN21QAbstractSocketEngine4bindERK12QHostAddresst',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('unsigned short', 'number', ''),
           )),
      ),
      'listen': (
          ('_ZN21QAbstractSocketEngine6listenEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'accept': (
          ('_ZN21QAbstractSocketEngine6acceptEv',
           ('long long', 'number', ''),
           ()),
      ),
      'close': (
          ('_ZN21QAbstractSocketEngine5closeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'bytesAvailable': (
          ('_ZNK21QAbstractSocketEngine14bytesAvailableEv',
           ('long long', 'number', ''),
           ()),
      ),
      'read': (
          ('_ZN21QAbstractSocketEngine4readEPcx',
           ('long long', 'number', ''),
           (
               ('address', 'buffer', '1'),
               ('long long', 'number', ''),
           )),
      ),
      'write': (
          ('_ZN21QAbstractSocketEngine5writeEPKcx',
           ('long long', 'number', ''),
           (
               ('address', 'bytes', '1'),
               ('long long', 'length', ''),
           )),
      ),
      'joinMulticastGroup': (
          ('_ZN21QAbstractSocketEngine18joinMulticastGroupERK12QHostAddress'
           'RK17QNetworkInterface',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('address', 'value', 'QtNetwork:QNetworkInterface'),
           )),
      ),
      'leaveMulticastGroup': (
          ('_ZN21QAbstractSocketEngine19leaveMulticastGroupERK12QHostAddres'
           'sRK17QNetworkInterface',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('address', 'value', 'QtNetwork:QNetworkInterface'),
           )),
      ),
      'multicastInterface': (
          ('_ZNK21QAbstractSocketEngine18multicastInterfaceEv',
           ('address', 'value', 'QtNetwork:QNetworkInterface'),
           ()),
      ),
      'setMulticastInterface': (
          ('_ZN21QAbstractSocketEngine21setMulticastInterfaceERK17QNetworkI'
           'nterface',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtNetwork:QNetworkInterface'),
           )),
      ),
      'hasPendingDatagrams': (
          ('_ZNK21QAbstractSocketEngine19hasPendingDatagramsEv',
           ('bool', 'number', ''),
           ()),
      ),
      'pendingDatagramSize': (
          ('_ZNK21QAbstractSocketEngine19pendingDatagramSizeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'readDatagram': (
          ('_ZN21QAbstractSocketEngine12readDatagramEPcxP15QIpPacketHeader6'
           'QFlagsINS_18PacketHeaderOptionEE',
           ('long long', 'number', ''),
           (
               ('address', 'buffer', '1'),
               ('long long', 'number', ''),
               ('address', 'address', 'QtNetwork:QIpPacketHeader'),
               ('int', 'flags',
                'QtNetwork:QAbstractSocketEngine.PacketHeaderOption'),
           )),
      ),
      'writeDatagram': (
          ('_ZN21QAbstractSocketEngine13writeDatagramEPKcxRK15QIpPacketHead'
           'er',
           ('long long', 'number', ''),
           (
               ('address', 'bytes', '1'),
               ('long long', 'length', ''),
               ('address', 'value', 'QtNetwork:QIpPacketHeader'),
           )),
      ),
      'bytesToWrite': (
          ('_ZNK21QAbstractSocketEngine12bytesToWriteEv',
           ('long long', 'number', ''),
           ()),
      ),
      'option': (
          ('_ZNK21QAbstractSocketEngine6optionENS_12SocketOptionE',
           ('int', 'number', ''),
           (
               ('int', 'enum',
                'QtNetwork:QAbstractSocketEngine.SocketOption'),
           )),
      ),
      'setOption': (
          ('_ZN21QAbstractSocketEngine9setOptionENS_12SocketOptionEi',
           ('bool', 'number', ''),
           (
               ('int', 'enum',
                'QtNetwork:QAbstractSocketEngine.SocketOption'),
               ('int', 'number', ''),
           )),
      ),
      'waitForRead': (
          ('_ZN21QAbstractSocketEngine11waitForReadE14QDeadlineTimerPb',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QDeadlineTimer'),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'waitForWrite': (
          ('_ZN21QAbstractSocketEngine12waitForWriteE14QDeadlineTimerPb',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QDeadlineTimer'),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'waitForReadOrWrite': (
          ('_ZN21QAbstractSocketEngine18waitForReadOrWriteEPbS0_bb14QDeadli'
           'neTimerS0_',
           ('bool', 'number', ''),
           (
               ('address', 'number given back', 'bool'),
               ('address', 'number given back', 'bool'),
               ('bool', 'number', ''),
               ('bool', 'number', ''),
               ('address', 'value', 'QtCore:QDeadlineTimer'),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'isReadNotificationEnabled': (
          ('_ZNK21QAbstractSocketEngine25isReadNotificationEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setReadNotificationEnabled': (
          ('_ZN21QAbstractSocketEngine26setReadNotificationEnabledEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'isWriteNotificationEnabled': (
          ('_ZNK21QAbstractSocketEngine26isWriteNotificationEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setWriteNotificationEnabled': (
          ('_ZN21QAbstractSocketEngine27setWriteNotificationEnabledEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'isExceptionNotificationEnabled': (
          ('_ZNK21QAbstractSocketEngine30isExceptionNotificationEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setExceptionNotificationEnabled': (
          ('_ZN21QAbstractSocketEngine31setExceptionNotificationEnabledEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractSocketEngine::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractSocketEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def socketDescriptor(self) -> int:
    """
    Qt's 'qintptr QAbstractSocketEngine::socketDescriptor() const', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#socketDescriptor
    """

  @abstract
  def isValid(self) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::isValid() const', an abstract method: a
    class built on QAbstractSocketEngine writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#isValid
    """

  @abstract
  def bytesAvailable(self) -> int:
    """
    Qt's 'qint64 QAbstractSocketEngine::bytesAvailable() const', an abstract
    method: a class built on QAbstractSocketEngine writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#bytesAvailable
    """

  @abstract
  def multicastInterface(self) -> QNetworkInterface:
    """
    Qt's 'QNetworkInterface QAbstractSocketEngine::multicastInterface()
    const', an abstract method: a class built on QAbstractSocketEngine writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#multicastInterface

    Returns
    -------

    QNetworkInterface
      A new cute QNetworkInterface around the copy Qt gave back. Python owns
      it.
    """

  @abstract
  def hasPendingDatagrams(self) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::hasPendingDatagrams() const', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#hasPendingDatagrams
    """

  @abstract
  def pendingDatagramSize(self) -> int:
    """
    Qt's 'qint64 QAbstractSocketEngine::pendingDatagramSize() const', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#pendingDatagramSize
    """

  @abstract
  def bytesToWrite(self) -> int:
    """
    Qt's 'qint64 QAbstractSocketEngine::bytesToWrite() const', an abstract
    method: a class built on QAbstractSocketEngine writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#bytesToWrite
    """

  @overload(SocketOption)
  @abstract
  def option(self, option: SocketOption) -> int:
    """
    Qt's 'int QAbstractSocketEngine::option(SocketOption option) const', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#option

    Parameters
    ----------

    option : SocketOption
      Passed on as its number.
    """

  def error(self) -> QAbstractSocket.SocketError:
    """
    Calls Qt's 'QAbstractSocket::SocketError QAbstractSocketEngine::error()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#error

    Returns
    -------

    QAbstractSocket.SocketError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractSocket.SocketError(number)' gives.
    """
    #  QAbstractSocket::SocketError QAbstractSocketEngine::error() const
    return QAbstractSocket.SocketError(self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QAbstractSocketEngine::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractSocketEngine::errorString() const
    return self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine11errorStringEv',
    )

  def state(self) -> QAbstractSocket.SocketState:
    """
    Calls Qt's 'QAbstractSocket::SocketState QAbstractSocketEngine::state()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#state

    Returns
    -------

    QAbstractSocket.SocketState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractSocket.SocketState(number)' gives.
    """
    #  QAbstractSocket::SocketState QAbstractSocketEngine::state() const
    return QAbstractSocket.SocketState(self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine5stateEv',
    ))

  def socketType(self) -> QAbstractSocket.SocketType:
    """
    Calls Qt's 'QAbstractSocket::SocketType
    QAbstractSocketEngine::socketType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#socketType

    Returns
    -------

    QAbstractSocket.SocketType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractSocket.SocketType(number)' gives.
    """
    #  QAbstractSocket::SocketType QAbstractSocketEngine::socketType() const
    return QAbstractSocket.SocketType(self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine10socketTypeEv',
    ))

  def protocol(self) -> QAbstractSocket.NetworkLayerProtocol:
    """
    Calls Qt's 'QAbstractSocket::NetworkLayerProtocol
    QAbstractSocketEngine::protocol() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#protocol

    Returns
    -------

    QAbstractSocket.NetworkLayerProtocol
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractSocket.NetworkLayerProtocol(number)' gives.
    """
    #  QAbstractSocket::NetworkLayerProtocol
    #      QAbstractSocketEngine::protocol() const
    return QAbstractSocket.NetworkLayerProtocol(self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine8protocolEv',
    ))

  def localAddress(self) -> QHostAddress:
    """
    Calls Qt's 'QHostAddress QAbstractSocketEngine::localAddress() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#localAddress

    Returns
    -------

    QHostAddress
      A new cute QHostAddress around the copy Qt gave back. Python owns it.
    """
    #  QHostAddress QAbstractSocketEngine::localAddress() const
    address = self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine12localAddressEv',
    )
    from . import QHostAddress
    return QHostAddress._cuteOwning(address)

  def localPort(self) -> int:
    """
    Calls Qt's 'quint16 QAbstractSocketEngine::localPort() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#localPort
    """
    #  quint16 QAbstractSocketEngine::localPort() const
    return self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine9localPortEv',
    )

  def peerAddress(self) -> QHostAddress:
    """
    Calls Qt's 'QHostAddress QAbstractSocketEngine::peerAddress() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#peerAddress

    Returns
    -------

    QHostAddress
      A new cute QHostAddress around the copy Qt gave back. Python owns it.
    """
    #  QHostAddress QAbstractSocketEngine::peerAddress() const
    address = self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine11peerAddressEv',
    )
    from . import QHostAddress
    return QHostAddress._cuteOwning(address)

  def peerPort(self) -> int:
    """
    Calls Qt's 'quint16 QAbstractSocketEngine::peerPort() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#peerPort
    """
    #  quint16 QAbstractSocketEngine::peerPort() const
    return self.uglySide.call('ritual_ZNK21QAbstractSocketEngine8peerPortEv')

  def inboundStreamCount(self) -> int:
    """
    Calls Qt's 'int QAbstractSocketEngine::inboundStreamCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#inboundStreamCount
    """
    #  int QAbstractSocketEngine::inboundStreamCount() const
    return self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine18inboundStreamCountEv',
    )

  def outboundStreamCount(self) -> int:
    """
    Calls Qt's 'int QAbstractSocketEngine::outboundStreamCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#outboundStreamCount
    """
    #  int QAbstractSocketEngine::outboundStreamCount() const
    return self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine19outboundStreamCountEv',
    )

  @abstract
  def isReadNotificationEnabled(self) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::isReadNotificationEnabled() const', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html
    """

  @abstract
  def isWriteNotificationEnabled(self) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::isWriteNotificationEnabled() const', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html
    """

  @abstract
  def isExceptionNotificationEnabled(self) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::isExceptionNotificationEnabled()
    const', an abstract method: a class built on QAbstractSocketEngine writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QNetworkInterface)
  @abstract
  def setMulticastInterface(self, iface: QNetworkInterface) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::setMulticastInterface(const
    QNetworkInterface &iface)', an abstract method: a class built on
    QAbstractSocketEngine writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setMulticastInterface

    Parameters
    ----------

    iface : QNetworkInterface
      Passed on as a value: Qt reads the C++ QNetworkInterface, which stays
      Python's own.
    """

  @overload(SocketOption, int)
  @abstract
  def setOption(self, option: SocketOption, value: int) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::setOption(SocketOption option, int
    value)', an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setOption

    Parameters
    ----------

    option : SocketOption
      Passed on as its number.

    value : int
      Passed on as it is.
    """

  @overload(bool)
  @abstract
  def setReadNotificationEnabled(self, enable: bool) -> None:
    """
    Qt's 'void QAbstractSocketEngine::setReadNotificationEnabled(bool
    enable)', an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """

  @overload(bool)
  @abstract
  def setWriteNotificationEnabled(self, enable: bool) -> None:
    """
    Qt's 'void QAbstractSocketEngine::setWriteNotificationEnabled(bool
    enable)', an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """

  @overload(bool)
  @abstract
  def setExceptionNotificationEnabled(self, enable: bool) -> None:
    """
    Qt's 'void QAbstractSocketEngine::setExceptionNotificationEnabled(bool
    enable)', an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """

  @overload(QAbstractSocketEngineReceiver)
  @overload(NoneType)
  def setReceiver(
      self,
      receiver: Optional[QAbstractSocketEngineReceiver],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketEngine::setReceiver(QAbstractSocketEngineReceiver
    *receiver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setReceiver

    Parameters
    ----------

    receiver : Optional[QAbstractSocketEngineReceiver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractSocketEngine::setReceiver(QAbstractSocketEngineReceiver
    #      *receiver)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine11setReceiverEP29QAbstractSocketEn'
        'gineReceiver',
        self._addressOf(receiver, 'QAbstractSocketEngineReceiver'),
    )

  @overload(QAbstractSocket.SocketError, str)
  def setError(
      self,
      error: QAbstractSocket.SocketError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketEngine::setError(QAbstractSocket::SocketError error, const
    QString &errorString) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setError

    Parameters
    ----------

    error : QAbstractSocket.SocketError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractSocketEngine::setError(QAbstractSocket::SocketError
    #      error, const QString &errorString) const
    self.uglySide.call(
        'ritual_ZNK21QAbstractSocketEngine8setErrorEN15QAbstractSocket11Soc'
        'ketErrorERK7QString',
        error.value, errorString,
    )

  @overload(QAbstractSocket.SocketState)
  def setState(self, state: QAbstractSocket.SocketState) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketEngine::setState(QAbstractSocket::SocketState state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setState

    Parameters
    ----------

    state : QAbstractSocket.SocketState
      Passed on as its number.
    """
    #  void QAbstractSocketEngine::setState(QAbstractSocket::SocketState
    #      state)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine8setStateEN15QAbstractSocket11Sock'
        'etStateE',
        state.value,
    )

  @overload(QAbstractSocket.SocketType)
  def setSocketType(self, socketType: QAbstractSocket.SocketType) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketEngine::setSocketType(QAbstractSocket::SocketType
    socketType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setSocketType

    Parameters
    ----------

    socketType : QAbstractSocket.SocketType
      Passed on as its number.
    """
    #  void QAbstractSocketEngine::setSocketType(QAbstractSocket::SocketType
    #      socketType)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine13setSocketTypeEN15QAbstractSocket'
        '10SocketTypeE',
        socketType.value,
    )

  @overload(QAbstractSocket.NetworkLayerProtocol)
  def setProtocol(
      self,
      protocol: QAbstractSocket.NetworkLayerProtocol,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketEngine::setProtocol(QAbstractSocket::NetworkLayerProtocol
    protocol)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setProtocol

    Parameters
    ----------

    protocol : QAbstractSocket.NetworkLayerProtocol
      Passed on as its number.
    """
    #  void QAbstractSocketEngine::setProtocol(QAbstractSocket::
    #      NetworkLayerProtocol protocol)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine11setProtocolEN15QAbstractSocket20'
        'NetworkLayerProtocolE',
        protocol.value,
    )

  @overload(QHostAddress)
  def setLocalAddress(self, address: QHostAddress) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::setLocalAddress(const
    QHostAddress &address)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setLocalAddress

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.
    """
    #  void QAbstractSocketEngine::setLocalAddress(const QHostAddress
    #      &address)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine15setLocalAddressERK12QHostAddress',
        self._valueOf(address),
    )

  @overload(int)
  def setLocalPort(self, port: int) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::setLocalPort(quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setLocalPort

    Parameters
    ----------

    port : int
      Passed on as it is.
    """
    #  void QAbstractSocketEngine::setLocalPort(quint16 port)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine12setLocalPortEt', port,
    )

  @overload(QHostAddress)
  def setPeerAddress(self, address: QHostAddress) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::setPeerAddress(const QHostAddress
    &address)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setPeerAddress

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.
    """
    #  void QAbstractSocketEngine::setPeerAddress(const QHostAddress
    #      &address)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine14setPeerAddressERK12QHostAddress',
        self._valueOf(address),
    )

  @overload(int)
  def setPeerPort(self, port: int) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::setPeerPort(quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#setPeerPort

    Parameters
    ----------

    port : int
      Passed on as it is.
    """
    #  void QAbstractSocketEngine::setPeerPort(quint16 port)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine11setPeerPortEt', port,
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
    - Qt's 'QAbstractSocketEngine::QAbstractSocketEngine(QObject *parent)':
      the class is abstract, so C++ cannot make one, and the Cute++ class
      does not fill in every function it leaves open.
    - Qt's 'QAbstractSocketEngine::QAbstractSocketEngine(
      QAbstractSocketEnginePrivate &dd, QObject *parent)': the class is
      abstract, so C++ cannot make one, and the Cute++ class does not fill in
      every function it leaves open.
    """
    raise NotImplementedError(
        "'QAbstractSocketEngine.__init__' has no cute function yet. Qt's "
        "'QAbstractSocketEngine::QAbstractSocketEngine(QObject *parent)': "
        "the class is abstract, so C++ cannot make one, and the Cute++ "
        "class does not fill in every function it leaves open. Qt's "
        "'QAbstractSocketEngine::QAbstractSocketEngine(QAbstractSocketEngine"
        "Private &dd, QObject *parent)': the class is abstract, so C++ "
        "cannot make one, and the Cute++ class does not fill in every "
        "function it leaves open.")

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

  @overload(QAbstractSocket.SocketType, QAbstractSocket.NetworkLayerProtocol)
  @abstract
  def initialize(
      self,
      type: QAbstractSocket.SocketType,
      protocol: QAbstractSocket.NetworkLayerProtocol,
  ) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::initialize(QAbstractSocket::SocketType
    type, QAbstractSocket::NetworkLayerProtocol protocol)', an abstract
    method: a class built on QAbstractSocketEngine writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#initialize

    Parameters
    ----------

    type : QAbstractSocket.SocketType
      Passed on as its number.

    protocol : QAbstractSocket.NetworkLayerProtocol
      Passed on as its number.
    """

  @overload(int, QAbstractSocket.SocketState)
  @abstract
  def initialize(
      self,
      socketDescriptor: int,
      socketState: QAbstractSocket.SocketState,
  ) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::initialize(qintptr socketDescriptor,
    QAbstractSocket::SocketState socketState)', an abstract method: a class
    built on QAbstractSocketEngine writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#initialize

    Parameters
    ----------

    socketDescriptor : int
      Passed on as it is.

    socketState : QAbstractSocket.SocketState
      Passed on as its number.
    """

  @overload(QHostAddress, int)
  @abstract
  def connectToHost(self, address: QHostAddress, port: int) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::connectToHost(const QHostAddress
    &address, quint16 port)', an abstract method: a class built on
    QAbstractSocketEngine writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#connectToHost

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.
    """

  @overload(str, int)
  @abstract
  def connectToHostByName(self, name: str, port: int) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::connectToHostByName(const QString
    &name, quint16 port)', an abstract method: a class built on
    QAbstractSocketEngine writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#connectToHostByName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    port : int
      Passed on as it is.
    """

  @overload(QHostAddress, int)
  @abstract
  def bind(self, address: QHostAddress, port: int) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::bind(const QHostAddress &address,
    quint16 port)', an abstract method: a class built on
    QAbstractSocketEngine writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#bind

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def listen(self, backlog: int) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::listen(int backlog)', an abstract
    method: a class built on QAbstractSocketEngine writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#listen

    Parameters
    ----------

    backlog : int
      Passed on as it is.
    """

  @abstract
  def accept(self) -> int:
    """
    Qt's 'qintptr QAbstractSocketEngine::accept()', an abstract method: a
    class built on QAbstractSocketEngine writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#accept
    """

  @abstract
  def close(self) -> None:
    """
    Qt's 'void QAbstractSocketEngine::close()', an abstract method: a class
    built on QAbstractSocketEngine writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#close
    """

  @overload(object, int)
  @abstract
  def read(self, data: Optional[memoryview], maxlen: int) -> int:
    """
    Qt's 'qint64 QAbstractSocketEngine::read(char *data, qint64 maxlen)', an
    abstract method: a class built on QAbstractSocketEngine writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#read

    Parameters
    ----------

    data : Optional[memoryview]
      The memory Qt lends to be filled: a writable memoryview of as many
      bytes as 'maxlen' says, as 'data[:3] = b"abc"' fills it. What it holds
      is written into Qt's memory as the method returns, and the view is
      released: kept after the call it raises 'ValueError', and a view made
      of it and kept, as 'data[2:]', has the call refused with 'BufferError'.
      None where Qt hands no memory.

    maxlen : int
      How many bytes 'data' holds.
    """

  @overload(bytes)
  @abstract
  def write(self, data: bytes) -> int:
    """
    Qt's 'qint64 QAbstractSocketEngine::write(const char *data, qint64 len)',
    an abstract method: a class built on QAbstractSocketEngine writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#write

    Parameters
    ----------

    data : bytes
      The bytes Qt hands, a copy of all of them.
    """

  @overload(QHostAddress, QNetworkInterface)
  @abstract
  def joinMulticastGroup(
      self,
      groupAddress: QHostAddress,
      iface: QNetworkInterface,
  ) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::joinMulticastGroup(const QHostAddress
    &groupAddress, const QNetworkInterface &iface)', an abstract method: a
    class built on QAbstractSocketEngine writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#joinMulticastGroup

    Parameters
    ----------

    groupAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    iface : QNetworkInterface
      Passed on as a value: Qt reads the C++ QNetworkInterface, which stays
      Python's own.
    """

  @overload(QHostAddress, QNetworkInterface)
  @abstract
  def leaveMulticastGroup(
      self,
      groupAddress: QHostAddress,
      iface: QNetworkInterface,
  ) -> bool:
    """
    Qt's 'bool QAbstractSocketEngine::leaveMulticastGroup(const QHostAddress
    &groupAddress, const QNetworkInterface &iface)', an abstract method: a
    class built on QAbstractSocketEngine writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#leaveMulticastGroup

    Parameters
    ----------

    groupAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    iface : QNetworkInterface
      Passed on as a value: Qt reads the C++ QNetworkInterface, which stays
      Python's own.
    """

  @overload(object, int)
  @overload(object, int, QIpPacketHeader)
  @overload(object, int, NoneType)
  @overload(object, int, QIpPacketHeader, PacketHeaderOptions)
  @overload(object, int, NoneType, PacketHeaderOptions)
  def readDatagram(
      self,
      data: object,
      maxlen: int,
      header: Optional[QIpPacketHeader] = None,
      a3: PacketHeaderOptions = PacketHeaderOptions.WantNone,
  ) -> int:
    """
    Calls Qt's 'qint64 QAbstractSocketEngine::readDatagram(char *data, qint64
    maxlen, QIpPacketHeader *header, PacketHeaderOptions a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#readDatagram

    In Qt it is an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QHttpSocketEngine', built on
    QAbstractSocketEngine, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.

    header : Optional[QIpPacketHeader]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    a3 : PacketHeaderOptions
      Passed on as its number. May be left out, as in Qt: it is then
      PacketHeaderOptions.WantNone.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractSocketEngine, as 'super().readDatagram(data, maxlen, header,
      a3)': Qt has no 'readDatagram' of its own to run.
    """
    #  qint64 QAbstractSocketEngine::readDatagram(char *data, qint64 maxlen,
    #      QIpPacketHeader *header, PacketHeaderOptions a3)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractSocketEngine has no 'readDatagram' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine12readDatagramEPcxP15QIpPacketHead'
        'er6QFlagsINS_18PacketHeaderOptionEE',
        data[0], maxlen, self._addressOf(header), a3.value,
    )

  @overload(bytes, QIpPacketHeader)
  def writeDatagram(self, data: bytes, header: QIpPacketHeader) -> int:
    """
    Calls Qt's 'qint64 QAbstractSocketEngine::writeDatagram(const char *data,
    qint64 len, const QIpPacketHeader &header)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#writeDatagram

    In Qt it is an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QHttpSocketEngine', built on
    QAbstractSocketEngine, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    header : QIpPacketHeader
      Passed on as a value: Qt reads the C++ QIpPacketHeader, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractSocketEngine, as 'super().writeDatagram(data, header)': Qt has
      no 'writeDatagram' of its own to run.
    """
    #  qint64 QAbstractSocketEngine::writeDatagram(const char *data, qint64
    #      len, const QIpPacketHeader &header)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractSocketEngine has no 'writeDatagram' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine13writeDatagramEPKcxRK15QIpPacketH'
        'eader',
        data, len(data), self._valueOf(header),
    )

  @overload(QDeadlineTimer)
  def waitForRead(self, deadline: QDeadlineTimer) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QAbstractSocketEngine::waitForRead(QDeadlineTimer
    deadline, bool *timedOut)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#waitForRead

    In Qt it is an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QHttpSocketEngine', built on
    QAbstractSocketEngine, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'timedOut'.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractSocketEngine, as 'super().waitForRead(deadline)': Qt has no
      'waitForRead' of its own to run.
    """
    #  bool QAbstractSocketEngine::waitForRead(QDeadlineTimer deadline, bool
    #      *timedOut)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractSocketEngine has no 'waitForRead' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    timedOut = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine11waitForReadE14QDeadlineTimerPb',
        self._valueOf(deadline), ctypes.addressof(timedOut),
    )
    return given, timedOut.value

  @overload(QDeadlineTimer)
  def waitForWrite(self, deadline: QDeadlineTimer) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QAbstractSocketEngine::waitForWrite(QDeadlineTimer
    deadline, bool *timedOut)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#waitForWrite

    In Qt it is an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QHttpSocketEngine', built on
    QAbstractSocketEngine, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'timedOut'.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractSocketEngine, as 'super().waitForWrite(deadline)': Qt has no
      'waitForWrite' of its own to run.
    """
    #  bool QAbstractSocketEngine::waitForWrite(QDeadlineTimer deadline, bool
    #      *timedOut)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractSocketEngine has no 'waitForWrite' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    timedOut = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine12waitForWriteE14QDeadlineTimerPb',
        self._valueOf(deadline), ctypes.addressof(timedOut),
    )
    return given, timedOut.value

  @overload(bool, bool, QDeadlineTimer)
  def waitForReadOrWrite(
      self,
      checkRead: bool,
      checkWrite: bool,
      deadline: QDeadlineTimer,
  ) -> Tuple[bool, bool, bool, bool]:
    """
    Calls Qt's 'bool QAbstractSocketEngine::waitForReadOrWrite(bool
    *readyToRead, bool *readyToWrite, bool checkRead, bool checkWrite,
    QDeadlineTimer deadline, bool *timedOut)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#waitForReadOrWrite

    In Qt it is an abstract method: a class built on QAbstractSocketEngine
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QHttpSocketEngine', built on
    QAbstractSocketEngine, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    checkRead : bool
      Passed on as it is.

    checkWrite : bool
      Passed on as it is.

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    Returns
    -------

    Tuple[bool, bool, bool, bool]
      What Qt gave back. Then what Qt left in 'readyToRead', 'readyToWrite'
      and 'timedOut'.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractSocketEngine, as 'super().waitForReadOrWrite(checkRead,
      checkWrite, deadline)': Qt has no 'waitForReadOrWrite' of its own to
      run.
    """
    #  bool QAbstractSocketEngine::waitForReadOrWrite(bool *readyToRead, bool
    #      *readyToWrite, bool checkRead, bool checkWrite, QDeadlineTimer
    #      deadline, bool *timedOut)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractSocketEngine has no 'waitForReadOrWrite'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    readyToRead = ctypes.c_bool()
    readyToWrite = ctypes.c_bool()
    timedOut = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine18waitForReadOrWriteEPbS0_bb14QDea'
        'dlineTimerS0_',
        ctypes.addressof(readyToRead), ctypes.addressof(readyToWrite),
        checkRead, checkWrite, self._valueOf(deadline),
        ctypes.addressof(timedOut),
    )
    return given, readyToRead.value, readyToWrite.value, timedOut.value

  def readNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::readNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#readNotification
    """
    #  void QAbstractSocketEngine::readNotification()
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine16readNotificationEv',
    )

  def writeNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::writeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#writeNotification
    """
    #  void QAbstractSocketEngine::writeNotification()
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine17writeNotificationEv',
    )

  def closeNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::closeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#closeNotification
    """
    #  void QAbstractSocketEngine::closeNotification()
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine17closeNotificationEv',
    )

  def exceptionNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::exceptionNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#exceptionNotification
    """
    #  void QAbstractSocketEngine::exceptionNotification()
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine21exceptionNotificationEv',
    )

  def connectionNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::connectionNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html#connectionNotification
    """
    #  void QAbstractSocketEngine::connectionNotification()
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine22connectionNotificationEv',
    )

  @overload(QNetworkProxy, QAuthenticator)
  @overload(QNetworkProxy, NoneType)
  def proxyAuthenticationRequired(
      self,
      proxy: QNetworkProxy,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QAbstractSocketEngine::proxyAuthenticationRequired(const
    QNetworkProxy &proxy, QAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengine.html

    Parameters
    ----------

    proxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractSocketEngine::proxyAuthenticationRequired(const
    #      QNetworkProxy &proxy, QAuthenticator *authenticator)
    self.uglySide.call(
        'ritual_ZN21QAbstractSocketEngine27proxyAuthenticationRequiredERK13'
        'QNetworkProxyP14QAuthenticator',
        self._valueOf(proxy), self._addressOf(authenticator),
    )

  def d_func(self) -> Optional[QAbstractSocketEnginePrivate]:
    """
    Calls Qt's 'QAbstractSocketEnginePrivate
    *QAbstractSocketEngine::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketengine.html#d_func

    Returns
    -------

    Optional[QAbstractSocketEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSocketEnginePrivate *QAbstractSocketEngine::d_func()
    address = self.uglySide.call('ritual_ZN21QAbstractSocketEngine6d_funcEv')
    from . import QAbstractSocketEnginePrivate
    return QAbstractSocketEnginePrivate._cuteAt(address)

  @staticmethod
  def createSocketEngine(*__, **_) -> Never:
    """
    - Qt's 'QAbstractSocketEngine
      *QAbstractSocketEngine::createSocketEngine(QAbstractSocket::SocketType
      socketType, const QNetworkProxy &a1, QObject *parent)': Qt's library
      has no name for it, and its code in Qt's source does not compile apart
      from its file: use of undeclared identifier 'socketHandlers'.
    - Qt's 'QAbstractSocketEngine
      *QAbstractSocketEngine::createSocketEngine(qintptr socketDescriptor,
      QObject *parent)': Qt's library has no name for it, and its code in
      Qt's source does not compile apart from its file: use of undeclared
      identifier 'socketHandlers'.
    """
    raise NotImplementedError(
        "'QAbstractSocketEngine.createSocketEngine' has no cute function "
        "yet. Qt's 'QAbstractSocketEngine "
        "*QAbstractSocketEngine::createSocketEngine(QAbstractSocket::SocketT"
        "ype socketType, const QNetworkProxy &a1, QObject *parent)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'socketHandlers'. Qt's 'QAbstractSocketEngine "
        "*QAbstractSocketEngine::createSocketEngine(qintptr "
        "socketDescriptor, QObject *parent)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'socketHandlers'.")
