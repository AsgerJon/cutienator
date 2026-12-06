"""
QNetworkReplyHttpImplPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkreplyhttpimpl_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkReplyHttpImplPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QHttpNetworkRequest, QNetworkAccessManager, QNetworkReply
from . import QNetworkReplyPrivate, QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QNonContiguousByteDevice, QUrl
  from . import QNetworkReplyHttpImpl, QSslConfiguration, QSslError
  from . import QSslPreSharedKeyAuthenticator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSslConfiguration = WAIT['QSslConfiguration']
  QSslError = WAIT['QSslError']
  QSslPreSharedKeyAuthenticator = WAIT['QSslPreSharedKeyAuthenticator']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkReplyHttpImplPrivate(QNetworkReplyPrivate):
  """
  The cute side of Qt's QNetworkReplyHttpImplPrivate: a plain Python object
  standing in front of one C++ QNetworkReplyHttpImplPrivate.

  It is built on the cute 'QNetworkReplyPrivate', as Qt's
  QNetworkReplyHttpImplPrivate is built on Qt's QNetworkReplyPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkReplyHttpImplPrivate that has a ritual and
  that Python can call so far, 32 names in all: 'convert',
  '_q_bufferOutgoingData', '_q_bufferOutgoingDataFinished',
  '_q_cacheSaveDeviceAboutToClose', '_q_finished', 'finished', 'error',
  '_q_error', '_q_metaDataChanged', 'checkForRedirect',
  'maybeDropUploadDevice', 'createUploadByteDevice', 'createCache',
  'completeCacheSave', 'setCachingEnabled', 'isCachingEnabled',
  'isCachingAllowed', 'canResume', 'setResumeOffset', 'invalidateCache',
  'getRedirectOperation', 'createRedirectRequest', 'isHttpRedirectResponse',
  'replyFinished', 'httpError', 'replyEncrypted', 'replySslErrors',
  'replySslConfigurationChanged',
  'replyPreSharedKeyAuthenticationRequiredSlot', 'resetUploadDataSlot',
  'sentUploadDataSlot', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QNetworkReplyHttpImplPrivate that
  Python can read are attributes, 32 in all: 'manager', 'managerPrivate',
  'httpRequest', 'synchronous', 'state', 'statusCode', 'reasonPhrase',
  'uploadByteDevice', 'uploadByteDevicePosition', 'uploadDeviceChoking',
  'outgoingData', 'outgoingDataBuffer', 'bytesUploaded', 'cacheLoadDevice',
  'loadingFromCache', 'cacheSaveDevice', 'cacheEnabled',
  'urlForLastAuthentication', 'lastProxyAuthentication', 'resumeOffset',
  'bytesDownloaded', 'bytesBuffered', 'lastReadyReadEmittedSize',
  'transferTimeout', 'downloadBufferReadPosition',
  'downloadBufferCurrentSize', 'downloadZerocopyBuffer',
  'pendingDownloadDataEmissions', 'pendingDownloadProgressEmissions',
  'pendingIgnoreAllSslErrors', 'pendingIgnoreSslErrorsList',
  'redirectRequest'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkReplyHttpImplPrivate::~QNetworkReplyHttpImplPrivate()': the
    destructor: Python never removes a C++ QNetworkReplyHttpImplPrivate.
  - Qt's 'const QNetworkReplyHttpImpl *QNetworkReplyHttpImplPrivate::q_func()
    const': takes in Python what 'QNetworkReplyHttpImpl
    *QNetworkReplyHttpImplPrivate::q_func()' takes.
  - Qt's 'writes the data member std::shared_ptr<QNonContiguousByteDevice>
    QNetworkReplyHttpImplPrivate::uploadByteDevice': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QRingBuffer>
    QNetworkReplyHttpImplPrivate::outgoingDataBuffer': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member char *
    QNetworkReplyHttpImplPrivate::downloadZerocopyBuffer': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QAtomicInt>
    QNetworkReplyHttpImplPrivate::pendingDownloadDataEmissions': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QAtomicInt>
    QNetworkReplyHttpImplPrivate::pendingDownloadProgressEmissions': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  19 of the 54 functions Qt declares: 4 leans on 'QHttpThreadDelegate; 4
  leans on 'QNetworkReplyPrivate; 3 leans on 'QNetworkHeadersPrivate; 3 leans
  on 'QNetworkReplyHttpImpl; 2 Qt's library has no name for it, and its code
  in Qt's source does not compile apart from its file; 2 leans on
  'QNetworkAccessCache; 1 leans on 'QNetworkReplyHttpImplPrivate.

  What to expect
  --------------

  - The C++ QNetworkReplyHttpImplPrivate is created at the first use, not by
    'QNetworkReplyHttpImplPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkReplyHttpImplPrivate.
  - Each name of Qt's QNetworkReplyHttpImplPrivate that has no cute function
    yet, '_q_cacheLoadReadyRead', '_q_startOperation', '_q_transferTimedOut',
    'emitReplyUploadProgress', 'fetchCacheMetaData', 'followRedirect',
    'httpAuthenticationRequired', 'initCacheSaveDevice',
    'loadFromCacheIfAllowed', 'onRedirected', 'postRequest',
    'proxyAuthenticationRequired', 'replyDownloadData',
    'replyDownloadMetaData', 'replyDownloadProgressSlot',
    'sendCacheContents', 'setupTransferTimeout',
    'uploadByteDeviceReadyReadSlot', 'wantUploadDataSlot', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QNetworkRequest.Priority)
  def convert(
      prio: QNetworkRequest.Priority,
  ) -> QHttpNetworkRequest.Priority:
    """
    Calls Qt's 'QHttpNetworkRequest::Priority
    QNetworkReplyHttpImplPrivate::convert(QNetworkRequest::Priority prio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#convert

    Parameters
    ----------

    prio : QNetworkRequest.Priority
      Passed on as its number.

    Returns
    -------

    QHttpNetworkRequest.Priority
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QHttpNetworkRequest.Priority(number)' gives.
    """
    #  QHttpNetworkRequest::Priority
    #      QNetworkReplyHttpImplPrivate::convert(QNetworkRequest::Priority
    #      prio)
    return QHttpNetworkRequest.Priority(Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN28QNetworkReplyHttpImplPrivate7convertEN15QNetworkRequest'
        '8PriorityE',
        prio.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkReplyHttpImplPrivate'

  #  A C++ QNetworkReplyHttpImplPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkReplyHttpImplPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkReplyHttpImplPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  manager = Field()
  managerPrivate = Field()
  httpRequest = Field()
  synchronous = Field()
  state = Field()
  statusCode = Field()
  reasonPhrase = Field()
  uploadByteDevice = Field()
  uploadByteDevicePosition = Field()
  uploadDeviceChoking = Field()
  outgoingData = Field()
  outgoingDataBuffer = Field()
  bytesUploaded = Field()
  cacheLoadDevice = Field()
  loadingFromCache = Field()
  cacheSaveDevice = Field()
  cacheEnabled = Field()
  urlForLastAuthentication = Field()
  lastProxyAuthentication = Field()
  resumeOffset = Field()
  bytesDownloaded = Field()
  bytesBuffered = Field()
  lastReadyReadEmittedSize = Field()
  transferTimeout = Field()
  downloadBufferReadPosition = Field()
  downloadBufferCurrentSize = Field()
  downloadZerocopyBuffer = Field()
  pendingDownloadDataEmissions = Field()
  pendingDownloadProgressEmissions = Field()
  pendingIgnoreAllSslErrors = Field()
  pendingIgnoreSslErrorsList = Field()
  redirectRequest = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @manager.GET
  def _getManager(self) -> Optional[QNetworkAccessManager]:
    """
    Reads Qt's data member 'QNetworkAccessManager *
    QNetworkReplyHttpImplPrivate::manager'.
    """
    #  reads the data member QNetworkAccessManager *
    #      QNetworkReplyHttpImplPrivate::manager
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate7manager',
    )
    return QNetworkAccessManager._cuteAt(address)

  @managerPrivate.GET
  def _getManagerPrivate(self) -> Optional[QNetworkAccessManagerPrivate]:
    """
    Reads Qt's data member 'QNetworkAccessManagerPrivate *
    QNetworkReplyHttpImplPrivate::managerPrivate'.
    """
    #  reads the data member QNetworkAccessManagerPrivate *
    #      QNetworkReplyHttpImplPrivate::managerPrivate
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate14managerPrivate',
    )
    from . import QNetworkAccessManagerPrivate
    return QNetworkAccessManagerPrivate._cuteAt(address)

  @httpRequest.GET
  def _getHttpRequest(self) -> QHttpNetworkRequest:
    """
    Reads Qt's data member 'QHttpNetworkRequest
    QNetworkReplyHttpImplPrivate::httpRequest' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkReplyHttpImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHttpNetworkRequest
    #      QNetworkReplyHttpImplPrivate::httpRequest
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate11httpRequest',
    )
    return QHttpNetworkRequest._cuteInside(address, self)

  @synchronous.GET
  def _getSynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkReplyHttpImplPrivate::synchronous'.
    """
    #  reads the data member bool QNetworkReplyHttpImplPrivate::synchronous
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate11synchronous',
    )

  @state.GET
  def _getState(self) -> QNetworkReplyPrivate.State:
    """
    Reads Qt's data member 'QNetworkReplyPrivate::State
    QNetworkReplyHttpImplPrivate::state'.
    """
    #  reads the data member State QNetworkReplyHttpImplPrivate::state
    return QNetworkReplyPrivate.State(self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate5state',
    ))

  @statusCode.GET
  def _getStatusCode(self) -> int:
    """
    Reads Qt's data member 'int QNetworkReplyHttpImplPrivate::statusCode'.
    """
    #  reads the data member int QNetworkReplyHttpImplPrivate::statusCode
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate10statusCode',
    )

  @reasonPhrase.GET
  def _getReasonPhrase(self) -> str:
    """
    Reads Qt's data member 'QString
    QNetworkReplyHttpImplPrivate::reasonPhrase'.
    """
    #  reads the data member QString
    #      QNetworkReplyHttpImplPrivate::reasonPhrase
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate12reasonPhrase',
    )

  @uploadByteDevice.GET
  def _getUploadByteDevice(self) -> Optional[QNonContiguousByteDevice]:
    """
    Reads Qt's data member 'std::shared_ptr<QNonContiguousByteDevice>
    QNetworkReplyHttpImplPrivate::uploadByteDevice'.
    """
    #  reads the data member std::shared_ptr<QNonContiguousByteDevice>
    #      QNetworkReplyHttpImplPrivate::uploadByteDevice
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate16uploadByteDevice',
    )
    from ..QtCore import QNonContiguousByteDevice
    return QNonContiguousByteDevice._cuteShared(
        address,
        'QtNetwork',
        'QNetworkReplyHttpImplPrivate__ssp_QNonContiguousByteDevice')

  @uploadByteDevicePosition.GET
  def _getUploadByteDevicePosition(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::uploadByteDevicePosition'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::uploadByteDevicePosition
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate24uploadByteDevicePositio'
        'n',
    )

  @uploadDeviceChoking.GET
  def _getUploadDeviceChoking(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::uploadDeviceChoking'.
    """
    #  reads the data member bool
    #      QNetworkReplyHttpImplPrivate::uploadDeviceChoking
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate19uploadDeviceChoking',
    )

  @outgoingData.GET
  def _getOutgoingData(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNetworkReplyHttpImplPrivate::outgoingData'.
    """
    #  reads the data member QIODevice *
    #      QNetworkReplyHttpImplPrivate::outgoingData
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate12outgoingData',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @outgoingDataBuffer.GET
  def _getOutgoingDataBuffer(self) -> Optional[QRingBuffer]:
    """
    Reads Qt's data member 'std::shared_ptr<QRingBuffer>
    QNetworkReplyHttpImplPrivate::outgoingDataBuffer'.
    """
    #  reads the data member std::shared_ptr<QRingBuffer>
    #      QNetworkReplyHttpImplPrivate::outgoingDataBuffer
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate18outgoingDataBuffer',
    )
    from ..QtCore import QRingBuffer
    return QRingBuffer._cuteShared(
        address,
        'QtNetwork',
        'QNetworkReplyHttpImplPrivate__ssp_QRingBuffer')

  @bytesUploaded.GET
  def _getBytesUploaded(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::bytesUploaded'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::bytesUploaded
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate13bytesUploaded',
    )

  @cacheLoadDevice.GET
  def _getCacheLoadDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNetworkReplyHttpImplPrivate::cacheLoadDevice'.
    """
    #  reads the data member QIODevice *
    #      QNetworkReplyHttpImplPrivate::cacheLoadDevice
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate15cacheLoadDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @loadingFromCache.GET
  def _getLoadingFromCache(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::loadingFromCache'.
    """
    #  reads the data member bool
    #      QNetworkReplyHttpImplPrivate::loadingFromCache
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate16loadingFromCache',
    )

  @cacheSaveDevice.GET
  def _getCacheSaveDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNetworkReplyHttpImplPrivate::cacheSaveDevice'.
    """
    #  reads the data member QIODevice *
    #      QNetworkReplyHttpImplPrivate::cacheSaveDevice
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate15cacheSaveDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @cacheEnabled.GET
  def _getCacheEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkReplyHttpImplPrivate::cacheEnabled'.
    """
    #  reads the data member bool QNetworkReplyHttpImplPrivate::cacheEnabled
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate12cacheEnabled',
    )

  @urlForLastAuthentication.GET
  def _getUrlForLastAuthentication(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QNetworkReplyHttpImplPrivate::urlForLastAuthentication' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNetworkReplyHttpImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl
    #      QNetworkReplyHttpImplPrivate::urlForLastAuthentication
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate24urlForLastAuthenticatio'
        'n',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @lastProxyAuthentication.GET
  def _getLastProxyAuthentication(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QNetworkReplyHttpImplPrivate::lastProxyAuthentication' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNetworkReplyHttpImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkProxy
    #      QNetworkReplyHttpImplPrivate::lastProxyAuthentication
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate23lastProxyAuthentication',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @resumeOffset.GET
  def _getResumeOffset(self) -> int:
    """
    Reads Qt's data member 'quint64
    QNetworkReplyHttpImplPrivate::resumeOffset'.
    """
    #  reads the data member quint64
    #      QNetworkReplyHttpImplPrivate::resumeOffset
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate12resumeOffset',
    )

  @bytesDownloaded.GET
  def _getBytesDownloaded(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::bytesDownloaded'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::bytesDownloaded
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate15bytesDownloaded',
    )

  @bytesBuffered.GET
  def _getBytesBuffered(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::bytesBuffered'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::bytesBuffered
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate13bytesBuffered',
    )

  @lastReadyReadEmittedSize.GET
  def _getLastReadyReadEmittedSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::lastReadyReadEmittedSize'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::lastReadyReadEmittedSize
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate24lastReadyReadEmittedSiz'
        'e',
    )

  @transferTimeout.GET
  def _getTransferTimeout(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QNetworkReplyHttpImplPrivate::transferTimeout'.
    """
    #  reads the data member QTimer *
    #      QNetworkReplyHttpImplPrivate::transferTimeout
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate15transferTimeout',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @downloadBufferReadPosition.GET
  def _getDownloadBufferReadPosition(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::downloadBufferReadPosition'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::downloadBufferReadPosition
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate26downloadBufferReadPosit'
        'ion',
    )

  @downloadBufferCurrentSize.GET
  def _getDownloadBufferCurrentSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::downloadBufferCurrentSize'.
    """
    #  reads the data member qint64
    #      QNetworkReplyHttpImplPrivate::downloadBufferCurrentSize
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate25downloadBufferCurrentSi'
        'ze',
    )

  @downloadZerocopyBuffer.GET
  def _getDownloadZerocopyBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'char *
    QNetworkReplyHttpImplPrivate::downloadZerocopyBuffer'.
    """
    #  reads the data member char *
    #      QNetworkReplyHttpImplPrivate::downloadZerocopyBuffer
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate22downloadZerocopyBuffer',
    )

  @pendingDownloadDataEmissions.GET
  def _getPendingDownloadDataEmissions(self) -> Optional[QAtomicInt]:
    """
    Reads Qt's data member 'std::shared_ptr<QAtomicInt>
    QNetworkReplyHttpImplPrivate::pendingDownloadDataEmissions'.
    """
    #  reads the data member std::shared_ptr<QAtomicInt>
    #      QNetworkReplyHttpImplPrivate::pendingDownloadDataEmissions
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate28pendingDownloadDataEmis'
        'sions',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteShared(
        address,
        'QtNetwork',
        'QNetworkReplyHttpImplPrivate__ssp_QAtomicInt')

  @pendingDownloadProgressEmissions.GET
  def _getPendingDownloadProgressEmissions(self) -> Optional[QAtomicInt]:
    """
    Reads Qt's data member 'std::shared_ptr<QAtomicInt>
    QNetworkReplyHttpImplPrivate::pendingDownloadProgressEmissions'.
    """
    #  reads the data member std::shared_ptr<QAtomicInt>
    #      QNetworkReplyHttpImplPrivate::pendingDownloadProgressEmissions
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate32pendingDownloadProgress'
        'Emissions',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteShared(
        address,
        'QtNetwork',
        'QNetworkReplyHttpImplPrivate__ssp_QAtomicInt')

  @pendingIgnoreAllSslErrors.GET
  def _getPendingIgnoreAllSslErrors(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::pendingIgnoreAllSslErrors'.
    """
    #  reads the data member bool
    #      QNetworkReplyHttpImplPrivate::pendingIgnoreAllSslErrors
    return self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate25pendingIgnoreAllSslErro'
        'rs',
    )

  @pendingIgnoreSslErrorsList.GET
  def _getPendingIgnoreSslErrorsList(self) -> QList[QSslError]:
    """
    Reads Qt's data member 'QList<QSslError>
    QNetworkReplyHttpImplPrivate::pendingIgnoreSslErrorsList' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QNetworkReplyHttpImplPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QSslError>
    #      QNetworkReplyHttpImplPrivate::pendingIgnoreSslErrorsList
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate26pendingIgnoreSslErrorsL'
        'ist',
    )
    from . import QSslError
    return QList[QSslError]._cuteInside(address, self)

  @redirectRequest.GET
  def _getRedirectRequest(self) -> QNetworkRequest:
    """
    Reads Qt's data member 'QNetworkRequest
    QNetworkReplyHttpImplPrivate::redirectRequest' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNetworkReplyHttpImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkRequest
    #      QNetworkReplyHttpImplPrivate::redirectRequest
    address = self.uglySide.call(
        'ritual_get_28QNetworkReplyHttpImplPrivate15redirectRequest',
    )
    return QNetworkRequest._cuteInside(address, self)

  def isCachingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QNetworkReplyHttpImplPrivate::isCachingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#isCachingEnabled
    """
    #  bool QNetworkReplyHttpImplPrivate::isCachingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK28QNetworkReplyHttpImplPrivate16isCachingEnabledEv',
    )

  def isCachingAllowed(self) -> bool:
    """
    Calls Qt's 'bool QNetworkReplyHttpImplPrivate::isCachingAllowed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#isCachingAllowed
    """
    #  bool QNetworkReplyHttpImplPrivate::isCachingAllowed() const
    return self.uglySide.call(
        'ritual_ZNK28QNetworkReplyHttpImplPrivate16isCachingAllowedEv',
    )

  def canResume(self) -> bool:
    """
    Calls Qt's 'bool QNetworkReplyHttpImplPrivate::canResume() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#canResume
    """
    #  bool QNetworkReplyHttpImplPrivate::canResume() const
    return self.uglySide.call(
        'ritual_ZNK28QNetworkReplyHttpImplPrivate9canResumeEv',
    )

  def isHttpRedirectResponse(self) -> bool:
    """
    Calls Qt's 'bool QNetworkReplyHttpImplPrivate::isHttpRedirectResponse()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  bool QNetworkReplyHttpImplPrivate::isHttpRedirectResponse() const
    return self.uglySide.call(
        'ritual_ZNK28QNetworkReplyHttpImplPrivate22isHttpRedirectResponseEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @manager.SET
  def _setManager(self, value: QNetworkAccessManager) -> None:
    """
    Writes Qt's data member 'QNetworkAccessManager *
    QNetworkReplyHttpImplPrivate::manager'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QNetworkAccessManager, NoneType)):
      raise TypeException('manager', value, QNetworkAccessManager, NoneType)
    #  writes the data member QNetworkAccessManager *
    #      QNetworkReplyHttpImplPrivate::manager
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate7manager',
        self._addressOf(value),
    )

  @managerPrivate.SET
  def _setManagerPrivate(self, value: QNetworkAccessManagerPrivate) -> None:
    """
    Writes Qt's data member 'QNetworkAccessManagerPrivate *
    QNetworkReplyHttpImplPrivate::managerPrivate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNetworkAccessManagerPrivate
    if not isinstance(value, (QNetworkAccessManagerPrivate, NoneType)):
      raise TypeException(
          'managerPrivate', value, QNetworkAccessManagerPrivate, NoneType)
    #  writes the data member QNetworkAccessManagerPrivate *
    #      QNetworkReplyHttpImplPrivate::managerPrivate
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate14managerPrivate',
        self._addressOf(value),
    )

  @httpRequest.SET
  def _setHttpRequest(self, value: QHttpNetworkRequest) -> None:
    """
    Writes Qt's data member 'QHttpNetworkRequest
    QNetworkReplyHttpImplPrivate::httpRequest'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkRequest):
      raise TypeException('httpRequest', value, QHttpNetworkRequest)
    #  writes the data member QHttpNetworkRequest
    #      QNetworkReplyHttpImplPrivate::httpRequest
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate11httpRequest',
        self._valueOf(value),
    )

  @synchronous.SET
  def _setSynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNetworkReplyHttpImplPrivate::synchronous'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('synchronous', value, bool)
    #  writes the data member bool QNetworkReplyHttpImplPrivate::synchronous
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate11synchronous', value,
    )

  @state.SET
  def _setState(self, value: QNetworkReplyPrivate.State) -> None:
    """
    Writes Qt's data member 'QNetworkReplyPrivate::State
    QNetworkReplyHttpImplPrivate::state'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkReplyPrivate.State):
      raise TypeException('state', value, QNetworkReplyPrivate.State)
    #  writes the data member State QNetworkReplyHttpImplPrivate::state
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate5state', value.value,
    )

  @statusCode.SET
  def _setStatusCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QNetworkReplyHttpImplPrivate::statusCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('statusCode', value, int)
    #  writes the data member int QNetworkReplyHttpImplPrivate::statusCode
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate10statusCode', value,
    )

  @reasonPhrase.SET
  def _setReasonPhrase(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkReplyHttpImplPrivate::reasonPhrase'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('reasonPhrase', value, str)
    #  writes the data member QString
    #      QNetworkReplyHttpImplPrivate::reasonPhrase
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate12reasonPhrase', value,
    )

  @uploadByteDevicePosition.SET
  def _setUploadByteDevicePosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::uploadByteDevicePosition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('uploadByteDevicePosition', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::uploadByteDevicePosition
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate24uploadByteDevicePositio'
        'n',
        value,
    )

  @uploadDeviceChoking.SET
  def _setUploadDeviceChoking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::uploadDeviceChoking'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('uploadDeviceChoking', value, bool)
    #  writes the data member bool
    #      QNetworkReplyHttpImplPrivate::uploadDeviceChoking
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate19uploadDeviceChoking',
        value,
    )

  @outgoingData.SET
  def _setOutgoingData(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNetworkReplyHttpImplPrivate::outgoingData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('outgoingData', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNetworkReplyHttpImplPrivate::outgoingData
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate12outgoingData',
        self._addressOf(value),
    )

  @bytesUploaded.SET
  def _setBytesUploaded(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::bytesUploaded'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesUploaded', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::bytesUploaded
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate13bytesUploaded', value,
    )

  @cacheLoadDevice.SET
  def _setCacheLoadDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNetworkReplyHttpImplPrivate::cacheLoadDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('cacheLoadDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNetworkReplyHttpImplPrivate::cacheLoadDevice
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate15cacheLoadDevice',
        self._addressOf(value),
    )

  @loadingFromCache.SET
  def _setLoadingFromCache(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::loadingFromCache'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('loadingFromCache', value, bool)
    #  writes the data member bool
    #      QNetworkReplyHttpImplPrivate::loadingFromCache
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate16loadingFromCache', value,
    )

  @cacheSaveDevice.SET
  def _setCacheSaveDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNetworkReplyHttpImplPrivate::cacheSaveDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('cacheSaveDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNetworkReplyHttpImplPrivate::cacheSaveDevice
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate15cacheSaveDevice',
        self._addressOf(value),
    )

  @cacheEnabled.SET
  def _setCacheEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::cacheEnabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cacheEnabled', value, bool)
    #  writes the data member bool QNetworkReplyHttpImplPrivate::cacheEnabled
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate12cacheEnabled', value,
    )

  @urlForLastAuthentication.SET
  def _setUrlForLastAuthentication(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QNetworkReplyHttpImplPrivate::urlForLastAuthentication'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('urlForLastAuthentication', value, QUrl)
    #  writes the data member QUrl
    #      QNetworkReplyHttpImplPrivate::urlForLastAuthentication
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate24urlForLastAuthenticatio'
        'n',
        self._valueOf(value),
    )

  @lastProxyAuthentication.SET
  def _setLastProxyAuthentication(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QNetworkReplyHttpImplPrivate::lastProxyAuthentication'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('lastProxyAuthentication', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QNetworkReplyHttpImplPrivate::lastProxyAuthentication
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate23lastProxyAuthentication',
        self._valueOf(value),
    )

  @resumeOffset.SET
  def _setResumeOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    QNetworkReplyHttpImplPrivate::resumeOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resumeOffset', value, int)
    #  writes the data member quint64
    #      QNetworkReplyHttpImplPrivate::resumeOffset
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate12resumeOffset', value,
    )

  @bytesDownloaded.SET
  def _setBytesDownloaded(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::bytesDownloaded'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesDownloaded', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::bytesDownloaded
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate15bytesDownloaded', value,
    )

  @bytesBuffered.SET
  def _setBytesBuffered(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::bytesBuffered'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesBuffered', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::bytesBuffered
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate13bytesBuffered', value,
    )

  @lastReadyReadEmittedSize.SET
  def _setLastReadyReadEmittedSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::lastReadyReadEmittedSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastReadyReadEmittedSize', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::lastReadyReadEmittedSize
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate24lastReadyReadEmittedSiz'
        'e',
        value,
    )

  @transferTimeout.SET
  def _setTransferTimeout(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QNetworkReplyHttpImplPrivate::transferTimeout'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('transferTimeout', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QNetworkReplyHttpImplPrivate::transferTimeout
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate15transferTimeout',
        self._addressOf(value),
    )

  @downloadBufferReadPosition.SET
  def _setDownloadBufferReadPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::downloadBufferReadPosition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloadBufferReadPosition', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::downloadBufferReadPosition
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate26downloadBufferReadPosit'
        'ion',
        value,
    )

  @downloadBufferCurrentSize.SET
  def _setDownloadBufferCurrentSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyHttpImplPrivate::downloadBufferCurrentSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloadBufferCurrentSize', value, int)
    #  writes the data member qint64
    #      QNetworkReplyHttpImplPrivate::downloadBufferCurrentSize
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate25downloadBufferCurrentSi'
        'ze',
        value,
    )

  @pendingIgnoreAllSslErrors.SET
  def _setPendingIgnoreAllSslErrors(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkReplyHttpImplPrivate::pendingIgnoreAllSslErrors'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pendingIgnoreAllSslErrors', value, bool)
    #  writes the data member bool
    #      QNetworkReplyHttpImplPrivate::pendingIgnoreAllSslErrors
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate25pendingIgnoreAllSslErro'
        'rs',
        value,
    )

  @pendingIgnoreSslErrorsList.SET
  def _setPendingIgnoreSslErrorsList(self, value: QList[QSslError]) -> None:
    """
    Writes Qt's data member 'QList<QSslError>
    QNetworkReplyHttpImplPrivate::pendingIgnoreSslErrorsList'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSslError
    if isinstance(value, (list, tuple)):
      value = QList[QSslError](value)
    if not isinstance(value, QList[QSslError]):
      raise TypeException(
          'pendingIgnoreSslErrorsList', value, QList[QSslError])
    #  writes the data member QList<QSslError>
    #      QNetworkReplyHttpImplPrivate::pendingIgnoreSslErrorsList
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate26pendingIgnoreSslErrorsL'
        'ist',
        self._valueOf(value),
    )

  @redirectRequest.SET
  def _setRedirectRequest(self, value: QNetworkRequest) -> None:
    """
    Writes Qt's data member 'QNetworkRequest
    QNetworkReplyHttpImplPrivate::redirectRequest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkRequest):
      raise TypeException('redirectRequest', value, QNetworkRequest)
    #  writes the data member QNetworkRequest
    #      QNetworkReplyHttpImplPrivate::redirectRequest
    self.uglySide.call(
        'ritual_set_28QNetworkReplyHttpImplPrivate15redirectRequest',
        self._valueOf(value),
    )

  @overload(bool)
  def setCachingEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::setCachingEnabled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QNetworkReplyHttpImplPrivate::setCachingEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate17setCachingEnabledEb',
        enable,
    )

  @overload(int)
  def setResumeOffset(self, offset: int) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::setResumeOffset(quint64
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#setResumeOffset

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QNetworkReplyHttpImplPrivate::setResumeOffset(quint64 offset)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate15setResumeOffsetEy', offset,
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
    'QNetworkReplyHttpImplPrivate::QNetworkReplyHttpImplPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  QNetworkReplyHttpImplPrivate::QNetworkReplyHttpImplPrivate()
    self._noteCreation(
        QNetworkReplyHttpImplPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN28QNetworkReplyHttpImplPrivateC1Ev',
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

  def _q_bufferOutgoingData(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::_q_bufferOutgoingData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  void QNetworkReplyHttpImplPrivate::_q_bufferOutgoingData()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate21_q_bufferOutgoingDataEv',
    )

  def _q_bufferOutgoingDataFinished(self) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::_q_bufferOutgoingDataFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  void QNetworkReplyHttpImplPrivate::_q_bufferOutgoingDataFinished()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate29_q_bufferOutgoingDataFini'
        'shedEv',
    )

  def _q_cacheSaveDeviceAboutToClose(self) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::_q_cacheSaveDeviceAboutToClose()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  void QNetworkReplyHttpImplPrivate::_q_cacheSaveDeviceAboutToClose()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate30_q_cacheSaveDeviceAboutTo'
        'CloseEv',
    )

  def _q_finished(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::_q_finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#_q_finished
    """
    #  void QNetworkReplyHttpImplPrivate::_q_finished()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate11_q_finishedEv',
    )

  def finished(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#finished
    """
    #  void QNetworkReplyHttpImplPrivate::finished()
    self.uglySide.call('ritual_ZN28QNetworkReplyHttpImplPrivate8finishedEv')

  @overload(QNetworkReply.NetworkError, str)
  def error(
      self,
      code: QNetworkReply.NetworkError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::error(QNetworkReply::NetworkError code,
    const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#error

    Parameters
    ----------

    code : QNetworkReply.NetworkError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNetworkReplyHttpImplPrivate::error(QNetworkReply::NetworkError
    #      code, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate5errorEN13QNetworkReply12Ne'
        'tworkErrorERK7QString',
        code.value, errorString,
    )

  @overload(QNetworkReply.NetworkError, str)
  def _q_error(
      self,
      code: QNetworkReply.NetworkError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::_q_error(QNetworkReply::NetworkError code,
    const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#_q_error

    Parameters
    ----------

    code : QNetworkReply.NetworkError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void
    #      QNetworkReplyHttpImplPrivate::_q_error(QNetworkReply::NetworkError
    #      code, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate8_q_errorEN13QNetworkReply1'
        '2NetworkErrorERK7QString',
        code.value, errorString,
    )

  def _q_metaDataChanged(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::_q_metaDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  void QNetworkReplyHttpImplPrivate::_q_metaDataChanged()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate18_q_metaDataChangedEv',
    )

  @overload(int)
  def checkForRedirect(self, statusCode: int) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::checkForRedirect(const int
    statusCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#checkForRedirect

    Parameters
    ----------

    statusCode : int
      Passed on as it is.
    """
    #  void QNetworkReplyHttpImplPrivate::checkForRedirect(const int
    #      statusCode)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate16checkForRedirectEi',
        statusCode,
    )

  @overload(QNetworkRequest)
  def maybeDropUploadDevice(self, newHttpRequest: QNetworkRequest) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::maybeDropUploadDevice(const QNetworkRequest
    &newHttpRequest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    newHttpRequest : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.
    """
    #  void QNetworkReplyHttpImplPrivate::maybeDropUploadDevice(const
    #      QNetworkRequest &newHttpRequest)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate21maybeDropUploadDeviceERK1'
        '5QNetworkRequest',
        self._valueOf(newHttpRequest),
    )

  def createUploadByteDevice(self) -> Optional[QNonContiguousByteDevice]:
    """
    Calls Qt's 'QNonContiguousByteDevice
    *QNetworkReplyHttpImplPrivate::createUploadByteDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Returns
    -------

    Optional[QNonContiguousByteDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNonContiguousByteDevice
    #      *QNetworkReplyHttpImplPrivate::createUploadByteDevice()
    address = self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate22createUploadByteDeviceEv',
    )
    from ..QtCore import QNonContiguousByteDevice
    return QNonContiguousByteDevice._cuteAt(address)

  def createCache(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::createCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#createCache
    """
    #  void QNetworkReplyHttpImplPrivate::createCache()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate11createCacheEv',
    )

  def completeCacheSave(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::completeCacheSave()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html
    """
    #  void QNetworkReplyHttpImplPrivate::completeCacheSave()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate17completeCacheSaveEv',
    )

  def invalidateCache(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::invalidateCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#invalidateCache
    """
    #  void QNetworkReplyHttpImplPrivate::invalidateCache()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate15invalidateCacheEv',
    )

  @overload(QNetworkAccessManager.Operation, int)
  def getRedirectOperation(
      self,
      currentOp: QNetworkAccessManager.Operation,
      httpStatus: int,
  ) -> QNetworkAccessManager.Operation:
    """
    Calls Qt's 'QNetworkAccessManager::Operation
    QNetworkReplyHttpImplPrivate::getRedirectOperation(
    QNetworkAccessManager::Operation currentOp, int httpStatus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    currentOp : QNetworkAccessManager.Operation
      Passed on as its number.

    httpStatus : int
      Passed on as it is.

    Returns
    -------

    QNetworkAccessManager.Operation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QNetworkAccessManager.Operation(number)' gives.
    """
    #  QNetworkAccessManager::Operation
    #      QNetworkReplyHttpImplPrivate::getRedirectOperation(
    #      QNetworkAccessManager::Operation currentOp, int httpStatus)
    return QNetworkAccessManager.Operation(self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate20getRedirectOperationEN21Q'
        'NetworkAccessManager9OperationEi',
        currentOp.value, httpStatus,
    ))

  @overload(QNetworkRequest, QUrl, int)
  def createRedirectRequest(
      self,
      originalRequests: QNetworkRequest,
      url: QUrl,
      maxRedirectsRemainig: int,
  ) -> QNetworkRequest:
    """
    Calls Qt's 'QNetworkRequest
    QNetworkReplyHttpImplPrivate::createRedirectRequest(const QNetworkRequest
    &originalRequests, const QUrl &url, int maxRedirectsRemainig)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    originalRequests : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    maxRedirectsRemainig : int
      Passed on as it is.

    Returns
    -------

    QNetworkRequest
      A new cute QNetworkRequest around the copy Qt gave back. Python owns
      it.
    """
    #  QNetworkRequest
    #      QNetworkReplyHttpImplPrivate::createRedirectRequest(const
    #      QNetworkRequest &originalRequests, const QUrl &url, int
    #      maxRedirectsRemainig)
    address = self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate21createRedirectRequestERK1'
        '5QNetworkRequestRK4QUrli',
        self._valueOf(originalRequests), self._valueOf(url),
        maxRedirectsRemainig,
    )
    return QNetworkRequest._cuteOwning(address)

  def replyFinished(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::replyFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#replyFinished
    """
    #  void QNetworkReplyHttpImplPrivate::replyFinished()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate13replyFinishedEv',
    )

  @overload(QNetworkReply.NetworkError, str)
  def httpError(
      self,
      error: QNetworkReply.NetworkError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::httpError(QNetworkReply::NetworkError
    error, const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#httpError

    Parameters
    ----------

    error : QNetworkReply.NetworkError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNetworkReplyHttpImplPrivate::httpError(QNetworkReply::
    #      NetworkError error, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate9httpErrorEN13QNetworkReply'
        '12NetworkErrorERK7QString',
        error.value, errorString,
    )

  def replyEncrypted(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::replyEncrypted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#replyEncrypted
    """
    #  void QNetworkReplyHttpImplPrivate::replyEncrypted()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate14replyEncryptedEv',
    )

  @overload(QList[QSslError], int)
  @overload(QList[QSslError], NoneType)
  def replySslErrors(
      self,
      list: QList[QSslError],
      toBeIgnored: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::replySslErrors(const
    QList<QSslError> &a0, bool *a1, QList<QSslError> *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#replySslErrors

    Parameters
    ----------

    list : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    toBeIgnored : Optional[int]
      The address of a 'QList<QSslError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    bool
      What Qt left in 'ignoreAll', in that order.
    """
    #  void QNetworkReplyHttpImplPrivate::replySslErrors(const
    #      QList<QSslError> &a0, bool *a1, QList<QSslError> *a2)
    ignoreAll = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate14replySslErrorsERK5QListI9'
        'QSslErrorEPbPS2_',
        self._valueOf(list), ctypes.addressof(ignoreAll), toBeIgnored,
    )
    return ignoreAll.value

  @overload(QSslConfiguration)
  def replySslConfigurationChanged(
      self,
      newSslConfiguration: QSslConfiguration,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyHttpImplPrivate::replySslConfigurationChanged(const
    QSslConfiguration &newSslConfiguration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    newSslConfiguration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  void QNetworkReplyHttpImplPrivate::replySslConfigurationChanged(const
    #      QSslConfiguration &newSslConfiguration)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate28replySslConfigurationChan'
        'gedERK17QSslConfiguration',
        self._valueOf(newSslConfiguration),
    )

  @overload(QSslPreSharedKeyAuthenticator)
  @overload(NoneType)
  def replyPreSharedKeyAuthenticationRequiredSlot(
      self,
      authenticator: Optional[QSslPreSharedKeyAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::
    replyPreSharedKeyAuthenticationRequiredSlot(QSslPreSharedKeyAuthenticator
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    authenticator : Optional[QSslPreSharedKeyAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkReplyHttpImplPrivate::
    #      replyPreSharedKeyAuthenticationRequiredSlot(
    #      QSslPreSharedKeyAuthenticator *a0)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate43replyPreSharedKeyAuthenti'
        'cationRequiredSlotEP29QSslPreSharedKeyAuthenticator',
        self._addressOf(authenticator),
    )

  def resetUploadDataSlot(self) -> bool:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::resetUploadDataSlot(bool
    *r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Returns
    -------

    bool
      What Qt left in 'r', in that order.
    """
    #  void QNetworkReplyHttpImplPrivate::resetUploadDataSlot(bool *r)
    r = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate19resetUploadDataSlotEPb',
        ctypes.addressof(r),
    )
    return r.value

  @overload(int, int)
  def sentUploadDataSlot(self, pos: int, amount: int) -> None:
    """
    Calls Qt's 'void QNetworkReplyHttpImplPrivate::sentUploadDataSlot(qint64
    a0, qint64 a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html

    Parameters
    ----------

    pos : int
      Passed on as it is.

    amount : int
      Passed on as it is.
    """
    #  void QNetworkReplyHttpImplPrivate::sentUploadDataSlot(qint64 a0,
    #      qint64 a1)
    self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate18sentUploadDataSlotExx',
        pos, amount,
    )

  def q_func(self) -> Optional[QNetworkReplyHttpImpl]:
    """
    Calls Qt's 'QNetworkReplyHttpImpl
    *QNetworkReplyHttpImplPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyhttpimplprivate.html#q_func

    Returns
    -------

    Optional[QNetworkReplyHttpImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReplyHttpImpl *QNetworkReplyHttpImplPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QNetworkReplyHttpImplPrivate6q_funcEv',
    )
    from . import QNetworkReplyHttpImpl
    return QNetworkReplyHttpImpl._cuteAt(address)

  @staticmethod
  def _q_cacheLoadReadyRead(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::_q_cacheLoadReadyRead()': leans
    on 'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate._q_cacheLoadReadyRead' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::_q_cacheLoadReadyRead()': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def _q_startOperation(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::_q_startOperation()': leans on
    'QHttpThreadDelegate::requestSent()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate._q_startOperation' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::_q_startOperation()': leans on "
        "'QHttpThreadDelegate::requestSent()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def _q_transferTimedOut(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::_q_transferTimedOut()': leans on
    'QNetworkReplyHttpImpl::abortHttpRequest()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate._q_transferTimedOut' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::_q_transferTimedOut()': leans on "
        "'QNetworkReplyHttpImpl::abortHttpRequest()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def emitReplyUploadProgress(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::emitReplyUploadProgress(qint64
    bytesSent, qint64 bytesTotal)': leans on
    'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.emitReplyUploadProgress' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::emitReplyUploadProgress(qint64 "
        "bytesSent, qint64 bytesTotal)': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def fetchCacheMetaData(*__, **_) -> Never:
    """
    Qt's 'QNetworkCacheMetaData
    QNetworkReplyHttpImplPrivate::fetchCacheMetaData(const
    QNetworkCacheMetaData &metaData) const': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'isAsciiDigit'; did you mean
    'QtMiscUtils::isAsciiDigit'?.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.fetchCacheMetaData' has no cute "
        "function yet. Qt's 'QNetworkCacheMetaData "
        "QNetworkReplyHttpImplPrivate::fetchCacheMetaData(const "
        "QNetworkCacheMetaData &metaData) const': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'isAsciiDigit'; did you "
        "mean 'QtMiscUtils::isAsciiDigit'?.")

  @staticmethod
  def followRedirect(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::followRedirect()': leans on
    'QHttpThreadDelegate::requestSent()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.followRedirect' has no cute function "
        "yet. Qt's 'void QNetworkReplyHttpImplPrivate::followRedirect()': "
        "leans on 'QHttpThreadDelegate::requestSent()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def httpAuthenticationRequired(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::httpAuthenticationRequired(const
    QHttpNetworkRequest &request, QAuthenticator *auth)': leans on
    'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.httpAuthenticationRequired' has no "
        "cute function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::httpAuthenticationRequired(const "
        "QHttpNetworkRequest &request, QAuthenticator *auth)': leans on "
        "'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def initCacheSaveDevice(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::initCacheSaveDevice()': leans on
    'QNetworkReplyHttpImplPrivate::fetchCacheMetaData(QNetworkCacheMetaData
    const&) const', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.initCacheSaveDevice' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::initCacheSaveDevice()': leans on "
        "'QNetworkReplyHttpImplPrivate::fetchCacheMetaData(QNetworkCacheMeta"
        "Data const&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def loadFromCacheIfAllowed(*__, **_) -> Never:
    """
    Qt's 'bool
    QNetworkReplyHttpImplPrivate::loadFromCacheIfAllowed(QHttpNetworkRequest
    &httpRequest)': leans on
    'QNetworkHeadersPrivate::setHeaders(QHttpHeaders&&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.loadFromCacheIfAllowed' has no cute "
        "function yet. Qt's 'bool "
        "QNetworkReplyHttpImplPrivate::loadFromCacheIfAllowed(QHttpNetworkRe"
        "quest &httpRequest)': leans on "
        "'QNetworkHeadersPrivate::setHeaders(QHttpHeaders&&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def onRedirected(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::onRedirected(const QUrl
    &redirectUrl, int httpStatus, int maxRedirectsRemainig)': leans on
    'QHttpThreadDelegate::requestSent()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.onRedirected' has no cute function "
        "yet. Qt's 'void QNetworkReplyHttpImplPrivate::onRedirected(const "
        "QUrl &redirectUrl, int httpStatus, int maxRedirectsRemainig)': "
        "leans on 'QHttpThreadDelegate::requestSent()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def postRequest(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::postRequest(const
    QNetworkRequest &newHttpRequest)': leans on
    'QHttpThreadDelegate::requestSent()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.postRequest' has no cute function "
        "yet. Qt's 'void QNetworkReplyHttpImplPrivate::postRequest(const "
        "QNetworkRequest &newHttpRequest)': leans on "
        "'QHttpThreadDelegate::requestSent()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def proxyAuthenticationRequired(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkReplyHttpImplPrivate::proxyAuthenticationRequired(const
    QNetworkProxy &proxy, QAuthenticator *auth)': leans on
    'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.proxyAuthenticationRequired' has no "
        "cute function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::proxyAuthenticationRequired(const "
        "QNetworkProxy &proxy, QAuthenticator *auth)': leans on "
        "'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def replyDownloadData(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::replyDownloadData(QByteArray
    a0)': leans on 'QNetworkReplyPrivate::progressSignalInterval', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.replyDownloadData' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::replyDownloadData(QByteArray a0)': "
        "leans on 'QNetworkReplyPrivate::progressSignalInterval', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def replyDownloadMetaData(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::replyDownloadMetaData(const
    QHttpHeaders &a0, int a1, const QString &a2, bool a3,
    QSharedPointer<char> a4, qint64 a5, qint64 a6, bool a7, bool a8)': leans
    on 'QNetworkHeadersPrivate::setHeaders(QHttpHeaders&&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.replyDownloadMetaData' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::replyDownloadMetaData(const "
        "QHttpHeaders &a0, int a1, const QString &a2, bool a3, "
        "QSharedPointer<char> a4, qint64 a5, qint64 a6, bool a7, bool a8)': "
        "leans on 'QNetworkHeadersPrivate::setHeaders(QHttpHeaders&&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def replyDownloadProgressSlot(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::replyDownloadProgressSlot(qint64
    a0, qint64 a1)': leans on 'QNetworkReplyPrivate::progressSignalInterval',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.replyDownloadProgressSlot' has no "
        "cute function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::replyDownloadProgressSlot(qint64 a0, "
        "qint64 a1)': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def sendCacheContents(*__, **_) -> Never:
    """
    Qt's 'bool QNetworkReplyHttpImplPrivate::sendCacheContents(const
    QNetworkCacheMetaData &metaData)': leans on
    'QNetworkHeadersPrivate::setHeaders(QHttpHeaders&&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.sendCacheContents' has no cute "
        "function yet. Qt's 'bool "
        "QNetworkReplyHttpImplPrivate::sendCacheContents(const "
        "QNetworkCacheMetaData &metaData)': leans on "
        "'QNetworkHeadersPrivate::setHeaders(QHttpHeaders&&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setupTransferTimeout(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::setupTransferTimeout()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no matching literal operator for call to
    'operator""ms' with argument of type 'unsigned long long' or 'const char
    *', and no matching literal operator template.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.setupTransferTimeout' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::setupTransferTimeout()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: no matching literal operator for call "
        "to 'operator\"\"ms' with argument of type 'unsigned long long' or "
        "'const char *', and no matching literal operator template.")

  @staticmethod
  def uploadByteDeviceReadyReadSlot(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkReplyHttpImplPrivate::uploadByteDeviceReadyReadSlot()': leans on
    'QNetworkReplyHttpImpl::haveUploadData(long long, QByteArray const&,
    bool, long long)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.uploadByteDeviceReadyReadSlot' has "
        "no cute function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::uploadByteDeviceReadyReadSlot()': "
        "leans on 'QNetworkReplyHttpImpl::haveUploadData(long long, "
        "QByteArray const&, bool, long long)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def wantUploadDataSlot(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyHttpImplPrivate::wantUploadDataSlot(qint64 a0)':
    leans on 'QNetworkReplyHttpImpl::haveUploadData(long long, QByteArray
    const&, bool, long long)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyHttpImplPrivate.wantUploadDataSlot' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyHttpImplPrivate::wantUploadDataSlot(qint64 a0)': "
        "leans on 'QNetworkReplyHttpImpl::haveUploadData(long long, "
        "QByteArray const&, bool, long long)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
