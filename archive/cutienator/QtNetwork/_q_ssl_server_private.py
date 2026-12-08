"""
QSslServerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsslserver_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSslServerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject
from . import QTcpServerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSslServer, QSslSocket
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSslSocket = WAIT['QSslSocket']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSslServerPrivate(QTcpServerPrivate):
  """
  The cute side of Qt's QSslServerPrivate: a plain Python object standing in
  front of one C++ QSslServerPrivate.

  It is built on the cute 'QTcpServerPrivate', as Qt's QSslServerPrivate is
  built on Qt's QTcpServerPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSslServerPrivate that has a ritual and that Python
  can call so far, 6 names in all: 'q_func', 'checkClientHelloAndContinue',
  'initializeHandshakeProcess', 'removeSocketData',
  'handleHandshakeTimedOut', 'totalPendingConnections'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSslServerPrivate that Python can read are attributes, 2 in all:
  'sslConfiguration', 'handshakeTimeout'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSslServer *QSslServerPrivate::q_func() const': takes in
    Python what 'QSslServer *QSslServerPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QSslServerPrivate is created at the first use, not by
    'QSslServerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSslServerPrivate.
  """

  #  The classes Qt writes inside QSslServerPrivate, each a class in here as
  #  in C++.

  class SocketData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSslServerPrivate::SocketData: a plain Python
    object standing in front of one C++ QSslServerPrivate::SocketData.

    C++ hands a QSslServerPrivate::SocketData around as a copy, so every C++
    QSslServerPrivate::SocketData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSslServerPrivate::SocketData that has a ritual
    and that Python can call so far, 1 name in all: 'disconnectSignals'. It
    can be made from Python, in 1 way; see '__init__'. The data members of
    Qt's QSslServerPrivate::SocketData that Python can read are attributes, 3
    in all: 'readyReadConnection', 'destroyedConnection', 'timeoutTimer'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSslServerPrivate::SocketData::SocketData(QMetaObject::Connection
      readyRead, QMetaObject::Connection destroyed, std::shared_ptr<QTimer>
      &&timer)': takes a type Python has no way to hand over yet.
    - Qt's 'QSslServerPrivate::SocketData::~SocketData()': the destructor:
      Python removes its C++ QSslServerPrivate::SocketData by it, and has no
      other use for it.
    - Qt's 'writes the data member std::shared_ptr<QTimer>
      QSslServerPrivate::SocketData::timeoutTimer': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QSslServerPrivate::SocketData is created at the first use, not
      by 'QSslServerPrivate::SocketData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSslServerPrivate::SocketData back gives a copy the
      ritual made for Python, in a new cute QSslServerPrivate::SocketData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSslServerPrivate::SocketData'

    #  Qt's '~QSslServerPrivate::SocketData()'. Naming it makes this a value
    #  class: Python owns every C++ QSslServerPrivate::SocketData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSslServerPrivate10SocketDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSslServerPrivate::SocketData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    readyReadConnection = Field()
    destroyedConnection = Field()
    timeoutTimer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @readyReadConnection.GET
    def _getReadyReadConnection(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSslServerPrivate::SocketData::readyReadConnection' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSslServerPrivate::SocketData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSslServerPrivate::SocketData::readyReadConnection
      address = self.uglySide.call(
          'ritual_get_17QSslServerPrivate10SocketData19readyReadConnection',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @destroyedConnection.GET
    def _getDestroyedConnection(self) -> QMetaObject.Connection:
      """
      Reads Qt's data member 'QMetaObject::Connection
      QSslServerPrivate::SocketData::destroyedConnection' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSslServerPrivate::SocketData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QMetaObject::Connection
      #      QSslServerPrivate::SocketData::destroyedConnection
      address = self.uglySide.call(
          'ritual_get_17QSslServerPrivate10SocketData19destroyedConnection',
      )
      return QMetaObject.Connection._cuteInside(address, self)

    @timeoutTimer.GET
    def _getTimeoutTimer(self) -> Optional[QTimer]:
      """
      Reads Qt's data member 'std::shared_ptr<QTimer>
      QSslServerPrivate::SocketData::timeoutTimer'.
      """
      #  reads the data member std::shared_ptr<QTimer>
      #      QSslServerPrivate::SocketData::timeoutTimer
      address = self.uglySide.call(
          'ritual_get_17QSslServerPrivate10SocketData12timeoutTimer',
      )
      from ..QtCore import QTimer
      return QTimer._cuteShared(
          address,
          'QtNetwork',
          'QSslServerPrivate_SocketData__ssp_QTimer')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @readyReadConnection.SET
    def _setReadyReadConnection(self, value: QMetaObject.Connection) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSslServerPrivate::SocketData::readyReadConnection'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'readyReadConnection', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSslServerPrivate::SocketData::readyReadConnection
      self.uglySide.call(
          'ritual_set_17QSslServerPrivate10SocketData19readyReadConnection',
          self._valueOf(value),
      )

    @destroyedConnection.SET
    def _setDestroyedConnection(self, value: QMetaObject.Connection) -> None:
      """
      Writes Qt's data member 'QMetaObject::Connection
      QSslServerPrivate::SocketData::destroyedConnection'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMetaObject.Connection):
        raise TypeException(
            'destroyedConnection', value, QMetaObject.Connection)
      #  writes the data member QMetaObject::Connection
      #      QSslServerPrivate::SocketData::destroyedConnection
      self.uglySide.call(
          'ritual_set_17QSslServerPrivate10SocketData19destroyedConnection',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SocketData:
      """
      Gives a new QSslServerPrivate::SocketData made by Qt's copy
      constructor: a C++ QSslServerPrivate::SocketData of its own, which
      Python owns, holding what this one holds.
      """
      return QSslServerPrivate.SocketData(self)

    def __deepcopy__(self, memo: dict) -> SocketData:
      """As '__copy__': C++ copies a QSslServerPrivate::SocketData whole."""
      return QSslServerPrivate.SocketData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QSslServerPrivate.SocketData) -> None:
      """
      Notes what was given, for Qt's
      'QSslServerPrivate::SocketData::SocketData(const
      QSslServerPrivate::SocketData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsslserverprivate-socketdata.html#SocketData

      Parameters
      ----------

      other : QSslServerPrivate.SocketData
        Passed on as a value: Qt reads the C++ QSslServerPrivate::SocketData,
        which stays Python's own.
      """
      #  QSslServerPrivate::SocketData::SocketData(const
      #      QSslServerPrivate::SocketData &other)
      self._noteCreation(
          QSslServerPrivate.SocketData, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN17QSslServerPrivate10SocketDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def disconnectSignals(self) -> None:
      """
      Calls Qt's 'void QSslServerPrivate::SocketData::disconnectSignals()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsslserverprivate-socketdata.html
      """
      #  void QSslServerPrivate::SocketData::disconnectSignals()
      self.uglySide.call(
          'ritual_ZN17QSslServerPrivate10SocketData17disconnectSignalsEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslServerPrivate'

  #  A C++ QSslServerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSslServerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslServerPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sslConfiguration = Field()
  handshakeTimeout = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sslConfiguration.GET
  def _getSslConfiguration(self) -> QSslConfiguration:
    """
    Reads Qt's data member 'QSslConfiguration
    QSslServerPrivate::sslConfiguration' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSslServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslConfiguration
    #      QSslServerPrivate::sslConfiguration
    address = self.uglySide.call(
        'ritual_get_17QSslServerPrivate16sslConfiguration',
    )
    from . import QSslConfiguration
    return QSslConfiguration._cuteInside(address, self)

  @handshakeTimeout.GET
  def _getHandshakeTimeout(self) -> int:
    """
    Reads Qt's data member 'int QSslServerPrivate::handshakeTimeout'.
    """
    #  reads the data member int QSslServerPrivate::handshakeTimeout
    return self.uglySide.call(
        'ritual_get_17QSslServerPrivate16handshakeTimeout',
    )

  def totalPendingConnections(self) -> int:
    """
    Calls Qt's 'int QSslServerPrivate::totalPendingConnections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslserverprivate.html#totalPendingConnections
    """
    #  int QSslServerPrivate::totalPendingConnections() const
    ritual = 'ritual_ZNK17QSslServerPrivate23totalPendingConnectionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSslServerPrivate23totalPendingConnectionsEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sslConfiguration.SET
  def _setSslConfiguration(self, value: QSslConfiguration) -> None:
    """
    Writes Qt's data member 'QSslConfiguration
    QSslServerPrivate::sslConfiguration'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSslConfiguration
    if not isinstance(value, QSslConfiguration):
      raise TypeException('sslConfiguration', value, QSslConfiguration)
    #  writes the data member QSslConfiguration
    #      QSslServerPrivate::sslConfiguration
    self.uglySide.call(
        'ritual_set_17QSslServerPrivate16sslConfiguration',
        self._valueOf(value),
    )

  @handshakeTimeout.SET
  def _setHandshakeTimeout(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSslServerPrivate::handshakeTimeout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handshakeTimeout', value, int)
    #  writes the data member int QSslServerPrivate::handshakeTimeout
    self.uglySide.call(
        'ritual_set_17QSslServerPrivate16handshakeTimeout', value,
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
    Notes what was given, for Qt's 'QSslServerPrivate::QSslServerPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslserverprivate.html#QSslServerPrivate
    """
    #  QSslServerPrivate::QSslServerPrivate()
    self._noteCreation(QSslServerPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslServerPrivateC1Ev',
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

  def q_func(self) -> Optional[QSslServer]:
    """
    Calls Qt's 'QSslServer *QSslServerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslserverprivate.html#q_func

    Returns
    -------

    Optional[QSslServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSslServer *QSslServerPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QSslServerPrivate6q_funcEv')
    from . import QSslServer
    return QSslServer._cuteAt(address)

  def checkClientHelloAndContinue(self) -> None:
    """
    Calls Qt's 'void QSslServerPrivate::checkClientHelloAndContinue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslserverprivate.html#checkClientHelloAndContinue
    """
    #  void QSslServerPrivate::checkClientHelloAndContinue()
    self.uglySide.call(
        'ritual_ZN17QSslServerPrivate27checkClientHelloAndContinueEv',
    )

  @overload(QSslSocket)
  @overload(NoneType)
  def initializeHandshakeProcess(self, socket: Optional[QSslSocket]) -> None:
    """
    Calls Qt's 'void QSslServerPrivate::initializeHandshakeProcess(QSslSocket
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslserverprivate.html#initializeHandshakeProcess

    Parameters
    ----------

    socket : Optional[QSslSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSslServerPrivate::initializeHandshakeProcess(QSslSocket *socket)
    self.uglySide.call(
        'ritual_ZN17QSslServerPrivate26initializeHandshakeProcessEP10QSslSo'
        'cket',
        self._addressOf(socket),
    )

  @overload(int)
  def removeSocketData(self, socket: int) -> None:
    """
    Calls Qt's 'void QSslServerPrivate::removeSocketData(quintptr socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslserverprivate.html#removeSocketData

    Parameters
    ----------

    socket : int
      Passed on as it is.
    """
    #  void QSslServerPrivate::removeSocketData(quintptr socket)
    self.uglySide.call(
        'ritual_ZN17QSslServerPrivate16removeSocketDataEy', socket,
    )

  @overload(QSslSocket)
  @overload(NoneType)
  def handleHandshakeTimedOut(self, socket: Optional[QSslSocket]) -> None:
    """
    Calls Qt's 'void QSslServerPrivate::handleHandshakeTimedOut(QSslSocket
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslserverprivate.html#handleHandshakeTimedOut

    Parameters
    ----------

    socket : Optional[QSslSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSslServerPrivate::handleHandshakeTimedOut(QSslSocket *socket)
    self.uglySide.call(
        'ritual_ZN17QSslServerPrivate23handleHandshakeTimedOutEP10QSslSocke'
        't',
        self._addressOf(socket),
    )
