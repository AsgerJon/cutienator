"""
QHttpNetworkReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkreply_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpNetworkReplyPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QHttpNetworkHeaderPrivate, QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QByteArrayView, QIODevice, QUrl
  from . import QByteDataBuffer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QByteDataBuffer = WAIT['QByteDataBuffer']
  QIODevice = WAIT['QIODevice']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpNetworkReplyPrivate(QObjectPrivate, QHttpNetworkHeaderPrivate):
  """
  The cute side of Qt's QHttpNetworkReplyPrivate: a plain Python object
  standing in front of one C++ QHttpNetworkReplyPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QHttpNetworkReplyPrivate
  is built on Qt's QObjectPrivate, and has everything that class has. It is
  built on the cute 'QHttpNetworkHeaderPrivate' as well, as Qt's
  QHttpNetworkReplyPrivate is built on Qt's QHttpNetworkHeaderPrivate too,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpNetworkReplyPrivate that has a ritual and that
  Python can call so far, 22 names in all: 'readStatus', 'parseStatus',
  'readHeader', 'parseHeader', 'appendHeaderField', 'readBody',
  'readBodyVeryFast', 'readBodyFast', 'clear', 'clearHttpLayerInformation',
  'readReplyBodyRaw', 'readReplyBodyChunked', 'getChunkSize',
  'isRedirecting', 'shouldEmitSignals', 'expectContent', 'eraseData',
  'bytesAvailable', 'isChunked', 'isConnectionCloseEnabled', 'isCompressed',
  'removeAutoDecompressHeader'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QHttpNetworkReplyPrivate that Python
  can read are attributes, 27 in all: 'request', 'ssl', 'errorString',
  'bodyLength', 'contentRead', 'totalProgress', 'fragment',
  'chunkedTransferEncoding', 'connectionCloseEnabled',
  'forceConnectionCloseEnabled', 'lastChunkRead', 'currentChunkSize',
  'currentChunkRead', 'readBufferMaxSize', 'totallyUploadedData',
  'removedContentLength', 'connection', 'connectionChannel', 'httpErrorCode',
  'autoDecompress', 'responseData', 'requestIsPrepared', 'pipeliningUsed',
  'h2Used', 'downstreamLimited', 'userProvidedDownloadBuffer', 'redirectUrl';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpNetworkReplyPrivate::~QHttpNetworkReplyPrivate()': the
    destructor: Python never removes a C++ QHttpNetworkReplyPrivate.
  - Qt's 'writes the data member QPointer<QHttpNetworkConnection>
    QHttpNetworkReplyPrivate::connection': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QHttpNetworkConnectionChannel>
    QHttpNetworkReplyPrivate::connectionChannel': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member char *
    QHttpNetworkReplyPrivate::userProvidedDownloadBuffer': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QHttpNetworkReplyPrivate is created at the first use, not by
    'QHttpNetworkReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpNetworkReplyPrivate.
  """

  #  The enums Qt writes inside QHttpNetworkReplyPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ReplyState(CuteNum):
    """
    The enum 'QHttpNetworkReplyPrivate::ReplyState' of Qt, with the 6 names
    Qt gives in it.
    """

    NothingDoneState = Kee[int](0)
    ReadingStatusState = Kee[int](1)
    ReadingHeaderState = Kee[int](2)
    ReadingDataState = Kee[int](3)
    AllDoneState = Kee[int](4)
    Aborted = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpNetworkReplyPrivate'

  #  Qt's QHttpNetworkReplyPrivate is built on more than one class. The part
  #  of a C++ QHttpNetworkReplyPrivate that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QHttpNetworkHeaderPrivate':
          'ritual_cast_QHttpNetworkReplyPrivate_QHttpNetworkHeaderPrivate',
  }

  #  What C++ makes a QHttpNetworkReplyPrivate of, unasked, where a
  #  QHttpNetworkReplyPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QHttpNetworkReplyPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QUrl',)

  #  A C++ QHttpNetworkReplyPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpNetworkReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpNetworkReplyPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  request = Field()
  ssl = Field()
  errorString = Field()
  bodyLength = Field()
  contentRead = Field()
  totalProgress = Field()
  fragment = Field()
  chunkedTransferEncoding = Field()
  connectionCloseEnabled = Field()
  forceConnectionCloseEnabled = Field()
  lastChunkRead = Field()
  currentChunkSize = Field()
  currentChunkRead = Field()
  readBufferMaxSize = Field()
  totallyUploadedData = Field()
  removedContentLength = Field()
  connection = Field()
  connectionChannel = Field()
  httpErrorCode = Field()
  autoDecompress = Field()
  responseData = Field()
  requestIsPrepared = Field()
  pipeliningUsed = Field()
  h2Used = Field()
  downstreamLimited = Field()
  userProvidedDownloadBuffer = Field()
  redirectUrl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @request.GET
  def _getRequest(self) -> QHttpNetworkRequest:
    """
    Reads Qt's data member 'QHttpNetworkRequest
    QHttpNetworkReplyPrivate::request' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QHttpNetworkReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpNetworkRequest
    #      QHttpNetworkReplyPrivate::request
    address = self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate7request',
    )
    from . import QHttpNetworkRequest
    return QHttpNetworkRequest._cuteInside(address, self)

  @ssl.GET
  def _getSsl(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkReplyPrivate::ssl'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::ssl
    return self.uglySide.call('ritual_get_24QHttpNetworkReplyPrivate3ssl')

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QHttpNetworkReplyPrivate::errorString'.
    """
    #  reads the data member QString QHttpNetworkReplyPrivate::errorString
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate11errorString',
    )

  @bodyLength.GET
  def _getBodyLength(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpNetworkReplyPrivate::bodyLength'.
    """
    #  reads the data member qint64 QHttpNetworkReplyPrivate::bodyLength
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate10bodyLength',
    )

  @contentRead.GET
  def _getContentRead(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpNetworkReplyPrivate::contentRead'.
    """
    #  reads the data member qint64 QHttpNetworkReplyPrivate::contentRead
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate11contentRead',
    )

  @totalProgress.GET
  def _getTotalProgress(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpNetworkReplyPrivate::totalProgress'.
    """
    #  reads the data member qint64 QHttpNetworkReplyPrivate::totalProgress
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate13totalProgress',
    )

  @fragment.GET
  def _getFragment(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpNetworkReplyPrivate::fragment' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpNetworkReplyPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QHttpNetworkReplyPrivate::fragment
    address = self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate8fragment',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @chunkedTransferEncoding.GET
  def _getChunkedTransferEncoding(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkReplyPrivate::chunkedTransferEncoding'.
    """
    #  reads the data member bool
    #      QHttpNetworkReplyPrivate::chunkedTransferEncoding
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate23chunkedTransferEncoding',
    )

  @connectionCloseEnabled.GET
  def _getConnectionCloseEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkReplyPrivate::connectionCloseEnabled'.
    """
    #  reads the data member bool
    #      QHttpNetworkReplyPrivate::connectionCloseEnabled
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate22connectionCloseEnabled',
    )

  @forceConnectionCloseEnabled.GET
  def _getForceConnectionCloseEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkReplyPrivate::forceConnectionCloseEnabled'.
    """
    #  reads the data member bool
    #      QHttpNetworkReplyPrivate::forceConnectionCloseEnabled
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate27forceConnectionCloseEnabled',
    )

  @lastChunkRead.GET
  def _getLastChunkRead(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkReplyPrivate::lastChunkRead'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::lastChunkRead
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate13lastChunkRead',
    )

  @currentChunkSize.GET
  def _getCurrentChunkSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpNetworkReplyPrivate::currentChunkSize'.
    """
    #  reads the data member qint64
    #      QHttpNetworkReplyPrivate::currentChunkSize
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate16currentChunkSize',
    )

  @currentChunkRead.GET
  def _getCurrentChunkRead(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpNetworkReplyPrivate::currentChunkRead'.
    """
    #  reads the data member qint64
    #      QHttpNetworkReplyPrivate::currentChunkRead
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate16currentChunkRead',
    )

  @readBufferMaxSize.GET
  def _getReadBufferMaxSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpNetworkReplyPrivate::readBufferMaxSize'.
    """
    #  reads the data member qint64
    #      QHttpNetworkReplyPrivate::readBufferMaxSize
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate17readBufferMaxSize',
    )

  @totallyUploadedData.GET
  def _getTotallyUploadedData(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpNetworkReplyPrivate::totallyUploadedData'.
    """
    #  reads the data member qint64
    #      QHttpNetworkReplyPrivate::totallyUploadedData
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate19totallyUploadedData',
    )

  @removedContentLength.GET
  def _getRemovedContentLength(self) -> int:
    """
    Reads Qt's data member 'qint64
    QHttpNetworkReplyPrivate::removedContentLength'.
    """
    #  reads the data member qint64
    #      QHttpNetworkReplyPrivate::removedContentLength
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate20removedContentLength',
    )

  @connection.GET
  def _getConnection(self) -> Optional[QHttpNetworkConnection]:
    """
    Reads Qt's data member 'QPointer<QHttpNetworkConnection>
    QHttpNetworkReplyPrivate::connection'.
    """
    #  reads the data member QPointer<QHttpNetworkConnection>
    #      QHttpNetworkReplyPrivate::connection
    address = self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate10connection',
    )
    from . import QHttpNetworkConnection
    return QHttpNetworkConnection._cuteAt(address)

  @connectionChannel.GET
  def _getConnectionChannel(self) -> Optional[QHttpNetworkConnectionChannel]:
    """
    Reads Qt's data member 'QPointer<QHttpNetworkConnectionChannel>
    QHttpNetworkReplyPrivate::connectionChannel'.
    """
    #  reads the data member QPointer<QHttpNetworkConnectionChannel>
    #      QHttpNetworkReplyPrivate::connectionChannel
    address = self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate17connectionChannel',
    )
    from . import QHttpNetworkConnectionChannel
    return QHttpNetworkConnectionChannel._cuteAt(address)

  @httpErrorCode.GET
  def _getHttpErrorCode(self) -> QNetworkReply.NetworkError:
    """
    Reads Qt's data member 'QNetworkReply::NetworkError
    QHttpNetworkReplyPrivate::httpErrorCode'.
    """
    #  reads the data member QNetworkReply::NetworkError
    #      QHttpNetworkReplyPrivate::httpErrorCode
    return QNetworkReply.NetworkError(self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate13httpErrorCode',
    ))

  @autoDecompress.GET
  def _getAutoDecompress(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkReplyPrivate::autoDecompress'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::autoDecompress
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate14autoDecompress',
    )

  @responseData.GET
  def _getResponseData(self) -> QByteDataBuffer:
    """
    Reads Qt's data member 'QByteDataBuffer
    QHttpNetworkReplyPrivate::responseData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpNetworkReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteDataBuffer
    #      QHttpNetworkReplyPrivate::responseData
    address = self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate12responseData',
    )
    from . import QByteDataBuffer
    return QByteDataBuffer._cuteInside(address, self)

  @requestIsPrepared.GET
  def _getRequestIsPrepared(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkReplyPrivate::requestIsPrepared'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::requestIsPrepared
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate17requestIsPrepared',
    )

  @pipeliningUsed.GET
  def _getPipeliningUsed(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkReplyPrivate::pipeliningUsed'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::pipeliningUsed
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate14pipeliningUsed',
    )

  @h2Used.GET
  def _getH2Used(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkReplyPrivate::h2Used'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::h2Used
    return self.uglySide.call('ritual_get_24QHttpNetworkReplyPrivate6h2Used')

  @downstreamLimited.GET
  def _getDownstreamLimited(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkReplyPrivate::downstreamLimited'.
    """
    #  reads the data member bool QHttpNetworkReplyPrivate::downstreamLimited
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate17downstreamLimited',
    )

  @userProvidedDownloadBuffer.GET
  def _getUserProvidedDownloadBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'char *
    QHttpNetworkReplyPrivate::userProvidedDownloadBuffer'.
    """
    #  reads the data member char *
    #      QHttpNetworkReplyPrivate::userProvidedDownloadBuffer
    return self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate26userProvidedDownloadBuffer',
    )

  @redirectUrl.GET
  def _getRedirectUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QHttpNetworkReplyPrivate::redirectUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpNetworkReplyPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QHttpNetworkReplyPrivate::redirectUrl
    address = self.uglySide.call(
        'ritual_get_24QHttpNetworkReplyPrivate11redirectUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  def isRedirecting(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::isRedirecting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#isRedirecting
    """
    #  bool QHttpNetworkReplyPrivate::isRedirecting() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpNetworkReplyPrivate13isRedirectingEv',
    )

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::bytesAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#bytesAvailable
    """
    #  qint64 QHttpNetworkReplyPrivate::bytesAvailable() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpNetworkReplyPrivate14bytesAvailableEv',
    )

  def isCompressed(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::isCompressed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#isCompressed
    """
    #  bool QHttpNetworkReplyPrivate::isCompressed() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpNetworkReplyPrivate12isCompressedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @request.SET
  def _setRequest(self, value: QHttpNetworkRequest) -> None:
    """
    Writes Qt's data member 'QHttpNetworkRequest
    QHttpNetworkReplyPrivate::request'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpNetworkRequest
    if not isinstance(value, QHttpNetworkRequest):
      raise TypeException('request', value, QHttpNetworkRequest)
    #  writes the data member QHttpNetworkRequest
    #      QHttpNetworkReplyPrivate::request
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate7request',
        self._valueOf(value),
    )

  @ssl.SET
  def _setSsl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkReplyPrivate::ssl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ssl', value, bool)
    #  writes the data member bool QHttpNetworkReplyPrivate::ssl
    self.uglySide.call('ritual_set_24QHttpNetworkReplyPrivate3ssl', value)

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHttpNetworkReplyPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QHttpNetworkReplyPrivate::errorString
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate11errorString', value,
    )

  @bodyLength.SET
  def _setBodyLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpNetworkReplyPrivate::bodyLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bodyLength', value, int)
    #  writes the data member qint64 QHttpNetworkReplyPrivate::bodyLength
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate10bodyLength', value,
    )

  @contentRead.SET
  def _setContentRead(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpNetworkReplyPrivate::contentRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contentRead', value, int)
    #  writes the data member qint64 QHttpNetworkReplyPrivate::contentRead
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate11contentRead', value,
    )

  @totalProgress.SET
  def _setTotalProgress(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpNetworkReplyPrivate::totalProgress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalProgress', value, int)
    #  writes the data member qint64 QHttpNetworkReplyPrivate::totalProgress
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate13totalProgress', value,
    )

  @fragment.SET
  def _setFragment(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpNetworkReplyPrivate::fragment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('fragment', value, QByteArray)
    #  writes the data member QByteArray QHttpNetworkReplyPrivate::fragment
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate8fragment',
        self._valueOf(value),
    )

  @chunkedTransferEncoding.SET
  def _setChunkedTransferEncoding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkReplyPrivate::chunkedTransferEncoding'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('chunkedTransferEncoding', value, bool)
    #  writes the data member bool
    #      QHttpNetworkReplyPrivate::chunkedTransferEncoding
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate23chunkedTransferEncoding',
        value,
    )

  @connectionCloseEnabled.SET
  def _setConnectionCloseEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkReplyPrivate::connectionCloseEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('connectionCloseEnabled', value, bool)
    #  writes the data member bool
    #      QHttpNetworkReplyPrivate::connectionCloseEnabled
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate22connectionCloseEnabled',
        value,
    )

  @forceConnectionCloseEnabled.SET
  def _setForceConnectionCloseEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkReplyPrivate::forceConnectionCloseEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceConnectionCloseEnabled', value, bool)
    #  writes the data member bool
    #      QHttpNetworkReplyPrivate::forceConnectionCloseEnabled
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate27forceConnectionCloseEnabled',
        value,
    )

  @lastChunkRead.SET
  def _setLastChunkRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkReplyPrivate::lastChunkRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastChunkRead', value, bool)
    #  writes the data member bool QHttpNetworkReplyPrivate::lastChunkRead
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate13lastChunkRead', value,
    )

  @currentChunkSize.SET
  def _setCurrentChunkSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpNetworkReplyPrivate::currentChunkSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentChunkSize', value, int)
    #  writes the data member qint64
    #      QHttpNetworkReplyPrivate::currentChunkSize
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate16currentChunkSize', value,
    )

  @currentChunkRead.SET
  def _setCurrentChunkRead(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpNetworkReplyPrivate::currentChunkRead'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentChunkRead', value, int)
    #  writes the data member qint64
    #      QHttpNetworkReplyPrivate::currentChunkRead
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate16currentChunkRead', value,
    )

  @readBufferMaxSize.SET
  def _setReadBufferMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpNetworkReplyPrivate::readBufferMaxSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferMaxSize', value, int)
    #  writes the data member qint64
    #      QHttpNetworkReplyPrivate::readBufferMaxSize
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate17readBufferMaxSize', value,
    )

  @totallyUploadedData.SET
  def _setTotallyUploadedData(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpNetworkReplyPrivate::totallyUploadedData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totallyUploadedData', value, int)
    #  writes the data member qint64
    #      QHttpNetworkReplyPrivate::totallyUploadedData
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate19totallyUploadedData', value,
    )

  @removedContentLength.SET
  def _setRemovedContentLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QHttpNetworkReplyPrivate::removedContentLength'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('removedContentLength', value, int)
    #  writes the data member qint64
    #      QHttpNetworkReplyPrivate::removedContentLength
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate20removedContentLength', value,
    )

  @httpErrorCode.SET
  def _setHttpErrorCode(self, value: QNetworkReply.NetworkError) -> None:
    """
    Writes Qt's data member 'QNetworkReply::NetworkError
    QHttpNetworkReplyPrivate::httpErrorCode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkReply.NetworkError):
      raise TypeException('httpErrorCode', value, QNetworkReply.NetworkError)
    #  writes the data member QNetworkReply::NetworkError
    #      QHttpNetworkReplyPrivate::httpErrorCode
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate13httpErrorCode', value.value,
    )

  @autoDecompress.SET
  def _setAutoDecompress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkReplyPrivate::autoDecompress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoDecompress', value, bool)
    #  writes the data member bool QHttpNetworkReplyPrivate::autoDecompress
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate14autoDecompress', value,
    )

  @responseData.SET
  def _setResponseData(self, value: QByteDataBuffer) -> None:
    """
    Writes Qt's data member 'QByteDataBuffer
    QHttpNetworkReplyPrivate::responseData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QByteDataBuffer
    if not isinstance(value, QByteDataBuffer):
      raise TypeException('responseData', value, QByteDataBuffer)
    #  writes the data member QByteDataBuffer
    #      QHttpNetworkReplyPrivate::responseData
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate12responseData',
        self._valueOf(value),
    )

  @requestIsPrepared.SET
  def _setRequestIsPrepared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkReplyPrivate::requestIsPrepared'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requestIsPrepared', value, bool)
    #  writes the data member bool
    #      QHttpNetworkReplyPrivate::requestIsPrepared
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate17requestIsPrepared', value,
    )

  @pipeliningUsed.SET
  def _setPipeliningUsed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkReplyPrivate::pipeliningUsed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pipeliningUsed', value, bool)
    #  writes the data member bool QHttpNetworkReplyPrivate::pipeliningUsed
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate14pipeliningUsed', value,
    )

  @h2Used.SET
  def _setH2Used(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkReplyPrivate::h2Used'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('h2Used', value, bool)
    #  writes the data member bool QHttpNetworkReplyPrivate::h2Used
    self.uglySide.call('ritual_set_24QHttpNetworkReplyPrivate6h2Used', value)

  @downstreamLimited.SET
  def _setDownstreamLimited(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkReplyPrivate::downstreamLimited'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('downstreamLimited', value, bool)
    #  writes the data member bool
    #      QHttpNetworkReplyPrivate::downstreamLimited
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate17downstreamLimited', value,
    )

  @redirectUrl.SET
  def _setRedirectUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QHttpNetworkReplyPrivate::redirectUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('redirectUrl', value, QUrl)
    #  writes the data member QUrl QHttpNetworkReplyPrivate::redirectUrl
    self.uglySide.call(
        'ritual_set_24QHttpNetworkReplyPrivate11redirectUrl',
        self._valueOf(value),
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
  @overload(QUrl)
  def __init__(self, newUrl: Optional[QUrl] = None) -> None:
    """
    Notes what was given, for Qt's
    'QHttpNetworkReplyPrivate::QHttpNetworkReplyPrivate(const QUrl &newUrl)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html

    Parameters
    ----------

    newUrl : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  QHttpNetworkReplyPrivate::QHttpNetworkReplyPrivate(const QUrl &newUrl)
    if newUrl is None:
      from ..QtCore import QUrl
      newUrl = QUrl()
    self._noteCreation(QHttpNetworkReplyPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QHttpNetworkReplyPrivateC1ERK4QUrl',
        self._valueOf(newUrl),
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

  @overload(QIODevice)
  @overload(NoneType)
  def readStatus(self, socket: Optional[QIODevice]) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::readStatus(QIODevice
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readStatus

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QHttpNetworkReplyPrivate::readStatus(QIODevice *socket)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate10readStatusEP9QIODevice',
        self._addressOf(socket),
    )

  @overload(QByteArrayView)
  def parseStatus(self, status: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::parseStatus(QByteArrayView
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#parseStatus

    Parameters
    ----------

    status : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QHttpNetworkReplyPrivate::parseStatus(QByteArrayView status)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate11parseStatusE14QByteArrayView',
        self._valueOf(status),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def readHeader(self, socket: Optional[QIODevice]) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::readHeader(QIODevice
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readHeader

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QHttpNetworkReplyPrivate::readHeader(QIODevice *socket)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate10readHeaderEP9QIODevice',
        self._addressOf(socket),
    )

  @overload(QByteArrayView)
  def parseHeader(self, header: QByteArrayView) -> None:
    """
    Calls Qt's 'void QHttpNetworkReplyPrivate::parseHeader(QByteArrayView
    header)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#parseHeader

    Parameters
    ----------

    header : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QHttpNetworkReplyPrivate::parseHeader(QByteArrayView header)
    self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate11parseHeaderE14QByteArrayView',
        self._valueOf(header),
    )

  @overload(QByteArray, QByteArray)
  def appendHeaderField(self, name: QByteArray, data: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpNetworkReplyPrivate::appendHeaderField(const
    QByteArray &name, const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#appendHeaderField

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpNetworkReplyPrivate::appendHeaderField(const QByteArray
    #      &name, const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate17appendHeaderFieldERK10QByteAr'
        'rayS2_',
        self._valueOf(name), self._valueOf(data),
    )

  @overload(QIODevice, QByteDataBuffer)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QByteDataBuffer)
  @overload(NoneType, NoneType)
  def readBody(
      self,
      socket: Optional[QIODevice],
      out: Optional[QByteDataBuffer],
  ) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::readBody(QIODevice *socket,
    QByteDataBuffer *out)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readBody

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    out : Optional[QByteDataBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QHttpNetworkReplyPrivate::readBody(QIODevice *socket,
    #      QByteDataBuffer *out)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate8readBodyEP9QIODeviceP15QByteDa'
        'taBuffer',
        self._addressOf(socket), self._addressOf(out),
    )

  @overload(QIODevice, object)
  @overload(NoneType, object)
  def readBodyVeryFast(self, socket: Optional[QIODevice], b: object) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::readBodyVeryFast(QIODevice
    *socket, char *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readBodyVeryFast

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    b : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  qint64 QHttpNetworkReplyPrivate::readBodyVeryFast(QIODevice *socket,
    #      char *b)
    b = self._memoryOf(b, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate16readBodyVeryFastEP9QIODeviceP'
        'c',
        self._addressOf(socket), b[0],
    )

  @overload(QIODevice, QByteDataBuffer)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QByteDataBuffer)
  @overload(NoneType, NoneType)
  def readBodyFast(
      self,
      socket: Optional[QIODevice],
      rb: Optional[QByteDataBuffer],
  ) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::readBodyFast(QIODevice
    *socket, QByteDataBuffer *rb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readBodyFast

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rb : Optional[QByteDataBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QHttpNetworkReplyPrivate::readBodyFast(QIODevice *socket,
    #      QByteDataBuffer *rb)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate12readBodyFastEP9QIODeviceP15QB'
        'yteDataBuffer',
        self._addressOf(socket), self._addressOf(rb),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkReplyPrivate::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#clear
    """
    #  void QHttpNetworkReplyPrivate::clear()
    self.uglySide.call('ritual_ZN24QHttpNetworkReplyPrivate5clearEv')

  def clearHttpLayerInformation(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkReplyPrivate::clearHttpLayerInformation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html
    """
    #  void QHttpNetworkReplyPrivate::clearHttpLayerInformation()
    self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate25clearHttpLayerInformationEv',
    )

  @overload(QIODevice, QByteDataBuffer, int)
  @overload(QIODevice, NoneType, int)
  @overload(NoneType, QByteDataBuffer, int)
  @overload(NoneType, NoneType, int)
  def readReplyBodyRaw(
      self,
      in_: Optional[QIODevice],
      out: Optional[QByteDataBuffer],
      size: int,
  ) -> int:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::readReplyBodyRaw(QIODevice
    *in, QByteDataBuffer *out, qint64 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readReplyBodyRaw

    Parameters
    ----------

    in_ : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    out : Optional[QByteDataBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is.
    """
    #  qint64 QHttpNetworkReplyPrivate::readReplyBodyRaw(QIODevice *in,
    #      QByteDataBuffer *out, qint64 size)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate16readReplyBodyRawEP9QIODeviceP'
        '15QByteDataBufferx',
        self._addressOf(in_), self._addressOf(out), size,
    )

  @overload(QIODevice, QByteDataBuffer)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QByteDataBuffer)
  @overload(NoneType, NoneType)
  def readReplyBodyChunked(
      self,
      in_: Optional[QIODevice],
      out: Optional[QByteDataBuffer],
  ) -> int:
    """
    Calls Qt's 'qint64
    QHttpNetworkReplyPrivate::readReplyBodyChunked(QIODevice *in,
    QByteDataBuffer *out)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#readReplyBodyChunked

    Parameters
    ----------

    in_ : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    out : Optional[QByteDataBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qint64 QHttpNetworkReplyPrivate::readReplyBodyChunked(QIODevice *in,
    #      QByteDataBuffer *out)
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate20readReplyBodyChunkedEP9QIODev'
        'iceP15QByteDataBuffer',
        self._addressOf(in_), self._addressOf(out),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def getChunkSize(self, in_: Optional[QIODevice]) -> Tuple[int, int]:
    """
    Calls Qt's 'qint64 QHttpNetworkReplyPrivate::getChunkSize(QIODevice *in,
    qint64 *chunkSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#getChunkSize

    Parameters
    ----------

    in_ : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'chunkSize'.
    """
    #  qint64 QHttpNetworkReplyPrivate::getChunkSize(QIODevice *in, qint64
    #      *chunkSize)
    chunkSize = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate12getChunkSizeEP9QIODevicePx',
        self._addressOf(in_), ctypes.addressof(chunkSize),
    )
    return given, chunkSize.value

  def shouldEmitSignals(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::shouldEmitSignals()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#shouldEmitSignals
    """
    #  bool QHttpNetworkReplyPrivate::shouldEmitSignals()
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate17shouldEmitSignalsEv',
    )

  def expectContent(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::expectContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#expectContent
    """
    #  bool QHttpNetworkReplyPrivate::expectContent()
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate13expectContentEv',
    )

  def eraseData(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkReplyPrivate::eraseData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#eraseData
    """
    #  void QHttpNetworkReplyPrivate::eraseData()
    self.uglySide.call('ritual_ZN24QHttpNetworkReplyPrivate9eraseDataEv')

  def isChunked(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::isChunked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html#isChunked
    """
    #  bool QHttpNetworkReplyPrivate::isChunked()
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate9isChunkedEv',
    )

  def isConnectionCloseEnabled(self) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkReplyPrivate::isConnectionCloseEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html
    """
    #  bool QHttpNetworkReplyPrivate::isConnectionCloseEnabled()
    return self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate24isConnectionCloseEnabledEv',
    )

  def removeAutoDecompressHeader(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkReplyPrivate::removeAutoDecompressHeader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkreplyprivate.html
    """
    #  void QHttpNetworkReplyPrivate::removeAutoDecompressHeader()
    self.uglySide.call(
        'ritual_ZN24QHttpNetworkReplyPrivate26removeAutoDecompressHeaderEv',
    )
