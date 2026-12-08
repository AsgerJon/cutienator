"""
QWebSocketPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocket_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWebSocketPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate, QStringList
from ..QtNetwork import QAbstractSocket
from . import QWebSocketProtocol

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QObject
  from ..QtNetwork import QNetworkRequest, QSslConfiguration, QSslError
  from ..QtNetwork import QTcpSocket
  from . import QWebSocket, QWebSocketHandshakeOptions
  from . import QWebSocketHandshakeRequest, QWebSocketHandshakeResponse
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QNetworkRequest = WAIT['QNetworkRequest']
  QObject = WAIT['QObject']
  QSslConfiguration = WAIT['QSslConfiguration']
  QSslError = WAIT['QSslError']
  QTcpSocket = WAIT['QTcpSocket']
  QWebSocketHandshakeOptions = WAIT['QWebSocketHandshakeOptions']
  QWebSocketHandshakeRequest = WAIT['QWebSocketHandshakeRequest']
  QWebSocketHandshakeResponse = WAIT['QWebSocketHandshakeResponse']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebSocketPrivate(QObjectPrivate):
  """
  The cute side of Qt's QWebSocketPrivate: a plain Python object standing in
  front of one C++ QWebSocketPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWebSocketPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebSocketPrivate that has a ritual and that Python
  can call so far, 38 names in all: 'q_func', 'abort', 'error',
  'errorString', 'flush', 'version', 'resourceName', 'request', 'origin',
  'handshakeOptions', 'protocol', 'extension', 'closeCode', 'closeReason',
  'ignoreSslErrors', 'continueInterruptedHandshake', 'setSslConfiguration',
  'sslConfiguration', '_q_updateSslConfiguration', 'ping', 'setVersion',
  'setResourceName', 'setRequest', 'setOrigin', 'setProtocol',
  'setExtension', 'enableMasking', 'requestedSubProtocols',
  'processHandshake', 'doWriteFrames', 'releaseConnections',
  'getFrameHeader', 'calculateAcceptKey', 'upgradeFrom',
  'generateMaskingKey', 'generateKey', 'writeFrames', 'writeFrame'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QWebSocketPrivate that Python can
  read are attributes, 27 in all: 'm_pSocket', 'm_errorString', 'm_version',
  'm_resource', 'm_resourceName', 'm_request', 'm_options', 'm_origin',
  'm_protocol', 'm_extension', 'm_socketState', 'm_pauseMode',
  'm_readBufferSize', 'm_authenticator', 'm_bytesToSkipBeforeNewResponse',
  'm_key', 'm_mustMask', 'm_isClosingHandshakeSent',
  'm_isClosingHandshakeReceived', 'm_needsResendWithCredentials',
  'm_needsReconnect', 'm_closeCode', 'm_closeReason', 'm_pingTimer',
  'm_dataProcessor', 'm_pMaskGenerator', 'm_outgoingFrameSize'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWebSocket *QWebSocketPrivate::q_func() const': takes in
    Python what 'QWebSocket *QWebSocketPrivate::q_func()' takes.
  - Qt's 'QWebSocketPrivate::~QWebSocketPrivate()': the destructor: Python
    never removes a C++ QWebSocketPrivate.

  What has no ritual
  ------------------

  48 of the 89 functions Qt declares: 40 cannot be called and cannot be
  called through the meta-object and cannot be copied; 3 leans on
  'QWebSocketPrivate; 2 forbidden; 2 leans on 'vtable for
  QWebSocketDataProcessor', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 1 Qt's library has no
  name for it, and its code in Qt's source does not compile apart from its
  file.

  What to expect
  --------------

  - The C++ QWebSocketPrivate is created at the first use, not by
    'QWebSocketPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebSocketPrivate.
  - Each name of Qt's QWebSocketPrivate that has no cute function yet,
    '__init__', 'close', 'closeGoingAway', 'createHandShakeRequest',
    'doClose', 'emitErrorOccurred', 'init', 'isValid', 'localAddress',
    'localPort', 'makeConnections', 'maskGenerator',
    'maxAllowedIncomingFrameSize', 'maxAllowedIncomingMessageSize',
    'maxIncomingFrameSize', 'maxIncomingMessageSize', 'maxOutgoingFrameSize',
    'open', 'outgoingFrameSize', 'pauseMode', 'peerAddress', 'peerName',
    'peerPort', 'processClose', 'processData', 'processError', 'processPing',
    'processPong', 'processStateChanged', 'proxy', 'readBufferSize',
    'resume', 'sendBinaryMessage', 'sendTextMessage', 'setErrorString',
    'setMaskGenerator', 'setMaxAllowedIncomingFrameSize',
    'setMaxAllowedIncomingMessageSize', 'setOutgoingFrameSize',
    'setPauseMode', 'setProxy', 'setReadBufferSize', 'setSocketState',
    'socketDestroyed', 'state', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QTcpSocket, QWebSocketHandshakeRequest, QWebSocketHandshakeResponse,
  )
  @overload(
      NoneType, QWebSocketHandshakeRequest, QWebSocketHandshakeResponse,
  )
  @overload(
      QTcpSocket, QWebSocketHandshakeRequest, QWebSocketHandshakeResponse,
      QObject,
  )
  @overload(
      QTcpSocket, QWebSocketHandshakeRequest, QWebSocketHandshakeResponse,
      NoneType,
  )
  @overload(
      NoneType, QWebSocketHandshakeRequest, QWebSocketHandshakeResponse,
      QObject,
  )
  @overload(
      NoneType, QWebSocketHandshakeRequest, QWebSocketHandshakeResponse,
      NoneType,
  )
  def upgradeFrom(
      tcpSocket: Optional[QTcpSocket],
      request: QWebSocketHandshakeRequest,
      response: QWebSocketHandshakeResponse,
      parent: Optional[QObject] = None,
  ) -> Optional[QWebSocket]:
    """
    Calls Qt's 'QWebSocket *QWebSocketPrivate::upgradeFrom(QTcpSocket
    *tcpSocket, const QWebSocketHandshakeRequest &request, const
    QWebSocketHandshakeResponse &response, QObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#upgradeFrom

    Parameters
    ----------

    tcpSocket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    request : QWebSocketHandshakeRequest
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    response : QWebSocketHandshakeResponse
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWebSocket]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebSocket *QWebSocketPrivate::upgradeFrom(QTcpSocket *tcpSocket,
    #      const QWebSocketHandshakeRequest &request, const
    #      QWebSocketHandshakeResponse &response, QObject *parent)
    address = Rituals.callFrom(
        'QtWebSockets',
        'ritual_ZN17QWebSocketPrivate11upgradeFromEP10QTcpSocketRK26QWebSoc'
        'ketHandshakeRequestRK27QWebSocketHandshakeResponseP7QObject',
        CuteMixin._addressOf(tcpSocket), CuteMixin._addressOf(request),
        CuteMixin._addressOf(response), CuteMixin._addressOf(parent,
        'QObject'),
    )
    from . import QWebSocket
    return QWebSocket._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketPrivate'

  #  A C++ QWebSocketPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebSocketPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pSocket = Field()
  m_errorString = Field()
  m_version = Field()
  m_resource = Field()
  m_resourceName = Field()
  m_request = Field()
  m_options = Field()
  m_origin = Field()
  m_protocol = Field()
  m_extension = Field()
  m_socketState = Field()
  m_pauseMode = Field()
  m_readBufferSize = Field()
  m_authenticator = Field()
  m_bytesToSkipBeforeNewResponse = Field()
  m_key = Field()
  m_mustMask = Field()
  m_isClosingHandshakeSent = Field()
  m_isClosingHandshakeReceived = Field()
  m_needsResendWithCredentials = Field()
  m_needsReconnect = Field()
  m_closeCode = Field()
  m_closeReason = Field()
  m_pingTimer = Field()
  m_dataProcessor = Field()
  m_pMaskGenerator = Field()
  m_outgoingFrameSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pSocket.GET
  def _getM_pSocket(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket * QWebSocketPrivate::m_pSocket'.
    """
    #  reads the data member QTcpSocket * QWebSocketPrivate::m_pSocket
    address = self.uglySide.call('ritual_get_17QWebSocketPrivate9m_pSocket')
    from ..QtNetwork import QTcpSocket
    return QTcpSocket._cuteAt(address)

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketPrivate::m_errorString'.
    """
    #  reads the data member QString QWebSocketPrivate::m_errorString
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate13m_errorString',
    )

  @m_version.GET
  def _getM_version(self) -> QWebSocketProtocol.Version:
    """
    Reads Qt's data member 'QWebSocketProtocol::Version
    QWebSocketPrivate::m_version'.
    """
    #  reads the data member QWebSocketProtocol::Version
    #      QWebSocketPrivate::m_version
    return QWebSocketProtocol.Version(self.uglySide.call(
        'ritual_get_17QWebSocketPrivate9m_version',
    ))

  @m_resource.GET
  def _getM_resource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QWebSocketPrivate::m_resource' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWebSocketPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QWebSocketPrivate::m_resource
    address = self.uglySide.call(
        'ritual_get_17QWebSocketPrivate10m_resource',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_resourceName.GET
  def _getM_resourceName(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketPrivate::m_resourceName'.
    """
    #  reads the data member QString QWebSocketPrivate::m_resourceName
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate14m_resourceName',
    )

  @m_request.GET
  def _getM_request(self) -> QNetworkRequest:
    """
    Reads Qt's data member 'QNetworkRequest QWebSocketPrivate::m_request' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWebSocketPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QNetworkRequest QWebSocketPrivate::m_request
    address = self.uglySide.call('ritual_get_17QWebSocketPrivate9m_request')
    from ..QtNetwork import QNetworkRequest
    return QNetworkRequest._cuteInside(address, self)

  @m_options.GET
  def _getM_options(self) -> QWebSocketHandshakeOptions:
    """
    Reads Qt's data member 'QWebSocketHandshakeOptions
    QWebSocketPrivate::m_options' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QWebSocketPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QWebSocketHandshakeOptions
    #      QWebSocketPrivate::m_options
    address = self.uglySide.call('ritual_get_17QWebSocketPrivate9m_options')
    from . import QWebSocketHandshakeOptions
    return QWebSocketHandshakeOptions._cuteInside(address, self)

  @m_origin.GET
  def _getM_origin(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketPrivate::m_origin'.
    """
    #  reads the data member QString QWebSocketPrivate::m_origin
    return self.uglySide.call('ritual_get_17QWebSocketPrivate8m_origin')

  @m_protocol.GET
  def _getM_protocol(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketPrivate::m_protocol'.
    """
    #  reads the data member QString QWebSocketPrivate::m_protocol
    return self.uglySide.call('ritual_get_17QWebSocketPrivate10m_protocol')

  @m_extension.GET
  def _getM_extension(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketPrivate::m_extension'.
    """
    #  reads the data member QString QWebSocketPrivate::m_extension
    return self.uglySide.call('ritual_get_17QWebSocketPrivate11m_extension')

  @m_socketState.GET
  def _getM_socketState(self) -> QAbstractSocket.SocketState:
    """
    Reads Qt's data member 'QAbstractSocket::SocketState
    QWebSocketPrivate::m_socketState'.
    """
    #  reads the data member QAbstractSocket::SocketState
    #      QWebSocketPrivate::m_socketState
    return QAbstractSocket.SocketState(self.uglySide.call(
        'ritual_get_17QWebSocketPrivate13m_socketState',
    ))

  @m_pauseMode.GET
  def _getM_pauseMode(self) -> QAbstractSocket.PauseModes:
    """
    Reads Qt's data member 'QAbstractSocket::PauseModes
    QWebSocketPrivate::m_pauseMode'.
    """
    #  reads the data member QAbstractSocket::PauseModes
    #      QWebSocketPrivate::m_pauseMode
    return QAbstractSocket.PauseModes(self.uglySide.call(
        'ritual_get_17QWebSocketPrivate11m_pauseMode',
    ))

  @m_readBufferSize.GET
  def _getM_readBufferSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QWebSocketPrivate::m_readBufferSize'.
    """
    #  reads the data member qint64 QWebSocketPrivate::m_readBufferSize
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate16m_readBufferSize',
    )

  @m_authenticator.GET
  def _getM_authenticator(self) -> QAuthenticator:
    """
    Reads Qt's data member 'QAuthenticator
    QWebSocketPrivate::m_authenticator' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QWebSocketPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAuthenticator
    #      QWebSocketPrivate::m_authenticator
    address = self.uglySide.call(
        'ritual_get_17QWebSocketPrivate15m_authenticator',
    )
    from ..QtNetwork import QAuthenticator
    return QAuthenticator._cuteInside(address, self)

  @m_bytesToSkipBeforeNewResponse.GET
  def _getM_bytesToSkipBeforeNewResponse(self) -> int:
    """
    Reads Qt's data member 'qint64
    QWebSocketPrivate::m_bytesToSkipBeforeNewResponse'.
    """
    #  reads the data member qint64
    #      QWebSocketPrivate::m_bytesToSkipBeforeNewResponse
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate30m_bytesToSkipBeforeNewResponse',
    )

  @m_key.GET
  def _getM_key(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QWebSocketPrivate::m_key' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWebSocketPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QWebSocketPrivate::m_key
    address = self.uglySide.call('ritual_get_17QWebSocketPrivate5m_key')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_mustMask.GET
  def _getM_mustMask(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketPrivate::m_mustMask'.
    """
    #  reads the data member bool QWebSocketPrivate::m_mustMask
    return self.uglySide.call('ritual_get_17QWebSocketPrivate10m_mustMask')

  @m_isClosingHandshakeSent.GET
  def _getM_isClosingHandshakeSent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebSocketPrivate::m_isClosingHandshakeSent'.
    """
    #  reads the data member bool QWebSocketPrivate::m_isClosingHandshakeSent
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate24m_isClosingHandshakeSent',
    )

  @m_isClosingHandshakeReceived.GET
  def _getM_isClosingHandshakeReceived(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebSocketPrivate::m_isClosingHandshakeReceived'.
    """
    #  reads the data member bool
    #      QWebSocketPrivate::m_isClosingHandshakeReceived
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate28m_isClosingHandshakeReceived',
    )

  @m_needsResendWithCredentials.GET
  def _getM_needsResendWithCredentials(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebSocketPrivate::m_needsResendWithCredentials'.
    """
    #  reads the data member bool
    #      QWebSocketPrivate::m_needsResendWithCredentials
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate28m_needsResendWithCredentials',
    )

  @m_needsReconnect.GET
  def _getM_needsReconnect(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketPrivate::m_needsReconnect'.
    """
    #  reads the data member bool QWebSocketPrivate::m_needsReconnect
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate16m_needsReconnect',
    )

  @m_closeCode.GET
  def _getM_closeCode(self) -> QWebSocketProtocol.CloseCode:
    """
    Reads Qt's data member 'QWebSocketProtocol::CloseCode
    QWebSocketPrivate::m_closeCode'.
    """
    #  reads the data member QWebSocketProtocol::CloseCode
    #      QWebSocketPrivate::m_closeCode
    return QWebSocketProtocol.CloseCode(self.uglySide.call(
        'ritual_get_17QWebSocketPrivate11m_closeCode',
    ))

  @m_closeReason.GET
  def _getM_closeReason(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketPrivate::m_closeReason'.
    """
    #  reads the data member QString QWebSocketPrivate::m_closeReason
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate13m_closeReason',
    )

  @m_pingTimer.GET
  def _getM_pingTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QWebSocketPrivate::m_pingTimer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWebSocketPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QWebSocketPrivate::m_pingTimer
    address = self.uglySide.call(
        'ritual_get_17QWebSocketPrivate11m_pingTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_dataProcessor.GET
  def _getM_dataProcessor(self) -> Optional[QWebSocketDataProcessor]:
    """
    Reads Qt's data member 'QWebSocketDataProcessor *
    QWebSocketPrivate::m_dataProcessor'.
    """
    #  reads the data member QWebSocketDataProcessor *
    #      QWebSocketPrivate::m_dataProcessor
    address = self.uglySide.call(
        'ritual_get_17QWebSocketPrivate15m_dataProcessor',
    )
    from . import QWebSocketDataProcessor
    return QWebSocketDataProcessor._cuteAt(address)

  @m_pMaskGenerator.GET
  def _getM_pMaskGenerator(self) -> Optional[QMaskGenerator]:
    """
    Reads Qt's data member 'QMaskGenerator *
    QWebSocketPrivate::m_pMaskGenerator'.
    """
    #  reads the data member QMaskGenerator *
    #      QWebSocketPrivate::m_pMaskGenerator
    address = self.uglySide.call(
        'ritual_get_17QWebSocketPrivate16m_pMaskGenerator',
    )
    from . import QMaskGenerator
    return QMaskGenerator._cuteAt(address)

  @m_outgoingFrameSize.GET
  def _getM_outgoingFrameSize(self) -> int:
    """
    Reads Qt's data member 'quint64 QWebSocketPrivate::m_outgoingFrameSize'.
    """
    #  reads the data member quint64 QWebSocketPrivate::m_outgoingFrameSize
    return self.uglySide.call(
        'ritual_get_17QWebSocketPrivate19m_outgoingFrameSize',
    )

  def error(self) -> QAbstractSocket.SocketError:
    """
    Calls Qt's 'QAbstractSocket::SocketError QWebSocketPrivate::error()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#error

    Returns
    -------

    QAbstractSocket.SocketError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractSocket.SocketError(number)' gives.
    """
    #  QAbstractSocket::SocketError QWebSocketPrivate::error() const
    return QAbstractSocket.SocketError(self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::errorString() const
    return self.uglySide.call('ritual_ZNK17QWebSocketPrivate11errorStringEv')

  def version(self) -> QWebSocketProtocol.Version:
    """
    Calls Qt's 'QWebSocketProtocol::Version QWebSocketPrivate::version()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#version

    Returns
    -------

    QWebSocketProtocol.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QWebSocketProtocol.Version(number)' gives.
    """
    #  QWebSocketProtocol::Version QWebSocketPrivate::version() const
    return QWebSocketProtocol.Version(self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate7versionEv',
    ))

  def resourceName(self) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::resourceName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#resourceName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::resourceName() const
    return self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate12resourceNameEv',
    )

  def request(self) -> QNetworkRequest:
    """
    Calls Qt's 'QNetworkRequest QWebSocketPrivate::request() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#request

    Returns
    -------

    QNetworkRequest
      A new cute QNetworkRequest around the copy Qt gave back. Python owns
      it.
    """
    #  QNetworkRequest QWebSocketPrivate::request() const
    address = self.uglySide.call('ritual_ZNK17QWebSocketPrivate7requestEv')
    from ..QtNetwork import QNetworkRequest
    return QNetworkRequest._cuteOwning(address)

  def origin(self) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::origin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#origin

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::origin() const
    return self.uglySide.call('ritual_ZNK17QWebSocketPrivate6originEv')

  def handshakeOptions(self) -> QWebSocketHandshakeOptions:
    """
    Calls Qt's 'QWebSocketHandshakeOptions
    QWebSocketPrivate::handshakeOptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#handshakeOptions

    Returns
    -------

    QWebSocketHandshakeOptions
      A new cute QWebSocketHandshakeOptions around the copy Qt gave back.
      Python owns it.
    """
    #  QWebSocketHandshakeOptions QWebSocketPrivate::handshakeOptions() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate16handshakeOptionsEv',
    )
    from . import QWebSocketHandshakeOptions
    return QWebSocketHandshakeOptions._cuteOwning(address)

  def protocol(self) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::protocol() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#protocol

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::protocol() const
    return self.uglySide.call('ritual_ZNK17QWebSocketPrivate8protocolEv')

  def extension(self) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::extension() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#extension

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::extension() const
    return self.uglySide.call('ritual_ZNK17QWebSocketPrivate9extensionEv')

  def closeCode(self) -> QWebSocketProtocol.CloseCode:
    """
    Calls Qt's 'QWebSocketProtocol::CloseCode QWebSocketPrivate::closeCode()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#closeCode

    Returns
    -------

    QWebSocketProtocol.CloseCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QWebSocketProtocol.CloseCode(number)' gives.
    """
    #  QWebSocketProtocol::CloseCode QWebSocketPrivate::closeCode() const
    return QWebSocketProtocol.CloseCode(self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate9closeCodeEv',
    ))

  def closeReason(self) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::closeReason() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#closeReason

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::closeReason() const
    return self.uglySide.call('ritual_ZNK17QWebSocketPrivate11closeReasonEv')

  def sslConfiguration(self) -> QSslConfiguration:
    """
    Calls Qt's 'QSslConfiguration QWebSocketPrivate::sslConfiguration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#sslConfiguration

    Returns
    -------

    QSslConfiguration
      A new cute QSslConfiguration around the copy Qt gave back. Python owns
      it.
    """
    #  QSslConfiguration QWebSocketPrivate::sslConfiguration() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate16sslConfigurationEv',
    )
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteOwning(address)

  def requestedSubProtocols(self) -> QStringList:
    """
    Calls Qt's 'QStringList QWebSocketPrivate::requestedSubProtocols()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#requestedSubProtocols

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QWebSocketPrivate::requestedSubProtocols() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate21requestedSubProtocolsEv',
    )
    return QStringList._cuteOwning(address)

  @overload(QByteArray)
  def calculateAcceptKey(self, key: QByteArray) -> str:
    """
    Calls Qt's 'QString QWebSocketPrivate::calculateAcceptKey(const
    QByteArray &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#calculateAcceptKey

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketPrivate::calculateAcceptKey(const QByteArray &key)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate18calculateAcceptKeyERK10QByteArray',
        self._valueOf(key),
    )

  def generateMaskingKey(self) -> int:
    """
    Calls Qt's 'quint32 QWebSocketPrivate::generateMaskingKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#generateMaskingKey
    """
    #  quint32 QWebSocketPrivate::generateMaskingKey() const
    return self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate18generateMaskingKeyEv',
    )

  def generateKey(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QWebSocketPrivate::generateKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#generateKey

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWebSocketPrivate::generateKey() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebSocketPrivate11generateKeyEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pSocket.SET
  def _setM_pSocket(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket * QWebSocketPrivate::m_pSocket'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('m_pSocket', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket * QWebSocketPrivate::m_pSocket
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate9m_pSocket', self._addressOf(value),
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketPrivate::m_errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QWebSocketPrivate::m_errorString
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate13m_errorString', value,
    )

  @m_version.SET
  def _setM_version(self, value: QWebSocketProtocol.Version) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::Version
    QWebSocketPrivate::m_version'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.Version):
      raise TypeException('m_version', value, QWebSocketProtocol.Version)
    #  writes the data member QWebSocketProtocol::Version
    #      QWebSocketPrivate::m_version
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate9m_version', value.value,
    )

  @m_resource.SET
  def _setM_resource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QWebSocketPrivate::m_resource'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_resource', value, QUrl)
    #  writes the data member QUrl QWebSocketPrivate::m_resource
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate10m_resource', self._valueOf(value),
    )

  @m_resourceName.SET
  def _setM_resourceName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketPrivate::m_resourceName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_resourceName', value, str)
    #  writes the data member QString QWebSocketPrivate::m_resourceName
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate14m_resourceName', value,
    )

  @m_request.SET
  def _setM_request(self, value: QNetworkRequest) -> None:
    """
    Writes Qt's data member 'QNetworkRequest QWebSocketPrivate::m_request'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QNetworkRequest
    if not isinstance(value, QNetworkRequest):
      raise TypeException('m_request', value, QNetworkRequest)
    #  writes the data member QNetworkRequest QWebSocketPrivate::m_request
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate9m_request', self._valueOf(value),
    )

  @m_options.SET
  def _setM_options(self, value: QWebSocketHandshakeOptions) -> None:
    """
    Writes Qt's data member 'QWebSocketHandshakeOptions
    QWebSocketPrivate::m_options'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWebSocketHandshakeOptions
    if not isinstance(value, QWebSocketHandshakeOptions):
      raise TypeException('m_options', value, QWebSocketHandshakeOptions)
    #  writes the data member QWebSocketHandshakeOptions
    #      QWebSocketPrivate::m_options
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate9m_options', self._valueOf(value),
    )

  @m_origin.SET
  def _setM_origin(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketPrivate::m_origin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_origin', value, str)
    #  writes the data member QString QWebSocketPrivate::m_origin
    self.uglySide.call('ritual_set_17QWebSocketPrivate8m_origin', value)

  @m_protocol.SET
  def _setM_protocol(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketPrivate::m_protocol'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_protocol', value, str)
    #  writes the data member QString QWebSocketPrivate::m_protocol
    self.uglySide.call('ritual_set_17QWebSocketPrivate10m_protocol', value)

  @m_extension.SET
  def _setM_extension(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketPrivate::m_extension'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_extension', value, str)
    #  writes the data member QString QWebSocketPrivate::m_extension
    self.uglySide.call('ritual_set_17QWebSocketPrivate11m_extension', value)

  @m_socketState.SET
  def _setM_socketState(self, value: QAbstractSocket.SocketState) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketState
    QWebSocketPrivate::m_socketState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketState):
      raise TypeException(
          'm_socketState', value, QAbstractSocket.SocketState)
    #  writes the data member QAbstractSocket::SocketState
    #      QWebSocketPrivate::m_socketState
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate13m_socketState', value.value,
    )

  @m_pauseMode.SET
  def _setM_pauseMode(self, value: QAbstractSocket.PauseModes) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::PauseModes
    QWebSocketPrivate::m_pauseMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.PauseModes):
      raise TypeException('m_pauseMode', value, QAbstractSocket.PauseModes)
    #  writes the data member QAbstractSocket::PauseModes
    #      QWebSocketPrivate::m_pauseMode
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate11m_pauseMode', value.value,
    )

  @m_readBufferSize.SET
  def _setM_readBufferSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QWebSocketPrivate::m_readBufferSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_readBufferSize', value, int)
    #  writes the data member qint64 QWebSocketPrivate::m_readBufferSize
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate16m_readBufferSize', value,
    )

  @m_authenticator.SET
  def _setM_authenticator(self, value: QAuthenticator) -> None:
    """
    Writes Qt's data member 'QAuthenticator
    QWebSocketPrivate::m_authenticator'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QAuthenticator
    if not isinstance(value, QAuthenticator):
      raise TypeException('m_authenticator', value, QAuthenticator)
    #  writes the data member QAuthenticator
    #      QWebSocketPrivate::m_authenticator
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate15m_authenticator',
        self._valueOf(value),
    )

  @m_bytesToSkipBeforeNewResponse.SET
  def _setM_bytesToSkipBeforeNewResponse(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QWebSocketPrivate::m_bytesToSkipBeforeNewResponse'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bytesToSkipBeforeNewResponse', value, int)
    #  writes the data member qint64
    #      QWebSocketPrivate::m_bytesToSkipBeforeNewResponse
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate30m_bytesToSkipBeforeNewResponse',
        value,
    )

  @m_key.SET
  def _setM_key(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QWebSocketPrivate::m_key'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_key', value, QByteArray)
    #  writes the data member QByteArray QWebSocketPrivate::m_key
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate5m_key', self._valueOf(value),
    )

  @m_mustMask.SET
  def _setM_mustMask(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketPrivate::m_mustMask'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mustMask', value, bool)
    #  writes the data member bool QWebSocketPrivate::m_mustMask
    self.uglySide.call('ritual_set_17QWebSocketPrivate10m_mustMask', value)

  @m_isClosingHandshakeSent.SET
  def _setM_isClosingHandshakeSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebSocketPrivate::m_isClosingHandshakeSent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isClosingHandshakeSent', value, bool)
    #  writes the data member bool
    #      QWebSocketPrivate::m_isClosingHandshakeSent
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate24m_isClosingHandshakeSent', value,
    )

  @m_isClosingHandshakeReceived.SET
  def _setM_isClosingHandshakeReceived(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebSocketPrivate::m_isClosingHandshakeReceived'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isClosingHandshakeReceived', value, bool)
    #  writes the data member bool
    #      QWebSocketPrivate::m_isClosingHandshakeReceived
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate28m_isClosingHandshakeReceived',
        value,
    )

  @m_needsResendWithCredentials.SET
  def _setM_needsResendWithCredentials(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebSocketPrivate::m_needsResendWithCredentials'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsResendWithCredentials', value, bool)
    #  writes the data member bool
    #      QWebSocketPrivate::m_needsResendWithCredentials
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate28m_needsResendWithCredentials',
        value,
    )

  @m_needsReconnect.SET
  def _setM_needsReconnect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketPrivate::m_needsReconnect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsReconnect', value, bool)
    #  writes the data member bool QWebSocketPrivate::m_needsReconnect
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate16m_needsReconnect', value,
    )

  @m_closeCode.SET
  def _setM_closeCode(self, value: QWebSocketProtocol.CloseCode) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::CloseCode
    QWebSocketPrivate::m_closeCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.CloseCode):
      raise TypeException('m_closeCode', value, QWebSocketProtocol.CloseCode)
    #  writes the data member QWebSocketProtocol::CloseCode
    #      QWebSocketPrivate::m_closeCode
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate11m_closeCode', value.value,
    )

  @m_closeReason.SET
  def _setM_closeReason(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketPrivate::m_closeReason'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_closeReason', value, str)
    #  writes the data member QString QWebSocketPrivate::m_closeReason
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate13m_closeReason', value,
    )

  @m_pingTimer.SET
  def _setM_pingTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QWebSocketPrivate::m_pingTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_pingTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QWebSocketPrivate::m_pingTimer
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate11m_pingTimer', self._valueOf(value),
    )

  @m_dataProcessor.SET
  def _setM_dataProcessor(self, value: QWebSocketDataProcessor) -> None:
    """
    Writes Qt's data member 'QWebSocketDataProcessor *
    QWebSocketPrivate::m_dataProcessor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWebSocketDataProcessor
    if not isinstance(value, (QWebSocketDataProcessor, NoneType)):
      raise TypeException(
          'm_dataProcessor', value, QWebSocketDataProcessor, NoneType)
    #  writes the data member QWebSocketDataProcessor *
    #      QWebSocketPrivate::m_dataProcessor
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate15m_dataProcessor',
        self._addressOf(value),
    )

  @m_pMaskGenerator.SET
  def _setM_pMaskGenerator(self, value: QMaskGenerator) -> None:
    """
    Writes Qt's data member 'QMaskGenerator *
    QWebSocketPrivate::m_pMaskGenerator'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QMaskGenerator
    if not isinstance(value, (QMaskGenerator, NoneType)):
      raise TypeException(
          'm_pMaskGenerator', value, QMaskGenerator, NoneType)
    #  writes the data member QMaskGenerator *
    #      QWebSocketPrivate::m_pMaskGenerator
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate16m_pMaskGenerator',
        self._addressOf(value),
    )

  @m_outgoingFrameSize.SET
  def _setM_outgoingFrameSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QWebSocketPrivate::m_outgoingFrameSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_outgoingFrameSize', value, int)
    #  writes the data member quint64 QWebSocketPrivate::m_outgoingFrameSize
    self.uglySide.call(
        'ritual_set_17QWebSocketPrivate19m_outgoingFrameSize', value,
    )

  @overload(QSslConfiguration)
  def setSslConfiguration(self, sslConfiguration: QSslConfiguration) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::setSslConfiguration(const
    QSslConfiguration &sslConfiguration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#setSslConfiguration

    Parameters
    ----------

    sslConfiguration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  void QWebSocketPrivate::setSslConfiguration(const QSslConfiguration
    #      &sslConfiguration)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate19setSslConfigurationERK17QSslConfigur'
        'ation',
        self._valueOf(sslConfiguration),
    )

  @overload(QWebSocketProtocol.Version)
  def setVersion(self, version: QWebSocketProtocol.Version) -> None:
    """
    Calls Qt's 'void
    QWebSocketPrivate::setVersion(QWebSocketProtocol::Version version)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#setVersion

    Parameters
    ----------

    version : QWebSocketProtocol.Version
      Passed on as its number.
    """
    #  void QWebSocketPrivate::setVersion(QWebSocketProtocol::Version
    #      version)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate10setVersionEN18QWebSocketProtocol7Ver'
        'sionE',
        version.value,
    )

  @overload(str)
  def setResourceName(self, resourceName: str) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::setResourceName(const QString
    &resourceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#setResourceName

    Parameters
    ----------

    resourceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketPrivate::setResourceName(const QString &resourceName)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate15setResourceNameERK7QString',
        resourceName,
    )

  @overload(QNetworkRequest)
  @overload(QNetworkRequest, QWebSocketHandshakeOptions)
  def setRequest(
      self,
      request: QNetworkRequest,
      options: Optional[QWebSocketHandshakeOptions] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::setRequest(const QNetworkRequest
    &request, const QWebSocketHandshakeOptions &options)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#setRequest

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    options : Optional[QWebSocketHandshakeOptions]
      Passed on as a value: Qt reads the C++ QWebSocketHandshakeOptions,
      which stays Python's own. May be left out, as in Qt: a new
      'QWebSocketHandshakeOptions()' is then passed on.
    """
    #  void QWebSocketPrivate::setRequest(const QNetworkRequest &request,
    #      const QWebSocketHandshakeOptions &options)
    if options is None:
      from . import QWebSocketHandshakeOptions
      options = QWebSocketHandshakeOptions()
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate10setRequestERK15QNetworkRequestRK26QW'
        'ebSocketHandshakeOptions',
        self._valueOf(request), self._valueOf(options),
    )

  @overload(str)
  def setOrigin(self, origin: str) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::setOrigin(const QString &origin)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#setOrigin

    Parameters
    ----------

    origin : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketPrivate::setOrigin(const QString &origin)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate9setOriginERK7QString', origin,
    )

  @overload(str)
  def setProtocol(self, protocol: str) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::setProtocol(const QString
    &protocol)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#setProtocol

    Parameters
    ----------

    protocol : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketPrivate::setProtocol(const QString &protocol)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate11setProtocolERK7QString', protocol,
    )

  @overload(str)
  def setExtension(self, extension: str) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::setExtension(const QString
    &extension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#setExtension

    Parameters
    ----------

    extension : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebSocketPrivate::setExtension(const QString &extension)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate12setExtensionERK7QString', extension,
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
    - Qt's 'QWebSocketPrivate::QWebSocketPrivate(const QString &origin,
      QWebSocketProtocol::Version version)': leans on 'vtable for
      QWebSocketDataProcessor', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's 'QWebSocketPrivate::QWebSocketPrivate(QTcpSocket *pTcpSocket,
      QWebSocketProtocol::Version version)': leans on 'vtable for
      QWebSocketDataProcessor', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.__init__' has no cute function yet. Qt's "
        "'QWebSocketPrivate::QWebSocketPrivate(const QString &origin, "
        "QWebSocketProtocol::Version version)': leans on 'vtable for "
        "QWebSocketDataProcessor', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken. Qt's "
        "'QWebSocketPrivate::QWebSocketPrivate(QTcpSocket *pTcpSocket, "
        "QWebSocketProtocol::Version version)': leans on 'vtable for "
        "QWebSocketDataProcessor', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QWebSocket]:
    """
    Calls Qt's 'QWebSocket *QWebSocketPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#q_func

    Returns
    -------

    Optional[QWebSocket]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebSocket *QWebSocketPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QWebSocketPrivate6q_funcEv')
    from . import QWebSocket
    return QWebSocket._cuteAt(address)

  def abort(self) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::abort()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#abort
    """
    #  void QWebSocketPrivate::abort()
    self.uglySide.call('ritual_ZN17QWebSocketPrivate5abortEv')

  def flush(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketPrivate::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#flush
    """
    #  bool QWebSocketPrivate::flush()
    return self.uglySide.call('ritual_ZN17QWebSocketPrivate5flushEv')

  @overload(QList[QSslError])
  def ignoreSslErrors(self, errors: QList[QSslError]) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::ignoreSslErrors(const
    QList<QSslError> &errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#ignoreSslErrors

    Parameters
    ----------

    errors : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QWebSocketPrivate::ignoreSslErrors(const QList<QSslError>
    #      &errors)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate15ignoreSslErrorsERK5QListI9QSslErrorE',
        self._valueOf(errors),
    )

  @overload()
  def ignoreSslErrors(self) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::ignoreSslErrors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#ignoreSslErrors
    """
    #  void QWebSocketPrivate::ignoreSslErrors()
    self.uglySide.call('ritual_ZN17QWebSocketPrivate15ignoreSslErrorsEv')

  def continueInterruptedHandshake(self) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::continueInterruptedHandshake()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html
    """
    #  void QWebSocketPrivate::continueInterruptedHandshake()
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate28continueInterruptedHandshakeEv',
    )

  def _q_updateSslConfiguration(self) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::_q_updateSslConfiguration()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#_q_updateSslConfiguration
    """
    #  void QWebSocketPrivate::_q_updateSslConfiguration()
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate25_q_updateSslConfigurationEv',
    )

  @overload(QByteArray)
  def ping(self, payload: QByteArray) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::ping(const QByteArray &payload)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#ping

    Parameters
    ----------

    payload : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QWebSocketPrivate::ping(const QByteArray &payload)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate4pingERK10QByteArray',
        self._valueOf(payload),
    )

  @overload(bool)
  def enableMasking(self, enable: bool) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::enableMasking(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#enableMasking

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QWebSocketPrivate::enableMasking(bool enable)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate13enableMaskingEb', enable,
    )

  @overload(QTcpSocket)
  @overload(NoneType)
  def processHandshake(self, pSocket: Optional[QTcpSocket]) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::processHandshake(QTcpSocket
    *pSocket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#processHandshake

    Parameters
    ----------

    pSocket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebSocketPrivate::processHandshake(QTcpSocket *pSocket)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate16processHandshakeEP10QTcpSocket',
        self._addressOf(pSocket),
    )

  @overload(QByteArray, bool)
  def doWriteFrames(self, data: QByteArray, isBinary: bool) -> int:
    """
    Calls Qt's 'qint64 QWebSocketPrivate::doWriteFrames(const QByteArray
    &data, bool isBinary)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#doWriteFrames

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    isBinary : bool
      Passed on as it is.
    """
    #  qint64 QWebSocketPrivate::doWriteFrames(const QByteArray &data, bool
    #      isBinary)
    return self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate13doWriteFramesERK10QByteArrayb',
        self._valueOf(data), isBinary,
    )

  @overload(QTcpSocket)
  @overload(NoneType)
  def releaseConnections(self, pTcpSocket: Optional[QTcpSocket]) -> None:
    """
    Calls Qt's 'void QWebSocketPrivate::releaseConnections(const QTcpSocket
    *pTcpSocket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#releaseConnections

    Parameters
    ----------

    pTcpSocket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebSocketPrivate::releaseConnections(const QTcpSocket
    #      *pTcpSocket)
    self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate18releaseConnectionsEPK10QTcpSocket',
        self._addressOf(pTcpSocket),
    )

  @overload(QWebSocketProtocol.OpCode, int, int, bool)
  def getFrameHeader(
      self,
      opCode: QWebSocketProtocol.OpCode,
      payloadLength: int,
      maskingKey: int,
      lastFrame: bool,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QWebSocketPrivate::getFrameHeader(QWebSocketProtocol::OpCode opCode,
    quint64 payloadLength, quint32 maskingKey, bool lastFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketprivate.html#getFrameHeader

    Parameters
    ----------

    opCode : QWebSocketProtocol.OpCode
      Passed on as its number.

    payloadLength : int
      Passed on as it is.

    maskingKey : int
      Passed on as it is.

    lastFrame : bool
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray
    #      QWebSocketPrivate::getFrameHeader(QWebSocketProtocol::OpCode
    #      opCode, quint64 payloadLength, quint32 maskingKey, bool lastFrame)
    address = self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate14getFrameHeaderEN18QWebSocketProtocol'
        '6OpCodeEyjb',
        opCode.value, payloadLength, maskingKey, lastFrame,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QList[QByteArray])
  def writeFrames(self, frames: QList[QByteArray]) -> int:
    """
    Calls Qt's 'qint64 QWebSocketPrivate::writeFrames(const QList<QByteArray>
    &frames)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#writeFrames

    Parameters
    ----------

    frames : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  qint64 QWebSocketPrivate::writeFrames(const QList<QByteArray> &frames)
    return self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate11writeFramesERK5QListI10QByteArrayE',
        self._valueOf(frames),
    )

  @overload(QByteArray)
  def writeFrame(self, frame: QByteArray) -> int:
    """
    Calls Qt's 'qint64 QWebSocketPrivate::writeFrame(const QByteArray
    &frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebsocketprivate.html#writeFrame

    Parameters
    ----------

    frame : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  qint64 QWebSocketPrivate::writeFrame(const QByteArray &frame)
    return self.uglySide.call(
        'ritual_ZN17QWebSocketPrivate10writeFrameERK10QByteArray',
        self._valueOf(frame),
    )

  @staticmethod
  def close(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::close(QWebSocketProtocol::CloseCode
    closeCode, QString reason)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.close' has no cute function yet. Qt's 'void "
        "QWebSocketPrivate::close(QWebSocketProtocol::CloseCode closeCode, "
        "QString reason)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def closeGoingAway(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::closeGoingAway()': leans on
    'QWebSocketPrivate::close(QWebSocketProtocol::CloseCode, QString)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.closeGoingAway' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::closeGoingAway()': leans on "
        "'QWebSocketPrivate::close(QWebSocketProtocol::CloseCode, "
        "QString)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def createHandShakeRequest(*__, **_) -> Never:
    """
    Qt's 'QString QWebSocketPrivate::createHandShakeRequest(QString
    resourceName, QString host, QString origin, QString extensions, const
    QStringList &options, QByteArray key, const QList<QPair<QString,
    QString>> &headers)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.createHandShakeRequest' has no cute function "
        "yet. Qt's 'QString "
        "QWebSocketPrivate::createHandShakeRequest(QString resourceName, "
        "QString host, QString origin, QString extensions, const "
        "QStringList &options, QByteArray key, const QList<QPair<QString, "
        "QString>> &headers)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def doClose(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::doClose(QWebSocketProtocol::CloseCode
    closeCode, QString reason, bool isFailed)': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.doClose' has no cute function yet. Qt's 'void "
        "QWebSocketPrivate::doClose(QWebSocketProtocol::CloseCode "
        "closeCode, QString reason, bool isFailed)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def emitErrorOccurred(*__, **_) -> Never:
    """
    Qt's 'void
    QWebSocketPrivate::emitErrorOccurred(QAbstractSocket::SocketError
    error)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.emitErrorOccurred' has no cute function yet. "
        "Qt's 'void "
        "QWebSocketPrivate::emitErrorOccurred(QAbstractSocket::SocketError "
        "error)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::init()': leans on
    'QWebSocketPrivate::close(QWebSocketProtocol::CloseCode, QString)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.init' has no cute function yet. Qt's 'void "
        "QWebSocketPrivate::init()': leans on "
        "'QWebSocketPrivate::close(QWebSocketProtocol::CloseCode, "
        "QString)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def isValid(*__, **_) -> Never:
    """
    Qt's 'bool QWebSocketPrivate::isValid() const': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'm_socketContext'.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.isValid' has no cute function yet. Qt's 'bool "
        "QWebSocketPrivate::isValid() const': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'm_socketContext'.")

  @staticmethod
  def localAddress(*__, **_) -> Never:
    """
    Qt's 'QHostAddress QWebSocketPrivate::localAddress() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.localAddress' has no cute function yet. Qt's "
        "'QHostAddress QWebSocketPrivate::localAddress() const': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def localPort(*__, **_) -> Never:
    """
    Qt's 'quint16 QWebSocketPrivate::localPort() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.localPort' has no cute function yet. Qt's "
        "'quint16 QWebSocketPrivate::localPort() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def makeConnections(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::makeConnections(QTcpSocket *pTcpSocket)':
    leans on 'QWebSocketPrivate::close(QWebSocketProtocol::CloseCode,
    QString)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.makeConnections' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::makeConnections(QTcpSocket *pTcpSocket)': "
        "leans on 'QWebSocketPrivate::close(QWebSocketProtocol::CloseCode, "
        "QString)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def maskGenerator(*__, **_) -> Never:
    """
    Qt's 'const QMaskGenerator *QWebSocketPrivate::maskGenerator() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.maskGenerator' has no cute function yet. Qt's "
        "'const QMaskGenerator *QWebSocketPrivate::maskGenerator() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def maxAllowedIncomingFrameSize(*__, **_) -> Never:
    """
    Qt's 'quint64 QWebSocketPrivate::maxAllowedIncomingFrameSize() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.maxAllowedIncomingFrameSize' has no cute "
        "function yet. Qt's 'quint64 "
        "QWebSocketPrivate::maxAllowedIncomingFrameSize() const': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def maxAllowedIncomingMessageSize(*__, **_) -> Never:
    """
    Qt's 'quint64 QWebSocketPrivate::maxAllowedIncomingMessageSize() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.maxAllowedIncomingMessageSize' has no cute "
        "function yet. Qt's 'quint64 "
        "QWebSocketPrivate::maxAllowedIncomingMessageSize() const': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def maxIncomingFrameSize(*__, **_) -> Never:
    """
    Qt's 'quint64 QWebSocketPrivate::maxIncomingFrameSize()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.maxIncomingFrameSize' has no cute function yet. "
        "Qt's 'quint64 QWebSocketPrivate::maxIncomingFrameSize()': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def maxIncomingMessageSize(*__, **_) -> Never:
    """
    Qt's 'quint64 QWebSocketPrivate::maxIncomingMessageSize()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.maxIncomingMessageSize' has no cute function "
        "yet. Qt's 'quint64 QWebSocketPrivate::maxIncomingMessageSize()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def maxOutgoingFrameSize(*__, **_) -> Never:
    """
    Qt's 'quint64 QWebSocketPrivate::maxOutgoingFrameSize()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.maxOutgoingFrameSize' has no cute function yet. "
        "Qt's 'quint64 QWebSocketPrivate::maxOutgoingFrameSize()': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def open(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::open(const QNetworkRequest &request, const
    QWebSocketHandshakeOptions &options, bool mask)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.open' has no cute function yet. Qt's 'void "
        "QWebSocketPrivate::open(const QNetworkRequest &request, const "
        "QWebSocketHandshakeOptions &options, bool mask)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def outgoingFrameSize(*__, **_) -> Never:
    """
    Qt's 'quint64 QWebSocketPrivate::outgoingFrameSize() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.outgoingFrameSize' has no cute function yet. "
        "Qt's 'quint64 QWebSocketPrivate::outgoingFrameSize() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def pauseMode(*__, **_) -> Never:
    """
    Qt's 'QAbstractSocket::PauseModes QWebSocketPrivate::pauseMode() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.pauseMode' has no cute function yet. Qt's "
        "'QAbstractSocket::PauseModes QWebSocketPrivate::pauseMode() "
        "const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def peerAddress(*__, **_) -> Never:
    """
    Qt's 'QHostAddress QWebSocketPrivate::peerAddress() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.peerAddress' has no cute function yet. Qt's "
        "'QHostAddress QWebSocketPrivate::peerAddress() const': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def peerName(*__, **_) -> Never:
    """
    Qt's 'QString QWebSocketPrivate::peerName() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.peerName' has no cute function yet. Qt's "
        "'QString QWebSocketPrivate::peerName() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def peerPort(*__, **_) -> Never:
    """
    Qt's 'quint16 QWebSocketPrivate::peerPort() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.peerPort' has no cute function yet. Qt's "
        "'quint16 QWebSocketPrivate::peerPort() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def processClose(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::processClose(QWebSocketProtocol::CloseCode
    closeCode, QString closeReason)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.processClose' has no cute function yet. Qt's "
        "'void "
        "QWebSocketPrivate::processClose(QWebSocketProtocol::CloseCode "
        "closeCode, QString closeReason)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def processData(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::processData()': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.processData' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::processData()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def processError(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::processError(QWebSocketProtocol::CloseCode
    closeCode, QString reason)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.processError' has no cute function yet. Qt's "
        "'void "
        "QWebSocketPrivate::processError(QWebSocketProtocol::CloseCode "
        "closeCode, QString reason)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def processPing(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::processPing(const QByteArray &data)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.processPing' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::processPing(const QByteArray &data)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def processPong(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::processPong(const QByteArray &data)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.processPong' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::processPong(const QByteArray &data)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def processStateChanged(*__, **_) -> Never:
    """
    Qt's 'void
    QWebSocketPrivate::processStateChanged(QAbstractSocket::SocketState
    socketState)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.processStateChanged' has no cute function yet. "
        "Qt's 'void "
        "QWebSocketPrivate::processStateChanged(QAbstractSocket::SocketState"
        " socketState)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def proxy(*__, **_) -> Never:
    """
    Qt's 'QNetworkProxy QWebSocketPrivate::proxy() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.proxy' has no cute function yet. Qt's "
        "'QNetworkProxy QWebSocketPrivate::proxy() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def readBufferSize(*__, **_) -> Never:
    """
    Qt's 'qint64 QWebSocketPrivate::readBufferSize() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.readBufferSize' has no cute function yet. Qt's "
        "'qint64 QWebSocketPrivate::readBufferSize() const': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def resume(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::resume()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.resume' has no cute function yet. Qt's 'void "
        "QWebSocketPrivate::resume()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def sendBinaryMessage(*__, **_) -> Never:
    """
    Qt's 'qint64 QWebSocketPrivate::sendBinaryMessage(const QByteArray
    &data)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.sendBinaryMessage' has no cute function yet. "
        "Qt's 'qint64 QWebSocketPrivate::sendBinaryMessage(const QByteArray "
        "&data)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def sendTextMessage(*__, **_) -> Never:
    """
    Qt's 'qint64 QWebSocketPrivate::sendTextMessage(const QString &message)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.sendTextMessage' has no cute function yet. Qt's "
        "'qint64 QWebSocketPrivate::sendTextMessage(const QString "
        "&message)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setErrorString(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setErrorString(const QString
    &errorString)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setErrorString' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::setErrorString(const QString "
        "&errorString)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setMaskGenerator(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setMaskGenerator(const QMaskGenerator
    *maskGenerator)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setMaskGenerator' has no cute function yet. "
        "Qt's 'void QWebSocketPrivate::setMaskGenerator(const "
        "QMaskGenerator *maskGenerator)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setMaxAllowedIncomingFrameSize(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setMaxAllowedIncomingFrameSize(quint64
    maxAllowedIncomingFrameSize)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setMaxAllowedIncomingFrameSize' has no cute "
        "function yet. Qt's 'void "
        "QWebSocketPrivate::setMaxAllowedIncomingFrameSize(quint64 "
        "maxAllowedIncomingFrameSize)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setMaxAllowedIncomingMessageSize(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setMaxAllowedIncomingMessageSize(quint64
    maxAllowedIncomingMessageSize)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setMaxAllowedIncomingMessageSize' has no cute "
        "function yet. Qt's 'void "
        "QWebSocketPrivate::setMaxAllowedIncomingMessageSize(quint64 "
        "maxAllowedIncomingMessageSize)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setOutgoingFrameSize(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setOutgoingFrameSize(quint64
    outgoingFrameSize)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setOutgoingFrameSize' has no cute function yet. "
        "Qt's 'void QWebSocketPrivate::setOutgoingFrameSize(quint64 "
        "outgoingFrameSize)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setPauseMode(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setPauseMode(QAbstractSocket::PauseModes
    pauseMode)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setPauseMode' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::setPauseMode(QAbstractSocket::PauseModes "
        "pauseMode)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setProxy(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setProxy(const QNetworkProxy
    &networkProxy)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setProxy' has no cute function yet. Qt's 'void "
        "QWebSocketPrivate::setProxy(const QNetworkProxy &networkProxy)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def setReadBufferSize(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setReadBufferSize(qint64 size)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setReadBufferSize' has no cute function yet. "
        "Qt's 'void QWebSocketPrivate::setReadBufferSize(qint64 size)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def setSocketState(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::setSocketState(QAbstractSocket::SocketState
    state)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.setSocketState' has no cute function yet. Qt's "
        "'void "
        "QWebSocketPrivate::setSocketState(QAbstractSocket::SocketState "
        "state)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def socketDestroyed(*__, **_) -> Never:
    """
    Qt's 'void QWebSocketPrivate::socketDestroyed(QObject *socket)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.socketDestroyed' has no cute function yet. Qt's "
        "'void QWebSocketPrivate::socketDestroyed(QObject *socket)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def state(*__, **_) -> Never:
    """
    Qt's 'QAbstractSocket::SocketState QWebSocketPrivate::state() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWebSocketPrivate.state' has no cute function yet. Qt's "
        "'QAbstractSocket::SocketState QWebSocketPrivate::state() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
