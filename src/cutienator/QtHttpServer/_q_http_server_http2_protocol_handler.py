"""
QHttpServerHttp2ProtocolHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerHttp2ProtocolHandler to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QHash
from . import QHttpServerResponder, QHttpServerStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
  from ..QtNetwork import QHttp2Stream, QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QHttp2Stream = WAIT['QHttp2Stream']
  QHttpHeaders = WAIT['QHttpHeaders']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServerHttp2ProtocolHandler(QHttpServerStream):
  """
  The cute side of Qt's QHttpServerHttp2ProtocolHandler: a plain Python
  object standing in front of one C++ QHttpServerHttp2ProtocolHandler.

  It is built on the cute 'QHttpServerStream', as Qt's
  QHttpServerHttp2ProtocolHandler is built on Qt's QHttpServerStream, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpServerHttp2ProtocolHandler that has a ritual
  and that Python can call so far, 17 names in all: 'metaObject',
  'responderDestroyed', 'startHandlingRequest', 'socketDisconnected',
  'write', 'writeBeginChunked', 'writeChunk', 'writeEndChunked',
  'writeHeadersAndStatus', 'checkKeepAliveTimeout', 'onStreamCreated',
  'onStreamClosed', 'onStreamHalfClosed', 'sendToStream', 'onDataReceived',
  'getStream', 'enqueueChunk'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  QHttpServerHttp2ProtocolHandler that Python can read are attributes, 10 in
  all: 'm_server', 'm_socket', 'm_tcpSocket', 'm_filter', 'm_connection',
  'm_streamQueue', 'm_streamData', 'm_responders', 'm_responderCounter',
  'lastActiveTimer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHttpServerHttp2ProtocolHandler::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QHttpServerHttp2ProtocolHandler::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QHttpServerHttp2ProtocolHandler::onHeadersReceived(quint32 id,
    const HPack::HttpHeader &headers)': names 'HPack::HttpHeader', which has
    no cute class yet.

  What has no ritual
  ------------------

  5 of the 26 functions Qt declares: 2 not a gap; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QHttpServerHttp2ProtocolHandler; 1 leans on 'vtable for
  QHttpServerStream', which Qt's source does not mark for use from outside Qt
  and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QHttpServerHttp2ProtocolHandler is created at the first use, not
    by 'QHttpServerHttp2ProtocolHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpServerHttp2ProtocolHandler.
  - Qt tells when it has removed the C++ QHttpServerHttp2ProtocolHandler.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QHttpServerHttp2ProtocolHandler that has no cute
    function yet, '__init__', 'onHeadersReceived', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerHttp2ProtocolHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerHttp2ProtocolHandler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_server = Field()
  m_socket = Field()
  m_tcpSocket = Field()
  m_filter = Field()
  m_connection = Field()
  m_streamQueue = Field()
  m_streamData = Field()
  m_responders = Field()
  m_responderCounter = Field()
  lastActiveTimer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_server.GET
  def _getM_server(self) -> Optional[QAbstractHttpServer]:
    """
    Reads Qt's data member 'QAbstractHttpServer *
    QHttpServerHttp2ProtocolHandler::m_server'.
    """
    #  reads the data member QAbstractHttpServer *
    #      QHttpServerHttp2ProtocolHandler::m_server
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler8m_server',
    )
    from . import QAbstractHttpServer
    return QAbstractHttpServer._cuteAt(address)

  @m_socket.GET
  def _getM_socket(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QHttpServerHttp2ProtocolHandler::m_socket'.
    """
    #  reads the data member QIODevice *
    #      QHttpServerHttp2ProtocolHandler::m_socket
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler8m_socket',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_tcpSocket.GET
  def _getM_tcpSocket(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket *
    QHttpServerHttp2ProtocolHandler::m_tcpSocket'.
    """
    #  reads the data member QTcpSocket *
    #      QHttpServerHttp2ProtocolHandler::m_tcpSocket
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler11m_tcpSocket',
    )
    from ..QtNetwork import QTcpSocket
    return QTcpSocket._cuteAt(address)

  @m_filter.GET
  def _getM_filter(self) -> Optional[QHttpServerRequestFilter]:
    """
    Reads Qt's data member 'QHttpServerRequestFilter *
    QHttpServerHttp2ProtocolHandler::m_filter'.
    """
    #  reads the data member QHttpServerRequestFilter *
    #      QHttpServerHttp2ProtocolHandler::m_filter
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler8m_filter',
    )
    from . import QHttpServerRequestFilter
    return QHttpServerRequestFilter._cuteAt(address)

  @m_connection.GET
  def _getM_connection(self) -> Optional[QHttp2Connection]:
    """
    Reads Qt's data member 'QHttp2Connection *
    QHttpServerHttp2ProtocolHandler::m_connection'.
    """
    #  reads the data member QHttp2Connection *
    #      QHttpServerHttp2ProtocolHandler::m_connection
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler12m_connection',
    )
    from ..QtNetwork import QHttp2Connection
    return QHttp2Connection._cuteAt(address)

  @m_streamQueue.GET
  def _getM_streamQueue(self) -> QHash['quint32', QHttpServerHttp2Queue]:
    """
    Reads Qt's data member 'QHash<quint32, QHttpServerHttp2Queue>
    QHttpServerHttp2ProtocolHandler::m_streamQueue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpServerHttp2ProtocolHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<quint32, QHttpServerHttp2Queue>
    #      QHttpServerHttp2ProtocolHandler::m_streamQueue
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler13m_streamQueue',
    )
    from . import QHttpServerHttp2Queue
    return QHash['quint32', QHttpServerHttp2Queue]._cuteInside(address, self)

  @m_streamData.GET
  def _getM_streamData(self) -> QHash['quint32', QHttpServerHttp2Data]:
    """
    Reads Qt's data member 'QHash<quint32, QHttpServerHttp2Data>
    QHttpServerHttp2ProtocolHandler::m_streamData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpServerHttp2ProtocolHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<quint32, QHttpServerHttp2Data>
    #      QHttpServerHttp2ProtocolHandler::m_streamData
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler12m_streamData',
    )
    from . import QHttpServerHttp2Data
    return QHash['quint32', QHttpServerHttp2Data]._cuteInside(address, self)

  @m_responders.GET
  def _getM_responders(
      self,
  ) -> QHash['quint32', QHttpServerResponderPrivate]:
    """
    Reads Qt's data member 'QHash<quint32, QHttpServerResponderPrivate *>
    QHttpServerHttp2ProtocolHandler::m_responders' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpServerHttp2ProtocolHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<quint32, QHttpServerResponderPrivate *>
    #      QHttpServerHttp2ProtocolHandler::m_responders
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler12m_responders',
    )
    from . import QHttpServerResponderPrivate
    return QHash['quint32', QHttpServerResponderPrivate]._cuteInside(address, self)

  @m_responderCounter.GET
  def _getM_responderCounter(self) -> int:
    """
    Reads Qt's data member 'qint32
    QHttpServerHttp2ProtocolHandler::m_responderCounter'.
    """
    #  reads the data member qint32
    #      QHttpServerHttp2ProtocolHandler::m_responderCounter
    return self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler18m_responderCounter',
    )

  @lastActiveTimer.GET
  def _getLastActiveTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QHttpServerHttp2ProtocolHandler::lastActiveTimer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpServerHttp2ProtocolHandler. It keeps this object alive while it is
    held.
    """
    #  reads the data member QElapsedTimer
    #      QHttpServerHttp2ProtocolHandler::lastActiveTimer
    address = self.uglySide.call(
        'ritual_get_31QHttpServerHttp2ProtocolHandler15lastActiveTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QHttpServerHttp2ProtocolHandler::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHttpServerHttp2ProtocolHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QHttpServerHttp2ProtocolHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(int)
  def getStream(self, streamId: int) -> Optional[QHttp2Stream]:
    """
    Calls Qt's 'QHttp2Stream
    *QHttpServerHttp2ProtocolHandler::getStream(quint32 streamId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#getStream

    Parameters
    ----------

    streamId : int
      Passed on as it is.

    Returns
    -------

    Optional[QHttp2Stream]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttp2Stream *QHttpServerHttp2ProtocolHandler::getStream(quint32
    #      streamId) const
    address = self.uglySide.call(
        'ritual_ZNK31QHttpServerHttp2ProtocolHandler9getStreamEj', streamId,
    )
    from ..QtNetwork import QHttp2Stream
    return QHttp2Stream._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_server.SET
  def _setM_server(self, value: QAbstractHttpServer) -> None:
    """
    Writes Qt's data member 'QAbstractHttpServer *
    QHttpServerHttp2ProtocolHandler::m_server'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractHttpServer
    if not isinstance(value, (QAbstractHttpServer, NoneType)):
      raise TypeException('m_server', value, QAbstractHttpServer, NoneType)
    #  writes the data member QAbstractHttpServer *
    #      QHttpServerHttp2ProtocolHandler::m_server
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler8m_server',
        self._addressOf(value),
    )

  @m_socket.SET
  def _setM_socket(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QHttpServerHttp2ProtocolHandler::m_socket'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_socket', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QHttpServerHttp2ProtocolHandler::m_socket
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler8m_socket',
        self._addressOf(value),
    )

  @m_tcpSocket.SET
  def _setM_tcpSocket(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket *
    QHttpServerHttp2ProtocolHandler::m_tcpSocket'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('m_tcpSocket', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket *
    #      QHttpServerHttp2ProtocolHandler::m_tcpSocket
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler11m_tcpSocket',
        self._addressOf(value),
    )

  @m_filter.SET
  def _setM_filter(self, value: QHttpServerRequestFilter) -> None:
    """
    Writes Qt's data member 'QHttpServerRequestFilter *
    QHttpServerHttp2ProtocolHandler::m_filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpServerRequestFilter
    if not isinstance(value, (QHttpServerRequestFilter, NoneType)):
      raise TypeException(
          'm_filter', value, QHttpServerRequestFilter, NoneType)
    #  writes the data member QHttpServerRequestFilter *
    #      QHttpServerHttp2ProtocolHandler::m_filter
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler8m_filter',
        self._addressOf(value),
    )

  @m_connection.SET
  def _setM_connection(self, value: QHttp2Connection) -> None:
    """
    Writes Qt's data member 'QHttp2Connection *
    QHttpServerHttp2ProtocolHandler::m_connection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHttp2Connection
    if not isinstance(value, (QHttp2Connection, NoneType)):
      raise TypeException('m_connection', value, QHttp2Connection, NoneType)
    #  writes the data member QHttp2Connection *
    #      QHttpServerHttp2ProtocolHandler::m_connection
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler12m_connection',
        self._addressOf(value),
    )

  @m_streamQueue.SET
  def _setM_streamQueue(
      self,
      value: QHash['quint32', QHttpServerHttp2Queue],
  ) -> None:
    """
    Writes Qt's data member 'QHash<quint32, QHttpServerHttp2Queue>
    QHttpServerHttp2ProtocolHandler::m_streamQueue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QHttpServerHttp2Queue
    if isinstance(value, (list, tuple)):
      value = QHash['quint32', QHttpServerHttp2Queue](value)
    if not isinstance(value, QHash['quint32', QHttpServerHttp2Queue]):
      raise TypeException(
          'm_streamQueue', value, QHash['quint32', QHttpServerHttp2Queue])
    #  writes the data member QHash<quint32, QHttpServerHttp2Queue>
    #      QHttpServerHttp2ProtocolHandler::m_streamQueue
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler13m_streamQueue',
        self._valueOf(value),
    )

  @m_streamData.SET
  def _setM_streamData(
      self,
      value: QHash['quint32', QHttpServerHttp2Data],
  ) -> None:
    """
    Writes Qt's data member 'QHash<quint32, QHttpServerHttp2Data>
    QHttpServerHttp2ProtocolHandler::m_streamData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QHttpServerHttp2Data
    if isinstance(value, (list, tuple)):
      value = QHash['quint32', QHttpServerHttp2Data](value)
    if not isinstance(value, QHash['quint32', QHttpServerHttp2Data]):
      raise TypeException(
          'm_streamData', value, QHash['quint32', QHttpServerHttp2Data])
    #  writes the data member QHash<quint32, QHttpServerHttp2Data>
    #      QHttpServerHttp2ProtocolHandler::m_streamData
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler12m_streamData',
        self._valueOf(value),
    )

  @m_responders.SET
  def _setM_responders(
      self,
      value: QHash['quint32', QHttpServerResponderPrivate],
  ) -> None:
    """
    Writes Qt's data member 'QHash<quint32, QHttpServerResponderPrivate *>
    QHttpServerHttp2ProtocolHandler::m_responders'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QHttpServerResponderPrivate
    if isinstance(value, (list, tuple)):
      value = QHash['quint32', QHttpServerResponderPrivate](value)
    if not isinstance(value, QHash['quint32', QHttpServerResponderPrivate]):
      raise TypeException(
          'm_responders', value, QHash['quint32', QHttpServerResponderPrivate])
    #  writes the data member QHash<quint32, QHttpServerResponderPrivate *>
    #      QHttpServerHttp2ProtocolHandler::m_responders
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler12m_responders',
        self._valueOf(value),
    )

  @m_responderCounter.SET
  def _setM_responderCounter(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QHttpServerHttp2ProtocolHandler::m_responderCounter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_responderCounter', value, int)
    #  writes the data member qint32
    #      QHttpServerHttp2ProtocolHandler::m_responderCounter
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler18m_responderCounter',
        value,
    )

  @lastActiveTimer.SET
  def _setLastActiveTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QHttpServerHttp2ProtocolHandler::lastActiveTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('lastActiveTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QHttpServerHttp2ProtocolHandler::lastActiveTimer
    self.uglySide.call(
        'ritual_set_31QHttpServerHttp2ProtocolHandler15lastActiveTimer',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QHttpServerHttp2ProtocolHandler::QHttpServerHttp2ProtocolHandler(
    QAbstractHttpServer *server, QIODevice *socket, QHttpServerRequestFilter
    *filter)': leans on 'vtable for QHttpServerStream', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QHttpServerHttp2ProtocolHandler.__init__' has no cute function "
        "yet. Qt's "
        "'QHttpServerHttp2ProtocolHandler::QHttpServerHttp2ProtocolHandler(Q"
        "AbstractHttpServer *server, QIODevice *socket, "
        "QHttpServerRequestFilter *filter)': leans on 'vtable for "
        "QHttpServerStream', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @overload(int)
  def responderDestroyed(self, streamId: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp2ProtocolHandler::responderDestroyed(quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::responderDestroyed(quint32
    #      streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler18responderDestroyedEj',
        streamId,
    )

  def startHandlingRequest(self) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp2ProtocolHandler::startHandlingRequest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html
    """
    #  void QHttpServerHttp2ProtocolHandler::startHandlingRequest()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler20startHandlingRequestEv',
    )

  def socketDisconnected(self) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::socketDisconnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html
    """
    #  void QHttpServerHttp2ProtocolHandler::socketDisconnected()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler18socketDisconnectedEv',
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
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::write(const QByteArray
    &body, const QHttpHeaders &headers, QHttpServerResponder::StatusCode
    status, quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#write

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
    #  void QHttpServerHttp2ProtocolHandler::write(const QByteArray &body,
    #      const QHttpHeaders &headers, QHttpServerResponder::StatusCode
    #      status, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler5writeERK10QByteArrayRK1'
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
    QHttpServerHttp2ProtocolHandler::write(QHttpServerResponder::StatusCode
    status, quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#write

    Parameters
    ----------

    status : QHttpServerResponder.StatusCode
      Passed on as its number.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::write(QHttpServerResponder::
    #      StatusCode status, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler5writeEN20QHttpServerRes'
        'ponder10StatusCodeEj',
        status.value, streamId,
    )

  @overload(QHttpHeaders, QHttpServerResponder.StatusCode, int)
  def writeBeginChunked(
      self,
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::writeBeginChunked(const
    QHttpHeaders &headers, QHttpServerResponder::StatusCode status, quint32
    streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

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
    #  void QHttpServerHttp2ProtocolHandler::writeBeginChunked(const
    #      QHttpHeaders &headers, QHttpServerResponder::StatusCode status,
    #      quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler17writeBeginChunkedERK12'
        'QHttpHeadersN20QHttpServerResponder10StatusCodeEj',
        self._valueOf(headers), status.value, streamId,
    )

  @overload(QByteArray, int)
  def writeChunk(self, body: QByteArray, streamId: int) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::writeChunk(const
    QByteArray &body, quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#writeChunk

    Parameters
    ----------

    body : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::writeChunk(const QByteArray
    #      &body, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler10writeChunkERK10QByteAr'
        'rayj',
        self._valueOf(body), streamId,
    )

  @overload(QByteArray, QHttpHeaders, int)
  def writeEndChunked(
      self,
      data: QByteArray,
      trailers: QHttpHeaders,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::writeEndChunked(const
    QByteArray &data, const QHttpHeaders &trailers, quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    trailers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::writeEndChunked(const QByteArray
    #      &data, const QHttpHeaders &trailers, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler15writeEndChunkedERK10QB'
        'yteArrayRK12QHttpHeadersj',
        self._valueOf(data), self._valueOf(trailers), streamId,
    )

  @overload(QHttpHeaders, QHttpServerResponder.StatusCode, bool, int)
  def writeHeadersAndStatus(
      self,
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
      endStream: bool,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp2ProtocolHandler::writeHeadersAndStatus(const QHttpHeaders
    &headers, QHttpServerResponder::StatusCode status, bool endStream,
    quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    status : QHttpServerResponder.StatusCode
      Passed on as its number.

    endStream : bool
      Passed on as it is.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::writeHeadersAndStatus(const
    #      QHttpHeaders &headers, QHttpServerResponder::StatusCode status,
    #      bool endStream, quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler21writeHeadersAndStatusE'
        'RK12QHttpHeadersN20QHttpServerResponder10StatusCodeEbj',
        self._valueOf(headers), status.value, endStream, streamId,
    )

  def checkKeepAliveTimeout(self) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp2ProtocolHandler::checkKeepAliveTimeout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html
    """
    #  void QHttpServerHttp2ProtocolHandler::checkKeepAliveTimeout()
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler21checkKeepAliveTimeoutE'
        'v',
    )

  @overload(QHttp2Stream)
  @overload(NoneType)
  def onStreamCreated(self, stream: Optional[QHttp2Stream]) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp2ProtocolHandler::onStreamCreated(QHttp2Stream *stream)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    stream : Optional[QHttp2Stream]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpServerHttp2ProtocolHandler::onStreamCreated(QHttp2Stream
    #      *stream)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler15onStreamCreatedEP12QHt'
        'tp2Stream',
        self._addressOf(stream),
    )

  @overload(int)
  def onStreamClosed(self, streamId: int) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::onStreamClosed(quint32
    streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::onStreamClosed(quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler14onStreamClosedEj',
        streamId,
    )

  @overload(int)
  def onStreamHalfClosed(self, streamId: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerHttp2ProtocolHandler::onStreamHalfClosed(quint32 streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::onStreamHalfClosed(quint32
    #      streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler18onStreamHalfClosedEj',
        streamId,
    )

  @overload(int)
  def sendToStream(self, streamId: int) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::sendToStream(quint32
    streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#sendToStream

    Parameters
    ----------

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::sendToStream(quint32 streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler12sendToStreamEj',
        streamId,
    )

  @overload(int, int)
  def onDataReceived(self, id: int, size: int) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::onDataReceived(quint32
    id, qsizetype size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    size : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::onDataReceived(quint32 id,
    #      qsizetype size)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler14onDataReceivedEjx',
        id, size,
    )

  @overload(QByteArray, bool, QHttpHeaders, int)
  def enqueueChunk(
      self,
      body: QByteArray,
      allEnqueued: bool,
      trailers: QHttpHeaders,
      streamId: int,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerHttp2ProtocolHandler::enqueueChunk(const
    QByteArray &body, bool allEnqueued, const QHttpHeaders &trailers, quint32
    streamId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2protocolhandler.html#enqueueChunk

    Parameters
    ----------

    body : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    allEnqueued : bool
      Passed on as it is.

    trailers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    streamId : int
      Passed on as it is.
    """
    #  void QHttpServerHttp2ProtocolHandler::enqueueChunk(const QByteArray
    #      &body, bool allEnqueued, const QHttpHeaders &trailers, quint32
    #      streamId)
    self.uglySide.call(
        'ritual_ZN31QHttpServerHttp2ProtocolHandler12enqueueChunkERK10QByte'
        'ArraybRK12QHttpHeadersj',
        self._valueOf(body), allEnqueued, self._valueOf(trailers), streamId,
    )

  @staticmethod
  def onHeadersReceived(*__, **_) -> Never:
    """
    Qt's 'void QHttpServerHttp2ProtocolHandler::onHeadersReceived(quint32 id,
    const HPack::HttpHeader &headers)': names 'HPack::HttpHeader', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QHttpServerHttp2ProtocolHandler.onHeadersReceived' has no cute "
        "function yet. Qt's 'void "
        "QHttpServerHttp2ProtocolHandler::onHeadersReceived(quint32 id, "
        "const HPack::HttpHeader &headers)': names 'HPack::HttpHeader', "
        "which has no cute class yet.")
