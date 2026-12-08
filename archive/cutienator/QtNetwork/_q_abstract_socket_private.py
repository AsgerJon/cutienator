"""
QAbstractSocketPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qabstractsocket_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractSocketPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QtPrivate_6_12_0, QIODevicePrivate, QList
from . import QAbstractSocket, QAbstractSocketEngineReceiver

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractSocketEngine, QAuthenticator, QHostAddress
  from . import QHostInfo, QNetworkInterface, QNetworkProxy
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QHostAddress = WAIT['QHostAddress']
  QHostInfo = WAIT['QHostInfo']
  QNetworkInterface = WAIT['QNetworkInterface']
  QNetworkProxy = WAIT['QNetworkProxy']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSocketPrivate(QIODevicePrivate, QAbstractSocketEngineReceiver):
  """
  The cute side of Qt's QAbstractSocketPrivate: a plain Python object
  standing in front of one C++ QAbstractSocketPrivate.

  It is built on the cute 'QIODevicePrivate', as Qt's QAbstractSocketPrivate
  is built on Qt's QIODevicePrivate, and has everything that class has. It is
  built on the cute 'QAbstractSocketEngineReceiver' as well, as Qt's
  QAbstractSocketPrivate is built on Qt's QAbstractSocketEngineReceiver too,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractSocketPrivate that has a ritual and that
  Python can call so far, 31 names in all: 'q_func', 'readNotification',
  'writeNotification', 'exceptionNotification', 'closeNotification',
  'connectionNotification', 'proxyAuthenticationRequired', 'bind',
  'canReadNotification', 'canWriteNotification', 'canCloseNotification',
  '_q_connectToNextAddress', '_q_startConnecting', '_q_testConnection',
  '_q_abortConnectionAttempt', 'resolveProxy', 'resetSocketLayer', 'flush',
  'initSocketLayer', 'configureCreatedSocket', 'startConnectingByName',
  'fetchConnectionParameters', 'readFromSocket', 'writeToSocket',
  'emitReadyRead', 'emitBytesWritten', 'setError', 'setErrorAndEmit',
  'pauseSocketNotifiers', 'resumeSocketNotifiers', 'getSocketEngine'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractSocketPrivate that Python can read are attributes, 33 in all:
  'emittedReadyRead', 'emittedBytesWritten', 'abortCalled', 'pendingClose',
  'pauseMode', 'hostName', 'port', 'host', 'addresses', 'localPort',
  'peerPort', 'localAddress', 'peerAddress', 'peerName', 'socketEngine',
  'cachedSocketDescriptor', 'proxy', 'proxyInUse', 'protocolTag',
  'readBufferMaxSize', 'isBuffered', 'hasPendingData', 'hasPendingDatagram',
  'bytesWrittenEmissionCount', 'connectTimer', 'hostLookupId', 'socketType',
  'state', 'socketError', 'preferredNetworkLayerProtocol',
  'prePauseReadSocketNotifierState', 'prePauseWriteSocketNotifierState',
  'prePauseExceptionSocketNotifierState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractSocket *QAbstractSocketPrivate::q_func() const':
    takes in Python what 'QAbstractSocket *QAbstractSocketPrivate::q_func()'
    takes.
  - Qt's 'QAbstractSocketPrivate::~QAbstractSocketPrivate()': the destructor:
    Python never removes a C++ QAbstractSocketPrivate.

  What to expect
  --------------

  - The C++ QAbstractSocketPrivate is created at the first use, not by
    'QAbstractSocketPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractSocketPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAbstractSocket)
  @overload(NoneType)
  def pauseSocketNotifiers(socket: Optional[QAbstractSocket]) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketPrivate::pauseSocketNotifiers(QAbstractSocket *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#pauseSocketNotifiers

    Parameters
    ----------

    socket : Optional[QAbstractSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractSocketPrivate::pauseSocketNotifiers(QAbstractSocket *a0)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QAbstractSocketPrivate20pauseSocketNotifiersEP15QAbstra'
        'ctSocket',
        CuteMixin._addressOf(socket),
    )

  @staticmethod
  @overload(QAbstractSocket)
  @overload(NoneType)
  def resumeSocketNotifiers(socket: Optional[QAbstractSocket]) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketPrivate::resumeSocketNotifiers(QAbstractSocket *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#resumeSocketNotifiers

    Parameters
    ----------

    socket : Optional[QAbstractSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractSocketPrivate::resumeSocketNotifiers(QAbstractSocket
    #      *a0)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QAbstractSocketPrivate21resumeSocketNotifiersEP15QAbstr'
        'actSocket',
        CuteMixin._addressOf(socket),
    )

  @staticmethod
  @overload(QAbstractSocket)
  @overload(NoneType)
  def getSocketEngine(
      socket: Optional[QAbstractSocket],
  ) -> Optional[QAbstractSocketEngine]:
    """
    Calls Qt's 'QAbstractSocketEngine
    *QAbstractSocketPrivate::getSocketEngine(QAbstractSocket *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#getSocketEngine

    Parameters
    ----------

    socket : Optional[QAbstractSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAbstractSocketEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSocketEngine
    #      *QAbstractSocketPrivate::getSocketEngine(QAbstractSocket *a0)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QAbstractSocketPrivate15getSocketEngineEP15QAbstractSoc'
        'ket',
        CuteMixin._addressOf(socket),
    )
    from . import QAbstractSocketEngine
    return QAbstractSocketEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractSocketPrivate'

  #  Qt's QAbstractSocketPrivate is built on more than one class. The part of
  #  a C++ QAbstractSocketPrivate that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QAbstractSocketEngineReceiver':
          'ritual_cast_QAbstractSocketPrivate_QAbstractSocketEngineReceiver',
  }

  #  What C++ makes a QAbstractSocketPrivate of, unasked, where a
  #  QAbstractSocketPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QAbstractSocketPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtPrivate_6_12_0',)

  #  A C++ QAbstractSocketPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractSocketPrivate'

  #  The functions Qt calls itself that QAbstractSocketPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'bind': (
          ('_ZN22QAbstractSocketPrivate4bindERK12QHostAddresst6QFlagsIN15QA'
           'bstractSocket8BindFlagEEPK17QNetworkInterface',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('unsigned short', 'number', ''),
               ('int', 'flags', 'QtNetwork:QAbstractSocket.BindFlag'),
               ('address', 'address', 'QtNetwork:QNetworkInterface'),
           )),
      ),
      'canReadNotification': (
          ('_ZN22QAbstractSocketPrivate19canReadNotificationEv',
           ('bool', 'number', ''),
           ()),
      ),
      'flush': (
          ('_ZN22QAbstractSocketPrivate5flushEv',
           ('bool', 'number', ''),
           ()),
      ),
      'configureCreatedSocket': (
          ('_ZN22QAbstractSocketPrivate22configureCreatedSocketEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'writeToSocket': (
          ('_ZN22QAbstractSocketPrivate13writeToSocketEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractSocketPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  emittedReadyRead = Field()
  emittedBytesWritten = Field()
  abortCalled = Field()
  pendingClose = Field()
  pauseMode = Field()
  hostName = Field()
  port = Field()
  host = Field()
  addresses = Field()
  localPort = Field()
  peerPort = Field()
  localAddress = Field()
  peerAddress = Field()
  peerName = Field()
  socketEngine = Field()
  cachedSocketDescriptor = Field()
  proxy = Field()
  proxyInUse = Field()
  protocolTag = Field()
  readBufferMaxSize = Field()
  isBuffered = Field()
  hasPendingData = Field()
  hasPendingDatagram = Field()
  bytesWrittenEmissionCount = Field()
  connectTimer = Field()
  hostLookupId = Field()
  socketType = Field()
  state = Field()
  socketError = Field()
  preferredNetworkLayerProtocol = Field()
  prePauseReadSocketNotifierState = Field()
  prePauseWriteSocketNotifierState = Field()
  prePauseExceptionSocketNotifierState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @emittedReadyRead.GET
  def _getEmittedReadyRead(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractSocketPrivate::emittedReadyRead'.
    """
    #  reads the data member bool QAbstractSocketPrivate::emittedReadyRead
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate16emittedReadyRead',
    )

  @emittedBytesWritten.GET
  def _getEmittedBytesWritten(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractSocketPrivate::emittedBytesWritten'.
    """
    #  reads the data member bool QAbstractSocketPrivate::emittedBytesWritten
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate19emittedBytesWritten',
    )

  @abortCalled.GET
  def _getAbortCalled(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractSocketPrivate::abortCalled'.
    """
    #  reads the data member bool QAbstractSocketPrivate::abortCalled
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate11abortCalled',
    )

  @pendingClose.GET
  def _getPendingClose(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractSocketPrivate::pendingClose'.
    """
    #  reads the data member bool QAbstractSocketPrivate::pendingClose
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate12pendingClose',
    )

  @pauseMode.GET
  def _getPauseMode(self) -> QAbstractSocket.PauseModes:
    """
    Reads Qt's data member 'QAbstractSocket::PauseModes
    QAbstractSocketPrivate::pauseMode'.
    """
    #  reads the data member QAbstractSocket::PauseModes
    #      QAbstractSocketPrivate::pauseMode
    return QAbstractSocket.PauseModes(self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate9pauseMode',
    ))

  @hostName.GET
  def _getHostName(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractSocketPrivate::hostName'.
    """
    #  reads the data member QString QAbstractSocketPrivate::hostName
    return self.uglySide.call('ritual_get_22QAbstractSocketPrivate8hostName')

  @port.GET
  def _getPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QAbstractSocketPrivate::port'.
    """
    #  reads the data member quint16 QAbstractSocketPrivate::port
    return self.uglySide.call('ritual_get_22QAbstractSocketPrivate4port')

  @host.GET
  def _getHost(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QAbstractSocketPrivate::host' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSocketPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHostAddress QAbstractSocketPrivate::host
    address = self.uglySide.call('ritual_get_22QAbstractSocketPrivate4host')
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @addresses.GET
  def _getAddresses(self) -> QList[QHostAddress]:
    """
    Reads Qt's data member 'QList<QHostAddress>
    QAbstractSocketPrivate::addresses' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QAbstractSocketPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QHostAddress>
    #      QAbstractSocketPrivate::addresses
    address = self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate9addresses',
    )
    from . import QHostAddress
    return QList[QHostAddress]._cuteInside(address, self)

  @localPort.GET
  def _getLocalPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QAbstractSocketPrivate::localPort'.
    """
    #  reads the data member quint16 QAbstractSocketPrivate::localPort
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate9localPort',
    )

  @peerPort.GET
  def _getPeerPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QAbstractSocketPrivate::peerPort'.
    """
    #  reads the data member quint16 QAbstractSocketPrivate::peerPort
    return self.uglySide.call('ritual_get_22QAbstractSocketPrivate8peerPort')

  @localAddress.GET
  def _getLocalAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QAbstractSocketPrivate::localAddress' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QAbstractSocketPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHostAddress
    #      QAbstractSocketPrivate::localAddress
    address = self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate12localAddress',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @peerAddress.GET
  def _getPeerAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QAbstractSocketPrivate::peerAddress'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSocketPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHostAddress QAbstractSocketPrivate::peerAddress
    address = self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate11peerAddress',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @peerName.GET
  def _getPeerName(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractSocketPrivate::peerName'.
    """
    #  reads the data member QString QAbstractSocketPrivate::peerName
    return self.uglySide.call('ritual_get_22QAbstractSocketPrivate8peerName')

  @socketEngine.GET
  def _getSocketEngine(self) -> Optional[QAbstractSocketEngine]:
    """
    Reads Qt's data member 'QAbstractSocketEngine *
    QAbstractSocketPrivate::socketEngine'.
    """
    #  reads the data member QAbstractSocketEngine *
    #      QAbstractSocketPrivate::socketEngine
    address = self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate12socketEngine',
    )
    from . import QAbstractSocketEngine
    return QAbstractSocketEngine._cuteAt(address)

  @cachedSocketDescriptor.GET
  def _getCachedSocketDescriptor(self) -> int:
    """
    Reads Qt's data member 'qintptr
    QAbstractSocketPrivate::cachedSocketDescriptor'.
    """
    #  reads the data member qintptr
    #      QAbstractSocketPrivate::cachedSocketDescriptor
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate22cachedSocketDescriptor',
    )

  @proxy.GET
  def _getProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy QAbstractSocketPrivate::proxy' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSocketPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNetworkProxy QAbstractSocketPrivate::proxy
    address = self.uglySide.call('ritual_get_22QAbstractSocketPrivate5proxy')
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @proxyInUse.GET
  def _getProxyInUse(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy QAbstractSocketPrivate::proxyInUse'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractSocketPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNetworkProxy QAbstractSocketPrivate::proxyInUse
    address = self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate10proxyInUse',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @protocolTag.GET
  def _getProtocolTag(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractSocketPrivate::protocolTag'.
    """
    #  reads the data member QString QAbstractSocketPrivate::protocolTag
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate11protocolTag',
    )

  @readBufferMaxSize.GET
  def _getReadBufferMaxSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QAbstractSocketPrivate::readBufferMaxSize'.
    """
    #  reads the data member qint64 QAbstractSocketPrivate::readBufferMaxSize
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate17readBufferMaxSize',
    )

  @isBuffered.GET
  def _getIsBuffered(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractSocketPrivate::isBuffered'.
    """
    #  reads the data member bool QAbstractSocketPrivate::isBuffered
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate10isBuffered',
    )

  @hasPendingData.GET
  def _getHasPendingData(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractSocketPrivate::hasPendingData'.
    """
    #  reads the data member bool QAbstractSocketPrivate::hasPendingData
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate14hasPendingData',
    )

  @hasPendingDatagram.GET
  def _getHasPendingDatagram(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractSocketPrivate::hasPendingDatagram'.
    """
    #  reads the data member bool QAbstractSocketPrivate::hasPendingDatagram
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate18hasPendingDatagram',
    )

  @bytesWrittenEmissionCount.GET
  def _getBytesWrittenEmissionCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QAbstractSocketPrivate::bytesWrittenEmissionCount'.
    """
    #  reads the data member quint32
    #      QAbstractSocketPrivate::bytesWrittenEmissionCount
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate25bytesWrittenEmissionCount',
    )

  @connectTimer.GET
  def _getConnectTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer * QAbstractSocketPrivate::connectTimer'.
    """
    #  reads the data member QTimer * QAbstractSocketPrivate::connectTimer
    address = self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate12connectTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @hostLookupId.GET
  def _getHostLookupId(self) -> int:
    """
    Reads Qt's data member 'int QAbstractSocketPrivate::hostLookupId'.
    """
    #  reads the data member int QAbstractSocketPrivate::hostLookupId
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate12hostLookupId',
    )

  @socketType.GET
  def _getSocketType(self) -> QAbstractSocket.SocketType:
    """
    Reads Qt's data member 'QAbstractSocket::SocketType
    QAbstractSocketPrivate::socketType'.
    """
    #  reads the data member QAbstractSocket::SocketType
    #      QAbstractSocketPrivate::socketType
    return QAbstractSocket.SocketType(self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate10socketType',
    ))

  @state.GET
  def _getState(self) -> QAbstractSocket.SocketState:
    """
    Reads Qt's data member 'QAbstractSocket::SocketState
    QAbstractSocketPrivate::state'.
    """
    #  reads the data member QAbstractSocket::SocketState
    #      QAbstractSocketPrivate::state
    return QAbstractSocket.SocketState(self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate5state',
    ))

  @socketError.GET
  def _getSocketError(self) -> QAbstractSocket.SocketError:
    """
    Reads Qt's data member 'QAbstractSocket::SocketError
    QAbstractSocketPrivate::socketError'.
    """
    #  reads the data member QAbstractSocket::SocketError
    #      QAbstractSocketPrivate::socketError
    return QAbstractSocket.SocketError(self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate11socketError',
    ))

  @preferredNetworkLayerProtocol.GET
  def _getPreferredNetworkLayerProtocol(
      self,
  ) -> QAbstractSocket.NetworkLayerProtocol:
    """
    Reads Qt's data member 'QAbstractSocket::NetworkLayerProtocol
    QAbstractSocketPrivate::preferredNetworkLayerProtocol'.
    """
    #  reads the data member QAbstractSocket::NetworkLayerProtocol
    #      QAbstractSocketPrivate::preferredNetworkLayerProtocol
    return QAbstractSocket.NetworkLayerProtocol(self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate29preferredNetworkLayerProtocol',
    ))

  @prePauseReadSocketNotifierState.GET
  def _getPrePauseReadSocketNotifierState(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractSocketPrivate::prePauseReadSocketNotifierState'.
    """
    #  reads the data member bool
    #      QAbstractSocketPrivate::prePauseReadSocketNotifierState
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate31prePauseReadSocketNotifierSta'
        'te',
    )

  @prePauseWriteSocketNotifierState.GET
  def _getPrePauseWriteSocketNotifierState(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractSocketPrivate::prePauseWriteSocketNotifierState'.
    """
    #  reads the data member bool
    #      QAbstractSocketPrivate::prePauseWriteSocketNotifierState
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate32prePauseWriteSocketNotifierSt'
        'ate',
    )

  @prePauseExceptionSocketNotifierState.GET
  def _getPrePauseExceptionSocketNotifierState(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractSocketPrivate::prePauseExceptionSocketNotifierState'.
    """
    #  reads the data member bool
    #      QAbstractSocketPrivate::prePauseExceptionSocketNotifierState
    return self.uglySide.call(
        'ritual_get_22QAbstractSocketPrivate36prePauseExceptionSocketNotifi'
        'erState',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @emittedReadyRead.SET
  def _setEmittedReadyRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractSocketPrivate::emittedReadyRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emittedReadyRead', value, bool)
    #  writes the data member bool QAbstractSocketPrivate::emittedReadyRead
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate16emittedReadyRead', value,
    )

  @emittedBytesWritten.SET
  def _setEmittedBytesWritten(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSocketPrivate::emittedBytesWritten'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emittedBytesWritten', value, bool)
    #  writes the data member bool
    #      QAbstractSocketPrivate::emittedBytesWritten
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate19emittedBytesWritten', value,
    )

  @abortCalled.SET
  def _setAbortCalled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractSocketPrivate::abortCalled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('abortCalled', value, bool)
    #  writes the data member bool QAbstractSocketPrivate::abortCalled
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate11abortCalled', value,
    )

  @pendingClose.SET
  def _setPendingClose(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractSocketPrivate::pendingClose'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pendingClose', value, bool)
    #  writes the data member bool QAbstractSocketPrivate::pendingClose
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate12pendingClose', value,
    )

  @pauseMode.SET
  def _setPauseMode(self, value: QAbstractSocket.PauseModes) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::PauseModes
    QAbstractSocketPrivate::pauseMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.PauseModes):
      raise TypeException('pauseMode', value, QAbstractSocket.PauseModes)
    #  writes the data member QAbstractSocket::PauseModes
    #      QAbstractSocketPrivate::pauseMode
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate9pauseMode', value.value,
    )

  @hostName.SET
  def _setHostName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractSocketPrivate::hostName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('hostName', value, str)
    #  writes the data member QString QAbstractSocketPrivate::hostName
    self.uglySide.call('ritual_set_22QAbstractSocketPrivate8hostName', value)

  @port.SET
  def _setPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QAbstractSocketPrivate::port'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('port', value, int)
    #  writes the data member quint16 QAbstractSocketPrivate::port
    self.uglySide.call('ritual_set_22QAbstractSocketPrivate4port', value)

  @host.SET
  def _setHost(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress QAbstractSocketPrivate::host'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('host', value, QHostAddress)
    #  writes the data member QHostAddress QAbstractSocketPrivate::host
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate4host', self._valueOf(value),
    )

  @addresses.SET
  def _setAddresses(self, value: QList[QHostAddress]) -> None:
    """
    Writes Qt's data member 'QList<QHostAddress>
    QAbstractSocketPrivate::addresses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHostAddress
    if isinstance(value, (list, tuple)):
      value = QList[QHostAddress](value)
    if not isinstance(value, QList[QHostAddress]):
      raise TypeException('addresses', value, QList[QHostAddress])
    #  writes the data member QList<QHostAddress>
    #      QAbstractSocketPrivate::addresses
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate9addresses',
        self._valueOf(value),
    )

  @localPort.SET
  def _setLocalPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QAbstractSocketPrivate::localPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('localPort', value, int)
    #  writes the data member quint16 QAbstractSocketPrivate::localPort
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate9localPort', value,
    )

  @peerPort.SET
  def _setPeerPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QAbstractSocketPrivate::peerPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('peerPort', value, int)
    #  writes the data member quint16 QAbstractSocketPrivate::peerPort
    self.uglySide.call('ritual_set_22QAbstractSocketPrivate8peerPort', value)

  @localAddress.SET
  def _setLocalAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QAbstractSocketPrivate::localAddress'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('localAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QAbstractSocketPrivate::localAddress
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate12localAddress',
        self._valueOf(value),
    )

  @peerAddress.SET
  def _setPeerAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QAbstractSocketPrivate::peerAddress'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('peerAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QAbstractSocketPrivate::peerAddress
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate11peerAddress',
        self._valueOf(value),
    )

  @peerName.SET
  def _setPeerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractSocketPrivate::peerName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('peerName', value, str)
    #  writes the data member QString QAbstractSocketPrivate::peerName
    self.uglySide.call('ritual_set_22QAbstractSocketPrivate8peerName', value)

  @socketEngine.SET
  def _setSocketEngine(self, value: QAbstractSocketEngine) -> None:
    """
    Writes Qt's data member 'QAbstractSocketEngine *
    QAbstractSocketPrivate::socketEngine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstractSocketEngine
    if not isinstance(value, (QAbstractSocketEngine, NoneType)):
      raise TypeException(
          'socketEngine', value, QAbstractSocketEngine, NoneType)
    #  writes the data member QAbstractSocketEngine *
    #      QAbstractSocketPrivate::socketEngine
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate12socketEngine',
        self._addressOf(value),
    )

  @cachedSocketDescriptor.SET
  def _setCachedSocketDescriptor(self, value: int) -> None:
    """
    Writes Qt's data member 'qintptr
    QAbstractSocketPrivate::cachedSocketDescriptor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cachedSocketDescriptor', value, int)
    #  writes the data member qintptr
    #      QAbstractSocketPrivate::cachedSocketDescriptor
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate22cachedSocketDescriptor', value,
    )

  @proxy.SET
  def _setProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy QAbstractSocketPrivate::proxy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy QAbstractSocketPrivate::proxy
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate5proxy', self._valueOf(value),
    )

  @proxyInUse.SET
  def _setProxyInUse(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QAbstractSocketPrivate::proxyInUse'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxyInUse', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QAbstractSocketPrivate::proxyInUse
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate10proxyInUse',
        self._valueOf(value),
    )

  @protocolTag.SET
  def _setProtocolTag(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractSocketPrivate::protocolTag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('protocolTag', value, str)
    #  writes the data member QString QAbstractSocketPrivate::protocolTag
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate11protocolTag', value,
    )

  @readBufferMaxSize.SET
  def _setReadBufferMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QAbstractSocketPrivate::readBufferMaxSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferMaxSize', value, int)
    #  writes the data member qint64
    #      QAbstractSocketPrivate::readBufferMaxSize
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate17readBufferMaxSize', value,
    )

  @isBuffered.SET
  def _setIsBuffered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractSocketPrivate::isBuffered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isBuffered', value, bool)
    #  writes the data member bool QAbstractSocketPrivate::isBuffered
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate10isBuffered', value,
    )

  @hasPendingData.SET
  def _setHasPendingData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractSocketPrivate::hasPendingData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasPendingData', value, bool)
    #  writes the data member bool QAbstractSocketPrivate::hasPendingData
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate14hasPendingData', value,
    )

  @hasPendingDatagram.SET
  def _setHasPendingDatagram(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSocketPrivate::hasPendingDatagram'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasPendingDatagram', value, bool)
    #  writes the data member bool QAbstractSocketPrivate::hasPendingDatagram
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate18hasPendingDatagram', value,
    )

  @bytesWrittenEmissionCount.SET
  def _setBytesWrittenEmissionCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QAbstractSocketPrivate::bytesWrittenEmissionCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesWrittenEmissionCount', value, int)
    #  writes the data member quint32
    #      QAbstractSocketPrivate::bytesWrittenEmissionCount
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate25bytesWrittenEmissionCount',
        value,
    )

  @connectTimer.SET
  def _setConnectTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer * QAbstractSocketPrivate::connectTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('connectTimer', value, QTimer, NoneType)
    #  writes the data member QTimer * QAbstractSocketPrivate::connectTimer
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate12connectTimer',
        self._addressOf(value),
    )

  @hostLookupId.SET
  def _setHostLookupId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractSocketPrivate::hostLookupId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hostLookupId', value, int)
    #  writes the data member int QAbstractSocketPrivate::hostLookupId
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate12hostLookupId', value,
    )

  @socketType.SET
  def _setSocketType(self, value: QAbstractSocket.SocketType) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketType
    QAbstractSocketPrivate::socketType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketType):
      raise TypeException('socketType', value, QAbstractSocket.SocketType)
    #  writes the data member QAbstractSocket::SocketType
    #      QAbstractSocketPrivate::socketType
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate10socketType', value.value,
    )

  @state.SET
  def _setState(self, value: QAbstractSocket.SocketState) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketState
    QAbstractSocketPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketState):
      raise TypeException('state', value, QAbstractSocket.SocketState)
    #  writes the data member QAbstractSocket::SocketState
    #      QAbstractSocketPrivate::state
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate5state', value.value,
    )

  @socketError.SET
  def _setSocketError(self, value: QAbstractSocket.SocketError) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketError
    QAbstractSocketPrivate::socketError'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketError):
      raise TypeException('socketError', value, QAbstractSocket.SocketError)
    #  writes the data member QAbstractSocket::SocketError
    #      QAbstractSocketPrivate::socketError
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate11socketError', value.value,
    )

  @preferredNetworkLayerProtocol.SET
  def _setPreferredNetworkLayerProtocol(
      self,
      value: QAbstractSocket.NetworkLayerProtocol,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::NetworkLayerProtocol
    QAbstractSocketPrivate::preferredNetworkLayerProtocol'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.NetworkLayerProtocol):
      raise TypeException(
          'preferredNetworkLayerProtocol', value, QAbstractSocket.NetworkLayerProtocol)
    #  writes the data member QAbstractSocket::NetworkLayerProtocol
    #      QAbstractSocketPrivate::preferredNetworkLayerProtocol
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate29preferredNetworkLayerProtocol',
        value.value,
    )

  @prePauseReadSocketNotifierState.SET
  def _setPrePauseReadSocketNotifierState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSocketPrivate::prePauseReadSocketNotifierState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('prePauseReadSocketNotifierState', value, bool)
    #  writes the data member bool
    #      QAbstractSocketPrivate::prePauseReadSocketNotifierState
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate31prePauseReadSocketNotifierSta'
        'te',
        value,
    )

  @prePauseWriteSocketNotifierState.SET
  def _setPrePauseWriteSocketNotifierState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSocketPrivate::prePauseWriteSocketNotifierState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('prePauseWriteSocketNotifierState', value, bool)
    #  writes the data member bool
    #      QAbstractSocketPrivate::prePauseWriteSocketNotifierState
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate32prePauseWriteSocketNotifierSt'
        'ate',
        value,
    )

  @prePauseExceptionSocketNotifierState.SET
  def _setPrePauseExceptionSocketNotifierState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSocketPrivate::prePauseExceptionSocketNotifierState'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'prePauseExceptionSocketNotifierState', value, bool)
    #  writes the data member bool
    #      QAbstractSocketPrivate::prePauseExceptionSocketNotifierState
    self.uglySide.call(
        'ritual_set_22QAbstractSocketPrivate36prePauseExceptionSocketNotifi'
        'erState',
        value,
    )

  @overload(QAbstractSocket.SocketError, str)
  def setError(
      self,
      errorCode: QAbstractSocket.SocketError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketPrivate::setError(QAbstractSocket::SocketError errorCode,
    const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#setError

    Parameters
    ----------

    errorCode : QAbstractSocket.SocketError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractSocketPrivate::setError(QAbstractSocket::SocketError
    #      errorCode, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate8setErrorEN15QAbstractSocket11Soc'
        'ketErrorERK7QString',
        errorCode.value, errorString,
    )

  @overload(QAbstractSocket.SocketError, str)
  def setErrorAndEmit(
      self,
      errorCode: QAbstractSocket.SocketError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketPrivate::setErrorAndEmit(QAbstractSocket::SocketError
    errorCode, const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#setErrorAndEmit

    Parameters
    ----------

    errorCode : QAbstractSocket.SocketError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractSocketPrivate::setErrorAndEmit(QAbstractSocket::
    #      SocketError errorCode, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate15setErrorAndEmitEN15QAbstractSoc'
        'ket11SocketErrorERK7QString',
        errorCode.value, errorString,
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
  @overload(QtPrivate_6_12_0)
  def __init__(
      self,
      version: QtPrivate_6_12_0 = QtPrivate_6_12_0.QObjectPrivateVersion,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractSocketPrivate::QAbstractSocketPrivate(decltype(
    QObjectPrivateVersion) version)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#QAbstractSocketPrivate

    Parameters
    ----------

    version : QtPrivate_6_12_0
      Passed on as its number. May be left out, as in Qt: it is then
      QtPrivate_6_12_0.QObjectPrivateVersion.
    """
    #  QAbstractSocketPrivate::QAbstractSocketPrivate(decltype(
    #      QObjectPrivateVersion) version)
    self._noteCreation(QAbstractSocketPrivate, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QAbstractSocketPrivateC1E16QtPrivate_6_12_0',
        version.value,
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

  def q_func(self) -> Optional[QAbstractSocket]:
    """
    Calls Qt's 'QAbstractSocket *QAbstractSocketPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketprivate.html#q_func

    Returns
    -------

    Optional[QAbstractSocket]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSocket *QAbstractSocketPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate6q_funcEv',
    )
    return QAbstractSocket._cuteAt(address)

  def readNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::readNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#readNotification
    """
    #  void QAbstractSocketPrivate::readNotification()
    ritual = 'ritual_ZN22QAbstractSocketPrivate16readNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstractSocketPrivate16readNotificationEv'
    self.uglySide.call(ritual)

  def writeNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::writeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#writeNotification
    """
    #  void QAbstractSocketPrivate::writeNotification()
    ritual = 'ritual_ZN22QAbstractSocketPrivate17writeNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstractSocketPrivate17writeNotificationEv'
    self.uglySide.call(ritual)

  def exceptionNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::exceptionNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#exceptionNotification
    """
    #  void QAbstractSocketPrivate::exceptionNotification()
    ritual = 'ritual_ZN22QAbstractSocketPrivate21exceptionNotificationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QAbstractSocketPrivate21exceptionNotificationEv')
    self.uglySide.call(ritual)

  def closeNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::closeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#closeNotification
    """
    #  void QAbstractSocketPrivate::closeNotification()
    ritual = 'ritual_ZN22QAbstractSocketPrivate17closeNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstractSocketPrivate17closeNotificationEv'
    self.uglySide.call(ritual)

  def connectionNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::connectionNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#connectionNotification
    """
    #  void QAbstractSocketPrivate::connectionNotification()
    ritual = 'ritual_ZN22QAbstractSocketPrivate22connectionNotificationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QAbstractSocketPrivate22connectionNotificationEv')
    self.uglySide.call(ritual)

  @overload(QNetworkProxy, QAuthenticator)
  @overload(QNetworkProxy, NoneType)
  def proxyAuthenticationRequired(
      self,
      proxy: QNetworkProxy,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractSocketPrivate::proxyAuthenticationRequired(const QNetworkProxy
    &proxy, QAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html

    Parameters
    ----------

    proxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractSocketPrivate::proxyAuthenticationRequired(const
    #      QNetworkProxy &proxy, QAuthenticator *authenticator)
    ritual = (
        'ritual_ZN22QAbstractSocketPrivate27proxyAuthenticationRequiredERK1'
        '3QNetworkProxyP14QAuthenticator')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QAbstractSocketPrivate27proxyAuthenticationRequir'
          'edERK13QNetworkProxyP14QAuthenticator')
    self.uglySide.call(
        ritual, self._valueOf(proxy), self._addressOf(authenticator),
    )

  @overload(QHostAddress, int, QAbstractSocket.BindMode)
  @overload(QHostAddress, int, QAbstractSocket.BindMode, QNetworkInterface)
  @overload(QHostAddress, int, QAbstractSocket.BindMode, NoneType)
  def bind(
      self,
      address: QHostAddress,
      port: int,
      mode: QAbstractSocket.BindMode,
      iface: Optional[QNetworkInterface] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QAbstractSocketPrivate::bind(const QHostAddress
    &address, quint16 port, QAbstractSocket::BindMode mode, const
    QNetworkInterface *iface)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketprivate.html#bind

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.

    mode : QAbstractSocket.BindMode
      Passed on as its number.

    iface : Optional[QNetworkInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QAbstractSocketPrivate::bind(const QHostAddress &address, quint16
    #      port, QAbstractSocket::BindMode mode, const QNetworkInterface
    #      *iface)
    ritual = (
        'ritual_ZN22QAbstractSocketPrivate4bindERK12QHostAddresst6QFlagsIN1'
        '5QAbstractSocket8BindFlagEEPK17QNetworkInterface')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QAbstractSocketPrivate4bindERK12QHostAddresst6QFl'
          'agsIN15QAbstractSocket8BindFlagEEPK17QNetworkInterface')
    return self.uglySide.call(
        ritual,
        self._valueOf(address), port, mode.value, self._addressOf(iface),
    )

  def canReadNotification(self) -> bool:
    """
    Calls Qt's 'bool QAbstractSocketPrivate::canReadNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#canReadNotification
    """
    #  bool QAbstractSocketPrivate::canReadNotification()
    ritual = 'ritual_ZN22QAbstractSocketPrivate19canReadNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstractSocketPrivate19canReadNotificationEv'
    return self.uglySide.call(ritual)

  def canWriteNotification(self) -> bool:
    """
    Calls Qt's 'bool QAbstractSocketPrivate::canWriteNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#canWriteNotification
    """
    #  bool QAbstractSocketPrivate::canWriteNotification()
    return self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate20canWriteNotificationEv',
    )

  def canCloseNotification(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::canCloseNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#canCloseNotification
    """
    #  void QAbstractSocketPrivate::canCloseNotification()
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate20canCloseNotificationEv',
    )

  def _q_connectToNextAddress(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::_q_connectToNextAddress()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html
    """
    #  void QAbstractSocketPrivate::_q_connectToNextAddress()
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate23_q_connectToNextAddressEv',
    )

  @overload(QHostInfo)
  def _q_startConnecting(self, hostInfo: QHostInfo) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::_q_startConnecting(const
    QHostInfo &hostInfo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#_q_startConnecting

    Parameters
    ----------

    hostInfo : QHostInfo
      Passed on as a value: Qt reads the C++ QHostInfo, which stays Python's
      own.
    """
    #  void QAbstractSocketPrivate::_q_startConnecting(const QHostInfo
    #      &hostInfo)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate18_q_startConnectingERK9QHostInfo',
        self._valueOf(hostInfo),
    )

  def _q_testConnection(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::_q_testConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#_q_testConnection
    """
    #  void QAbstractSocketPrivate::_q_testConnection()
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate17_q_testConnectionEv',
    )

  def _q_abortConnectionAttempt(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::_q_abortConnectionAttempt()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html
    """
    #  void QAbstractSocketPrivate::_q_abortConnectionAttempt()
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate25_q_abortConnectionAttemptEv',
    )

  @overload(str, int)
  def resolveProxy(self, hostName: str, port: int) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::resolveProxy(const QString
    &hostName, quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#resolveProxy

    Parameters
    ----------

    hostName : str
      Passed on as it is: a QString is made of it for the call.

    port : int
      Passed on as it is.
    """
    #  void QAbstractSocketPrivate::resolveProxy(const QString &hostName,
    #      quint16 port)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate12resolveProxyERK7QStringt',
        hostName, port,
    )

  @overload(int)
  def resolveProxy(self, port: int) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::resolveProxy(quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#resolveProxy

    Parameters
    ----------

    port : int
      Passed on as it is.
    """
    #  void QAbstractSocketPrivate::resolveProxy(quint16 port)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate12resolveProxyEt', port,
    )

  def resetSocketLayer(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::resetSocketLayer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#resetSocketLayer
    """
    #  void QAbstractSocketPrivate::resetSocketLayer()
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate16resetSocketLayerEv',
    )

  def flush(self) -> bool:
    """
    Calls Qt's 'bool QAbstractSocketPrivate::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractsocketprivate.html#flush
    """
    #  bool QAbstractSocketPrivate::flush()
    ritual = 'ritual_ZN22QAbstractSocketPrivate5flushEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstractSocketPrivate5flushEv'
    return self.uglySide.call(ritual)

  @overload(QAbstractSocket.NetworkLayerProtocol)
  def initSocketLayer(
      self,
      protocol: QAbstractSocket.NetworkLayerProtocol,
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractSocketPrivate::initSocketLayer(QAbstractSocket::
    NetworkLayerProtocol protocol)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#initSocketLayer

    Parameters
    ----------

    protocol : QAbstractSocket.NetworkLayerProtocol
      Passed on as its number.
    """
    #  bool QAbstractSocketPrivate::initSocketLayer(QAbstractSocket::
    #      NetworkLayerProtocol protocol)
    return self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate15initSocketLayerEN15QAbstractSoc'
        'ket20NetworkLayerProtocolE',
        protocol.value,
    )

  def configureCreatedSocket(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::configureCreatedSocket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#configureCreatedSocket
    """
    #  void QAbstractSocketPrivate::configureCreatedSocket()
    ritual = 'ritual_ZN22QAbstractSocketPrivate22configureCreatedSocketEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QAbstractSocketPrivate22configureCreatedSocketEv')
    self.uglySide.call(ritual)

  @overload(str)
  def startConnectingByName(self, host: str) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::startConnectingByName(const
    QString &host)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#startConnectingByName

    Parameters
    ----------

    host : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractSocketPrivate::startConnectingByName(const QString
    #      &host)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate21startConnectingByNameERK7QStrin'
        'g',
        host,
    )

  def fetchConnectionParameters(self) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::fetchConnectionParameters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html
    """
    #  void QAbstractSocketPrivate::fetchConnectionParameters()
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate25fetchConnectionParametersEv',
    )

  def readFromSocket(self) -> bool:
    """
    Calls Qt's 'bool QAbstractSocketPrivate::readFromSocket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#readFromSocket
    """
    #  bool QAbstractSocketPrivate::readFromSocket()
    return self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate14readFromSocketEv',
    )

  def writeToSocket(self) -> bool:
    """
    Calls Qt's 'bool QAbstractSocketPrivate::writeToSocket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#writeToSocket
    """
    #  bool QAbstractSocketPrivate::writeToSocket()
    ritual = 'ritual_ZN22QAbstractSocketPrivate13writeToSocketEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QAbstractSocketPrivate13writeToSocketEv'
    return self.uglySide.call(ritual)

  @overload()
  @overload(int)
  def emitReadyRead(self, channel: int = 0) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::emitReadyRead(int channel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#emitReadyRead

    Parameters
    ----------

    channel : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QAbstractSocketPrivate::emitReadyRead(int channel)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate13emitReadyReadEi', channel,
    )

  @overload(int)
  @overload(int, int)
  def emitBytesWritten(self, bytes: int, channel: int = 0) -> None:
    """
    Calls Qt's 'void QAbstractSocketPrivate::emitBytesWritten(qint64 bytes,
    int channel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketprivate.html#emitBytesWritten

    Parameters
    ----------

    bytes : int
      Passed on as it is.

    channel : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QAbstractSocketPrivate::emitBytesWritten(qint64 bytes, int
    #      channel)
    self.uglySide.call(
        'ritual_ZN22QAbstractSocketPrivate16emitBytesWrittenExi',
        bytes, channel,
    )
