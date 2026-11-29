"""
QHttpServerParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverparser_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpServerParser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QHttpServerRequest, QHttpServerResponder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QByteArrayView, QIODevice
  from ..QtNetwork import QHostAddress
  from . import QHttpServerRequestFilter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QHostAddress = WAIT['QHostAddress']
  QHttpServerRequestFilter = WAIT['QHttpServerRequestFilter']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServerParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerParser: a plain Python object standing in
  front of one C++ QHttpServerParser.

  C++ hands a QHttpServerParser around as a copy, so every C++
  QHttpServerParser behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttpServerParser that has a ritual and that Python
  can call so far, 11 names in all: 'parseRequestLine', 'sendContinue',
  'readBodyFast', 'readRequestBodyRaw', 'getChunkSize', 'sendError',
  'isUrlSizeAllowed', 'clear', 'contentLength', 'headerField',
  'getClientIpAddressAndPort'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QHttpServerParser that Python can read
  are attributes, 23 in all: 'port', 'headerParser', 'remoteAddress',
  'remotePort', 'localAddress', 'localPort', 'filter', 'url', 'method',
  'headers', 'body', 'handling', 'bodyLength', 'contentRead',
  'chunkedTransferEncoding', 'lastChunkRead', 'currentChunkRead',
  'currentChunkSize', 'upgrade', 'majorVersion', 'minorVersion', 'fragment',
  'bodyBuffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerParser::~QHttpServerParser()': the destructor: Python
    removes its C++ QHttpServerParser by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 19 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QHttpServerParser.

  What to expect
  --------------

  - The C++ QHttpServerParser is created at the first use, not by
    'QHttpServerParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerParser back gives a copy the ritual made
    for Python, in a new cute QHttpServerParser.
  - Each name of Qt's QHttpServerParser that has no cute function yet,
    'parse', 'readHeader', 'readRequestBodyChunked', 'readRequestLine', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QHttpServerParser, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum, scoped=True):
    """
    The enum 'QHttpServerParser::State' of Qt, with the 6 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NothingDone = Kee[int](0)
    ReadingRequestLine = Kee[int](1)
    ReadingHeader = Kee[int](2)
    ExpectContinue = Kee[int](3)
    ReadingData = Kee[int](4)
    AllDone = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerParser'

  #  Qt's '~QHttpServerParser()'. Naming it makes this a value class: Python
  #  owns every C++ QHttpServerParser behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QHttpServerParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  port = Field()
  headerParser = Field()
  remoteAddress = Field()
  remotePort = Field()
  localAddress = Field()
  localPort = Field()
  filter = Field()
  url = Field()
  method = Field()
  headers = Field()
  body = Field()
  handling = Field()
  bodyLength = Field()
  contentRead = Field()
  chunkedTransferEncoding = Field()
  lastChunkRead = Field()
  currentChunkRead = Field()
  currentChunkSize = Field()
  upgrade = Field()
  majorVersion = Field()
  minorVersion = Field()
  fragment = Field()
  bodyBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @port.GET
  def _getPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QHttpServerParser::port'.
    """
    #  reads the data member quint16 QHttpServerParser::port
    return self.uglySide.call('ritual_get_17QHttpServerParser4port')

  @headerParser.GET
  def _getHeaderParser(self) -> QHttpHeaderParser:
    """
    Reads Qt's data member 'QHttpHeaderParser
    QHttpServerParser::headerParser' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QHttpServerParser. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpHeaderParser
    #      QHttpServerParser::headerParser
    address = self.uglySide.call(
        'ritual_get_17QHttpServerParser12headerParser',
    )
    from ..QtNetwork import QHttpHeaderParser
    return QHttpHeaderParser._cuteInside(address, self)

  @remoteAddress.GET
  def _getRemoteAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QHttpServerParser::remoteAddress' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerParser. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHostAddress QHttpServerParser::remoteAddress
    address = self.uglySide.call(
        'ritual_get_17QHttpServerParser13remoteAddress',
    )
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @remotePort.GET
  def _getRemotePort(self) -> int:
    """
    Reads Qt's data member 'quint16 QHttpServerParser::remotePort'.
    """
    #  reads the data member quint16 QHttpServerParser::remotePort
    return self.uglySide.call('ritual_get_17QHttpServerParser10remotePort')

  @localAddress.GET
  def _getLocalAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QHttpServerParser::localAddress' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerParser. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHostAddress QHttpServerParser::localAddress
    address = self.uglySide.call(
        'ritual_get_17QHttpServerParser12localAddress',
    )
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @localPort.GET
  def _getLocalPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QHttpServerParser::localPort'.
    """
    #  reads the data member quint16 QHttpServerParser::localPort
    return self.uglySide.call('ritual_get_17QHttpServerParser9localPort')

  @filter.GET
  def _getFilter(self) -> Optional[QHttpServerRequestFilter]:
    """
    Reads Qt's data member 'QHttpServerRequestFilter *
    QHttpServerParser::filter'.
    """
    #  reads the data member QHttpServerRequestFilter *
    #      QHttpServerParser::filter
    address = self.uglySide.call('ritual_get_17QHttpServerParser6filter')
    from . import QHttpServerRequestFilter
    return QHttpServerRequestFilter._cuteAt(address)

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QHttpServerParser::url' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QHttpServerParser. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QHttpServerParser::url
    address = self.uglySide.call('ritual_get_17QHttpServerParser3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> QHttpServerRequest.Method:
    """
    Reads Qt's data member 'QHttpServerRequest::Method
    QHttpServerParser::method'.
    """
    #  reads the data member QHttpServerRequest::Method
    #      QHttpServerParser::method
    return QHttpServerRequest.Method(self.uglySide.call(
        'ritual_get_17QHttpServerParser6method',
    ))

  @headers.GET
  def _getHeaders(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders QHttpServerParser::headers' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerParser. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHttpHeaders QHttpServerParser::headers
    address = self.uglySide.call('ritual_get_17QHttpServerParser7headers')
    from ..QtNetwork import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  @body.GET
  def _getBody(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpServerParser::body' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHttpServerParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QHttpServerParser::body
    address = self.uglySide.call('ritual_get_17QHttpServerParser4body')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @handling.GET
  def _getHandling(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerParser::handling'.
    """
    #  reads the data member bool QHttpServerParser::handling
    return self.uglySide.call('ritual_get_17QHttpServerParser8handling')

  @bodyLength.GET
  def _getBodyLength(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerParser::bodyLength'.
    """
    #  reads the data member qsizetype QHttpServerParser::bodyLength
    return self.uglySide.call('ritual_get_17QHttpServerParser10bodyLength')

  @contentRead.GET
  def _getContentRead(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerParser::contentRead'.
    """
    #  reads the data member qsizetype QHttpServerParser::contentRead
    return self.uglySide.call('ritual_get_17QHttpServerParser11contentRead')

  @chunkedTransferEncoding.GET
  def _getChunkedTransferEncoding(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerParser::chunkedTransferEncoding'.
    """
    #  reads the data member bool QHttpServerParser::chunkedTransferEncoding
    return self.uglySide.call(
        'ritual_get_17QHttpServerParser23chunkedTransferEncoding',
    )

  @lastChunkRead.GET
  def _getLastChunkRead(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerParser::lastChunkRead'.
    """
    #  reads the data member bool QHttpServerParser::lastChunkRead
    return self.uglySide.call(
        'ritual_get_17QHttpServerParser13lastChunkRead',
    )

  @currentChunkRead.GET
  def _getCurrentChunkRead(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerParser::currentChunkRead'.
    """
    #  reads the data member qsizetype QHttpServerParser::currentChunkRead
    return self.uglySide.call(
        'ritual_get_17QHttpServerParser16currentChunkRead',
    )

  @currentChunkSize.GET
  def _getCurrentChunkSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerParser::currentChunkSize'.
    """
    #  reads the data member qsizetype QHttpServerParser::currentChunkSize
    return self.uglySide.call(
        'ritual_get_17QHttpServerParser16currentChunkSize',
    )

  @upgrade.GET
  def _getUpgrade(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerParser::upgrade'.
    """
    #  reads the data member bool QHttpServerParser::upgrade
    return self.uglySide.call('ritual_get_17QHttpServerParser7upgrade')

  @majorVersion.GET
  def _getMajorVersion(self) -> int:
    """
    Reads Qt's data member 'int QHttpServerParser::majorVersion'.
    """
    #  reads the data member int QHttpServerParser::majorVersion
    return self.uglySide.call('ritual_get_17QHttpServerParser12majorVersion')

  @minorVersion.GET
  def _getMinorVersion(self) -> int:
    """
    Reads Qt's data member 'int QHttpServerParser::minorVersion'.
    """
    #  reads the data member int QHttpServerParser::minorVersion
    return self.uglySide.call('ritual_get_17QHttpServerParser12minorVersion')

  @fragment.GET
  def _getFragment(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpServerParser::fragment' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHttpServerParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QHttpServerParser::fragment
    address = self.uglySide.call('ritual_get_17QHttpServerParser8fragment')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @bodyBuffer.GET
  def _getBodyBuffer(self) -> QByteDataBuffer:
    """
    Reads Qt's data member 'QByteDataBuffer QHttpServerParser::bodyBuffer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerParser. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteDataBuffer QHttpServerParser::bodyBuffer
    address = self.uglySide.call(
        'ritual_get_17QHttpServerParser10bodyBuffer',
    )
    from ..QtNetwork import QByteDataBuffer
    return QByteDataBuffer._cuteInside(address, self)

  def contentLength(self) -> int:
    """
    Calls Qt's 'qint64 QHttpServerParser::contentLength() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#contentLength
    """
    #  qint64 QHttpServerParser::contentLength() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpServerParser13contentLengthEv',
    )

  @overload(QByteArray)
  def headerField(self, name: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray QHttpServerParser::headerField(const QByteArray
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverparser.html#headerField

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QHttpServerParser::headerField(const QByteArray &name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QHttpServerParser11headerFieldERK10QByteArray',
        self._valueOf(name),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def getClientIpAddressAndPort(self) -> str:
    """
    Calls Qt's 'QString QHttpServerParser::getClientIpAddressAndPort()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#getClientIpAddressAndPort

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHttpServerParser::getClientIpAddressAndPort() const
    return self.uglySide.call(
        'ritual_ZNK17QHttpServerParser25getClientIpAddressAndPortEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @port.SET
  def _setPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QHttpServerParser::port'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('port', value, int)
    #  writes the data member quint16 QHttpServerParser::port
    self.uglySide.call('ritual_set_17QHttpServerParser4port', value)

  @headerParser.SET
  def _setHeaderParser(self, value: QHttpHeaderParser) -> None:
    """
    Writes Qt's data member 'QHttpHeaderParser
    QHttpServerParser::headerParser'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtNetwork import QHttpHeaderParser
    if not isinstance(value, QHttpHeaderParser):
      raise TypeException('headerParser', value, QHttpHeaderParser)
    #  writes the data member QHttpHeaderParser
    #      QHttpServerParser::headerParser
    self.uglySide.call(
        'ritual_set_17QHttpServerParser12headerParser', self._valueOf(value),
    )

  @remoteAddress.SET
  def _setRemoteAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress QHttpServerParser::remoteAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('remoteAddress', value, QHostAddress)
    #  writes the data member QHostAddress QHttpServerParser::remoteAddress
    self.uglySide.call(
        'ritual_set_17QHttpServerParser13remoteAddress',
        self._valueOf(value),
    )

  @remotePort.SET
  def _setRemotePort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QHttpServerParser::remotePort'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('remotePort', value, int)
    #  writes the data member quint16 QHttpServerParser::remotePort
    self.uglySide.call('ritual_set_17QHttpServerParser10remotePort', value)

  @localAddress.SET
  def _setLocalAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress QHttpServerParser::localAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('localAddress', value, QHostAddress)
    #  writes the data member QHostAddress QHttpServerParser::localAddress
    self.uglySide.call(
        'ritual_set_17QHttpServerParser12localAddress', self._valueOf(value),
    )

  @localPort.SET
  def _setLocalPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QHttpServerParser::localPort'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('localPort', value, int)
    #  writes the data member quint16 QHttpServerParser::localPort
    self.uglySide.call('ritual_set_17QHttpServerParser9localPort', value)

  @filter.SET
  def _setFilter(self, value: QHttpServerRequestFilter) -> None:
    """
    Writes Qt's data member 'QHttpServerRequestFilter *
    QHttpServerParser::filter'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QHttpServerRequestFilter
    if not isinstance(value, (QHttpServerRequestFilter, NoneType)):
      raise TypeException(
          'filter', value, QHttpServerRequestFilter, NoneType)
    #  writes the data member QHttpServerRequestFilter *
    #      QHttpServerParser::filter
    self.uglySide.call(
        'ritual_set_17QHttpServerParser6filter', self._addressOf(value),
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QHttpServerParser::url'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QHttpServerParser::url
    self.uglySide.call(
        'ritual_set_17QHttpServerParser3url', self._valueOf(value),
    )

  @method.SET
  def _setMethod(self, value: QHttpServerRequest.Method) -> None:
    """
    Writes Qt's data member 'QHttpServerRequest::Method
    QHttpServerParser::method'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QHttpServerRequest.Method):
      raise TypeException('method', value, QHttpServerRequest.Method)
    #  writes the data member QHttpServerRequest::Method
    #      QHttpServerParser::method
    self.uglySide.call('ritual_set_17QHttpServerParser6method', value.value)

  @headers.SET
  def _setHeaders(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders QHttpServerParser::headers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('headers', value, QHttpHeaders)
    #  writes the data member QHttpHeaders QHttpServerParser::headers
    self.uglySide.call(
        'ritual_set_17QHttpServerParser7headers', self._valueOf(value),
    )

  @body.SET
  def _setBody(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpServerParser::body'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('body', value, QByteArray)
    #  writes the data member QByteArray QHttpServerParser::body
    self.uglySide.call(
        'ritual_set_17QHttpServerParser4body', self._valueOf(value),
    )

  @handling.SET
  def _setHandling(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpServerParser::handling'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('handling', value, bool)
    #  writes the data member bool QHttpServerParser::handling
    self.uglySide.call('ritual_set_17QHttpServerParser8handling', value)

  @bodyLength.SET
  def _setBodyLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpServerParser::bodyLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bodyLength', value, int)
    #  writes the data member qsizetype QHttpServerParser::bodyLength
    self.uglySide.call('ritual_set_17QHttpServerParser10bodyLength', value)

  @contentRead.SET
  def _setContentRead(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpServerParser::contentRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contentRead', value, int)
    #  writes the data member qsizetype QHttpServerParser::contentRead
    self.uglySide.call('ritual_set_17QHttpServerParser11contentRead', value)

  @chunkedTransferEncoding.SET
  def _setChunkedTransferEncoding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpServerParser::chunkedTransferEncoding'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('chunkedTransferEncoding', value, bool)
    #  writes the data member bool QHttpServerParser::chunkedTransferEncoding
    self.uglySide.call(
        'ritual_set_17QHttpServerParser23chunkedTransferEncoding', value,
    )

  @lastChunkRead.SET
  def _setLastChunkRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpServerParser::lastChunkRead'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastChunkRead', value, bool)
    #  writes the data member bool QHttpServerParser::lastChunkRead
    self.uglySide.call(
        'ritual_set_17QHttpServerParser13lastChunkRead', value,
    )

  @currentChunkRead.SET
  def _setCurrentChunkRead(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpServerParser::currentChunkRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentChunkRead', value, int)
    #  writes the data member qsizetype QHttpServerParser::currentChunkRead
    self.uglySide.call(
        'ritual_set_17QHttpServerParser16currentChunkRead', value,
    )

  @currentChunkSize.SET
  def _setCurrentChunkSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpServerParser::currentChunkSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentChunkSize', value, int)
    #  writes the data member qsizetype QHttpServerParser::currentChunkSize
    self.uglySide.call(
        'ritual_set_17QHttpServerParser16currentChunkSize', value,
    )

  @upgrade.SET
  def _setUpgrade(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpServerParser::upgrade'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('upgrade', value, bool)
    #  writes the data member bool QHttpServerParser::upgrade
    self.uglySide.call('ritual_set_17QHttpServerParser7upgrade', value)

  @majorVersion.SET
  def _setMajorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpServerParser::majorVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('majorVersion', value, int)
    #  writes the data member int QHttpServerParser::majorVersion
    self.uglySide.call('ritual_set_17QHttpServerParser12majorVersion', value)

  @minorVersion.SET
  def _setMinorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpServerParser::minorVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minorVersion', value, int)
    #  writes the data member int QHttpServerParser::minorVersion
    self.uglySide.call('ritual_set_17QHttpServerParser12minorVersion', value)

  @fragment.SET
  def _setFragment(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpServerParser::fragment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('fragment', value, QByteArray)
    #  writes the data member QByteArray QHttpServerParser::fragment
    self.uglySide.call(
        'ritual_set_17QHttpServerParser8fragment', self._valueOf(value),
    )

  @bodyBuffer.SET
  def _setBodyBuffer(self, value: QByteDataBuffer) -> None:
    """
    Writes Qt's data member 'QByteDataBuffer QHttpServerParser::bodyBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QByteDataBuffer
    if not isinstance(value, QByteDataBuffer):
      raise TypeException('bodyBuffer', value, QByteDataBuffer)
    #  writes the data member QByteDataBuffer QHttpServerParser::bodyBuffer
    self.uglySide.call(
        'ritual_set_17QHttpServerParser10bodyBuffer', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerParser:
    """
    Gives a new QHttpServerParser made by Qt's copy constructor: a C++
    QHttpServerParser of its own, which Python owns, holding what this one
    holds.
    """
    return QHttpServerParser(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerParser:
    """As '__copy__': C++ copies a QHttpServerParser whole."""
    return QHttpServerParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHostAddress, int, QHostAddress, int, QHttpServerRequestFilter)
  @overload(QHostAddress, int, QHostAddress, int, NoneType)
  def __init__(
      self,
      remoteAddress: QHostAddress,
      remotePort: int,
      localAddress: QHostAddress,
      localPort: int,
      filter: Optional[QHttpServerRequestFilter],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerParser::QHttpServerParser(const QHostAddress &remoteAddress,
    quint16 remotePort, const QHostAddress &localAddress, quint16 localPort,
    QHttpServerRequestFilter *filter)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#QHttpServerParser

    Parameters
    ----------

    remoteAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    remotePort : int
      Passed on as it is.

    localAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    localPort : int
      Passed on as it is.

    filter : Optional[QHttpServerRequestFilter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QHttpServerParser::QHttpServerParser(const QHostAddress
    #      &remoteAddress, quint16 remotePort, const QHostAddress
    #      &localAddress, quint16 localPort, QHttpServerRequestFilter
    #      *filter)
    self._noteCreation(QHttpServerParser, lambda: Rituals.call(
        'ritual_ZN17QHttpServerParserC1ERK12QHostAddresstS2_tP24QHttpServer'
        'RequestFilter',
        self._valueOf(remoteAddress), remotePort,
        self._valueOf(localAddress), localPort, self._addressOf(filter),
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerParser) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerParser::QHttpServerParser(const QHttpServerParser &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#QHttpServerParser

    Parameters
    ----------

    other : QHttpServerParser
      Passed on as a value: Qt reads the C++ QHttpServerParser, which stays
      Python's own.
    """
    #  QHttpServerParser::QHttpServerParser(const QHttpServerParser &other)
    self._noteCreation(QHttpServerParser, lambda: Rituals.call(
        'ritual_ZN17QHttpServerParserC1ERKS_', self._valueOf(other),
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

  @overload(QByteArrayView)
  def parseRequestLine(self, line: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QHttpServerParser::parseRequestLine(QByteArrayView
    line)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#parseRequestLine

    Parameters
    ----------

    line : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QHttpServerParser::parseRequestLine(QByteArrayView line)
    return self.uglySide.call(
        'ritual_ZN17QHttpServerParser16parseRequestLineE14QByteArrayView',
        self._valueOf(line),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def sendContinue(self, socket: Optional[QIODevice]) -> int:
    """
    Calls Qt's 'qsizetype QHttpServerParser::sendContinue(QIODevice
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#sendContinue

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qsizetype QHttpServerParser::sendContinue(QIODevice *socket)
    return self.uglySide.call(
        'ritual_ZN17QHttpServerParser12sendContinueEP9QIODevice',
        self._addressOf(socket),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def readBodyFast(self, socket: Optional[QIODevice]) -> int:
    """
    Calls Qt's 'qsizetype QHttpServerParser::readBodyFast(QIODevice
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#readBodyFast

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qsizetype QHttpServerParser::readBodyFast(QIODevice *socket)
    return self.uglySide.call(
        'ritual_ZN17QHttpServerParser12readBodyFastEP9QIODevice',
        self._addressOf(socket),
    )

  @overload(QIODevice, int)
  @overload(NoneType, int)
  def readRequestBodyRaw(
      self,
      socket: Optional[QIODevice],
      size: int,
  ) -> int:
    """
    Calls Qt's 'qsizetype QHttpServerParser::readRequestBodyRaw(QIODevice
    *socket, qsizetype size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#readRequestBodyRaw

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is.
    """
    #  qsizetype QHttpServerParser::readRequestBodyRaw(QIODevice *socket,
    #      qsizetype size)
    return self.uglySide.call(
        'ritual_ZN17QHttpServerParser18readRequestBodyRawEP9QIODevicex',
        self._addressOf(socket), size,
    )

  @overload(QIODevice)
  @overload(NoneType)
  def getChunkSize(self, socket: Optional[QIODevice]) -> Tuple[int, int]:
    """
    Calls Qt's 'qsizetype QHttpServerParser::getChunkSize(QIODevice *socket,
    qsizetype *chunkSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#getChunkSize

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'chunkSize'.
    """
    #  qsizetype QHttpServerParser::getChunkSize(QIODevice *socket, qsizetype
    #      *chunkSize)
    chunkSize = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZN17QHttpServerParser12getChunkSizeEP9QIODevicePx',
        self._addressOf(socket), ctypes.addressof(chunkSize),
    )
    return given, chunkSize.value

  @overload(QIODevice, QHttpServerResponder.StatusCode)
  @overload(NoneType, QHttpServerResponder.StatusCode)
  def sendError(
      self,
      socket: Optional[QIODevice],
      error: QHttpServerResponder.StatusCode,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerParser::sendError(QIODevice *socket,
    QHttpServerResponder::StatusCode error)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverparser.html#sendError

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    error : QHttpServerResponder.StatusCode
      Passed on as its number.
    """
    #  void QHttpServerParser::sendError(QIODevice *socket,
    #      QHttpServerResponder::StatusCode error)
    self.uglySide.call(
        'ritual_ZN17QHttpServerParser9sendErrorEP9QIODeviceN20QHttpServerRe'
        'sponder10StatusCodeE',
        self._addressOf(socket), error.value,
    )

  @overload(QByteArrayView)
  def isUrlSizeAllowed(self, requestLine: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QHttpServerParser::isUrlSizeAllowed(QByteArrayView
    requestLine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverparser.html#isUrlSizeAllowed

    Parameters
    ----------

    requestLine : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QHttpServerParser::isUrlSizeAllowed(QByteArrayView requestLine)
    return self.uglySide.call(
        'ritual_ZN17QHttpServerParser16isUrlSizeAllowedE14QByteArrayView',
        self._valueOf(requestLine),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QHttpServerParser::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverparser.html#clear
    """
    #  void QHttpServerParser::clear()
    self.uglySide.call('ritual_ZN17QHttpServerParser5clearEv')

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    - Qt's 'bool QHttpServerParser::parse(QHttp2Stream *socket)': Qt's
      library has no name for it, and its code in Qt's source does not
      compile apart from its file: use of undeclared identifier
      'parseRequestMethod'; did you mean 'parseRequestLine'?.
    - Qt's 'bool QHttpServerParser::parse(QIODevice *socket)': leans on
      'QHttpServerParser::readHeader(QIODevice*)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpServerParser.parse' has no cute function yet. Qt's 'bool "
        "QHttpServerParser::parse(QHttp2Stream *socket)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'parseRequestMethod'; "
        "did you mean 'parseRequestLine'?. Qt's 'bool "
        "QHttpServerParser::parse(QIODevice *socket)': leans on "
        "'QHttpServerParser::readHeader(QIODevice*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def readHeader(*__, **_) -> Never:
    """
    Qt's 'qsizetype QHttpServerParser::readHeader(QIODevice *socket)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcHttpServerParser'; did you mean
    'QHttpServerParser'?.
    """
    raise NotImplementedError(
        "'QHttpServerParser.readHeader' has no cute function yet. Qt's "
        "'qsizetype QHttpServerParser::readHeader(QIODevice *socket)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name "
        "'lcHttpServerParser'; did you mean 'QHttpServerParser'?.")

  @staticmethod
  def readRequestBodyChunked(*__, **_) -> Never:
    """
    Qt's 'qsizetype QHttpServerParser::readRequestBodyChunked(QIODevice
    *socket)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name
    'lcHttpServerParser'; did you mean 'QHttpServerParser'?.
    """
    raise NotImplementedError(
        "'QHttpServerParser.readRequestBodyChunked' has no cute function "
        "yet. Qt's 'qsizetype "
        "QHttpServerParser::readRequestBodyChunked(QIODevice *socket)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name "
        "'lcHttpServerParser'; did you mean 'QHttpServerParser'?.")

  @staticmethod
  def readRequestLine(*__, **_) -> Never:
    """
    Qt's 'qsizetype QHttpServerParser::readRequestLine(QIODevice *socket)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'lcHttpServerParser'; did
    you mean 'QHttpServerParser'?.
    """
    raise NotImplementedError(
        "'QHttpServerParser.readRequestLine' has no cute function yet. Qt's "
        "'qsizetype QHttpServerParser::readRequestLine(QIODevice *socket)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name "
        "'lcHttpServerParser'; did you mean 'QHttpServerParser'?.")
