"""
QTcpServerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qtcpserver_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTcpServerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QAbstractSocket, QAbstractSocketEngineReceiver

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAuthenticator, QHostAddress, QNetworkProxy, QTcpServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QHostAddress = WAIT['QHostAddress']
  QNetworkProxy = WAIT['QNetworkProxy']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTcpServerPrivate(QObjectPrivate, QAbstractSocketEngineReceiver):
  """
  The cute side of Qt's QTcpServerPrivate: a plain Python object standing in
  front of one C++ QTcpServerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QTcpServerPrivate is
  built on Qt's QObjectPrivate, and has everything that class has. It is
  built on the cute 'QAbstractSocketEngineReceiver' as well, as Qt's
  QTcpServerPrivate is built on Qt's QAbstractSocketEngineReceiver too, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QTcpServerPrivate that has a ritual and that Python
  can call so far, 10 names in all: 'q_func', 'resolveProxy',
  'configureCreatedSocket', 'totalPendingConnections', 'readNotification',
  'closeNotification', 'writeNotification', 'exceptionNotification',
  'connectionNotification', 'proxyAuthenticationRequired'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QTcpServerPrivate that Python can read are attributes, 11 in all:
  'pendingConnections', 'port', 'address', 'socketType', 'state',
  'socketEngine', 'serverSocketError', 'serverSocketErrorString',
  'listenBacklog', 'maxConnections', 'proxy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTcpServer *QTcpServerPrivate::q_func() const': takes in
    Python what 'QTcpServer *QTcpServerPrivate::q_func()' takes.
  - Qt's 'QTcpServerPrivate::~QTcpServerPrivate()': the destructor: Python
    never removes a C++ QTcpServerPrivate.

  What to expect
  --------------

  - The C++ QTcpServerPrivate is created at the first use, not by
    'QTcpServerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTcpServerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTcpServerPrivate'

  #  Qt's QTcpServerPrivate is built on more than one class. The part of a
  #  C++ QTcpServerPrivate that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QAbstractSocketEngineReceiver':
          'ritual_cast_QTcpServerPrivate_QAbstractSocketEngineReceiver',
  }

  #  A C++ QTcpServerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTcpServerPrivate'

  #  The functions Qt calls itself that QTcpServerPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'configureCreatedSocket': (
          ('_ZN17QTcpServerPrivate22configureCreatedSocketEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'totalPendingConnections': (
          ('_ZNK17QTcpServerPrivate23totalPendingConnectionsEv',
           ('int', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTcpServerPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pendingConnections = Field()
  port = Field()
  address = Field()
  socketType = Field()
  state = Field()
  socketEngine = Field()
  serverSocketError = Field()
  serverSocketErrorString = Field()
  listenBacklog = Field()
  maxConnections = Field()
  proxy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pendingConnections.GET
  def _getPendingConnections(self) -> QList[QTcpSocket]:
    """
    Reads Qt's data member 'QList<QTcpSocket *>
    QTcpServerPrivate::pendingConnections' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTcpServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QTcpSocket *>
    #      QTcpServerPrivate::pendingConnections
    address = self.uglySide.call(
        'ritual_get_17QTcpServerPrivate18pendingConnections',
    )
    from . import QTcpSocket
    return QList[QTcpSocket]._cuteInside(address, self)

  @port.GET
  def _getPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QTcpServerPrivate::port'.
    """
    #  reads the data member quint16 QTcpServerPrivate::port
    return self.uglySide.call('ritual_get_17QTcpServerPrivate4port')

  @address.GET
  def _getAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QTcpServerPrivate::address' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTcpServerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHostAddress QTcpServerPrivate::address
    address = self.uglySide.call('ritual_get_17QTcpServerPrivate7address')
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @socketType.GET
  def _getSocketType(self) -> QAbstractSocket.SocketType:
    """
    Reads Qt's data member 'QAbstractSocket::SocketType
    QTcpServerPrivate::socketType'.
    """
    #  reads the data member QAbstractSocket::SocketType
    #      QTcpServerPrivate::socketType
    return QAbstractSocket.SocketType(self.uglySide.call(
        'ritual_get_17QTcpServerPrivate10socketType',
    ))

  @state.GET
  def _getState(self) -> QAbstractSocket.SocketState:
    """
    Reads Qt's data member 'QAbstractSocket::SocketState
    QTcpServerPrivate::state'.
    """
    #  reads the data member QAbstractSocket::SocketState
    #      QTcpServerPrivate::state
    return QAbstractSocket.SocketState(self.uglySide.call(
        'ritual_get_17QTcpServerPrivate5state',
    ))

  @socketEngine.GET
  def _getSocketEngine(self) -> Optional[QAbstractSocketEngine]:
    """
    Reads Qt's data member 'QAbstractSocketEngine *
    QTcpServerPrivate::socketEngine'.
    """
    #  reads the data member QAbstractSocketEngine *
    #      QTcpServerPrivate::socketEngine
    address = self.uglySide.call(
        'ritual_get_17QTcpServerPrivate12socketEngine',
    )
    from . import QAbstractSocketEngine
    return QAbstractSocketEngine._cuteAt(address)

  @serverSocketError.GET
  def _getServerSocketError(self) -> QAbstractSocket.SocketError:
    """
    Reads Qt's data member 'QAbstractSocket::SocketError
    QTcpServerPrivate::serverSocketError'.
    """
    #  reads the data member QAbstractSocket::SocketError
    #      QTcpServerPrivate::serverSocketError
    return QAbstractSocket.SocketError(self.uglySide.call(
        'ritual_get_17QTcpServerPrivate17serverSocketError',
    ))

  @serverSocketErrorString.GET
  def _getServerSocketErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QTcpServerPrivate::serverSocketErrorString'.
    """
    #  reads the data member QString
    #      QTcpServerPrivate::serverSocketErrorString
    return self.uglySide.call(
        'ritual_get_17QTcpServerPrivate23serverSocketErrorString',
    )

  @listenBacklog.GET
  def _getListenBacklog(self) -> int:
    """
    Reads Qt's data member 'int QTcpServerPrivate::listenBacklog'.
    """
    #  reads the data member int QTcpServerPrivate::listenBacklog
    return self.uglySide.call(
        'ritual_get_17QTcpServerPrivate13listenBacklog',
    )

  @maxConnections.GET
  def _getMaxConnections(self) -> int:
    """
    Reads Qt's data member 'int QTcpServerPrivate::maxConnections'.
    """
    #  reads the data member int QTcpServerPrivate::maxConnections
    return self.uglySide.call(
        'ritual_get_17QTcpServerPrivate14maxConnections',
    )

  @proxy.GET
  def _getProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy QTcpServerPrivate::proxy' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTcpServerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkProxy QTcpServerPrivate::proxy
    address = self.uglySide.call('ritual_get_17QTcpServerPrivate5proxy')
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  def totalPendingConnections(self) -> int:
    """
    Calls Qt's 'int QTcpServerPrivate::totalPendingConnections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#totalPendingConnections
    """
    #  int QTcpServerPrivate::totalPendingConnections() const
    ritual = 'ritual_ZNK17QTcpServerPrivate23totalPendingConnectionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QTcpServerPrivate23totalPendingConnectionsEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pendingConnections.SET
  def _setPendingConnections(self, value: QList[QTcpSocket]) -> None:
    """
    Writes Qt's data member 'QList<QTcpSocket *>
    QTcpServerPrivate::pendingConnections'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QTcpSocket
    if isinstance(value, (list, tuple)):
      value = QList[QTcpSocket](value)
    if not isinstance(value, QList[QTcpSocket]):
      raise TypeException('pendingConnections', value, QList[QTcpSocket])
    #  writes the data member QList<QTcpSocket *>
    #      QTcpServerPrivate::pendingConnections
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate18pendingConnections',
        self._valueOf(value),
    )

  @port.SET
  def _setPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QTcpServerPrivate::port'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('port', value, int)
    #  writes the data member quint16 QTcpServerPrivate::port
    self.uglySide.call('ritual_set_17QTcpServerPrivate4port', value)

  @address.SET
  def _setAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress QTcpServerPrivate::address'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('address', value, QHostAddress)
    #  writes the data member QHostAddress QTcpServerPrivate::address
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate7address', self._valueOf(value),
    )

  @socketType.SET
  def _setSocketType(self, value: QAbstractSocket.SocketType) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketType
    QTcpServerPrivate::socketType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketType):
      raise TypeException('socketType', value, QAbstractSocket.SocketType)
    #  writes the data member QAbstractSocket::SocketType
    #      QTcpServerPrivate::socketType
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate10socketType', value.value,
    )

  @state.SET
  def _setState(self, value: QAbstractSocket.SocketState) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketState
    QTcpServerPrivate::state'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketState):
      raise TypeException('state', value, QAbstractSocket.SocketState)
    #  writes the data member QAbstractSocket::SocketState
    #      QTcpServerPrivate::state
    self.uglySide.call('ritual_set_17QTcpServerPrivate5state', value.value)

  @socketEngine.SET
  def _setSocketEngine(self, value: QAbstractSocketEngine) -> None:
    """
    Writes Qt's data member 'QAbstractSocketEngine *
    QTcpServerPrivate::socketEngine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractSocketEngine
    if not isinstance(value, (QAbstractSocketEngine, NoneType)):
      raise TypeException(
          'socketEngine', value, QAbstractSocketEngine, NoneType)
    #  writes the data member QAbstractSocketEngine *
    #      QTcpServerPrivate::socketEngine
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate12socketEngine',
        self._addressOf(value),
    )

  @serverSocketError.SET
  def _setServerSocketError(
      self,
      value: QAbstractSocket.SocketError,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketError
    QTcpServerPrivate::serverSocketError'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketError):
      raise TypeException(
          'serverSocketError', value, QAbstractSocket.SocketError)
    #  writes the data member QAbstractSocket::SocketError
    #      QTcpServerPrivate::serverSocketError
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate17serverSocketError', value.value,
    )

  @serverSocketErrorString.SET
  def _setServerSocketErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QTcpServerPrivate::serverSocketErrorString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('serverSocketErrorString', value, str)
    #  writes the data member QString
    #      QTcpServerPrivate::serverSocketErrorString
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate23serverSocketErrorString', value,
    )

  @listenBacklog.SET
  def _setListenBacklog(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTcpServerPrivate::listenBacklog'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('listenBacklog', value, int)
    #  writes the data member int QTcpServerPrivate::listenBacklog
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate13listenBacklog', value,
    )

  @maxConnections.SET
  def _setMaxConnections(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTcpServerPrivate::maxConnections'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxConnections', value, int)
    #  writes the data member int QTcpServerPrivate::maxConnections
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate14maxConnections', value,
    )

  @proxy.SET
  def _setProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy QTcpServerPrivate::proxy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy QTcpServerPrivate::proxy
    self.uglySide.call(
        'ritual_set_17QTcpServerPrivate5proxy', self._valueOf(value),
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
    Notes what was given, for Qt's 'QTcpServerPrivate::QTcpServerPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#QTcpServerPrivate
    """
    #  QTcpServerPrivate::QTcpServerPrivate()
    self._noteCreation(QTcpServerPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QTcpServerPrivateC1Ev',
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

  def q_func(self) -> Optional[QTcpServer]:
    """
    Calls Qt's 'QTcpServer *QTcpServerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtcpserverprivate.html#q_func

    Returns
    -------

    Optional[QTcpServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTcpServer *QTcpServerPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QTcpServerPrivate6q_funcEv')
    from . import QTcpServer
    return QTcpServer._cuteAt(address)

  @overload(QHostAddress, int)
  def resolveProxy(self, address: QHostAddress, port: int) -> QNetworkProxy:
    """
    Calls Qt's 'QNetworkProxy QTcpServerPrivate::resolveProxy(const
    QHostAddress &address, quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#resolveProxy

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.

    Returns
    -------

    QNetworkProxy
      A new cute QNetworkProxy around the copy Qt gave back. Python owns it.
    """
    #  QNetworkProxy QTcpServerPrivate::resolveProxy(const QHostAddress
    #      &address, quint16 port)
    address = self.uglySide.call(
        'ritual_ZN17QTcpServerPrivate12resolveProxyERK12QHostAddresst',
        self._valueOf(address), port,
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteOwning(address)

  def configureCreatedSocket(self) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::configureCreatedSocket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#configureCreatedSocket
    """
    #  void QTcpServerPrivate::configureCreatedSocket()
    ritual = 'ritual_ZN17QTcpServerPrivate22configureCreatedSocketEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QTcpServerPrivate22configureCreatedSocketEv'
    self.uglySide.call(ritual)

  def readNotification(self) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::readNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#readNotification
    """
    #  void QTcpServerPrivate::readNotification()
    ritual = 'ritual_ZN17QTcpServerPrivate16readNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QTcpServerPrivate16readNotificationEv'
    self.uglySide.call(ritual)

  def closeNotification(self) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::closeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#closeNotification
    """
    #  void QTcpServerPrivate::closeNotification()
    ritual = 'ritual_ZN17QTcpServerPrivate17closeNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QTcpServerPrivate17closeNotificationEv'
    self.uglySide.call(ritual)

  def writeNotification(self) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::writeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#writeNotification
    """
    #  void QTcpServerPrivate::writeNotification()
    ritual = 'ritual_ZN17QTcpServerPrivate17writeNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QTcpServerPrivate17writeNotificationEv'
    self.uglySide.call(ritual)

  def exceptionNotification(self) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::exceptionNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#exceptionNotification
    """
    #  void QTcpServerPrivate::exceptionNotification()
    ritual = 'ritual_ZN17QTcpServerPrivate21exceptionNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QTcpServerPrivate21exceptionNotificationEv'
    self.uglySide.call(ritual)

  def connectionNotification(self) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::connectionNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#connectionNotification
    """
    #  void QTcpServerPrivate::connectionNotification()
    ritual = 'ritual_ZN17QTcpServerPrivate22connectionNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QTcpServerPrivate22connectionNotificationEv'
    self.uglySide.call(ritual)

  @overload(QNetworkProxy, QAuthenticator)
  @overload(QNetworkProxy, NoneType)
  def proxyAuthenticationRequired(
      self,
      proxy: QNetworkProxy,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void QTcpServerPrivate::proxyAuthenticationRequired(const
    QNetworkProxy &a0, QAuthenticator *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtcpserverprivate.html#proxyAuthenticationRequired

    Parameters
    ----------

    proxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTcpServerPrivate::proxyAuthenticationRequired(const
    #      QNetworkProxy &a0, QAuthenticator *a1)
    ritual = (
        'ritual_ZN17QTcpServerPrivate27proxyAuthenticationRequiredERK13QNet'
        'workProxyP14QAuthenticator')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QTcpServerPrivate27proxyAuthenticationRequiredERK'
          '13QNetworkProxyP14QAuthenticator')
    self.uglySide.call(
        ritual, self._valueOf(proxy), self._addressOf(authenticator),
    )
