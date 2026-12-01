"""
QHttpServerHttp1ProtocolHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverhttp1protocolhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerHttp1ProtocolHandler to be private: it declares the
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
from . import QHttpServerResponder, QHttpServerStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
  from ..QtNetwork import QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QHttpHeaders = WAIT['QHttpHeaders']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServerHttp1ProtocolHandler(QHttpServerStream):
  """
  The cute side of Qt's QHttpServerHttp1ProtocolHandler: a plain Python
  object standing in front of one C++ QHttpServerHttp1ProtocolHandler.

  It is built on the cute 'QHttpServerStream', as Qt's
  QHttpServerHttp1ProtocolHandler is built on Qt's QHttpServerStream, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpServerHttp1ProtocolHandler that has a ritual
  and that Python can call so far, 10 names in all: 'metaObject',
  'startHandlingRequest', 'socketDisconnected', 'write', 'writeBeginChunked',
  'writeStatusAndHeaders', 'writeHeader', 'addConnectionAndKeepAliveHeaders',
  'checkKeepAliveTimeout', 'closeConnection'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QHttpServerHttp1ProtocolHandler that Python can read are
  attributes, 11 in all: 'server', 'socket', 'tcpSocket', 'localSocket',
  'm_filter', 'm_configuration', 'handlingRequest', 'protocolChanged',
  'lastActiveTimer', 'useHttp1_1', 'keepAlive'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHttpServerHttp1ProtocolHandler::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QHttpServerHttp1ProtocolHandler::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  11 of the 26 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 3 leans on
  'QHttpServerParser; 2 not a gap; 1 leans on
  'QHttpServerHttp1ProtocolHandler.

  What to expect
  --------------

  - The C++ QHttpServerHttp1ProtocolHandler is created at the first use, not
    by 'QHttpServerHttp1ProtocolHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpServerHttp1ProtocolHandler.
  - Qt tells when it has removed the C++ QHttpServerHttp1ProtocolHandler.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QHttpServerHttp1ProtocolHandler that has no cute
    function yet, '__init__', 'completeWriting', 'handleReadyRead',
    'resumeListening', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QHttpServerHttp1ProtocolHandler, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class TransferState(CuteNum, scoped=True):
    """
    The enum 'QHttpServerHttp1ProtocolHandler::TransferState' of Qt, with the
    4 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Ready = Kee[int](0)
    HeadersSent = Kee[int](1)
    ChunkedTransferBegun = Kee[int](2)
    IODeviceTransferBegun = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerHttp1ProtocolHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerHttp1ProtocolHandler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  server = Field()
  socket = Field()
  tcpSocket = Field()
  localSocket = Field()
  m_filter = Field()
  m_configuration = Field()
  handlingRequest = Field()
  protocolChanged = Field()
  lastActiveTimer = Field()
  useHttp1_1 = Field()
  keepAlive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @server.GET
  def _getServer(self) -> Optional[QAbstractHttpServer]:
    """
    Reads Qt's data member 'QAbstractHttpServer *
    QHttpServerHttp1ProtocolHandler::server'.
    """
    #  reads the data member QAbstractHttpServer *
    #      QHttpServerHttp1ProtocolHandler::server
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler6server',
    )
    from . import QAbstractHttpServer
    return QAbstractHttpServer._cuteAt(address)

  @socket.GET
  def _getSocket(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QHttpServerHttp1ProtocolHandler::socket'.
    """
    #  reads the data member QIODevice *
    #      QHttpServerHttp1ProtocolHandler::socket
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler6socket',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @tcpSocket.GET
  def _getTcpSocket(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket *
    QHttpServerHttp1ProtocolHandler::tcpSocket'.
    """
    #  reads the data member QTcpSocket *
    #      QHttpServerHttp1ProtocolHandler::tcpSocket
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler9tcpSocket',
    )
    from ..QtNetwork import QTcpSocket
    return QTcpSocket._cuteAt(address)

  @localSocket.GET
  def _getLocalSocket(self) -> Optional[QLocalSocket]:
    """
    Reads Qt's data member 'QLocalSocket *
    QHttpServerHttp1ProtocolHandler::localSocket'.
    """
    #  reads the data member QLocalSocket *
    #      QHttpServerHttp1ProtocolHandler::localSocket
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler11localSocket',
    )
    from ..QtNetwork import QLocalSocket
    return QLocalSocket._cuteAt(address)

  @m_filter.GET
  def _getM_filter(self) -> Optional[QHttpServerRequestFilter]:
    """
    Reads Qt's data member 'QHttpServerRequestFilter *
    QHttpServerHttp1ProtocolHandler::m_filter'.
    """
    #  reads the data member QHttpServerRequestFilter *
    #      QHttpServerHttp1ProtocolHandler::m_filter
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler8m_filter',
    )
    from . import QHttpServerRequestFilter
    return QHttpServerRequestFilter._cuteAt(address)

  @m_configuration.GET
  def _getM_configuration(self) -> Optional[QHttpServerConfiguration]:
    """
    Reads Qt's data member 'QHttpServerConfiguration *
    QHttpServerHttp1ProtocolHandler::m_configuration'.
    """
    #  reads the data member QHttpServerConfiguration *
    #      QHttpServerHttp1ProtocolHandler::m_configuration
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler15m_configuration',
    )
    from . import QHttpServerConfiguration
    return QHttpServerConfiguration._cuteAt(address)

  @handlingRequest.GET
  def _getHandlingRequest(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::handlingRequest'.
    """
    #  reads the data member bool
    #      QHttpServerHttp1ProtocolHandler::handlingRequest
    return self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler15handlingRequest',
    )

  @protocolChanged.GET
  def _getProtocolChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::protocolChanged'.
    """
    #  reads the data member bool
    #      QHttpServerHttp1ProtocolHandler::protocolChanged
    return self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler15protocolChanged',
    )

  @lastActiveTimer.GET
  def _getLastActiveTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QHttpServerHttp1ProtocolHandler::lastActiveTimer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpServerHttp1ProtocolHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QElapsedTimer
    #      QHttpServerHttp1ProtocolHandler::lastActiveTimer
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler15lastActiveTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @useHttp1_1.GET
  def _getUseHttp1_1(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::useHttp1_1'.
    """
    #  reads the data member bool QHttpServerHttp1ProtocolHandler::useHttp1_1
    return self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler10useHttp1_1',
    )

  @keepAlive.GET
  def _getKeepAlive(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerHttp1ProtocolHandler::keepAlive'.
    """
    #  reads the data member bool QHttpServerHttp1ProtocolHandler::keepAlive
    return self.uglySide.call(
        'ritual_get_31QHttpServerHttp1ProtocolHandler9keepAlive',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QHttpServerHttp1ProtocolHandler::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHttpServerHttp1ProtocolHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QHttpServerHttp1ProtocolHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @server.SET
  def _setServer(self, value: QAbstractHttpServer) -> None:
    """
    Writes Qt's data member 'QAbstractHttpServer *
    QHttpServerHttp1ProtocolHandler::server'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractHttpServer
    if not isinstance(value, (QAbstractHttpServer, NoneType)):
      raise TypeException('server', value, QAbstractHttpServer, NoneType)
    #  writes the data member QAbstractHttpServer *
    #      QHttpServerHttp1ProtocolHandler::server
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler6server',
        self._addressOf(value),
    )

  @socket.SET
  def _setSocket(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QHttpServerHttp1ProtocolHandler::socket'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('socket', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QHttpServerHttp1ProtocolHandler::socket
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler6socket',
        self._addressOf(value),
    )

  @tcpSocket.SET
  def _setTcpSocket(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket *
    QHttpServerHttp1ProtocolHandler::tcpSocket'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('tcpSocket', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket *
    #      QHttpServerHttp1ProtocolHandler::tcpSocket
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler9tcpSocket',
        self._addressOf(value),
    )

  @localSocket.SET
  def _setLocalSocket(self, value: QLocalSocket) -> None:
    """
    Writes Qt's data member 'QLocalSocket *
    QHttpServerHttp1ProtocolHandler::localSocket'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QLocalSocket
    if not isinstance(value, (QLocalSocket, NoneType)):
      raise TypeException('localSocket', value, QLocalSocket, NoneType)
    #  writes the data member QLocalSocket *
    #      QHttpServerHttp1ProtocolHandler::localSocket
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler11localSocket',
        self._addressOf(value),
    )

  @m_filter.SET
  def _setM_filter(self, value: QHttpServerRequestFilter) -> None:
    """
    Writes Qt's data member 'QHttpServerRequestFilter *
    QHttpServerHttp1ProtocolHandler::m_filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpServerRequestFilter
    if not isinstance(value, (QHttpServerRequestFilter, NoneType)):
      raise TypeException(
          'm_filter', value, QHttpServerRequestFilter, NoneType)
    #  writes the data member QHttpServerRequestFilter *
    #      QHttpServerHttp1ProtocolHandler::m_filter
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler8m_filter',
        self._addressOf(value),
    )

  @m_configuration.SET
  def _setM_configuration(self, value: QHttpServerConfiguration) -> None:
    """
    Writes Qt's data member 'QHttpServerConfiguration *
    QHttpServerHttp1ProtocolHandler::m_configuration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QHttpServerConfiguration
    if not isinstance(value, (QHttpServerConfiguration, NoneType)):
      raise TypeException(
          'm_configuration', value, QHttpServerConfiguration, NoneType)
    #  writes the data member QHttpServerConfiguration *
    #      QHttpServerHttp1ProtocolHandler::m_configuration
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler15m_configuration',
        self._addressOf(value),
    )

  @handlingRequest.SET
  def _setHandlingRequest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::handlingRequest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('handlingRequest', value, bool)
    #  writes the data member bool
    #      QHttpServerHttp1ProtocolHandler::handlingRequest
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler15handlingRequest',
        value,
    )

  @protocolChanged.SET
  def _setProtocolChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::protocolChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('protocolChanged', value, bool)
    #  writes the data member bool
    #      QHttpServerHttp1ProtocolHandler::protocolChanged
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler15protocolChanged',
        value,
    )

  @lastActiveTimer.SET
  def _setLastActiveTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QHttpServerHttp1ProtocolHandler::lastActiveTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('lastActiveTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QHttpServerHttp1ProtocolHandler::lastActiveTimer
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler15lastActiveTimer',
        self._valueOf(value),
    )

  @useHttp1_1.SET
  def _setUseHttp1_1(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::useHttp1_1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useHttp1_1', value, bool)
    #  writes the data member bool
    #      QHttpServerHttp1ProtocolHandler::useHttp1_1
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler10useHttp1_1', value,
    )

  @keepAlive.SET
  def _setKeepAlive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpServerHttp1ProtocolHandler::keepAlive'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('keepAlive', value, bool)
    #  writes the data member bool QHttpServerHttp1ProtocolHandler::keepAlive
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp1ProtocolHandler9keepAlive', value,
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
    Qt's 'QHttpServerHttp1ProtocolHandler::QHttpServerHttp1ProtocolHandler(
    QAbstractHttpServer *server, QIODevice *socket, QHttpServerRequestFilter
    *filter, QHttpServerConfiguration *config)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'lcHttpServerHttp1Handler'.
    """
    raise NotImplementedError(
        "'QHttpServerHttp1ProtocolHandler.__init__' has no cute function "
        "yet. Qt's "
        "'QHttpServerHttp1ProtocolHandler::QHttpServerHttp1ProtocolHandler(Q"
        "AbstractHttpServer *server, QIODevice *socket, "
        "QHttpServerRequestFilter *filter, QHttpServerConfiguration "
        "*config)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'lcHttpServerHttp1Handler'.")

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

  def startHandlingRequest(self) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp1ProtocolHandler::startHandlingRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html
    """
    #  void QHttpServerHttp1ProtocolHandler::startHandlingRequest()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler20startHandlingRequestEv',
    )

  def socketDisconnected(self) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::socketDisconnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html
    """
    #  void QHttpServerHttp1ProtocolHandler::socketDisconnected()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler18socketDisconnectedEv',
    )

  @overload(QByteArray, QHttpHeaders, QHttpServerResponder.StatusCode, int)
  def write(
      self,
      body: QByteArray,
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::write(const QByteArray
    &body, const QHttpHeaders &headers, QHttpServerResponder::StatusCode
    status, quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html#write

    Parameters
    ----------

    body : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    status : QHttpServerResponder.StatusCode
      Passed on as its number.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp1ProtocolHandler::write(const QByteArray &body,
    #      const QHttpHeaders &headers, QHttpServerResponder::StatusCode
    #      status, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler5writeERK10QByteArrayRK1'
        '2QHttpHeadersN20QHttpServerResponder10StatusCodeEj',
        self._valueOf(body), self._valueOf(headers), status.value, streamId,
    )

  @overload(QHttpServerResponder.StatusCode, int)
  def write(
      self,
      status: QHttpServerResponder.StatusCode,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp1ProtocolHandler::write(QHttpServerResponder::StatusCode
    status, quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html#write

    Parameters
    ----------

    status : QHttpServerResponder.StatusCode
      Passed on as its number.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp1ProtocolHandler::write(QHttpServerResponder::
    #      StatusCode status, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler5writeEN20QHttpServerRes'
        'ponder10StatusCodeEj',
        status.value, streamId,
    )

  @overload(QByteArray)
  def write(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::write(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html#write

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpServerHttp1ProtocolHandler::write(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler5writeERK10QByteArray',
        self._valueOf(data),
    )

  @overload(bytes)
  def write(self, body: bytes) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::write(const char *body,
    qint64 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html#write

    Parameters
    ----------

    body : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QHttpServerHttp1ProtocolHandler::write(const char *body, qint64
    #      size)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler5writeEPKcx',
        body, len(body),
    )

  @overload(QHttpHeaders, QHttpServerResponder.StatusCode, int)
  def writeBeginChunked(
      self,
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::writeBeginChunked(const
    QHttpHeaders &headers, QHttpServerResponder::StatusCode status, quint32
    streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    status : QHttpServerResponder.StatusCode
      Passed on as its number.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp1ProtocolHandler::writeBeginChunked(const
    #      QHttpHeaders &headers, QHttpServerResponder::StatusCode status,
    #      quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler17writeBeginChunkedERK12'
        'QHttpHeadersN20QHttpServerResponder10StatusCodeEj',
        self._valueOf(headers), status.value, streamId,
    )

  @overload(QHttpServerResponder.StatusCode, QHttpHeaders)
  def writeStatusAndHeaders(
      self,
      status: QHttpServerResponder.StatusCode,
      headers: QHttpHeaders,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::writeStatusAndHeaders(
    QHttpServerResponder::StatusCode status, const QHttpHeaders &headers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html

    Parameters
    ----------

    status : QHttpServerResponder.StatusCode
      Passed on as its number.

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.
    """
    #  void QHttpServerHttp1ProtocolHandler::writeStatusAndHeaders(
    #      QHttpServerResponder::StatusCode status, const QHttpHeaders
    #      &headers)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler21writeStatusAndHeadersE'
        'N20QHttpServerResponder10StatusCodeERK12QHttpHeaders',
        status.value, self._valueOf(headers),
    )

  @overload(QByteArray, QByteArray)
  def writeHeader(self, key: QByteArray, value: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::writeHeader(const
    QByteArray &key, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html#writeHeader

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpServerHttp1ProtocolHandler::writeHeader(const QByteArray
    #      &key, const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler11writeHeaderERK10QByteA'
        'rrayS2_',
        self._valueOf(key), self._valueOf(value),
    )

  @overload(QHttpHeaders)
  def addConnectionAndKeepAliveHeaders(self, headers: QHttpHeaders) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp1ProtocolHandler::addConnectionAndKeepAliveHeaders(
    QHttpHeaders &headers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void
    #      QHttpServerHttp1ProtocolHandler::addConnectionAndKeepAliveHeaders(
    #      QHttpHeaders &headers)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler32addConnectionAndKeepAl'
        'iveHeadersER12QHttpHeaders',
        self._addressOf(headers),
    )

  def checkKeepAliveTimeout(self) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp1ProtocolHandler::checkKeepAliveTimeout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html
    """
    #  void QHttpServerHttp1ProtocolHandler::checkKeepAliveTimeout()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler21checkKeepAliveTimeoutE'
        'v',
    )

  def closeConnection(self) -> None:
    """
    Calls Qt's 'void QHttpServerHttp1ProtocolHandler::closeConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp1protocolhandler.html
    """
    #  void QHttpServerHttp1ProtocolHandler::closeConnection()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp1ProtocolHandler15closeConnectionEv',
    )

  @staticmethod
  def completeWriting(*__, **_) -> Never:
    """
    Qt's 'void QHttpServerHttp1ProtocolHandler::completeWriting()': leans on
    'QHttpServerParser::readHeader(QIODevice*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpServerHttp1ProtocolHandler.completeWriting' has no cute "
        "function yet. Qt's 'void "
        "QHttpServerHttp1ProtocolHandler::completeWriting()': leans on "
        "'QHttpServerParser::readHeader(QIODevice*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def handleReadyRead(*__, **_) -> Never:
    """
    Qt's 'void QHttpServerHttp1ProtocolHandler::handleReadyRead()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'lcHttpServerHttp1Handler'.
    """
    raise NotImplementedError(
        "'QHttpServerHttp1ProtocolHandler.handleReadyRead' has no cute "
        "function yet. Qt's 'void "
        "QHttpServerHttp1ProtocolHandler::handleReadyRead()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'lcHttpServerHttp1Handler'.")

  @staticmethod
  def resumeListening(*__, **_) -> Never:
    """
    Qt's 'void QHttpServerHttp1ProtocolHandler::resumeListening()': leans on
    'QHttpServerParser::readHeader(QIODevice*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpServerHttp1ProtocolHandler.resumeListening' has no cute "
        "function yet. Qt's 'void "
        "QHttpServerHttp1ProtocolHandler::resumeListening()': leans on "
        "'QHttpServerParser::readHeader(QIODevice*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
