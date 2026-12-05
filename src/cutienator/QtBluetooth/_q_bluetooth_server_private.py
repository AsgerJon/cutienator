"""
QBluetoothServerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothserver_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBluetoothServerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QBluetooth, QBluetoothServer, QBluetoothServiceInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBluetoothServerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBluetoothServerPrivate: a plain Python object
  standing in front of one C++ QBluetoothServerPrivate.

  What exists
  -----------

  Every function of Qt's QBluetoothServerPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', '_q_newConnection'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QBluetoothServerPrivate that Python can read are attributes, 7 in all:
  'socket', 'maxPendingConnections', 'securityFlags', 'serverType', 'q_ptr',
  'm_lastError', 'socketNotifier'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBluetoothServer *QBluetoothServerPrivate::q_func() const':
    takes in Python what 'QBluetoothServer
    *QBluetoothServerPrivate::q_func()' takes.

  What has no ritual
  ------------------

  5 of the 9 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'vtable for QBluetoothSocketPrivateBluez', which Qt's source does
  not mark for use from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QBluetoothServerPrivate is created at the first use, not by
    'QBluetoothServerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBluetoothServerPrivate.
  - Each name of Qt's QBluetoothServerPrivate that has no cute function yet,
    'createSocketForServer', 'setSocketSecurityLevel', 'socketSecurityLevel',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBluetoothServerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBluetoothServerPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  socket = Field()
  maxPendingConnections = Field()
  securityFlags = Field()
  serverType = Field()
  q_ptr = Field()
  m_lastError = Field()
  socketNotifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socket.GET
  def _getSocket(self) -> Optional[QBluetoothSocket]:
    """
    Reads Qt's data member 'QBluetoothSocket *
    QBluetoothServerPrivate::socket'.
    """
    #  reads the data member QBluetoothSocket *
    #      QBluetoothServerPrivate::socket
    address = self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate6socket',
    )
    from . import QBluetoothSocket
    return QBluetoothSocket._cuteAt(address)

  @maxPendingConnections.GET
  def _getMaxPendingConnections(self) -> int:
    """
    Reads Qt's data member 'int
    QBluetoothServerPrivate::maxPendingConnections'.
    """
    #  reads the data member int
    #      QBluetoothServerPrivate::maxPendingConnections
    return self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate21maxPendingConnections',
    )

  @securityFlags.GET
  def _getSecurityFlags(self) -> QBluetooth.SecurityFlags:
    """
    Reads Qt's data member 'QBluetooth::SecurityFlags
    QBluetoothServerPrivate::securityFlags'.
    """
    #  reads the data member QBluetooth::SecurityFlags
    #      QBluetoothServerPrivate::securityFlags
    return QBluetooth.SecurityFlags(self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate13securityFlags',
    ))

  @serverType.GET
  def _getServerType(self) -> QBluetoothServiceInfo.Protocol:
    """
    Reads Qt's data member 'QBluetoothServiceInfo::Protocol
    QBluetoothServerPrivate::serverType'.
    """
    #  reads the data member QBluetoothServiceInfo::Protocol
    #      QBluetoothServerPrivate::serverType
    return QBluetoothServiceInfo.Protocol(self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate10serverType',
    ))

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QBluetoothServer]:
    """
    Reads Qt's data member 'QBluetoothServer *
    QBluetoothServerPrivate::q_ptr'.
    """
    #  reads the data member QBluetoothServer *
    #      QBluetoothServerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate5q_ptr',
    )
    return QBluetoothServer._cuteAt(address)

  @m_lastError.GET
  def _getM_lastError(self) -> QBluetoothServer.Error:
    """
    Reads Qt's data member 'QBluetoothServer::Error
    QBluetoothServerPrivate::m_lastError'.
    """
    #  reads the data member QBluetoothServer::Error
    #      QBluetoothServerPrivate::m_lastError
    return QBluetoothServer.Error(self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate11m_lastError',
    ))

  @socketNotifier.GET
  def _getSocketNotifier(self) -> Optional[QSocketNotifier]:
    """
    Reads Qt's data member 'QSocketNotifier *
    QBluetoothServerPrivate::socketNotifier'.
    """
    #  reads the data member QSocketNotifier *
    #      QBluetoothServerPrivate::socketNotifier
    address = self.uglySide.call(
        'ritual_get_23QBluetoothServerPrivate14socketNotifier',
    )
    from ..QtCore import QSocketNotifier
    return QSocketNotifier._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socket.SET
  def _setSocket(self, value: QBluetoothSocket) -> None:
    """
    Writes Qt's data member 'QBluetoothSocket *
    QBluetoothServerPrivate::socket'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QBluetoothSocket
    if not isinstance(value, (QBluetoothSocket, NoneType)):
      raise TypeException('socket', value, QBluetoothSocket, NoneType)
    #  writes the data member QBluetoothSocket *
    #      QBluetoothServerPrivate::socket
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate6socket',
        self._addressOf(value),
    )

  @maxPendingConnections.SET
  def _setMaxPendingConnections(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QBluetoothServerPrivate::maxPendingConnections'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxPendingConnections', value, int)
    #  writes the data member int
    #      QBluetoothServerPrivate::maxPendingConnections
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate21maxPendingConnections', value,
    )

  @securityFlags.SET
  def _setSecurityFlags(self, value: QBluetooth.SecurityFlags) -> None:
    """
    Writes Qt's data member 'QBluetooth::SecurityFlags
    QBluetoothServerPrivate::securityFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetooth.SecurityFlags):
      raise TypeException('securityFlags', value, QBluetooth.SecurityFlags)
    #  writes the data member QBluetooth::SecurityFlags
    #      QBluetoothServerPrivate::securityFlags
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate13securityFlags', value.value,
    )

  @serverType.SET
  def _setServerType(self, value: QBluetoothServiceInfo.Protocol) -> None:
    """
    Writes Qt's data member 'QBluetoothServiceInfo::Protocol
    QBluetoothServerPrivate::serverType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothServiceInfo.Protocol):
      raise TypeException(
          'serverType', value, QBluetoothServiceInfo.Protocol)
    #  writes the data member QBluetoothServiceInfo::Protocol
    #      QBluetoothServerPrivate::serverType
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate10serverType', value.value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QBluetoothServer) -> None:
    """
    Writes Qt's data member 'QBluetoothServer *
    QBluetoothServerPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QBluetoothServer, NoneType)):
      raise TypeException('q_ptr', value, QBluetoothServer, NoneType)
    #  writes the data member QBluetoothServer *
    #      QBluetoothServerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate5q_ptr', self._addressOf(value),
    )

  @m_lastError.SET
  def _setM_lastError(self, value: QBluetoothServer.Error) -> None:
    """
    Writes Qt's data member 'QBluetoothServer::Error
    QBluetoothServerPrivate::m_lastError'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothServer.Error):
      raise TypeException('m_lastError', value, QBluetoothServer.Error)
    #  writes the data member QBluetoothServer::Error
    #      QBluetoothServerPrivate::m_lastError
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate11m_lastError', value.value,
    )

  @socketNotifier.SET
  def _setSocketNotifier(self, value: QSocketNotifier) -> None:
    """
    Writes Qt's data member 'QSocketNotifier *
    QBluetoothServerPrivate::socketNotifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSocketNotifier
    if not isinstance(value, (QSocketNotifier, NoneType)):
      raise TypeException('socketNotifier', value, QSocketNotifier, NoneType)
    #  writes the data member QSocketNotifier *
    #      QBluetoothServerPrivate::socketNotifier
    self.uglySide.call(
        'ritual_set_23QBluetoothServerPrivate14socketNotifier',
        self._addressOf(value),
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

  @overload(THIS)
  def __init__(self, other: QBluetoothServerPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothServerPrivate::QBluetoothServerPrivate(const
    QBluetoothServerPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothserverprivate.html

    Parameters
    ----------

    other : QBluetoothServerPrivate
      Passed on as a value: Qt reads the C++ QBluetoothServerPrivate, which
      stays Python's own.
    """
    #  QBluetoothServerPrivate::QBluetoothServerPrivate(const
    #      QBluetoothServerPrivate &other)
    self._noteCreation(QBluetoothServerPrivate, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN23QBluetoothServerPrivateC1ERKS_',
        self._valueOf(other),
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

  def q_func(self) -> Optional[QBluetoothServer]:
    """
    Calls Qt's 'QBluetoothServer *QBluetoothServerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothserverprivate.html#q_func

    Returns
    -------

    Optional[QBluetoothServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBluetoothServer *QBluetoothServerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QBluetoothServerPrivate6q_funcEv',
    )
    return QBluetoothServer._cuteAt(address)

  def _q_newConnection(self) -> None:
    """
    Calls Qt's 'void QBluetoothServerPrivate::_q_newConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothserverprivate.html#_q_newConnection
    """
    #  void QBluetoothServerPrivate::_q_newConnection()
    self.uglySide.call(
        'ritual_ZN23QBluetoothServerPrivate16_q_newConnectionEv',
    )

  @staticmethod
  def createSocketForServer(*__, **_) -> Never:
    """
    Qt's 'QBluetoothSocket
    *QBluetoothServerPrivate::createSocketForServer(QBluetoothServiceInfo::
    Protocol socketType)': leans on 'vtable for
    QBluetoothSocketPrivateBluez', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QBluetoothServerPrivate.createSocketForServer' has no cute "
        "function yet. Qt's 'QBluetoothSocket "
        "*QBluetoothServerPrivate::createSocketForServer(QBluetoothServiceIn"
        "fo::Protocol socketType)': leans on 'vtable for "
        "QBluetoothSocketPrivateBluez', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setSocketSecurityLevel(*__, **_) -> Never:
    """
    Qt's 'void
    QBluetoothServerPrivate::setSocketSecurityLevel(QBluetooth::SecurityFlags
    requestedSecLevel, int *errnoCode)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_BT_BLUEZ'.
    """
    raise NotImplementedError(
        "'QBluetoothServerPrivate.setSocketSecurityLevel' has no cute "
        "function yet. Qt's 'void "
        "QBluetoothServerPrivate::setSocketSecurityLevel(QBluetooth::Securit"
        "yFlags requestedSecLevel, int *errnoCode)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_BT_BLUEZ'.")

  @staticmethod
  def socketSecurityLevel(*__, **_) -> Never:
    """
    Qt's 'QBluetooth::SecurityFlags
    QBluetoothServerPrivate::socketSecurityLevel() const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: variable has incomplete type 'struct bt_security'.
    """
    raise NotImplementedError(
        "'QBluetoothServerPrivate.socketSecurityLevel' has no cute function "
        "yet. Qt's 'QBluetooth::SecurityFlags "
        "QBluetoothServerPrivate::socketSecurityLevel() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: variable has incomplete type 'struct "
        "bt_security'.")
