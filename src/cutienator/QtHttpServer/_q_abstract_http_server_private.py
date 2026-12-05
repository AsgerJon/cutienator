"""
QAbstractHttpServerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qabstracthttpserver_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAbstractHttpServerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice
  from . import QAbstractHttpServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractHttpServerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstractHttpServerPrivate: a plain Python object
  standing in front of one C++ QAbstractHttpServerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QAbstractHttpServerPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractHttpServerPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'q_func',
  'restartHeartbeatTimer', 'updateSocketCounter', 'socketDisconnected'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractHttpServerPrivate that Python can read are attributes, 4 in all:
  'h2Configuration', 'configuration', 'requestFilter', 'totalConnections';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractHttpServer *QAbstractHttpServerPrivate::q_func()
    const': takes in Python what 'QAbstractHttpServer
    *QAbstractHttpServerPrivate::q_func()' takes.

  What has no ritual
  ------------------

  7 of the 13 functions Qt declares: 5 leans on 'QAbstractHttpServerPrivate;
  2 Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ QAbstractHttpServerPrivate is created at the first use, not by
    'QAbstractHttpServerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractHttpServerPrivate.
  - Each name of Qt's QAbstractHttpServerPrivate that has no cute function
    yet, 'createHttp1Handler', 'createHttp2Handler', 'handleNewConnections',
    'handleNewLocalConnections', 'handleStartedEncryptionHandshake',
    'hasTooManyConnections', 'verifyThreadAffinity', holds a function that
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
  __qt_class__ = 'QAbstractHttpServerPrivate'

  #  A C++ QAbstractHttpServerPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractHttpServerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractHttpServerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  h2Configuration = Field()
  configuration = Field()
  requestFilter = Field()
  totalConnections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @h2Configuration.GET
  def _getH2Configuration(self) -> QHttp2Configuration:
    """
    Reads Qt's data member 'QHttp2Configuration
    QAbstractHttpServerPrivate::h2Configuration' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractHttpServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttp2Configuration
    #      QAbstractHttpServerPrivate::h2Configuration
    address = self.uglySide.call(
        'ritual_get_26QAbstractHttpServerPrivate15h2Configuration',
    )
    from ..QtNetwork import QHttp2Configuration
    return QHttp2Configuration._cuteInside(address, self)

  @configuration.GET
  def _getConfiguration(self) -> QHttpServerConfiguration:
    """
    Reads Qt's data member 'QHttpServerConfiguration
    QAbstractHttpServerPrivate::configuration' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractHttpServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpServerConfiguration
    #      QAbstractHttpServerPrivate::configuration
    address = self.uglySide.call(
        'ritual_get_26QAbstractHttpServerPrivate13configuration',
    )
    from . import QHttpServerConfiguration
    return QHttpServerConfiguration._cuteInside(address, self)

  @requestFilter.GET
  def _getRequestFilter(self) -> QHttpServerRequestFilter:
    """
    Reads Qt's data member 'QHttpServerRequestFilter
    QAbstractHttpServerPrivate::requestFilter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractHttpServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpServerRequestFilter
    #      QAbstractHttpServerPrivate::requestFilter
    address = self.uglySide.call(
        'ritual_get_26QAbstractHttpServerPrivate13requestFilter',
    )
    from . import QHttpServerRequestFilter
    return QHttpServerRequestFilter._cuteInside(address, self)

  @totalConnections.GET
  def _getTotalConnections(self) -> int:
    """
    Reads Qt's data member 'quint32
    QAbstractHttpServerPrivate::totalConnections'.
    """
    #  reads the data member quint32
    #      QAbstractHttpServerPrivate::totalConnections
    return self.uglySide.call(
        'ritual_get_26QAbstractHttpServerPrivate16totalConnections',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @h2Configuration.SET
  def _setH2Configuration(self, value: QHttp2Configuration) -> None:
    """
    Writes Qt's data member 'QHttp2Configuration
    QAbstractHttpServerPrivate::h2Configuration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHttp2Configuration
    if not isinstance(value, QHttp2Configuration):
      raise TypeException('h2Configuration', value, QHttp2Configuration)
    #  writes the data member QHttp2Configuration
    #      QAbstractHttpServerPrivate::h2Configuration
    self.uglySide.call(
        'ritual_set_26QAbstractHttpServerPrivate15h2Configuration',
        self._valueOf(value),
    )

  @configuration.SET
  def _setConfiguration(self, value: QHttpServerConfiguration) -> None:
    """
    Writes Qt's data member 'QHttpServerConfiguration
    QAbstractHttpServerPrivate::configuration'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpServerConfiguration
    if not isinstance(value, QHttpServerConfiguration):
      raise TypeException('configuration', value, QHttpServerConfiguration)
    #  writes the data member QHttpServerConfiguration
    #      QAbstractHttpServerPrivate::configuration
    self.uglySide.call(
        'ritual_set_26QAbstractHttpServerPrivate13configuration',
        self._valueOf(value),
    )

  @requestFilter.SET
  def _setRequestFilter(self, value: QHttpServerRequestFilter) -> None:
    """
    Writes Qt's data member 'QHttpServerRequestFilter
    QAbstractHttpServerPrivate::requestFilter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpServerRequestFilter
    if not isinstance(value, QHttpServerRequestFilter):
      raise TypeException('requestFilter', value, QHttpServerRequestFilter)
    #  writes the data member QHttpServerRequestFilter
    #      QAbstractHttpServerPrivate::requestFilter
    self.uglySide.call(
        'ritual_set_26QAbstractHttpServerPrivate13requestFilter',
        self._valueOf(value),
    )

  @totalConnections.SET
  def _setTotalConnections(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QAbstractHttpServerPrivate::totalConnections'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalConnections', value, int)
    #  writes the data member quint32
    #      QAbstractHttpServerPrivate::totalConnections
    self.uglySide.call(
        'ritual_set_26QAbstractHttpServerPrivate16totalConnections', value,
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
    'QAbstractHttpServerPrivate::QAbstractHttpServerPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserverprivate.html
    """
    #  QAbstractHttpServerPrivate::QAbstractHttpServerPrivate()
    self._noteCreation(QAbstractHttpServerPrivate, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN26QAbstractHttpServerPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractHttpServer]:
    """
    Calls Qt's 'QAbstractHttpServer *QAbstractHttpServerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserverprivate.html#q_func

    Returns
    -------

    Optional[QAbstractHttpServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractHttpServer *QAbstractHttpServerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QAbstractHttpServerPrivate6q_funcEv',
    )
    from . import QAbstractHttpServer
    return QAbstractHttpServer._cuteAt(address)

  def restartHeartbeatTimer(self) -> None:
    """
    Calls Qt's 'void QAbstractHttpServerPrivate::restartHeartbeatTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserverprivate.html
    """
    #  void QAbstractHttpServerPrivate::restartHeartbeatTimer()
    self.uglySide.call(
        'ritual_ZN26QAbstractHttpServerPrivate21restartHeartbeatTimerEv',
    )

  @overload(QIODevice)
  @overload(NoneType)
  def updateSocketCounter(self, socket: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void
    QAbstractHttpServerPrivate::updateSocketCounter(QIODevice *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserverprivate.html

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractHttpServerPrivate::updateSocketCounter(QIODevice
    #      *socket)
    self.uglySide.call(
        'ritual_ZN26QAbstractHttpServerPrivate19updateSocketCounterEP9QIODe'
        'vice',
        self._addressOf(socket),
    )

  def socketDisconnected(self) -> None:
    """
    Calls Qt's 'void QAbstractHttpServerPrivate::socketDisconnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracthttpserverprivate.html#socketDisconnected
    """
    #  void QAbstractHttpServerPrivate::socketDisconnected()
    self.uglySide.call(
        'ritual_ZN26QAbstractHttpServerPrivate18socketDisconnectedEv',
    )

  @staticmethod
  def createHttp1Handler(*__, **_) -> Never:
    """
    Qt's 'void QAbstractHttpServerPrivate::createHttp1Handler(QIODevice
    *socket)': leans on
    'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.createHttp1Handler' has no cute "
        "function yet. Qt's 'void "
        "QAbstractHttpServerPrivate::createHttp1Handler(QIODevice "
        "*socket)': leans on "
        "'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def createHttp2Handler(*__, **_) -> Never:
    """
    Qt's 'void QAbstractHttpServerPrivate::createHttp2Handler(QIODevice
    *socket)': leans on
    'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.createHttp2Handler' has no cute "
        "function yet. Qt's 'void "
        "QAbstractHttpServerPrivate::createHttp2Handler(QIODevice "
        "*socket)': leans on "
        "'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def handleNewConnections(*__, **_) -> Never:
    """
    Qt's 'void QAbstractHttpServerPrivate::handleNewConnections()': leans on
    'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.handleNewConnections' has no cute "
        "function yet. Qt's 'void "
        "QAbstractHttpServerPrivate::handleNewConnections()': leans on "
        "'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def handleNewLocalConnections(*__, **_) -> Never:
    """
    Qt's 'void QAbstractHttpServerPrivate::handleNewLocalConnections()':
    leans on 'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.handleNewLocalConnections' has no cute "
        "function yet. Qt's 'void "
        "QAbstractHttpServerPrivate::handleNewLocalConnections()': leans on "
        "'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def handleStartedEncryptionHandshake(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractHttpServerPrivate::handleStartedEncryptionHandshake(QSslSocket
    *socket)': leans on
    'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.handleStartedEncryptionHandshake' has "
        "no cute function yet. Qt's 'void "
        "QAbstractHttpServerPrivate::handleStartedEncryptionHandshake(QSslSo"
        "cket *socket)': leans on "
        "'QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def hasTooManyConnections(*__, **_) -> Never:
    """
    Qt's 'bool QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice
    *socket)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'lcHttpServer';
    did you mean 'QHttpServer'?.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.hasTooManyConnections' has no cute "
        "function yet. Qt's 'bool "
        "QAbstractHttpServerPrivate::hasTooManyConnections(QIODevice "
        "*socket)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'lcHttpServer'; did you mean 'QHttpServer'?.")

  @staticmethod
  def verifyThreadAffinity(*__, **_) -> Never:
    """
    Qt's 'bool QAbstractHttpServerPrivate::verifyThreadAffinity(const QObject
    *contextObject) const': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: unknown type name
    'lcHttpServer'; did you mean 'QHttpServer'?.
    """
    raise NotImplementedError(
        "'QAbstractHttpServerPrivate.verifyThreadAffinity' has no cute "
        "function yet. Qt's 'bool "
        "QAbstractHttpServerPrivate::verifyThreadAffinity(const QObject "
        "*contextObject) const': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: unknown "
        "type name 'lcHttpServer'; did you mean 'QHttpServer'?.")
