"""
QAbstractHttpServer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/qabstracthttpserver.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtNetwork import QHttp2Configuration, QLocalServer, QTcpServer
  from . import QAbstractHttpServerPrivate, QHttpServerConfiguration
  from . import QHttpServerRequest, QHttpServerResponder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractHttpServerPrivate = WAIT['QAbstractHttpServerPrivate']
  QHttp2Configuration = WAIT['QHttp2Configuration']
  QHttpServerConfiguration = WAIT['QHttpServerConfiguration']
  QHttpServerRequest = WAIT['QHttpServerRequest']
  QHttpServerResponder = WAIT['QHttpServerResponder']
  QLocalServer = WAIT['QLocalServer']
  QTcpServer = WAIT['QTcpServer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractHttpServer(QObject):
  """
  The cute side of Qt's QAbstractHttpServer: a plain Python object standing
  in front of one C++ QAbstractHttpServer.

  It is built on the cute 'QObject', as Qt's QAbstractHttpServer is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractHttpServer that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'serverPorts',
  'bind', 'servers', 'localServers', 'http2Configuration',
  'setHttp2Configuration', 'setConfiguration', 'configuration',
  'handleRequest', 'missingHandler', 'd_func'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractHttpServer::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractHttpServer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractHttpServer::~QAbstractHttpServer()': the destructor:
    Python never removes a C++ QAbstractHttpServer.
  - Qt's 'const QAbstractHttpServerPrivate *QAbstractHttpServer::d_func()
    const': takes in Python what 'QAbstractHttpServerPrivate
    *QAbstractHttpServer::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 22 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractHttpServer is created at the first use, not by
    'QAbstractHttpServer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractHttpServer.
  - Qt tells when it has removed the C++ QAbstractHttpServer. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QAbstractHttpServer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracthttpserver.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractHttpServer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN19QAbstractHttpServer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractHttpServer'

  #  What C++ makes a QAbstractHttpServer of, unasked, where a
  #  QAbstractHttpServer is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QAbstractHttpServer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstractHttpServerPrivate',)

  #  A C++ QAbstractHttpServer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractHttpServer'

  #  The functions Qt calls itself that QAbstractHttpServer is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'handleRequest': (
          ('_ZN19QAbstractHttpServer13handleRequestERK18QHttpServerRequestR'
           '20QHttpServerResponder',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtHttpServer:QHttpServerRequest'),
               ('address', 'address', 'QtHttpServer:QHttpServerResponder'),
           )),
      ),
      'missingHandler': (
          ('_ZN19QAbstractHttpServer14missingHandlerERK18QHttpServerRequest'
           'R20QHttpServerResponder',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtHttpServer:QHttpServerRequest'),
               ('address', 'address', 'QtHttpServer:QHttpServerResponder'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractHttpServer::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractHttpServer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractHttpServer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def serverPorts(self) -> QList['quint16']:
    """
    Calls Qt's 'QList<quint16> QAbstractHttpServer::serverPorts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#serverPorts

    Returns
    -------

    QList['quint16']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint16> QAbstractHttpServer::serverPorts() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractHttpServer11serverPortsEv',
    )
    return QList['quint16']._cuteOwning(address)

  def servers(self) -> QList[QTcpServer]:
    """
    Calls Qt's 'QList<QTcpServer *> QAbstractHttpServer::servers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracthttpserver.html#servers

    Returns
    -------

    QList[QTcpServer]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QTcpServer *> QAbstractHttpServer::servers() const
    address = self.uglySide.call('ritual_ZNK19QAbstractHttpServer7serversEv')
    from ..QtNetwork import QTcpServer
    return QList[QTcpServer]._cuteOwning(address)

  def localServers(self) -> QList[QLocalServer]:
    """
    Calls Qt's 'QList<QLocalServer *> QAbstractHttpServer::localServers()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#localServers

    Returns
    -------

    QList[QLocalServer]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QLocalServer *> QAbstractHttpServer::localServers() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractHttpServer12localServersEv',
    )
    from ..QtNetwork import QLocalServer
    return QList[QLocalServer]._cuteOwning(address)

  def http2Configuration(self) -> QHttp2Configuration:
    """
    Calls Qt's 'QHttp2Configuration QAbstractHttpServer::http2Configuration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#http2Configuration

    Returns
    -------

    QHttp2Configuration
      A new cute QHttp2Configuration around the copy Qt gave back. Python
      owns it.
    """
    #  QHttp2Configuration QAbstractHttpServer::http2Configuration() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractHttpServer18http2ConfigurationEv',
    )
    from ..QtNetwork import QHttp2Configuration
    return QHttp2Configuration._cuteOwning(address)

  def configuration(self) -> QHttpServerConfiguration:
    """
    Calls Qt's 'QHttpServerConfiguration QAbstractHttpServer::configuration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#configuration

    Returns
    -------

    QHttpServerConfiguration
      A new cute QHttpServerConfiguration around the copy Qt gave back.
      Python owns it.
    """
    #  QHttpServerConfiguration QAbstractHttpServer::configuration() const
    address = self.uglySide.call(
        'ritual_ZNK19QAbstractHttpServer13configurationEv',
    )
    from . import QHttpServerConfiguration
    return QHttpServerConfiguration._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHttp2Configuration)
  def setHttp2Configuration(
      self,
      configuration: QHttp2Configuration,
  ) -> None:
    """
    Calls Qt's 'void QAbstractHttpServer::setHttp2Configuration(const
    QHttp2Configuration &configuration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#setHttp2Configuration

    Parameters
    ----------

    configuration : QHttp2Configuration
      Passed on as a value: Qt reads the C++ QHttp2Configuration, which stays
      Python's own.
    """
    #  void QAbstractHttpServer::setHttp2Configuration(const
    #      QHttp2Configuration &configuration)
    self.uglySide.call(
        'ritual_ZN19QAbstractHttpServer21setHttp2ConfigurationERK19QHttp2Co'
        'nfiguration',
        self._valueOf(configuration),
    )

  @overload(QHttpServerConfiguration)
  def setConfiguration(self, config: QHttpServerConfiguration) -> None:
    """
    Calls Qt's 'void QAbstractHttpServer::setConfiguration(const
    QHttpServerConfiguration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#setConfiguration

    Parameters
    ----------

    config : QHttpServerConfiguration
      Passed on as a value: Qt reads the C++ QHttpServerConfiguration, which
      stays Python's own.
    """
    #  void QAbstractHttpServer::setConfiguration(const
    #      QHttpServerConfiguration &config)
    self.uglySide.call(
        'ritual_ZN19QAbstractHttpServer16setConfigurationERK24QHttpServerCo'
        'nfiguration',
        self._valueOf(config),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractHttpServer::QAbstractHttpServer(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#QAbstractHttpServer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractHttpServer::QAbstractHttpServer(QObject *parent)
    self._noteCreation(QAbstractHttpServer, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN19QAbstractHttpServerC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QAbstractHttpServerPrivate)
  @overload(QAbstractHttpServerPrivate, QObject)
  @overload(QAbstractHttpServerPrivate, NoneType)
  def __init__(
      self,
      dd: QAbstractHttpServerPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractHttpServer::QAbstractHttpServer(QAbstractHttpServerPrivate &dd,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#QAbstractHttpServer

    Parameters
    ----------

    dd : QAbstractHttpServerPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractHttpServer::QAbstractHttpServer(QAbstractHttpServerPrivate
    #      &dd, QObject *parent)
    self._noteCreation(QAbstractHttpServer, lambda: Rituals.callFrom(
        'QtHttpServer',
        'ritual_ZN19QAbstractHttpServerC1ER26QAbstractHttpServerPrivateP7QO'
        'bject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  @overload(QTcpServer)
  @overload(NoneType)
  def bind(self, server: Optional[QTcpServer]) -> bool:
    """
    Calls Qt's 'bool QAbstractHttpServer::bind(QTcpServer *server)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracthttpserver.html#bind

    Parameters
    ----------

    server : Optional[QTcpServer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractHttpServer::bind(QTcpServer *server)
    return self.uglySide.call(
        'ritual_ZN19QAbstractHttpServer4bindEP10QTcpServer',
        self._addressOf(server),
    )

  @overload(QLocalServer)
  def bind(self, server: Optional[QLocalServer]) -> bool:
    """
    Calls Qt's 'bool QAbstractHttpServer::bind(QLocalServer *server)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracthttpserver.html#bind

    Parameters
    ----------

    server : Optional[QLocalServer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractHttpServer::bind(QLocalServer *server)
    return self.uglySide.call(
        'ritual_ZN19QAbstractHttpServer4bindEP12QLocalServer',
        self._addressOf(server),
    )

  @overload(QHttpServerRequest, QHttpServerResponder)
  @abstract
  def handleRequest(
      self,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> bool:
    """
    Qt's 'bool QAbstractHttpServer::handleRequest(const QHttpServerRequest
    &request, QHttpServerResponder &responder)', an abstract method: a class
    built on QAbstractHttpServer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#handleRequest

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    responder : QHttpServerResponder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QHttpServerRequest, QHttpServerResponder)
  @abstract
  def missingHandler(
      self,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> None:
    """
    Qt's 'void QAbstractHttpServer::missingHandler(const QHttpServerRequest
    &request, QHttpServerResponder &responder)', an abstract method: a class
    built on QAbstractHttpServer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserver.html#missingHandler

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    responder : QHttpServerResponder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  def d_func(self) -> Optional[QAbstractHttpServerPrivate]:
    """
    Calls Qt's 'QAbstractHttpServerPrivate *QAbstractHttpServer::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstracthttpserver.html#d_func

    Returns
    -------

    Optional[QAbstractHttpServerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractHttpServerPrivate *QAbstractHttpServer::d_func()
    address = self.uglySide.call('ritual_ZN19QAbstractHttpServer6d_funcEv')
    from . import QAbstractHttpServerPrivate
    return QAbstractHttpServerPrivate._cuteAt(address)
