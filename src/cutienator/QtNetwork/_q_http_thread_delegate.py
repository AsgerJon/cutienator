"""
QHttpThreadDelegate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpthreaddelegate_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpThreadDelegate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QObject
from . import QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QUrl
  from . import QAuthenticator, QHttpNetworkRequest, QNetworkProxy
  from . import QSslConfiguration, QSslError, QSslPreSharedKeyAuthenticator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QByteArray = WAIT['QByteArray']
  QHttpNetworkRequest = WAIT['QHttpNetworkRequest']
  QNetworkProxy = WAIT['QNetworkProxy']
  QSslConfiguration = WAIT['QSslConfiguration']
  QSslError = WAIT['QSslError']
  QSslPreSharedKeyAuthenticator = WAIT['QSslPreSharedKeyAuthenticator']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpThreadDelegate(QObject):
  """
  The cute side of Qt's QHttpThreadDelegate: a plain Python object standing
  in front of one C++ QHttpThreadDelegate.

  It is built on the cute 'QObject', as Qt's QHttpThreadDelegate is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpThreadDelegate that has a ritual and that
  Python can call so far, 33 names in all: 'metaObject',
  'authenticationRequired', 'proxyAuthenticationRequired', 'encrypted',
  'sslErrors', 'sslConfigurationChanged',
  'preSharedKeyAuthenticationRequired', 'socketStartedConnecting',
  'requestSent', 'downloadProgress', 'downloadData', 'error',
  'downloadFinished', 'redirected', 'startRequest', 'abortRequest',
  'readBufferSizeChanged', 'readBufferFreed', 'startRequestSynchronously',
  'readyReadSlot', 'finishedSlot', 'finishedWithErrorSlot',
  'synchronousFinishedSlot', 'synchronousFinishedWithErrorSlot',
  'headerChangedSlot', 'synchronousHeaderChangedSlot',
  'dataReadProgressSlot', 'cacheCredentialsSlot', 'encryptedSlot',
  'sslErrorsSlot', 'preSharedKeyAuthenticationRequiredSlot',
  'synchronousAuthenticationRequiredSlot',
  'synchronousProxyAuthenticationRequiredSlot'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QHttpThreadDelegate that Python can read are attributes, 31
  in all: 'ssl', 'httpRequest', 'downloadBufferMaximumSize',
  'readBufferMaxSize', 'bytesEmitted', 'pendingDownloadData',
  'pendingDownloadProgress', 'cacheProxy', 'transparentProxy',
  'authenticationManager', 'synchronous',
  'connectionCacheExpiryTimeoutSeconds', 'synchronousDownloadData',
  'incomingHeaders', 'incomingStatusCode', 'incomingReasonPhrase',
  'isPipeliningUsed', 'isHttp2Used', 'isCompressed', 'incomingContentLength',
  'removedContentLength', 'incomingErrorCode', 'incomingErrorDetail',
  'http1Parameters', 'http2Parameters', 'tcpKeepAliveParameters',
  'httpConnection', 'cacheKey', 'httpReply', 'notifiedFinished',
  'synchronousRequestLoop'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHttpThreadDelegate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QHttpThreadDelegate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QHttpThreadDelegate::~QHttpThreadDelegate()': the destructor:
    Python never removes a C++ QHttpThreadDelegate.
  - Qt's 'void QHttpThreadDelegate::downloadMetaData(const QHttpHeaders &a0,
    int a1, const QString &a2, bool a3, QSharedPointer<char> a4, qint64 a5,
    qint64 a6, bool a7, bool a8)': takes a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member std::shared_ptr<QAtomicInt>
    QHttpThreadDelegate::pendingDownloadData': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QAtomicInt>
    QHttpThreadDelegate::pendingDownloadProgress': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member
    std::shared_ptr<QNetworkAccessAuthenticationManager>
    QHttpThreadDelegate::authenticationManager': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<qint64>
    QHttpThreadDelegate::connectionCacheExpiryTimeoutSeconds': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QNetworkAccessCachedHttpConnection *
    QHttpThreadDelegate::httpConnection': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 41 functions Qt declares: 2 not a gap; 2 leans on
  'QHttpThreadDelegate.

  What to expect
  --------------

  - The C++ QHttpThreadDelegate is created at the first use, not by
    'QHttpThreadDelegate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpThreadDelegate.
  - Qt tells when it has removed the C++ QHttpThreadDelegate. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QHttpThreadDelegate that has no cute function yet,
    '__init__', 'downloadMetaData', holds a function that raises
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
  __qt_class__ = 'QHttpThreadDelegate'
  #  The signals Qt declares in QHttpThreadDelegate, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'authenticationRequired', 'proxyAuthenticationRequired', 'encrypted',
      'sslErrors', 'sslConfigurationChanged',
      'preSharedKeyAuthenticationRequired', 'socketStartedConnecting',
      'requestSent', 'downloadMetaData', 'downloadProgress', 'downloadData',
      'error', 'downloadFinished', 'redirected',
  )

  #  A C++ QHttpThreadDelegate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpThreadDelegate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpThreadDelegate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ssl = Field()
  httpRequest = Field()
  downloadBufferMaximumSize = Field()
  readBufferMaxSize = Field()
  bytesEmitted = Field()
  pendingDownloadData = Field()
  pendingDownloadProgress = Field()
  cacheProxy = Field()
  transparentProxy = Field()
  authenticationManager = Field()
  synchronous = Field()
  connectionCacheExpiryTimeoutSeconds = Field()
  synchronousDownloadData = Field()
  incomingHeaders = Field()
  incomingStatusCode = Field()
  incomingReasonPhrase = Field()
  isPipeliningUsed = Field()
  isHttp2Used = Field()
  isCompressed = Field()
  incomingContentLength = Field()
  removedContentLength = Field()
  incomingErrorCode = Field()
  incomingErrorDetail = Field()
  http1Parameters = Field()
  http2Parameters = Field()
  tcpKeepAliveParameters = Field()
  httpConnection = Field()
  cacheKey = Field()
  httpReply = Field()
  notifiedFinished = Field()
  synchronousRequestLoop = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ssl.GET
  def _getSsl(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpThreadDelegate::ssl'.
    """
    #  reads the data member bool QHttpThreadDelegate::ssl
    return self.uglySide.call('ritual_get_19QHttpThreadDelegate3ssl')

  @httpRequest.GET
  def _getHttpRequest(self) -> QHttpNetworkRequest:
    """
    Reads Qt's data member 'QHttpNetworkRequest
    QHttpThreadDelegate::httpRequest' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpNetworkRequest
    #      QHttpThreadDelegate::httpRequest
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate11httpRequest',
    )
    from . import QHttpNetworkRequest
    return QHttpNetworkRequest._cuteInside(address, self)

  @downloadBufferMaximumSize.GET
  def _getDownloadBufferMaximumSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpThreadDelegate::downloadBufferMaximumSize'.
    """
    #  reads the data member qint64
    #      QHttpThreadDelegate::downloadBufferMaximumSize
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate25downloadBufferMaximumSize',
    )

  @readBufferMaxSize.GET
  def _getReadBufferMaxSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpThreadDelegate::readBufferMaxSize'.
    """
    #  reads the data member qint64 QHttpThreadDelegate::readBufferMaxSize
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate17readBufferMaxSize',
    )

  @bytesEmitted.GET
  def _getBytesEmitted(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpThreadDelegate::bytesEmitted'.
    """
    #  reads the data member qint64 QHttpThreadDelegate::bytesEmitted
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate12bytesEmitted',
    )

  @pendingDownloadData.GET
  def _getPendingDownloadData(self) -> Optional[QAtomicInt]:
    """
    Reads Qt's data member 'std::shared_ptr<QAtomicInt>
    QHttpThreadDelegate::pendingDownloadData'.
    """
    #  reads the data member std::shared_ptr<QAtomicInt>
    #      QHttpThreadDelegate::pendingDownloadData
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate19pendingDownloadData',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteShared(
        address,
        'QtNetwork',
        'QHttpThreadDelegate__ssp_QAtomicInt')

  @pendingDownloadProgress.GET
  def _getPendingDownloadProgress(self) -> Optional[QAtomicInt]:
    """
    Reads Qt's data member 'std::shared_ptr<QAtomicInt>
    QHttpThreadDelegate::pendingDownloadProgress'.
    """
    #  reads the data member std::shared_ptr<QAtomicInt>
    #      QHttpThreadDelegate::pendingDownloadProgress
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate23pendingDownloadProgress',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteShared(
        address,
        'QtNetwork',
        'QHttpThreadDelegate__ssp_QAtomicInt')

  @cacheProxy.GET
  def _getCacheProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy QHttpThreadDelegate::cacheProxy' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpThreadDelegate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QNetworkProxy QHttpThreadDelegate::cacheProxy
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate10cacheProxy',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @transparentProxy.GET
  def _getTransparentProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QHttpThreadDelegate::transparentProxy' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QNetworkProxy
    #      QHttpThreadDelegate::transparentProxy
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate16transparentProxy',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @authenticationManager.GET
  def _getAuthenticationManager(
      self,
  ) -> Optional[QNetworkAccessAuthenticationManager]:
    """
    Reads Qt's data member
    'std::shared_ptr<QNetworkAccessAuthenticationManager>
    QHttpThreadDelegate::authenticationManager'.
    """
    #  reads the data member
    #      std::shared_ptr<QNetworkAccessAuthenticationManager>
    #      QHttpThreadDelegate::authenticationManager
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate21authenticationManager',
    )
    from . import QNetworkAccessAuthenticationManager
    return QNetworkAccessAuthenticationManager._cuteShared(
        address,
        'QtNetwork',
        'QHttpThreadDelegate__ssp_QNetworkAccessAuthenticationManager')

  @synchronous.GET
  def _getSynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpThreadDelegate::synchronous'.
    """
    #  reads the data member bool QHttpThreadDelegate::synchronous
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate11synchronous',
    )

  @connectionCacheExpiryTimeoutSeconds.GET
  def _getConnectionCacheExpiryTimeoutSeconds(self) -> Optional[int]:
    """
    Reads Qt's data member 'std::optional<qint64>
    QHttpThreadDelegate::connectionCacheExpiryTimeoutSeconds'.
    """
    #  reads the data member std::optional<qint64>
    #      QHttpThreadDelegate::connectionCacheExpiryTimeoutSeconds
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate35connectionCacheExpiryTimeoutSeco'
        'nds',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @synchronousDownloadData.GET
  def _getSynchronousDownloadData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QHttpThreadDelegate::synchronousDownloadData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QHttpThreadDelegate::synchronousDownloadData
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate23synchronousDownloadData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @incomingHeaders.GET
  def _getIncomingHeaders(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders
    QHttpThreadDelegate::incomingHeaders' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpHeaders
    #      QHttpThreadDelegate::incomingHeaders
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate15incomingHeaders',
    )
    from . import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  @incomingStatusCode.GET
  def _getIncomingStatusCode(self) -> int:
    """
    Reads Qt's data member 'int QHttpThreadDelegate::incomingStatusCode'.
    """
    #  reads the data member int QHttpThreadDelegate::incomingStatusCode
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate18incomingStatusCode',
    )

  @incomingReasonPhrase.GET
  def _getIncomingReasonPhrase(self) -> str:
    """
    Reads Qt's data member 'QString
    QHttpThreadDelegate::incomingReasonPhrase'.
    """
    #  reads the data member QString
    #      QHttpThreadDelegate::incomingReasonPhrase
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate20incomingReasonPhrase',
    )

  @isPipeliningUsed.GET
  def _getIsPipeliningUsed(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpThreadDelegate::isPipeliningUsed'.
    """
    #  reads the data member bool QHttpThreadDelegate::isPipeliningUsed
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate16isPipeliningUsed',
    )

  @isHttp2Used.GET
  def _getIsHttp2Used(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpThreadDelegate::isHttp2Used'.
    """
    #  reads the data member bool QHttpThreadDelegate::isHttp2Used
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate11isHttp2Used',
    )

  @isCompressed.GET
  def _getIsCompressed(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpThreadDelegate::isCompressed'.
    """
    #  reads the data member bool QHttpThreadDelegate::isCompressed
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate12isCompressed',
    )

  @incomingContentLength.GET
  def _getIncomingContentLength(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpThreadDelegate::incomingContentLength'.
    """
    #  reads the data member qint64
    #      QHttpThreadDelegate::incomingContentLength
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate21incomingContentLength',
    )

  @removedContentLength.GET
  def _getRemovedContentLength(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpThreadDelegate::removedContentLength'.
    """
    #  reads the data member qint64 QHttpThreadDelegate::removedContentLength
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate20removedContentLength',
    )

  @incomingErrorCode.GET
  def _getIncomingErrorCode(self) -> QNetworkReply.NetworkError:
    """
    Reads Qt's data member 'QNetworkReply::NetworkError
    QHttpThreadDelegate::incomingErrorCode'.
    """
    #  reads the data member QNetworkReply::NetworkError
    #      QHttpThreadDelegate::incomingErrorCode
    return QNetworkReply.NetworkError(self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate17incomingErrorCode',
    ))

  @incomingErrorDetail.GET
  def _getIncomingErrorDetail(self) -> str:
    """
    Reads Qt's data member 'QString
    QHttpThreadDelegate::incomingErrorDetail'.
    """
    #  reads the data member QString QHttpThreadDelegate::incomingErrorDetail
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate19incomingErrorDetail',
    )

  @http1Parameters.GET
  def _getHttp1Parameters(self) -> QHttp1Configuration:
    """
    Reads Qt's data member 'QHttp1Configuration
    QHttpThreadDelegate::http1Parameters' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttp1Configuration
    #      QHttpThreadDelegate::http1Parameters
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate15http1Parameters',
    )
    from . import QHttp1Configuration
    return QHttp1Configuration._cuteInside(address, self)

  @http2Parameters.GET
  def _getHttp2Parameters(self) -> QHttp2Configuration:
    """
    Reads Qt's data member 'QHttp2Configuration
    QHttpThreadDelegate::http2Parameters' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttp2Configuration
    #      QHttpThreadDelegate::http2Parameters
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate15http2Parameters',
    )
    from . import QHttp2Configuration
    return QHttp2Configuration._cuteInside(address, self)

  @tcpKeepAliveParameters.GET
  def _getTcpKeepAliveParameters(self) -> QTcpKeepAliveConfiguration:
    """
    Reads Qt's data member 'QTcpKeepAliveConfiguration
    QHttpThreadDelegate::tcpKeepAliveParameters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpThreadDelegate. It keeps this object alive while it is held.
    """
    #  reads the data member QTcpKeepAliveConfiguration
    #      QHttpThreadDelegate::tcpKeepAliveParameters
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate22tcpKeepAliveParameters',
    )
    from . import QTcpKeepAliveConfiguration
    return QTcpKeepAliveConfiguration._cuteInside(address, self)

  @httpConnection.GET
  def _getHttpConnection(self) -> Optional[int]:
    """
    Reads Qt's data member 'QNetworkAccessCachedHttpConnection *
    QHttpThreadDelegate::httpConnection'.
    """
    #  reads the data member QNetworkAccessCachedHttpConnection *
    #      QHttpThreadDelegate::httpConnection
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate14httpConnection',
    )

  @cacheKey.GET
  def _getCacheKey(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpThreadDelegate::cacheKey' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpThreadDelegate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QHttpThreadDelegate::cacheKey
    address = self.uglySide.call('ritual_get_19QHttpThreadDelegate8cacheKey')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @httpReply.GET
  def _getHttpReply(self) -> Optional[QHttpNetworkReply]:
    """
    Reads Qt's data member 'QHttpNetworkReply *
    QHttpThreadDelegate::httpReply'.
    """
    #  reads the data member QHttpNetworkReply *
    #      QHttpThreadDelegate::httpReply
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate9httpReply',
    )
    from . import QHttpNetworkReply
    return QHttpNetworkReply._cuteAt(address)

  @notifiedFinished.GET
  def _getNotifiedFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpThreadDelegate::notifiedFinished'.
    """
    #  reads the data member bool QHttpThreadDelegate::notifiedFinished
    return self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate16notifiedFinished',
    )

  @synchronousRequestLoop.GET
  def _getSynchronousRequestLoop(self) -> Optional[QEventLoop]:
    """
    Reads Qt's data member 'QEventLoop *
    QHttpThreadDelegate::synchronousRequestLoop'.
    """
    #  reads the data member QEventLoop *
    #      QHttpThreadDelegate::synchronousRequestLoop
    address = self.uglySide.call(
        'ritual_get_19QHttpThreadDelegate22synchronousRequestLoop',
    )
    from ..QtCore import QEventLoop
    return QEventLoop._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QHttpThreadDelegate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHttpThreadDelegate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QHttpThreadDelegate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ssl.SET
  def _setSsl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpThreadDelegate::ssl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ssl', value, bool)
    #  writes the data member bool QHttpThreadDelegate::ssl
    self.uglySide.call('ritual_set_19QHttpThreadDelegate3ssl', value)

  @httpRequest.SET
  def _setHttpRequest(self, value: QHttpNetworkRequest) -> None:
    """
    Writes Qt's data member 'QHttpNetworkRequest
    QHttpThreadDelegate::httpRequest'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpNetworkRequest
    if not isinstance(value, QHttpNetworkRequest):
      raise TypeException('httpRequest', value, QHttpNetworkRequest)
    #  writes the data member QHttpNetworkRequest
    #      QHttpThreadDelegate::httpRequest
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate11httpRequest',
        self._valueOf(value),
    )

  @downloadBufferMaximumSize.SET
  def _setDownloadBufferMaximumSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpThreadDelegate::downloadBufferMaximumSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloadBufferMaximumSize', value, int)
    #  writes the data member qint64
    #      QHttpThreadDelegate::downloadBufferMaximumSize
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate25downloadBufferMaximumSize', value,
    )

  @readBufferMaxSize.SET
  def _setReadBufferMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpThreadDelegate::readBufferMaxSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferMaxSize', value, int)
    #  writes the data member qint64 QHttpThreadDelegate::readBufferMaxSize
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate17readBufferMaxSize', value,
    )

  @bytesEmitted.SET
  def _setBytesEmitted(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpThreadDelegate::bytesEmitted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesEmitted', value, int)
    #  writes the data member qint64 QHttpThreadDelegate::bytesEmitted
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate12bytesEmitted', value,
    )

  @cacheProxy.SET
  def _setCacheProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy QHttpThreadDelegate::cacheProxy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('cacheProxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy QHttpThreadDelegate::cacheProxy
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate10cacheProxy', self._valueOf(value),
    )

  @transparentProxy.SET
  def _setTransparentProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QHttpThreadDelegate::transparentProxy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('transparentProxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QHttpThreadDelegate::transparentProxy
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate16transparentProxy',
        self._valueOf(value),
    )

  @synchronous.SET
  def _setSynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpThreadDelegate::synchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('synchronous', value, bool)
    #  writes the data member bool QHttpThreadDelegate::synchronous
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate11synchronous', value,
    )

  @synchronousDownloadData.SET
  def _setSynchronousDownloadData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QHttpThreadDelegate::synchronousDownloadData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('synchronousDownloadData', value, QByteArray)
    #  writes the data member QByteArray
    #      QHttpThreadDelegate::synchronousDownloadData
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate23synchronousDownloadData',
        self._valueOf(value),
    )

  @incomingHeaders.SET
  def _setIncomingHeaders(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders
    QHttpThreadDelegate::incomingHeaders'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('incomingHeaders', value, QHttpHeaders)
    #  writes the data member QHttpHeaders
    #      QHttpThreadDelegate::incomingHeaders
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate15incomingHeaders',
        self._valueOf(value),
    )

  @incomingStatusCode.SET
  def _setIncomingStatusCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpThreadDelegate::incomingStatusCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('incomingStatusCode', value, int)
    #  writes the data member int QHttpThreadDelegate::incomingStatusCode
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate18incomingStatusCode', value,
    )

  @incomingReasonPhrase.SET
  def _setIncomingReasonPhrase(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpThreadDelegate::incomingReasonPhrase'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('incomingReasonPhrase', value, str)
    #  writes the data member QString
    #      QHttpThreadDelegate::incomingReasonPhrase
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate20incomingReasonPhrase', value,
    )

  @isPipeliningUsed.SET
  def _setIsPipeliningUsed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpThreadDelegate::isPipeliningUsed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isPipeliningUsed', value, bool)
    #  writes the data member bool QHttpThreadDelegate::isPipeliningUsed
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate16isPipeliningUsed', value,
    )

  @isHttp2Used.SET
  def _setIsHttp2Used(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpThreadDelegate::isHttp2Used'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isHttp2Used', value, bool)
    #  writes the data member bool QHttpThreadDelegate::isHttp2Used
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate11isHttp2Used', value,
    )

  @isCompressed.SET
  def _setIsCompressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpThreadDelegate::isCompressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isCompressed', value, bool)
    #  writes the data member bool QHttpThreadDelegate::isCompressed
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate12isCompressed', value,
    )

  @incomingContentLength.SET
  def _setIncomingContentLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpThreadDelegate::incomingContentLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('incomingContentLength', value, int)
    #  writes the data member qint64
    #      QHttpThreadDelegate::incomingContentLength
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate21incomingContentLength', value,
    )

  @removedContentLength.SET
  def _setRemovedContentLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpThreadDelegate::removedContentLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('removedContentLength', value, int)
    #  writes the data member qint64
    #      QHttpThreadDelegate::removedContentLength
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate20removedContentLength', value,
    )

  @incomingErrorCode.SET
  def _setIncomingErrorCode(self, value: QNetworkReply.NetworkError) -> None:
    """
    Writes Qt's data member 'QNetworkReply::NetworkError
    QHttpThreadDelegate::incomingErrorCode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkReply.NetworkError):
      raise TypeException(
          'incomingErrorCode', value, QNetworkReply.NetworkError)
    #  writes the data member QNetworkReply::NetworkError
    #      QHttpThreadDelegate::incomingErrorCode
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate17incomingErrorCode', value.value,
    )

  @incomingErrorDetail.SET
  def _setIncomingErrorDetail(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpThreadDelegate::incomingErrorDetail'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('incomingErrorDetail', value, str)
    #  writes the data member QString
    #      QHttpThreadDelegate::incomingErrorDetail
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate19incomingErrorDetail', value,
    )

  @http1Parameters.SET
  def _setHttp1Parameters(self, value: QHttp1Configuration) -> None:
    """
    Writes Qt's data member 'QHttp1Configuration
    QHttpThreadDelegate::http1Parameters'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttp1Configuration
    if not isinstance(value, QHttp1Configuration):
      raise TypeException('http1Parameters', value, QHttp1Configuration)
    #  writes the data member QHttp1Configuration
    #      QHttpThreadDelegate::http1Parameters
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate15http1Parameters',
        self._valueOf(value),
    )

  @http2Parameters.SET
  def _setHttp2Parameters(self, value: QHttp2Configuration) -> None:
    """
    Writes Qt's data member 'QHttp2Configuration
    QHttpThreadDelegate::http2Parameters'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttp2Configuration
    if not isinstance(value, QHttp2Configuration):
      raise TypeException('http2Parameters', value, QHttp2Configuration)
    #  writes the data member QHttp2Configuration
    #      QHttpThreadDelegate::http2Parameters
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate15http2Parameters',
        self._valueOf(value),
    )

  @tcpKeepAliveParameters.SET
  def _setTcpKeepAliveParameters(
      self,
      value: QTcpKeepAliveConfiguration,
  ) -> None:
    """
    Writes Qt's data member 'QTcpKeepAliveConfiguration
    QHttpThreadDelegate::tcpKeepAliveParameters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QTcpKeepAliveConfiguration
    if not isinstance(value, QTcpKeepAliveConfiguration):
      raise TypeException(
          'tcpKeepAliveParameters', value, QTcpKeepAliveConfiguration)
    #  writes the data member QTcpKeepAliveConfiguration
    #      QHttpThreadDelegate::tcpKeepAliveParameters
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate22tcpKeepAliveParameters',
        self._valueOf(value),
    )

  @cacheKey.SET
  def _setCacheKey(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpThreadDelegate::cacheKey'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('cacheKey', value, QByteArray)
    #  writes the data member QByteArray QHttpThreadDelegate::cacheKey
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate8cacheKey', self._valueOf(value),
    )

  @httpReply.SET
  def _setHttpReply(self, value: QHttpNetworkReply) -> None:
    """
    Writes Qt's data member 'QHttpNetworkReply *
    QHttpThreadDelegate::httpReply'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpNetworkReply
    if not isinstance(value, (QHttpNetworkReply, NoneType)):
      raise TypeException('httpReply', value, QHttpNetworkReply, NoneType)
    #  writes the data member QHttpNetworkReply *
    #      QHttpThreadDelegate::httpReply
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate9httpReply', self._addressOf(value),
    )

  @notifiedFinished.SET
  def _setNotifiedFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpThreadDelegate::notifiedFinished'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('notifiedFinished', value, bool)
    #  writes the data member bool QHttpThreadDelegate::notifiedFinished
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate16notifiedFinished', value,
    )

  @synchronousRequestLoop.SET
  def _setSynchronousRequestLoop(self, value: QEventLoop) -> None:
    """
    Writes Qt's data member 'QEventLoop *
    QHttpThreadDelegate::synchronousRequestLoop'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QEventLoop
    if not isinstance(value, (QEventLoop, NoneType)):
      raise TypeException(
          'synchronousRequestLoop', value, QEventLoop, NoneType)
    #  writes the data member QEventLoop *
    #      QHttpThreadDelegate::synchronousRequestLoop
    self.uglySide.call(
        'ritual_set_19QHttpThreadDelegate22synchronousRequestLoop',
        self._addressOf(value),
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
    Qt's 'QHttpThreadDelegate::QHttpThreadDelegate(QObject *parent)': leans
    on 'QHttpThreadDelegate::connections', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpThreadDelegate.__init__' has no cute function yet. Qt's "
        "'QHttpThreadDelegate::QHttpThreadDelegate(QObject *parent)': leans "
        "on 'QHttpThreadDelegate::connections', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(QHttpNetworkRequest, QAuthenticator)
  @overload(QHttpNetworkRequest, NoneType)
  def authenticationRequired(
      self,
      request: QHttpNetworkRequest,
      a1: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::authenticationRequired(const
    QHttpNetworkRequest &request, QAuthenticator *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#authenticationRequired

    Parameters
    ----------

    request : QHttpNetworkRequest
      Passed on as a value: Qt reads the C++ QHttpNetworkRequest, which stays
      Python's own.

    a1 : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::authenticationRequired(const
    #      QHttpNetworkRequest &request, QAuthenticator *a1)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate22authenticationRequiredERK19QHttpNe'
        'tworkRequestP14QAuthenticator',
        self._valueOf(request), self._addressOf(a1),
    )

  @overload(QNetworkProxy, QAuthenticator)
  @overload(QNetworkProxy, NoneType)
  def proxyAuthenticationRequired(
      self,
      proxy: QNetworkProxy,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::proxyAuthenticationRequired(const
    QNetworkProxy &a0, QAuthenticator *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html

    Parameters
    ----------

    proxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::proxyAuthenticationRequired(const
    #      QNetworkProxy &a0, QAuthenticator *a1)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate27proxyAuthenticationRequiredERK13QN'
        'etworkProxyP14QAuthenticator',
        self._valueOf(proxy), self._addressOf(authenticator),
    )

  def encrypted(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::encrypted()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpthreaddelegate.html#encrypted
    """
    #  void QHttpThreadDelegate::encrypted()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate9encryptedEv')

  @overload(QList[QSslError], int)
  @overload(QList[QSslError], NoneType)
  def sslErrors(self, a0: QList[QSslError], a2: Optional[int]) -> bool:
    """
    Calls Qt's 'void QHttpThreadDelegate::sslErrors(const QList<QSslError>
    &a0, bool *a1, QList<QSslError> *a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpthreaddelegate.html#sslErrors

    Parameters
    ----------

    a0 : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    a2 : Optional[int]
      The address of a 'QList<QSslError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    bool
      What Qt left in 'a1', in that order.
    """
    #  void QHttpThreadDelegate::sslErrors(const QList<QSslError> &a0, bool
    #      *a1, QList<QSslError> *a2)
    a1 = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate9sslErrorsERK5QListI9QSslErrorEPbPS2'
        '_',
        self._valueOf(a0), ctypes.addressof(a1), a2,
    )
    return a1.value

  @overload(QSslConfiguration)
  def sslConfigurationChanged(self, a0: QSslConfiguration) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::sslConfigurationChanged(const
    QSslConfiguration &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#sslConfigurationChanged

    Parameters
    ----------

    a0 : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  void QHttpThreadDelegate::sslConfigurationChanged(const
    #      QSslConfiguration &a0)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate23sslConfigurationChangedERK17QSslCo'
        'nfiguration',
        self._valueOf(a0),
    )

  @overload(QSslPreSharedKeyAuthenticator)
  @overload(NoneType)
  def preSharedKeyAuthenticationRequired(
      self,
      a0: Optional[QSslPreSharedKeyAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::preSharedKeyAuthenticationRequired(
    QSslPreSharedKeyAuthenticator *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html

    Parameters
    ----------

    a0 : Optional[QSslPreSharedKeyAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::preSharedKeyAuthenticationRequired(
    #      QSslPreSharedKeyAuthenticator *a0)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate34preSharedKeyAuthenticationRequired'
        'EP29QSslPreSharedKeyAuthenticator',
        self._addressOf(a0),
    )

  def socketStartedConnecting(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::socketStartedConnecting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#socketStartedConnecting
    """
    #  void QHttpThreadDelegate::socketStartedConnecting()
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate23socketStartedConnectingEv',
    )

  def requestSent(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::requestSent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#requestSent
    """
    #  void QHttpThreadDelegate::requestSent()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate11requestSentEv')

  @overload(int, int)
  def downloadProgress(self, a0: int, a1: int) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::downloadProgress(qint64 a0, qint64
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#downloadProgress

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    a1 : int
      Passed on as it is.
    """
    #  void QHttpThreadDelegate::downloadProgress(qint64 a0, qint64 a1)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate16downloadProgressExx', a0, a1,
    )

  @overload(QByteArray)
  def downloadData(self, a0: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::downloadData(const QByteArray
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#downloadData

    Parameters
    ----------

    a0 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpThreadDelegate::downloadData(const QByteArray &a0)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate12downloadDataERK10QByteArray',
        self._valueOf(a0),
    )

  @overload(QNetworkReply.NetworkError, str)
  def error(self, code: QNetworkReply.NetworkError, a1: str) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::error(QNetworkReply::NetworkError
    a0, const QString &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpthreaddelegate.html#error

    Parameters
    ----------

    code : QNetworkReply.NetworkError
      Passed on as its number.

    a1 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHttpThreadDelegate::error(QNetworkReply::NetworkError a0, const
    #      QString &a1)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate5errorEN13QNetworkReply12NetworkErro'
        'rERK7QString',
        code.value, a1,
    )

  def downloadFinished(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::downloadFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#downloadFinished
    """
    #  void QHttpThreadDelegate::downloadFinished()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate16downloadFinishedEv')

  @overload(QUrl, int, int)
  def redirected(
      self,
      url: QUrl,
      httpStatus: int,
      maxRedirectsRemainig: int,
  ) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::redirected(const QUrl &url, int
    httpStatus, int maxRedirectsRemainig)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#redirected

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    httpStatus : int
      Passed on as it is.

    maxRedirectsRemainig : int
      Passed on as it is.
    """
    #  void QHttpThreadDelegate::redirected(const QUrl &url, int httpStatus,
    #      int maxRedirectsRemainig)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate10redirectedERK4QUrlii',
        self._valueOf(url), httpStatus, maxRedirectsRemainig,
    )

  def startRequest(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::startRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#startRequest
    """
    #  void QHttpThreadDelegate::startRequest()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate12startRequestEv')

  def abortRequest(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::abortRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#abortRequest
    """
    #  void QHttpThreadDelegate::abortRequest()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate12abortRequestEv')

  @overload(int)
  def readBufferSizeChanged(self, size: int) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::readBufferSizeChanged(qint64
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#readBufferSizeChanged

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QHttpThreadDelegate::readBufferSizeChanged(qint64 size)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate21readBufferSizeChangedEx', size,
    )

  @overload(int)
  def readBufferFreed(self, size: int) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::readBufferFreed(qint64 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#readBufferFreed

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QHttpThreadDelegate::readBufferFreed(qint64 size)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate15readBufferFreedEx', size,
    )

  def startRequestSynchronously(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::startRequestSynchronously()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#startRequestSynchronously
    """
    #  void QHttpThreadDelegate::startRequestSynchronously()
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate25startRequestSynchronouslyEv',
    )

  def readyReadSlot(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::readyReadSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#readyReadSlot
    """
    #  void QHttpThreadDelegate::readyReadSlot()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate13readyReadSlotEv')

  def finishedSlot(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::finishedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#finishedSlot
    """
    #  void QHttpThreadDelegate::finishedSlot()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate12finishedSlotEv')

  @overload(QNetworkReply.NetworkError)
  @overload(QNetworkReply.NetworkError, str)
  def finishedWithErrorSlot(
      self,
      errorCode: QNetworkReply.NetworkError,
      detail: str = '',
  ) -> None:
    """
    Calls Qt's 'void
    QHttpThreadDelegate::finishedWithErrorSlot(QNetworkReply::NetworkError
    errorCode, const QString &detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#finishedWithErrorSlot

    Parameters
    ----------

    errorCode : QNetworkReply.NetworkError
      Passed on as its number.

    detail : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QHttpThreadDelegate::finishedWithErrorSlot(QNetworkReply::
    #      NetworkError errorCode, const QString &detail)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate21finishedWithErrorSlotEN13QNetworkR'
        'eply12NetworkErrorERK7QString',
        errorCode.value, detail,
    )

  def synchronousFinishedSlot(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::synchronousFinishedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#synchronousFinishedSlot
    """
    #  void QHttpThreadDelegate::synchronousFinishedSlot()
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate23synchronousFinishedSlotEv',
    )

  @overload(QNetworkReply.NetworkError)
  @overload(QNetworkReply.NetworkError, str)
  def synchronousFinishedWithErrorSlot(
      self,
      errorCode: QNetworkReply.NetworkError,
      detail: str = '',
  ) -> None:
    """
    Calls Qt's 'void
    QHttpThreadDelegate::synchronousFinishedWithErrorSlot(QNetworkReply::
    NetworkError errorCode, const QString &detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html

    Parameters
    ----------

    errorCode : QNetworkReply.NetworkError
      Passed on as its number.

    detail : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QHttpThreadDelegate::synchronousFinishedWithErrorSlot(
    #      QNetworkReply::NetworkError errorCode, const QString &detail)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate32synchronousFinishedWithErrorSlotEN'
        '13QNetworkReply12NetworkErrorERK7QString',
        errorCode.value, detail,
    )

  def headerChangedSlot(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::headerChangedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#headerChangedSlot
    """
    #  void QHttpThreadDelegate::headerChangedSlot()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate17headerChangedSlotEv')

  def synchronousHeaderChangedSlot(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::synchronousHeaderChangedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html
    """
    #  void QHttpThreadDelegate::synchronousHeaderChangedSlot()
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate28synchronousHeaderChangedSlotEv',
    )

  @overload(int, int)
  def dataReadProgressSlot(self, done: int, total: int) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::dataReadProgressSlot(qint64 done,
    qint64 total)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#dataReadProgressSlot

    Parameters
    ----------

    done : int
      Passed on as it is.

    total : int
      Passed on as it is.
    """
    #  void QHttpThreadDelegate::dataReadProgressSlot(qint64 done, qint64
    #      total)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate20dataReadProgressSlotExx',
        done, total,
    )

  @overload(QHttpNetworkRequest, QAuthenticator)
  @overload(QHttpNetworkRequest, NoneType)
  def cacheCredentialsSlot(
      self,
      request: QHttpNetworkRequest,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::cacheCredentialsSlot(const
    QHttpNetworkRequest &request, QAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#cacheCredentialsSlot

    Parameters
    ----------

    request : QHttpNetworkRequest
      Passed on as a value: Qt reads the C++ QHttpNetworkRequest, which stays
      Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::cacheCredentialsSlot(const
    #      QHttpNetworkRequest &request, QAuthenticator *authenticator)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate20cacheCredentialsSlotERK19QHttpNetw'
        'orkRequestP14QAuthenticator',
        self._valueOf(request), self._addressOf(authenticator),
    )

  def encryptedSlot(self) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::encryptedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#encryptedSlot
    """
    #  void QHttpThreadDelegate::encryptedSlot()
    self.uglySide.call('ritual_ZN19QHttpThreadDelegate13encryptedSlotEv')

  @overload(QList[QSslError])
  def sslErrorsSlot(self, errors: QList[QSslError]) -> None:
    """
    Calls Qt's 'void QHttpThreadDelegate::sslErrorsSlot(const
    QList<QSslError> &errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html#sslErrorsSlot

    Parameters
    ----------

    errors : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QHttpThreadDelegate::sslErrorsSlot(const QList<QSslError>
    #      &errors)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate13sslErrorsSlotERK5QListI9QSslErrorE',
        self._valueOf(errors),
    )

  @overload(QSslPreSharedKeyAuthenticator)
  @overload(NoneType)
  def preSharedKeyAuthenticationRequiredSlot(
      self,
      authenticator: Optional[QSslPreSharedKeyAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QHttpThreadDelegate::preSharedKeyAuthenticationRequiredSlot(
    QSslPreSharedKeyAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html

    Parameters
    ----------

    authenticator : Optional[QSslPreSharedKeyAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::preSharedKeyAuthenticationRequiredSlot(
    #      QSslPreSharedKeyAuthenticator *authenticator)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate38preSharedKeyAuthenticationRequired'
        'SlotEP29QSslPreSharedKeyAuthenticator',
        self._addressOf(authenticator),
    )

  @overload(QHttpNetworkRequest, QAuthenticator)
  @overload(QHttpNetworkRequest, NoneType)
  def synchronousAuthenticationRequiredSlot(
      self,
      request: QHttpNetworkRequest,
      a: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QHttpThreadDelegate::synchronousAuthenticationRequiredSlot(const
    QHttpNetworkRequest &request, QAuthenticator *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html

    Parameters
    ----------

    request : QHttpNetworkRequest
      Passed on as a value: Qt reads the C++ QHttpNetworkRequest, which stays
      Python's own.

    a : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::synchronousAuthenticationRequiredSlot(const
    #      QHttpNetworkRequest &request, QAuthenticator *a1)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate37synchronousAuthenticationRequiredS'
        'lotERK19QHttpNetworkRequestP14QAuthenticator',
        self._valueOf(request), self._addressOf(a),
    )

  @overload(QNetworkProxy, QAuthenticator)
  @overload(QNetworkProxy, NoneType)
  def synchronousProxyAuthenticationRequiredSlot(
      self,
      p: QNetworkProxy,
      a: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QHttpThreadDelegate::synchronousProxyAuthenticationRequiredSlot(const
    QNetworkProxy &a0, QAuthenticator *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpthreaddelegate.html

    Parameters
    ----------

    p : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    a : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpThreadDelegate::synchronousProxyAuthenticationRequiredSlot(
    #      const QNetworkProxy &a0, QAuthenticator *a1)
    self.uglySide.call(
        'ritual_ZN19QHttpThreadDelegate42synchronousProxyAuthenticationRequ'
        'iredSlotERK13QNetworkProxyP14QAuthenticator',
        self._valueOf(p), self._addressOf(a),
    )

  @staticmethod
  def downloadMetaData(*__, **_) -> Never:
    """
    Qt's 'void QHttpThreadDelegate::downloadMetaData(const QHttpHeaders &a0,
    int a1, const QString &a2, bool a3, QSharedPointer<char> a4, qint64 a5,
    qint64 a6, bool a7, bool a8)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QHttpThreadDelegate.downloadMetaData' has no cute function yet. "
        "Qt's 'void QHttpThreadDelegate::downloadMetaData(const "
        "QHttpHeaders &a0, int a1, const QString &a2, bool a3, "
        "QSharedPointer<char> a4, qint64 a5, qint64 a6, bool a7, bool a8)': "
        "takes a type Python has no way to hand over yet.")
