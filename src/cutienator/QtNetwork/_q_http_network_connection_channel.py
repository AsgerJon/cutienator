"""
QHttpNetworkConnectionChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkconnectionchannel_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QHttpNetworkConnectionChannel to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QList, QObject
from . import QAbstractSocket, QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QHttp2ProtocolHandler, QHttpNetworkConnection, QNetworkProxy
  from . import QSslConfiguration, QSslError
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttpNetworkConnection = WAIT['QHttpNetworkConnection']
  QNetworkProxy = WAIT['QNetworkProxy']
  QSslConfiguration = WAIT['QSslConfiguration']
  QSslError = WAIT['QSslError']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpNetworkConnectionChannel(QObject):
  """
  The cute side of Qt's QHttpNetworkConnectionChannel: a plain Python object
  standing in front of one C++ QHttpNetworkConnectionChannel.

  It is built on the cute 'QObject', as Qt's QHttpNetworkConnectionChannel is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpNetworkConnectionChannel that has a ritual and
  that Python can call so far, 26 names in all: 'h2ProtocolHandler',
  'isPendingReconnect', 'clearPendingReconnect', 'requeueHttp2Requests',
  'ignoreSslErrors', 'setSslConfiguration', 'emitFinishedWithError',
  'pipelineFlush', 'requeueCurrentlyPipelinedRequests',
  'detectPipeliningSupport', 'setConnection', 'setProxy', 'close', 'abort',
  'sendRequest', 'sendRequestDelayed', 'handleStatus', 'resetUploadData',
  'handleUnexpectedEOF', 'closeAndResendCurrentRequest',
  'resendCurrentRequest', 'checkAndResumeCommunication', 'isSocketBusy',
  'isSocketWriting', 'isSocketWaiting', 'isSocketReading'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QHttpNetworkConnectionChannel that Python
  can read are attributes, 29 in all: 'socket', 'ssl', 'isInitialized',
  'waitingForPotentialAbort', 'needInvokeReceiveReply',
  'needInvokeReadyRead', 'needInvokeSendRequest', 'state', 'request',
  'reply', 'written', 'bytesTotal', 'resendCurrent', 'lastStatus',
  'pendingEncrypt', 'reconnectAttempts', 'authenticator',
  'proxyAuthenticator', 'authenticationCredentialsSent',
  'proxyCredentialsSent', 'switchedToHttp2', 'ignoreAllSslErrors',
  'ignoreSslErrorsList', 'sslConfiguration', 'pipeliningSupported',
  'pipeline', 'networkLayerPreference', 'connection', 'proxy'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QHttpNetworkConnectionChannel::pipelineInto(HttpMessagePair
    &pair)': names 'HttpMessagePair', which has no cute class yet.
  - Qt's 'writes the data member std::optional<QSslConfiguration>
    QHttpNetworkConnectionChannel::sslConfiguration': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QHttpNetworkConnection>
    QHttpNetworkConnectionChannel::connection': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  25 of the 53 functions Qt declares: 19 leans on
  'QHttpNetworkConnectionChannel; 3 leans on 'QHttp2ProtocolHandler; 2 not a
  gap; 1 leans on 'vtable for QHttpNetworkConnectionChannel', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken.

  What to expect
  --------------

  - The C++ QHttpNetworkConnectionChannel is created at the first use, not by
    'QHttpNetworkConnectionChannel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpNetworkConnectionChannel.
  - Qt tells when it has removed the C++ QHttpNetworkConnectionChannel. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QHttpNetworkConnectionChannel that has no cute function
    yet, '__init__', '_q_bytesWritten', '_q_connected',
    '_q_connected_abstract_socket', '_q_connected_local_socket',
    '_q_disconnected', '_q_encrypted', '_q_encryptedBytesWritten',
    '_q_error', '_q_preSharedKeyAuthenticationRequired',
    '_q_proxyAuthenticationRequired', '_q_readyRead', '_q_receiveReply',
    '_q_sslErrors', '_q_uploadDataReadyRead', 'allDone', 'ensureConnection',
    'init', 'pipelineInto', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QHttpNetworkConnectionChannel, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class ChannelState(CuteNum):
    """
    The enum 'QHttpNetworkConnectionChannel::ChannelState' of Qt, with the 7
    names Qt gives in it.
    """

    IdleState = Kee[int](0)
    ConnectingState = Kee[int](1)
    WritingState = Kee[int](2)
    WaitingState = Kee[int](4)
    ReadingState = Kee[int](8)
    ClosingState = Kee[int](16)
    BusyState = Kee[int](31)

  class PipeliningSupport(CuteNum):
    """
    The enum 'QHttpNetworkConnectionChannel::PipeliningSupport' of Qt, with
    the 3 names Qt gives in it.
    """

    PipeliningSupportUnknown = Kee[int](0)
    PipeliningProbablySupported = Kee[int](1)
    PipeliningNotSupported = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpNetworkConnectionChannel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpNetworkConnectionChannel, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  socket = Field()
  ssl = Field()
  isInitialized = Field()
  waitingForPotentialAbort = Field()
  needInvokeReceiveReply = Field()
  needInvokeReadyRead = Field()
  needInvokeSendRequest = Field()
  state = Field()
  request = Field()
  reply = Field()
  written = Field()
  bytesTotal = Field()
  resendCurrent = Field()
  lastStatus = Field()
  pendingEncrypt = Field()
  reconnectAttempts = Field()
  authenticator = Field()
  proxyAuthenticator = Field()
  authenticationCredentialsSent = Field()
  proxyCredentialsSent = Field()
  switchedToHttp2 = Field()
  ignoreAllSslErrors = Field()
  ignoreSslErrorsList = Field()
  sslConfiguration = Field()
  pipeliningSupported = Field()
  pipeline = Field()
  networkLayerPreference = Field()
  connection = Field()
  proxy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socket.GET
  def _getSocket(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QHttpNetworkConnectionChannel::socket'.
    """
    #  reads the data member QIODevice *
    #      QHttpNetworkConnectionChannel::socket
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel6socket',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @ssl.GET
  def _getSsl(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkConnectionChannel::ssl'.
    """
    #  reads the data member bool QHttpNetworkConnectionChannel::ssl
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel3ssl',
    )

  @isInitialized.GET
  def _getIsInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::isInitialized'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::isInitialized
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel13isInitialized',
    )

  @waitingForPotentialAbort.GET
  def _getWaitingForPotentialAbort(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::waitingForPotentialAbort'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::waitingForPotentialAbort
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel24waitingForPotentialAbo'
        'rt',
    )

  @needInvokeReceiveReply.GET
  def _getNeedInvokeReceiveReply(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::needInvokeReceiveReply'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::needInvokeReceiveReply
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel22needInvokeReceiveReply',
    )

  @needInvokeReadyRead.GET
  def _getNeedInvokeReadyRead(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::needInvokeReadyRead'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::needInvokeReadyRead
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel19needInvokeReadyRead',
    )

  @needInvokeSendRequest.GET
  def _getNeedInvokeSendRequest(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::needInvokeSendRequest'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::needInvokeSendRequest
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel21needInvokeSendRequest',
    )

  @state.GET
  def _getState(self) -> ChannelState:
    """
    Reads Qt's data member 'QHttpNetworkConnectionChannel::ChannelState
    QHttpNetworkConnectionChannel::state'.
    """
    #  reads the data member ChannelState
    #      QHttpNetworkConnectionChannel::state
    return QHttpNetworkConnectionChannel.ChannelState(self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel5state',
    ))

  @request.GET
  def _getRequest(self) -> QHttpNetworkRequest:
    """
    Reads Qt's data member 'QHttpNetworkRequest
    QHttpNetworkConnectionChannel::request' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpNetworkConnectionChannel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHttpNetworkRequest
    #      QHttpNetworkConnectionChannel::request
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel7request',
    )
    from . import QHttpNetworkRequest
    return QHttpNetworkRequest._cuteInside(address, self)

  @reply.GET
  def _getReply(self) -> Optional[QHttpNetworkReply]:
    """
    Reads Qt's data member 'QHttpNetworkReply *
    QHttpNetworkConnectionChannel::reply'.
    """
    #  reads the data member QHttpNetworkReply *
    #      QHttpNetworkConnectionChannel::reply
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel5reply',
    )
    from . import QHttpNetworkReply
    return QHttpNetworkReply._cuteAt(address)

  @written.GET
  def _getWritten(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpNetworkConnectionChannel::written'.
    """
    #  reads the data member qint64 QHttpNetworkConnectionChannel::written
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel7written',
    )

  @bytesTotal.GET
  def _getBytesTotal(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpNetworkConnectionChannel::bytesTotal'.
    """
    #  reads the data member qint64 QHttpNetworkConnectionChannel::bytesTotal
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel10bytesTotal',
    )

  @resendCurrent.GET
  def _getResendCurrent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::resendCurrent'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::resendCurrent
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel13resendCurrent',
    )

  @lastStatus.GET
  def _getLastStatus(self) -> int:
    """
    Reads Qt's data member 'int QHttpNetworkConnectionChannel::lastStatus'.
    """
    #  reads the data member int QHttpNetworkConnectionChannel::lastStatus
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel10lastStatus',
    )

  @pendingEncrypt.GET
  def _getPendingEncrypt(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::pendingEncrypt'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::pendingEncrypt
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel14pendingEncrypt',
    )

  @reconnectAttempts.GET
  def _getReconnectAttempts(self) -> int:
    """
    Reads Qt's data member 'int
    QHttpNetworkConnectionChannel::reconnectAttempts'.
    """
    #  reads the data member int
    #      QHttpNetworkConnectionChannel::reconnectAttempts
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel17reconnectAttempts',
    )

  @authenticator.GET
  def _getAuthenticator(self) -> QAuthenticator:
    """
    Reads Qt's data member 'QAuthenticator
    QHttpNetworkConnectionChannel::authenticator' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpNetworkConnectionChannel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAuthenticator
    #      QHttpNetworkConnectionChannel::authenticator
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel13authenticator',
    )
    from . import QAuthenticator
    return QAuthenticator._cuteInside(address, self)

  @proxyAuthenticator.GET
  def _getProxyAuthenticator(self) -> QAuthenticator:
    """
    Reads Qt's data member 'QAuthenticator
    QHttpNetworkConnectionChannel::proxyAuthenticator' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QHttpNetworkConnectionChannel. It keeps this object alive while it
    is held.
    """
    #  reads the data member QAuthenticator
    #      QHttpNetworkConnectionChannel::proxyAuthenticator
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel18proxyAuthenticator',
    )
    from . import QAuthenticator
    return QAuthenticator._cuteInside(address, self)

  @authenticationCredentialsSent.GET
  def _getAuthenticationCredentialsSent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::authenticationCredentialsSent'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::authenticationCredentialsSent
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel29authenticationCredenti'
        'alsSent',
    )

  @proxyCredentialsSent.GET
  def _getProxyCredentialsSent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::proxyCredentialsSent'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::proxyCredentialsSent
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel20proxyCredentialsSent',
    )

  @switchedToHttp2.GET
  def _getSwitchedToHttp2(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::switchedToHttp2'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::switchedToHttp2
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel15switchedToHttp2',
    )

  @ignoreAllSslErrors.GET
  def _getIgnoreAllSslErrors(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionChannel::ignoreAllSslErrors'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionChannel::ignoreAllSslErrors
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel18ignoreAllSslErrors',
    )

  @ignoreSslErrorsList.GET
  def _getIgnoreSslErrorsList(self) -> QList[QSslError]:
    """
    Reads Qt's data member 'QList<QSslError>
    QHttpNetworkConnectionChannel::ignoreSslErrorsList' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QHttpNetworkConnectionChannel. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QSslError>
    #      QHttpNetworkConnectionChannel::ignoreSslErrorsList
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel19ignoreSslErrorsList',
    )
    from . import QSslError
    return QList[QSslError]._cuteInside(address, self)

  @sslConfiguration.GET
  def _getSslConfiguration(self) -> Optional[QSslConfiguration]:
    """
    Reads Qt's data member 'std::optional<QSslConfiguration>
    QHttpNetworkConnectionChannel::sslConfiguration'.
    """
    #  reads the data member std::optional<QSslConfiguration>
    #      QHttpNetworkConnectionChannel::sslConfiguration
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel16sslConfiguration',
    )
    if address is None:
      return None
    from . import QSslConfiguration
    return QSslConfiguration._cuteOwning(address)

  @pipeliningSupported.GET
  def _getPipeliningSupported(self) -> PipeliningSupport:
    """
    Reads Qt's data member 'QHttpNetworkConnectionChannel::PipeliningSupport
    QHttpNetworkConnectionChannel::pipeliningSupported'.
    """
    #  reads the data member PipeliningSupport
    #      QHttpNetworkConnectionChannel::pipeliningSupported
    return QHttpNetworkConnectionChannel.PipeliningSupport(
        self.uglySide.call(
            'ritual_get_29QHttpNetworkConnectionChannel19pipeliningSupporte'
            'd',
        ))

  @pipeline.GET
  def _getPipeline(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QHttpNetworkConnectionChannel::pipeline' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpNetworkConnectionChannel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QHttpNetworkConnectionChannel::pipeline
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel8pipeline',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @networkLayerPreference.GET
  def _getNetworkLayerPreference(
      self,
  ) -> QAbstractSocket.NetworkLayerProtocol:
    """
    Reads Qt's data member 'QAbstractSocket::NetworkLayerProtocol
    QHttpNetworkConnectionChannel::networkLayerPreference'.
    """
    #  reads the data member QAbstractSocket::NetworkLayerProtocol
    #      QHttpNetworkConnectionChannel::networkLayerPreference
    return QAbstractSocket.NetworkLayerProtocol(self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel22networkLayerPreference',
    ))

  @connection.GET
  def _getConnection(self) -> Optional[QHttpNetworkConnection]:
    """
    Reads Qt's data member 'QPointer<QHttpNetworkConnection>
    QHttpNetworkConnectionChannel::connection'.
    """
    #  reads the data member QPointer<QHttpNetworkConnection>
    #      QHttpNetworkConnectionChannel::connection
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel10connection',
    )
    from . import QHttpNetworkConnection
    return QHttpNetworkConnection._cuteAt(address)

  @proxy.GET
  def _getProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QHttpNetworkConnectionChannel::proxy' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpNetworkConnectionChannel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkProxy
    #      QHttpNetworkConnectionChannel::proxy
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionChannel5proxy',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  def h2ProtocolHandler(self) -> Optional[QHttp2ProtocolHandler]:
    """
    Calls Qt's 'QHttp2ProtocolHandler
    *QHttpNetworkConnectionChannel::h2ProtocolHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html

    Returns
    -------

    Optional[QHttp2ProtocolHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttp2ProtocolHandler
    #      *QHttpNetworkConnectionChannel::h2ProtocolHandler() const
    address = self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionChannel17h2ProtocolHandlerEv',
    )
    from . import QHttp2ProtocolHandler
    return QHttp2ProtocolHandler._cuteAt(address)

  def isPendingReconnect(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::isPendingReconnect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  bool QHttpNetworkConnectionChannel::isPendingReconnect() const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionChannel18isPendingReconnectEv',
    )

  def isSocketBusy(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::isSocketBusy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#isSocketBusy
    """
    #  bool QHttpNetworkConnectionChannel::isSocketBusy() const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionChannel12isSocketBusyEv',
    )

  def isSocketWriting(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::isSocketWriting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#isSocketWriting
    """
    #  bool QHttpNetworkConnectionChannel::isSocketWriting() const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionChannel15isSocketWritingEv',
    )

  def isSocketWaiting(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::isSocketWaiting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#isSocketWaiting
    """
    #  bool QHttpNetworkConnectionChannel::isSocketWaiting() const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionChannel15isSocketWaitingEv',
    )

  def isSocketReading(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::isSocketReading() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#isSocketReading
    """
    #  bool QHttpNetworkConnectionChannel::isSocketReading() const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionChannel15isSocketReadingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socket.SET
  def _setSocket(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QHttpNetworkConnectionChannel::socket'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('socket', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QHttpNetworkConnectionChannel::socket
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel6socket',
        self._addressOf(value),
    )

  @ssl.SET
  def _setSsl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkConnectionChannel::ssl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ssl', value, bool)
    #  writes the data member bool QHttpNetworkConnectionChannel::ssl
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel3ssl', value,
    )

  @isInitialized.SET
  def _setIsInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::isInitialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInitialized', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::isInitialized
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel13isInitialized', value,
    )

  @waitingForPotentialAbort.SET
  def _setWaitingForPotentialAbort(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::waitingForPotentialAbort'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('waitingForPotentialAbort', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::waitingForPotentialAbort
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel24waitingForPotentialAbo'
        'rt',
        value,
    )

  @needInvokeReceiveReply.SET
  def _setNeedInvokeReceiveReply(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::needInvokeReceiveReply'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needInvokeReceiveReply', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::needInvokeReceiveReply
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel22needInvokeReceiveReply',
        value,
    )

  @needInvokeReadyRead.SET
  def _setNeedInvokeReadyRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::needInvokeReadyRead'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needInvokeReadyRead', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::needInvokeReadyRead
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel19needInvokeReadyRead',
        value,
    )

  @needInvokeSendRequest.SET
  def _setNeedInvokeSendRequest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::needInvokeSendRequest'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needInvokeSendRequest', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::needInvokeSendRequest
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel21needInvokeSendRequest',
        value,
    )

  @state.SET
  def _setState(self, value: ChannelState) -> None:
    """
    Writes Qt's data member 'QHttpNetworkConnectionChannel::ChannelState
    QHttpNetworkConnectionChannel::state'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkConnectionChannel.ChannelState):
      raise TypeException(
          'state', value, QHttpNetworkConnectionChannel.ChannelState)
    #  writes the data member ChannelState
    #      QHttpNetworkConnectionChannel::state
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel5state', value.value,
    )

  @request.SET
  def _setRequest(self, value: QHttpNetworkRequest) -> None:
    """
    Writes Qt's data member 'QHttpNetworkRequest
    QHttpNetworkConnectionChannel::request'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpNetworkRequest
    if not isinstance(value, QHttpNetworkRequest):
      raise TypeException('request', value, QHttpNetworkRequest)
    #  writes the data member QHttpNetworkRequest
    #      QHttpNetworkConnectionChannel::request
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel7request',
        self._valueOf(value),
    )

  @reply.SET
  def _setReply(self, value: QHttpNetworkReply) -> None:
    """
    Writes Qt's data member 'QHttpNetworkReply *
    QHttpNetworkConnectionChannel::reply'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttpNetworkReply
    if not isinstance(value, (QHttpNetworkReply, NoneType)):
      raise TypeException('reply', value, QHttpNetworkReply, NoneType)
    #  writes the data member QHttpNetworkReply *
    #      QHttpNetworkConnectionChannel::reply
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel5reply',
        self._addressOf(value),
    )

  @written.SET
  def _setWritten(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpNetworkConnectionChannel::written'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('written', value, int)
    #  writes the data member qint64 QHttpNetworkConnectionChannel::written
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel7written', value,
    )

  @bytesTotal.SET
  def _setBytesTotal(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpNetworkConnectionChannel::bytesTotal'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesTotal', value, int)
    #  writes the data member qint64
    #      QHttpNetworkConnectionChannel::bytesTotal
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel10bytesTotal', value,
    )

  @resendCurrent.SET
  def _setResendCurrent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::resendCurrent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resendCurrent', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::resendCurrent
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel13resendCurrent', value,
    )

  @lastStatus.SET
  def _setLastStatus(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpNetworkConnectionChannel::lastStatus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastStatus', value, int)
    #  writes the data member int QHttpNetworkConnectionChannel::lastStatus
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel10lastStatus', value,
    )

  @pendingEncrypt.SET
  def _setPendingEncrypt(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::pendingEncrypt'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pendingEncrypt', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::pendingEncrypt
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel14pendingEncrypt', value,
    )

  @reconnectAttempts.SET
  def _setReconnectAttempts(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QHttpNetworkConnectionChannel::reconnectAttempts'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reconnectAttempts', value, int)
    #  writes the data member int
    #      QHttpNetworkConnectionChannel::reconnectAttempts
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel17reconnectAttempts',
        value,
    )

  @authenticator.SET
  def _setAuthenticator(self, value: QAuthenticator) -> None:
    """
    Writes Qt's data member 'QAuthenticator
    QHttpNetworkConnectionChannel::authenticator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAuthenticator
    if not isinstance(value, QAuthenticator):
      raise TypeException('authenticator', value, QAuthenticator)
    #  writes the data member QAuthenticator
    #      QHttpNetworkConnectionChannel::authenticator
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel13authenticator',
        self._valueOf(value),
    )

  @proxyAuthenticator.SET
  def _setProxyAuthenticator(self, value: QAuthenticator) -> None:
    """
    Writes Qt's data member 'QAuthenticator
    QHttpNetworkConnectionChannel::proxyAuthenticator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAuthenticator
    if not isinstance(value, QAuthenticator):
      raise TypeException('proxyAuthenticator', value, QAuthenticator)
    #  writes the data member QAuthenticator
    #      QHttpNetworkConnectionChannel::proxyAuthenticator
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel18proxyAuthenticator',
        self._valueOf(value),
    )

  @authenticationCredentialsSent.SET
  def _setAuthenticationCredentialsSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::authenticationCredentialsSent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('authenticationCredentialsSent', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::authenticationCredentialsSent
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel29authenticationCredenti'
        'alsSent',
        value,
    )

  @proxyCredentialsSent.SET
  def _setProxyCredentialsSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::proxyCredentialsSent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('proxyCredentialsSent', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::proxyCredentialsSent
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel20proxyCredentialsSent',
        value,
    )

  @switchedToHttp2.SET
  def _setSwitchedToHttp2(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::switchedToHttp2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('switchedToHttp2', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::switchedToHttp2
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel15switchedToHttp2', value,
    )

  @ignoreAllSslErrors.SET
  def _setIgnoreAllSslErrors(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionChannel::ignoreAllSslErrors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreAllSslErrors', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionChannel::ignoreAllSslErrors
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel18ignoreAllSslErrors',
        value,
    )

  @ignoreSslErrorsList.SET
  def _setIgnoreSslErrorsList(self, value: QList[QSslError]) -> None:
    """
    Writes Qt's data member 'QList<QSslError>
    QHttpNetworkConnectionChannel::ignoreSslErrorsList'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSslError
    if isinstance(value, (list, tuple)):
      value = QList[QSslError](value)
    if not isinstance(value, QList[QSslError]):
      raise TypeException('ignoreSslErrorsList', value, QList[QSslError])
    #  writes the data member QList<QSslError>
    #      QHttpNetworkConnectionChannel::ignoreSslErrorsList
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel19ignoreSslErrorsList',
        self._valueOf(value),
    )

  @pipeliningSupported.SET
  def _setPipeliningSupported(self, value: PipeliningSupport) -> None:
    """
    Writes Qt's data member 'QHttpNetworkConnectionChannel::PipeliningSupport
    QHttpNetworkConnectionChannel::pipeliningSupported'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkConnectionChannel.PipeliningSupport):
      raise TypeException(
          'pipeliningSupported', value, QHttpNetworkConnectionChannel.PipeliningSupport)
    #  writes the data member PipeliningSupport
    #      QHttpNetworkConnectionChannel::pipeliningSupported
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel19pipeliningSupported',
        value.value,
    )

  @pipeline.SET
  def _setPipeline(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QHttpNetworkConnectionChannel::pipeline'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('pipeline', value, QByteArray)
    #  writes the data member QByteArray
    #      QHttpNetworkConnectionChannel::pipeline
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel8pipeline',
        self._valueOf(value),
    )

  @networkLayerPreference.SET
  def _setNetworkLayerPreference(
      self,
      value: QAbstractSocket.NetworkLayerProtocol,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::NetworkLayerProtocol
    QHttpNetworkConnectionChannel::networkLayerPreference'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.NetworkLayerProtocol):
      raise TypeException(
          'networkLayerPreference', value, QAbstractSocket.NetworkLayerProtocol)
    #  writes the data member QAbstractSocket::NetworkLayerProtocol
    #      QHttpNetworkConnectionChannel::networkLayerPreference
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel22networkLayerPreference',
        value.value,
    )

  @proxy.SET
  def _setProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QHttpNetworkConnectionChannel::proxy'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QHttpNetworkConnectionChannel::proxy
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionChannel5proxy',
        self._valueOf(value),
    )

  @overload(QSslConfiguration)
  def setSslConfiguration(self, config: QSslConfiguration) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::setSslConfiguration(const
    QSslConfiguration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html

    Parameters
    ----------

    config : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  void QHttpNetworkConnectionChannel::setSslConfiguration(const
    #      QSslConfiguration &config)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel19setSslConfigurationERK17'
        'QSslConfiguration',
        self._valueOf(config),
    )

  @overload(QHttpNetworkConnection)
  @overload(NoneType)
  def setConnection(self, c: Optional[QHttpNetworkConnection]) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionChannel::setConnection(QHttpNetworkConnection *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#setConnection

    Parameters
    ----------

    c : Optional[QHttpNetworkConnection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpNetworkConnectionChannel::setConnection(
    #      QHttpNetworkConnection *c)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel13setConnectionEP22QHttpNe'
        'tworkConnection',
        self._addressOf(c),
    )

  @overload(QNetworkProxy)
  def setProxy(self, networkProxy: QNetworkProxy) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::setProxy(const
    QNetworkProxy &networkProxy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#setProxy

    Parameters
    ----------

    networkProxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.
    """
    #  void QHttpNetworkConnectionChannel::setProxy(const QNetworkProxy
    #      &networkProxy)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel8setProxyERK13QNetworkProx'
        'y',
        self._valueOf(networkProxy),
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
    Qt's 'QHttpNetworkConnectionChannel::QHttpNetworkConnectionChannel()':
    leans on 'vtable for QHttpNetworkConnectionChannel', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel.__init__' has no cute function yet. "
        "Qt's "
        "'QHttpNetworkConnectionChannel::QHttpNetworkConnectionChannel()': "
        "leans on 'vtable for QHttpNetworkConnectionChannel', which Qt's "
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

  def clearPendingReconnect(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::clearPendingReconnect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  bool QHttpNetworkConnectionChannel::clearPendingReconnect()
    return self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel21clearPendingReconnectEv',
    )

  def requeueHttp2Requests(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::requeueHttp2Requests()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::requeueHttp2Requests()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel20requeueHttp2RequestsEv',
    )

  @overload()
  def ignoreSslErrors(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::ignoreSslErrors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#ignoreSslErrors
    """
    #  void QHttpNetworkConnectionChannel::ignoreSslErrors()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel15ignoreSslErrorsEv',
    )

  @overload(QList[QSslError])
  def ignoreSslErrors(self, errors: QList[QSslError]) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::ignoreSslErrors(const
    QList<QSslError> &errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#ignoreSslErrors

    Parameters
    ----------

    errors : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QHttpNetworkConnectionChannel::ignoreSslErrors(const
    #      QList<QSslError> &errors)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel15ignoreSslErrorsERK5QList'
        'I9QSslErrorE',
        self._valueOf(errors),
    )

  @overload(QNetworkReply.NetworkError, str)
  def emitFinishedWithError(
      self,
      error: QNetworkReply.NetworkError,
      message: str,
  ) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionChannel::emitFinishedWithError(QNetworkReply::
    NetworkError error, const QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html

    Parameters
    ----------

    error : QNetworkReply.NetworkError
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHttpNetworkConnectionChannel::emitFinishedWithError(
    #      QNetworkReply::NetworkError error, const QString &message)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel21emitFinishedWithErrorEN1'
        '3QNetworkReply12NetworkErrorERK7QString',
        error.value, message,
    )

  def pipelineFlush(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::pipelineFlush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#pipelineFlush
    """
    #  void QHttpNetworkConnectionChannel::pipelineFlush()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel13pipelineFlushEv',
    )

  def requeueCurrentlyPipelinedRequests(self) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionChannel::requeueCurrentlyPipelinedRequests()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void
    #      QHttpNetworkConnectionChannel::requeueCurrentlyPipelinedRequests()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel33requeueCurrentlyPipeline'
        'dRequestsEv',
    )

  def detectPipeliningSupport(self) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionChannel::detectPipeliningSupport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::detectPipeliningSupport()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel23detectPipeliningSupportE'
        'v',
    )

  def close(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::close()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#close
    """
    #  void QHttpNetworkConnectionChannel::close()
    self.uglySide.call('ritual_ZN29QHttpNetworkConnectionChannel5closeEv')

  def abort(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::abort()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#abort
    """
    #  void QHttpNetworkConnectionChannel::abort()
    self.uglySide.call('ritual_ZN29QHttpNetworkConnectionChannel5abortEv')

  def sendRequest(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::sendRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#sendRequest
    """
    #  void QHttpNetworkConnectionChannel::sendRequest()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel11sendRequestEv',
    )

  def sendRequestDelayed(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::sendRequestDelayed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::sendRequestDelayed()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel18sendRequestDelayedEv',
    )

  def handleStatus(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::handleStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#handleStatus
    """
    #  void QHttpNetworkConnectionChannel::handleStatus()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel12handleStatusEv',
    )

  def resetUploadData(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionChannel::resetUploadData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html#resetUploadData
    """
    #  bool QHttpNetworkConnectionChannel::resetUploadData()
    return self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel15resetUploadDataEv',
    )

  def handleUnexpectedEOF(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::handleUnexpectedEOF()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::handleUnexpectedEOF()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel19handleUnexpectedEOFEv',
    )

  def closeAndResendCurrentRequest(self) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionChannel::closeAndResendCurrentRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::closeAndResendCurrentRequest()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel28closeAndResendCurrentReq'
        'uestEv',
    )

  def resendCurrentRequest(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionChannel::resendCurrentRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::resendCurrentRequest()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel20resendCurrentRequestEv',
    )

  def checkAndResumeCommunication(self) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionChannel::checkAndResumeCommunication()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionchannel.html
    """
    #  void QHttpNetworkConnectionChannel::checkAndResumeCommunication()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionChannel27checkAndResumeCommunicat'
        'ionEv',
    )

  @staticmethod
  def _q_bytesWritten(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_bytesWritten(qint64 bytes)':
    leans on 'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_bytesWritten' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_bytesWritten(qint64 bytes)': "
        "leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_connected(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_connected()': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_connected' has no cute function "
        "yet. Qt's 'void QHttpNetworkConnectionChannel::_q_connected()': "
        "leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_connected_abstract_socket(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_connected_abstract_socket(
    QAbstractSocket *socket)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_connected_abstract_socket' has "
        "no cute function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_connected_abstract_socket(QAbstra"
        "ctSocket *socket)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_connected_local_socket(*__, **_) -> Never:
    """
    Qt's 'void
    QHttpNetworkConnectionChannel::_q_connected_local_socket(QLocalSocket
    *socket)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_connected_local_socket' has no "
        "cute function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_connected_local_socket(QLocalSock"
        "et *socket)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_disconnected(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_disconnected()': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_disconnected' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_disconnected()': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_encrypted(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_encrypted()': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_encrypted' has no cute function "
        "yet. Qt's 'void QHttpNetworkConnectionChannel::_q_encrypted()': "
        "leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_encryptedBytesWritten(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_encryptedBytesWritten(qint64
    bytes)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_encryptedBytesWritten' has no "
        "cute function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_encryptedBytesWritten(qint64 "
        "bytes)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_error(*__, **_) -> Never:
    """
    Qt's 'void
    QHttpNetworkConnectionChannel::_q_error(QAbstractSocket::SocketError
    a0)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_error' has no cute function yet. "
        "Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_error(QAbstractSocket::SocketErro"
        "r a0)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_preSharedKeyAuthenticationRequired(*__, **_) -> Never:
    """
    Qt's 'void
    QHttpNetworkConnectionChannel::_q_preSharedKeyAuthenticationRequired(
    QSslPreSharedKeyAuthenticator *a0)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_preSharedKeyAuthenticationRequire"
        "d' has no cute function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_preSharedKeyAuthenticationRequire"
        "d(QSslPreSharedKeyAuthenticator *a0)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_proxyAuthenticationRequired(*__, **_) -> Never:
    """
    Qt's 'void
    QHttpNetworkConnectionChannel::_q_proxyAuthenticationRequired(const
    QNetworkProxy &proxy, QAuthenticator *auth)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_proxyAuthenticationRequired' has "
        "no cute function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_proxyAuthenticationRequired(const"
        " QNetworkProxy &proxy, QAuthenticator *auth)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_readyRead(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_readyRead()': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_readyRead' has no cute function "
        "yet. Qt's 'void QHttpNetworkConnectionChannel::_q_readyRead()': "
        "leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_receiveReply(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_receiveReply()': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_receiveReply' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_receiveReply()': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_sslErrors(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_sslErrors(const
    QList<QSslError> &errors)': leans on
    'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_sslErrors' has no cute function "
        "yet. Qt's 'void QHttpNetworkConnectionChannel::_q_sslErrors(const "
        "QList<QSslError> &errors)': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_uploadDataReadyRead(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::_q_uploadDataReadyRead()':
    leans on 'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel._q_uploadDataReadyRead' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::_q_uploadDataReadyRead()': leans on "
        "'QHttpNetworkConnectionChannel::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def allDone(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::allDone()': leans on
    'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel.allDone' has no cute function yet. "
        "Qt's 'void QHttpNetworkConnectionChannel::allDone()': leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def ensureConnection(*__, **_) -> Never:
    """
    Qt's 'bool QHttpNetworkConnectionChannel::ensureConnection()': leans on
    'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel.ensureConnection' has no cute "
        "function yet. Qt's 'bool "
        "QHttpNetworkConnectionChannel::ensureConnection()': leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::init()': leans on
    'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel.init' has no cute function yet. "
        "Qt's 'void QHttpNetworkConnectionChannel::init()': leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def pipelineInto(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionChannel::pipelineInto(HttpMessagePair
    &pair)': names 'HttpMessagePair', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionChannel.pipelineInto' has no cute function "
        "yet. Qt's 'void "
        "QHttpNetworkConnectionChannel::pipelineInto(HttpMessagePair "
        "&pair)': names 'HttpMessagePair', which has no cute class yet.")
