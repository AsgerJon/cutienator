"""
QNetworkReplyImplPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkreplyimpl_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkReplyImplPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QNetworkReply, QNetworkReplyPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from . import QAbstractNetworkCache, QNetworkReplyImpl, QSslError
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSslError = WAIT['QSslError']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkReplyImplPrivate(QNetworkReplyPrivate):
  """
  The cute side of Qt's QNetworkReplyImplPrivate: a plain Python object
  standing in front of one C++ QNetworkReplyImplPrivate.

  It is built on the cute 'QNetworkReplyPrivate', as Qt's
  QNetworkReplyImplPrivate is built on Qt's QNetworkReplyPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkReplyImplPrivate that has a ritual and that
  Python can call so far, 21 names in all: '_q_bufferOutgoingData',
  '_q_bufferOutgoingDataFinished', 'pauseNotificationHandling',
  'resumeNotificationHandling', 'backendNotify', 'createCache',
  'completeCacheSave', 'setCachingEnabled', 'isCachingEnabled',
  'nextDownstreamBlockSize', 'initCacheSaveDevice', 'getDownloadBuffer',
  'finished', 'error', 'metaDataChanged', 'redirectionRequested',
  'encrypted', 'sslErrors', 'readFromBackend', 'networkCache', 'q_func'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QNetworkReplyImplPrivate that Python can read are attributes, 19 in all:
  'backend', 'outgoingData', 'outgoingDataBuffer', 'copyDevice',
  'cacheEnabled', 'cacheSaveDevice', 'notificationHandlingPaused',
  'urlForLastAuthentication', 'lastProxyAuthentication', 'proxyList',
  'bytesDownloaded', 'bytesUploaded', 'httpReasonPhrase', 'httpStatusCode',
  'state', 'downloadBufferReadPosition', 'downloadBufferCurrentSize',
  'downloadBufferMaximumSize', 'downloadBuffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QNetworkReplyImplPrivate::setDownloadBuffer(QSharedPointer<char> sp,
    qint64 size)': takes a type Python has no way to hand over yet.
  - Qt's 'const QNetworkReplyImpl *QNetworkReplyImplPrivate::q_func() const':
    takes in Python what 'QNetworkReplyImpl
    *QNetworkReplyImplPrivate::q_func()' takes.
  - Qt's 'writes the data member std::shared_ptr<QRingBuffer>
    QNetworkReplyImplPrivate::outgoingDataBuffer': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member char *
    QNetworkReplyImplPrivate::downloadBuffer': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  11 of the 35 functions Qt declares: 10 leans on 'QNetworkReplyPrivate; 1
  cannot be called and cannot be called through the meta-object and cannot be
  copied.

  What to expect
  --------------

  - The C++ QNetworkReplyImplPrivate is created at the first use, not by
    'QNetworkReplyImplPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkReplyImplPrivate.
  - Each name of Qt's QNetworkReplyImplPrivate that has no cute function yet,
    '_q_copyReadChannelFinished', '_q_copyReadyRead', '_q_startOperation',
    'appendDownstreamData', 'appendDownstreamDataDownloadBuffer',
    'appendDownstreamDataSignalEmissions', 'consume', 'emitUploadProgress',
    'handleNotifications', 'setDownloadBuffer', 'setup', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QNetworkReplyImplPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class InternalNotifications(CuteNum):
    """
    The enum 'QNetworkReplyImplPrivate::InternalNotifications' of Qt, with
    the 1 names Qt gives in it.
    """

    NotifyDownstreamReadyWrite = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkReplyImplPrivate'

  #  A C++ QNetworkReplyImplPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkReplyImplPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkReplyImplPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  backend = Field()
  outgoingData = Field()
  outgoingDataBuffer = Field()
  copyDevice = Field()
  cacheEnabled = Field()
  cacheSaveDevice = Field()
  notificationHandlingPaused = Field()
  urlForLastAuthentication = Field()
  lastProxyAuthentication = Field()
  proxyList = Field()
  bytesDownloaded = Field()
  bytesUploaded = Field()
  httpReasonPhrase = Field()
  httpStatusCode = Field()
  state = Field()
  downloadBufferReadPosition = Field()
  downloadBufferCurrentSize = Field()
  downloadBufferMaximumSize = Field()
  downloadBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backend.GET
  def _getBackend(self) -> Optional[QNetworkAccessBackend]:
    """
    Reads Qt's data member 'QNetworkAccessBackend *
    QNetworkReplyImplPrivate::backend'.
    """
    #  reads the data member QNetworkAccessBackend *
    #      QNetworkReplyImplPrivate::backend
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate7backend',
    )
    from . import QNetworkAccessBackend
    return QNetworkAccessBackend._cuteAt(address)

  @outgoingData.GET
  def _getOutgoingData(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNetworkReplyImplPrivate::outgoingData'.
    """
    #  reads the data member QIODevice *
    #      QNetworkReplyImplPrivate::outgoingData
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate12outgoingData',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @outgoingDataBuffer.GET
  def _getOutgoingDataBuffer(self) -> Optional[QRingBuffer]:
    """
    Reads Qt's data member 'std::shared_ptr<QRingBuffer>
    QNetworkReplyImplPrivate::outgoingDataBuffer'.
    """
    #  reads the data member std::shared_ptr<QRingBuffer>
    #      QNetworkReplyImplPrivate::outgoingDataBuffer
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate18outgoingDataBuffer',
    )
    from ..QtCore import QRingBuffer
    return QRingBuffer._cuteShared(
        address,
        'QtNetwork',
        'QNetworkReplyImplPrivate__ssp_QRingBuffer')

  @copyDevice.GET
  def _getCopyDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNetworkReplyImplPrivate::copyDevice'.
    """
    #  reads the data member QIODevice * QNetworkReplyImplPrivate::copyDevice
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate10copyDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @cacheEnabled.GET
  def _getCacheEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkReplyImplPrivate::cacheEnabled'.
    """
    #  reads the data member bool QNetworkReplyImplPrivate::cacheEnabled
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate12cacheEnabled',
    )

  @cacheSaveDevice.GET
  def _getCacheSaveDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNetworkReplyImplPrivate::cacheSaveDevice'.
    """
    #  reads the data member QIODevice *
    #      QNetworkReplyImplPrivate::cacheSaveDevice
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate15cacheSaveDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @notificationHandlingPaused.GET
  def _getNotificationHandlingPaused(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkReplyImplPrivate::notificationHandlingPaused'.
    """
    #  reads the data member bool
    #      QNetworkReplyImplPrivate::notificationHandlingPaused
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate26notificationHandlingPaused',
    )

  @urlForLastAuthentication.GET
  def _getUrlForLastAuthentication(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QNetworkReplyImplPrivate::urlForLastAuthentication' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNetworkReplyImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl
    #      QNetworkReplyImplPrivate::urlForLastAuthentication
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate24urlForLastAuthentication',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @lastProxyAuthentication.GET
  def _getLastProxyAuthentication(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QNetworkReplyImplPrivate::lastProxyAuthentication' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNetworkReplyImplPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkProxy
    #      QNetworkReplyImplPrivate::lastProxyAuthentication
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate23lastProxyAuthentication',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @proxyList.GET
  def _getProxyList(self) -> QList[QNetworkProxy]:
    """
    Reads Qt's data member 'QList<QNetworkProxy>
    QNetworkReplyImplPrivate::proxyList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkReplyImplPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QNetworkProxy>
    #      QNetworkReplyImplPrivate::proxyList
    address = self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate9proxyList',
    )
    from . import QNetworkProxy
    return QList[QNetworkProxy]._cuteInside(address, self)

  @bytesDownloaded.GET
  def _getBytesDownloaded(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyImplPrivate::bytesDownloaded'.
    """
    #  reads the data member qint64 QNetworkReplyImplPrivate::bytesDownloaded
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate15bytesDownloaded',
    )

  @bytesUploaded.GET
  def _getBytesUploaded(self) -> int:
    """
    Reads Qt's data member 'qint64 QNetworkReplyImplPrivate::bytesUploaded'.
    """
    #  reads the data member qint64 QNetworkReplyImplPrivate::bytesUploaded
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate13bytesUploaded',
    )

  @httpReasonPhrase.GET
  def _getHttpReasonPhrase(self) -> str:
    """
    Reads Qt's data member 'QString
    QNetworkReplyImplPrivate::httpReasonPhrase'.
    """
    #  reads the data member QString
    #      QNetworkReplyImplPrivate::httpReasonPhrase
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate16httpReasonPhrase',
    )

  @httpStatusCode.GET
  def _getHttpStatusCode(self) -> int:
    """
    Reads Qt's data member 'int QNetworkReplyImplPrivate::httpStatusCode'.
    """
    #  reads the data member int QNetworkReplyImplPrivate::httpStatusCode
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate14httpStatusCode',
    )

  @state.GET
  def _getState(self) -> QNetworkReplyPrivate.State:
    """
    Reads Qt's data member 'QNetworkReplyPrivate::State
    QNetworkReplyImplPrivate::state'.
    """
    #  reads the data member State QNetworkReplyImplPrivate::state
    return QNetworkReplyPrivate.State(self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate5state',
    ))

  @downloadBufferReadPosition.GET
  def _getDownloadBufferReadPosition(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyImplPrivate::downloadBufferReadPosition'.
    """
    #  reads the data member qint64
    #      QNetworkReplyImplPrivate::downloadBufferReadPosition
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate26downloadBufferReadPosition',
    )

  @downloadBufferCurrentSize.GET
  def _getDownloadBufferCurrentSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyImplPrivate::downloadBufferCurrentSize'.
    """
    #  reads the data member qint64
    #      QNetworkReplyImplPrivate::downloadBufferCurrentSize
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate25downloadBufferCurrentSize',
    )

  @downloadBufferMaximumSize.GET
  def _getDownloadBufferMaximumSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkReplyImplPrivate::downloadBufferMaximumSize'.
    """
    #  reads the data member qint64
    #      QNetworkReplyImplPrivate::downloadBufferMaximumSize
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate25downloadBufferMaximumSize',
    )

  @downloadBuffer.GET
  def _getDownloadBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'char * QNetworkReplyImplPrivate::downloadBuffer'.
    """
    #  reads the data member char * QNetworkReplyImplPrivate::downloadBuffer
    return self.uglySide.call(
        'ritual_get_24QNetworkReplyImplPrivate14downloadBuffer',
    )

  def isCachingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QNetworkReplyImplPrivate::isCachingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#isCachingEnabled
    """
    #  bool QNetworkReplyImplPrivate::isCachingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK24QNetworkReplyImplPrivate16isCachingEnabledEv',
    )

  def nextDownstreamBlockSize(self) -> int:
    """
    Calls Qt's 'qint64 QNetworkReplyImplPrivate::nextDownstreamBlockSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html
    """
    #  qint64 QNetworkReplyImplPrivate::nextDownstreamBlockSize() const
    return self.uglySide.call(
        'ritual_ZNK24QNetworkReplyImplPrivate23nextDownstreamBlockSizeEv',
    )

  def networkCache(self) -> Optional[QAbstractNetworkCache]:
    """
    Calls Qt's 'QAbstractNetworkCache
    *QNetworkReplyImplPrivate::networkCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#networkCache

    Returns
    -------

    Optional[QAbstractNetworkCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractNetworkCache *QNetworkReplyImplPrivate::networkCache() const
    address = self.uglySide.call(
        'ritual_ZNK24QNetworkReplyImplPrivate12networkCacheEv',
    )
    from . import QAbstractNetworkCache
    return QAbstractNetworkCache._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backend.SET
  def _setBackend(self, value: QNetworkAccessBackend) -> None:
    """
    Writes Qt's data member 'QNetworkAccessBackend *
    QNetworkReplyImplPrivate::backend'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QNetworkAccessBackend
    if not isinstance(value, (QNetworkAccessBackend, NoneType)):
      raise TypeException('backend', value, QNetworkAccessBackend, NoneType)
    #  writes the data member QNetworkAccessBackend *
    #      QNetworkReplyImplPrivate::backend
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate7backend',
        self._addressOf(value),
    )

  @outgoingData.SET
  def _setOutgoingData(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNetworkReplyImplPrivate::outgoingData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('outgoingData', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNetworkReplyImplPrivate::outgoingData
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate12outgoingData',
        self._addressOf(value),
    )

  @copyDevice.SET
  def _setCopyDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNetworkReplyImplPrivate::copyDevice'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('copyDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNetworkReplyImplPrivate::copyDevice
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate10copyDevice',
        self._addressOf(value),
    )

  @cacheEnabled.SET
  def _setCacheEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNetworkReplyImplPrivate::cacheEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cacheEnabled', value, bool)
    #  writes the data member bool QNetworkReplyImplPrivate::cacheEnabled
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate12cacheEnabled', value,
    )

  @cacheSaveDevice.SET
  def _setCacheSaveDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNetworkReplyImplPrivate::cacheSaveDevice'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('cacheSaveDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNetworkReplyImplPrivate::cacheSaveDevice
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate15cacheSaveDevice',
        self._addressOf(value),
    )

  @notificationHandlingPaused.SET
  def _setNotificationHandlingPaused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkReplyImplPrivate::notificationHandlingPaused'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('notificationHandlingPaused', value, bool)
    #  writes the data member bool
    #      QNetworkReplyImplPrivate::notificationHandlingPaused
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate26notificationHandlingPaused',
        value,
    )

  @urlForLastAuthentication.SET
  def _setUrlForLastAuthentication(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QNetworkReplyImplPrivate::urlForLastAuthentication'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('urlForLastAuthentication', value, QUrl)
    #  writes the data member QUrl
    #      QNetworkReplyImplPrivate::urlForLastAuthentication
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate24urlForLastAuthentication',
        self._valueOf(value),
    )

  @lastProxyAuthentication.SET
  def _setLastProxyAuthentication(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QNetworkReplyImplPrivate::lastProxyAuthentication'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('lastProxyAuthentication', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QNetworkReplyImplPrivate::lastProxyAuthentication
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate23lastProxyAuthentication',
        self._valueOf(value),
    )

  @proxyList.SET
  def _setProxyList(self, value: QList[QNetworkProxy]) -> None:
    """
    Writes Qt's data member 'QList<QNetworkProxy>
    QNetworkReplyImplPrivate::proxyList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if isinstance(value, (list, tuple)):
      value = QList[QNetworkProxy](value)
    if not isinstance(value, QList[QNetworkProxy]):
      raise TypeException('proxyList', value, QList[QNetworkProxy])
    #  writes the data member QList<QNetworkProxy>
    #      QNetworkReplyImplPrivate::proxyList
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate9proxyList',
        self._valueOf(value),
    )

  @bytesDownloaded.SET
  def _setBytesDownloaded(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyImplPrivate::bytesDownloaded'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesDownloaded', value, int)
    #  writes the data member qint64
    #      QNetworkReplyImplPrivate::bytesDownloaded
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate15bytesDownloaded', value,
    )

  @bytesUploaded.SET
  def _setBytesUploaded(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QNetworkReplyImplPrivate::bytesUploaded'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesUploaded', value, int)
    #  writes the data member qint64 QNetworkReplyImplPrivate::bytesUploaded
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate13bytesUploaded', value,
    )

  @httpReasonPhrase.SET
  def _setHttpReasonPhrase(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkReplyImplPrivate::httpReasonPhrase'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('httpReasonPhrase', value, str)
    #  writes the data member QString
    #      QNetworkReplyImplPrivate::httpReasonPhrase
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate16httpReasonPhrase', value,
    )

  @httpStatusCode.SET
  def _setHttpStatusCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QNetworkReplyImplPrivate::httpStatusCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('httpStatusCode', value, int)
    #  writes the data member int QNetworkReplyImplPrivate::httpStatusCode
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate14httpStatusCode', value,
    )

  @state.SET
  def _setState(self, value: QNetworkReplyPrivate.State) -> None:
    """
    Writes Qt's data member 'QNetworkReplyPrivate::State
    QNetworkReplyImplPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkReplyPrivate.State):
      raise TypeException('state', value, QNetworkReplyPrivate.State)
    #  writes the data member State QNetworkReplyImplPrivate::state
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate5state', value.value,
    )

  @downloadBufferReadPosition.SET
  def _setDownloadBufferReadPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyImplPrivate::downloadBufferReadPosition'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloadBufferReadPosition', value, int)
    #  writes the data member qint64
    #      QNetworkReplyImplPrivate::downloadBufferReadPosition
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate26downloadBufferReadPosition',
        value,
    )

  @downloadBufferCurrentSize.SET
  def _setDownloadBufferCurrentSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyImplPrivate::downloadBufferCurrentSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloadBufferCurrentSize', value, int)
    #  writes the data member qint64
    #      QNetworkReplyImplPrivate::downloadBufferCurrentSize
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate25downloadBufferCurrentSize',
        value,
    )

  @downloadBufferMaximumSize.SET
  def _setDownloadBufferMaximumSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkReplyImplPrivate::downloadBufferMaximumSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloadBufferMaximumSize', value, int)
    #  writes the data member qint64
    #      QNetworkReplyImplPrivate::downloadBufferMaximumSize
    self.uglySide.call(
        'ritual_set_24QNetworkReplyImplPrivate25downloadBufferMaximumSize',
        value,
    )

  @overload(bool)
  def setCachingEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::setCachingEnabled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#setCachingEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QNetworkReplyImplPrivate::setCachingEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate17setCachingEnabledEb', enable,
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
    'QNetworkReplyImplPrivate::QNetworkReplyImplPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html
    """
    #  QNetworkReplyImplPrivate::QNetworkReplyImplPrivate()
    self._noteCreation(QNetworkReplyImplPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QNetworkReplyImplPrivateC1Ev',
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
    Calls Qt's 'void QNetworkReplyImplPrivate::_q_bufferOutgoingData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html
    """
    #  void QNetworkReplyImplPrivate::_q_bufferOutgoingData()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate21_q_bufferOutgoingDataEv',
    )

  def _q_bufferOutgoingDataFinished(self) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyImplPrivate::_q_bufferOutgoingDataFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html
    """
    #  void QNetworkReplyImplPrivate::_q_bufferOutgoingDataFinished()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate29_q_bufferOutgoingDataFinished'
        'Ev',
    )

  def pauseNotificationHandling(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::pauseNotificationHandling()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html
    """
    #  void QNetworkReplyImplPrivate::pauseNotificationHandling()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate25pauseNotificationHandlingEv',
    )

  def resumeNotificationHandling(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::resumeNotificationHandling()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html
    """
    #  void QNetworkReplyImplPrivate::resumeNotificationHandling()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate26resumeNotificationHandlingEv',
    )

  @overload(InternalNotifications)
  def backendNotify(self, notification: InternalNotifications) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyImplPrivate::backendNotify(InternalNotifications
    notification)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#backendNotify

    Parameters
    ----------

    notification : InternalNotifications
      Passed on as its number.
    """
    #  void QNetworkReplyImplPrivate::backendNotify(InternalNotifications
    #      notification)
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate13backendNotifyENS_21InternalNo'
        'tificationsE',
        notification.value,
    )

  def createCache(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::createCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#createCache
    """
    #  void QNetworkReplyImplPrivate::createCache()
    self.uglySide.call('ritual_ZN24QNetworkReplyImplPrivate11createCacheEv')

  def completeCacheSave(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::completeCacheSave()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#completeCacheSave
    """
    #  void QNetworkReplyImplPrivate::completeCacheSave()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate17completeCacheSaveEv',
    )

  def initCacheSaveDevice(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::initCacheSaveDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#initCacheSaveDevice
    """
    #  void QNetworkReplyImplPrivate::initCacheSaveDevice()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate19initCacheSaveDeviceEv',
    )

  @overload(int)
  def getDownloadBuffer(self, size: int) -> Optional[int]:
    """
    Calls Qt's 'char *QNetworkReplyImplPrivate::getDownloadBuffer(qint64
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#getDownloadBuffer

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QNetworkReplyImplPrivate::getDownloadBuffer(qint64 size)
    return self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate17getDownloadBufferEx', size,
    )

  def finished(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#finished
    """
    #  void QNetworkReplyImplPrivate::finished()
    self.uglySide.call('ritual_ZN24QNetworkReplyImplPrivate8finishedEv')

  @overload(QNetworkReply.NetworkError, str)
  def error(
      self,
      code: QNetworkReply.NetworkError,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkReplyImplPrivate::error(QNetworkReply::NetworkError code, const
    QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#error

    Parameters
    ----------

    code : QNetworkReply.NetworkError
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNetworkReplyImplPrivate::error(QNetworkReply::NetworkError code,
    #      const QString &errorString)
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate5errorEN13QNetworkReply12Networ'
        'kErrorERK7QString',
        code.value, errorString,
    )

  def metaDataChanged(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::metaDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#metaDataChanged
    """
    #  void QNetworkReplyImplPrivate::metaDataChanged()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate15metaDataChangedEv',
    )

  @overload(QUrl)
  def redirectionRequested(self, target: QUrl) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::redirectionRequested(const
    QUrl &target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#redirectionRequested

    Parameters
    ----------

    target : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QNetworkReplyImplPrivate::redirectionRequested(const QUrl
    #      &target)
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate20redirectionRequestedERK4QUrl',
        self._valueOf(target),
    )

  def encrypted(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::encrypted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#encrypted
    """
    #  void QNetworkReplyImplPrivate::encrypted()
    self.uglySide.call('ritual_ZN24QNetworkReplyImplPrivate9encryptedEv')

  @overload(QList[QSslError])
  def sslErrors(self, errors: QList[QSslError]) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::sslErrors(const
    QList<QSslError> &errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#sslErrors

    Parameters
    ----------

    errors : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QNetworkReplyImplPrivate::sslErrors(const QList<QSslError>
    #      &errors)
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate9sslErrorsERK5QListI9QSslErrorE',
        self._valueOf(errors),
    )

  def readFromBackend(self) -> None:
    """
    Calls Qt's 'void QNetworkReplyImplPrivate::readFromBackend()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#readFromBackend
    """
    #  void QNetworkReplyImplPrivate::readFromBackend()
    self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate15readFromBackendEv',
    )

  def q_func(self) -> Optional[QNetworkReplyImpl]:
    """
    Calls Qt's 'QNetworkReplyImpl *QNetworkReplyImplPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkreplyimplprivate.html#q_func

    Returns
    -------

    Optional[QNetworkReplyImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReplyImpl *QNetworkReplyImplPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QNetworkReplyImplPrivate6q_funcEv',
    )
    from . import QNetworkReplyImpl
    return QNetworkReplyImpl._cuteAt(address)

  @staticmethod
  def _q_copyReadChannelFinished(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyImplPrivate::_q_copyReadChannelFinished()': leans
    on 'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate._q_copyReadChannelFinished' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyImplPrivate::_q_copyReadChannelFinished()': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def _q_copyReadyRead(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyImplPrivate::_q_copyReadyRead()': leans on
    'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate._q_copyReadyRead' has no cute function "
        "yet. Qt's 'void QNetworkReplyImplPrivate::_q_copyReadyRead()': "
        "leans on 'QNetworkReplyPrivate::progressSignalInterval', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def _q_startOperation(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyImplPrivate::_q_startOperation()': leans on
    'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate._q_startOperation' has no cute function "
        "yet. Qt's 'void QNetworkReplyImplPrivate::_q_startOperation()': "
        "leans on 'QNetworkReplyPrivate::progressSignalInterval', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def appendDownstreamData(*__, **_) -> Never:
    """
    - Qt's 'void
      QNetworkReplyImplPrivate::appendDownstreamData(QByteDataBuffer &data)':
      leans on 'QNetworkReplyPrivate::progressSignalInterval', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'void QNetworkReplyImplPrivate::appendDownstreamData(QIODevice
      *data)': leans on 'QNetworkReplyPrivate::progressSignalInterval', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.appendDownstreamData' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyImplPrivate::appendDownstreamData(QByteDataBuffer "
        "&data)': leans on 'QNetworkReplyPrivate::progressSignalInterval', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's 'void "
        "QNetworkReplyImplPrivate::appendDownstreamData(QIODevice *data)': "
        "leans on 'QNetworkReplyPrivate::progressSignalInterval', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def appendDownstreamDataDownloadBuffer(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkReplyImplPrivate::appendDownstreamDataDownloadBuffer(qint64 a0,
    qint64 a1)': leans on 'QNetworkReplyPrivate::progressSignalInterval',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.appendDownstreamDataDownloadBuffer' has "
        "no cute function yet. Qt's 'void "
        "QNetworkReplyImplPrivate::appendDownstreamDataDownloadBuffer(qint64"
        " a0, qint64 a1)': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def appendDownstreamDataSignalEmissions(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkReplyImplPrivate::appendDownstreamDataSignalEmissions()': leans
    on 'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.appendDownstreamDataSignalEmissions' has "
        "no cute function yet. Qt's 'void "
        "QNetworkReplyImplPrivate::appendDownstreamDataSignalEmissions()': "
        "leans on 'QNetworkReplyPrivate::progressSignalInterval', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def consume(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyImplPrivate::consume(qint64 count)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.consume' has no cute function yet. Qt's "
        "'void QNetworkReplyImplPrivate::consume(qint64 count)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def emitUploadProgress(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyImplPrivate::emitUploadProgress(qint64 bytesSent,
    qint64 bytesTotal)': leans on
    'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.emitUploadProgress' has no cute function "
        "yet. Qt's 'void "
        "QNetworkReplyImplPrivate::emitUploadProgress(qint64 bytesSent, "
        "qint64 bytesTotal)': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def handleNotifications(*__, **_) -> Never:
    """
    Qt's 'void QNetworkReplyImplPrivate::handleNotifications()': leans on
    'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.handleNotifications' has no cute "
        "function yet. Qt's 'void "
        "QNetworkReplyImplPrivate::handleNotifications()': leans on "
        "'QNetworkReplyPrivate::progressSignalInterval', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setDownloadBuffer(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkReplyImplPrivate::setDownloadBuffer(QSharedPointer<char> sp,
    qint64 size)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.setDownloadBuffer' has no cute function "
        "yet. Qt's 'void "
        "QNetworkReplyImplPrivate::setDownloadBuffer(QSharedPointer<char> "
        "sp, qint64 size)': takes a type Python has no way to hand over yet."
    )

  @staticmethod
  def setup(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkReplyImplPrivate::setup(QNetworkAccessManager::Operation op,
    const QNetworkRequest &request, QIODevice *outgoingData)': leans on
    'QNetworkReplyPrivate::progressSignalInterval', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkReplyImplPrivate.setup' has no cute function yet. Qt's "
        "'void "
        "QNetworkReplyImplPrivate::setup(QNetworkAccessManager::Operation "
        "op, const QNetworkRequest &request, QIODevice *outgoingData)': "
        "leans on 'QNetworkReplyPrivate::progressSignalInterval', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
