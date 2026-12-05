"""
QAbstractSocketEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qabstractsocketengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractSocketEnginePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QAbstractSocket

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractSocketEngine

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSocketEnginePrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstractSocketEnginePrivate: a plain Python object
  standing in front of one C++ QAbstractSocketEnginePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QAbstractSocketEnginePrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractSocketEnginePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractSocketEnginePrivate that Python can read are attributes, 13 in
  all: 'socketError', 'hasSetSocketError', 'socketErrorString',
  'socketState', 'socketType', 'socketProtocol', 'localAddress', 'localPort',
  'peerAddress', 'peerPort', 'inboundStreamCount', 'outboundStreamCount',
  'receiver'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractSocketEngine *QAbstractSocketEnginePrivate::q_func()
    const': takes in Python what 'QAbstractSocketEngine
    *QAbstractSocketEnginePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QAbstractSocketEnginePrivate is created at the first use, not by
    'QAbstractSocketEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractSocketEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractSocketEnginePrivate'

  #  A C++ QAbstractSocketEnginePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractSocketEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractSocketEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  socketError = Field()
  hasSetSocketError = Field()
  socketErrorString = Field()
  socketState = Field()
  socketType = Field()
  socketProtocol = Field()
  localAddress = Field()
  localPort = Field()
  peerAddress = Field()
  peerPort = Field()
  inboundStreamCount = Field()
  outboundStreamCount = Field()
  receiver = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socketError.GET
  def _getSocketError(self) -> QAbstractSocket.SocketError:
    """
    Reads Qt's data member 'QAbstractSocket::SocketError
    QAbstractSocketEnginePrivate::socketError'.
    """
    #  reads the data member QAbstractSocket::SocketError
    #      QAbstractSocketEnginePrivate::socketError
    return QAbstractSocket.SocketError(self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate11socketError',
    ))

  @hasSetSocketError.GET
  def _getHasSetSocketError(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractSocketEnginePrivate::hasSetSocketError'.
    """
    #  reads the data member bool
    #      QAbstractSocketEnginePrivate::hasSetSocketError
    return self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate17hasSetSocketError',
    )

  @socketErrorString.GET
  def _getSocketErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QAbstractSocketEnginePrivate::socketErrorString'.
    """
    #  reads the data member QString
    #      QAbstractSocketEnginePrivate::socketErrorString
    return self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate17socketErrorString',
    )

  @socketState.GET
  def _getSocketState(self) -> QAbstractSocket.SocketState:
    """
    Reads Qt's data member 'QAbstractSocket::SocketState
    QAbstractSocketEnginePrivate::socketState'.
    """
    #  reads the data member QAbstractSocket::SocketState
    #      QAbstractSocketEnginePrivate::socketState
    return QAbstractSocket.SocketState(self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate11socketState',
    ))

  @socketType.GET
  def _getSocketType(self) -> QAbstractSocket.SocketType:
    """
    Reads Qt's data member 'QAbstractSocket::SocketType
    QAbstractSocketEnginePrivate::socketType'.
    """
    #  reads the data member QAbstractSocket::SocketType
    #      QAbstractSocketEnginePrivate::socketType
    return QAbstractSocket.SocketType(self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate10socketType',
    ))

  @socketProtocol.GET
  def _getSocketProtocol(self) -> QAbstractSocket.NetworkLayerProtocol:
    """
    Reads Qt's data member 'QAbstractSocket::NetworkLayerProtocol
    QAbstractSocketEnginePrivate::socketProtocol'.
    """
    #  reads the data member QAbstractSocket::NetworkLayerProtocol
    #      QAbstractSocketEnginePrivate::socketProtocol
    return QAbstractSocket.NetworkLayerProtocol(self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate14socketProtocol',
    ))

  @localAddress.GET
  def _getLocalAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QAbstractSocketEnginePrivate::localAddress' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractSocketEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHostAddress
    #      QAbstractSocketEnginePrivate::localAddress
    address = self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate12localAddress',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @localPort.GET
  def _getLocalPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QAbstractSocketEnginePrivate::localPort'.
    """
    #  reads the data member quint16 QAbstractSocketEnginePrivate::localPort
    return self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate9localPort',
    )

  @peerAddress.GET
  def _getPeerAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QAbstractSocketEnginePrivate::peerAddress' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractSocketEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHostAddress
    #      QAbstractSocketEnginePrivate::peerAddress
    address = self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate11peerAddress',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @peerPort.GET
  def _getPeerPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QAbstractSocketEnginePrivate::peerPort'.
    """
    #  reads the data member quint16 QAbstractSocketEnginePrivate::peerPort
    return self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate8peerPort',
    )

  @inboundStreamCount.GET
  def _getInboundStreamCount(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractSocketEnginePrivate::inboundStreamCount'.
    """
    #  reads the data member int
    #      QAbstractSocketEnginePrivate::inboundStreamCount
    return self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate18inboundStreamCount',
    )

  @outboundStreamCount.GET
  def _getOutboundStreamCount(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractSocketEnginePrivate::outboundStreamCount'.
    """
    #  reads the data member int
    #      QAbstractSocketEnginePrivate::outboundStreamCount
    return self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate19outboundStreamCount',
    )

  @receiver.GET
  def _getReceiver(self) -> Optional[QAbstractSocketEngineReceiver]:
    """
    Reads Qt's data member 'QAbstractSocketEngineReceiver *
    QAbstractSocketEnginePrivate::receiver'.
    """
    #  reads the data member QAbstractSocketEngineReceiver *
    #      QAbstractSocketEnginePrivate::receiver
    address = self.uglySide.call(
        'ritual_get_28QAbstractSocketEnginePrivate8receiver',
    )
    from . import QAbstractSocketEngineReceiver
    return QAbstractSocketEngineReceiver._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @socketError.SET
  def _setSocketError(self, value: QAbstractSocket.SocketError) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketError
    QAbstractSocketEnginePrivate::socketError'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketError):
      raise TypeException('socketError', value, QAbstractSocket.SocketError)
    #  writes the data member QAbstractSocket::SocketError
    #      QAbstractSocketEnginePrivate::socketError
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate11socketError',
        value.value,
    )

  @hasSetSocketError.SET
  def _setHasSetSocketError(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractSocketEnginePrivate::hasSetSocketError'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasSetSocketError', value, bool)
    #  writes the data member bool
    #      QAbstractSocketEnginePrivate::hasSetSocketError
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate17hasSetSocketError',
        value,
    )

  @socketErrorString.SET
  def _setSocketErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractSocketEnginePrivate::socketErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('socketErrorString', value, str)
    #  writes the data member QString
    #      QAbstractSocketEnginePrivate::socketErrorString
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate17socketErrorString',
        value,
    )

  @socketState.SET
  def _setSocketState(self, value: QAbstractSocket.SocketState) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketState
    QAbstractSocketEnginePrivate::socketState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketState):
      raise TypeException('socketState', value, QAbstractSocket.SocketState)
    #  writes the data member QAbstractSocket::SocketState
    #      QAbstractSocketEnginePrivate::socketState
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate11socketState',
        value.value,
    )

  @socketType.SET
  def _setSocketType(self, value: QAbstractSocket.SocketType) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::SocketType
    QAbstractSocketEnginePrivate::socketType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.SocketType):
      raise TypeException('socketType', value, QAbstractSocket.SocketType)
    #  writes the data member QAbstractSocket::SocketType
    #      QAbstractSocketEnginePrivate::socketType
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate10socketType', value.value,
    )

  @socketProtocol.SET
  def _setSocketProtocol(
      self,
      value: QAbstractSocket.NetworkLayerProtocol,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractSocket::NetworkLayerProtocol
    QAbstractSocketEnginePrivate::socketProtocol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSocket.NetworkLayerProtocol):
      raise TypeException(
          'socketProtocol', value, QAbstractSocket.NetworkLayerProtocol)
    #  writes the data member QAbstractSocket::NetworkLayerProtocol
    #      QAbstractSocketEnginePrivate::socketProtocol
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate14socketProtocol',
        value.value,
    )

  @localAddress.SET
  def _setLocalAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QAbstractSocketEnginePrivate::localAddress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('localAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QAbstractSocketEnginePrivate::localAddress
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate12localAddress',
        self._valueOf(value),
    )

  @localPort.SET
  def _setLocalPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QAbstractSocketEnginePrivate::localPort'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('localPort', value, int)
    #  writes the data member quint16 QAbstractSocketEnginePrivate::localPort
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate9localPort', value,
    )

  @peerAddress.SET
  def _setPeerAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QAbstractSocketEnginePrivate::peerAddress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('peerAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QAbstractSocketEnginePrivate::peerAddress
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate11peerAddress',
        self._valueOf(value),
    )

  @peerPort.SET
  def _setPeerPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QAbstractSocketEnginePrivate::peerPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('peerPort', value, int)
    #  writes the data member quint16 QAbstractSocketEnginePrivate::peerPort
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate8peerPort', value,
    )

  @inboundStreamCount.SET
  def _setInboundStreamCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractSocketEnginePrivate::inboundStreamCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inboundStreamCount', value, int)
    #  writes the data member int
    #      QAbstractSocketEnginePrivate::inboundStreamCount
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate18inboundStreamCount',
        value,
    )

  @outboundStreamCount.SET
  def _setOutboundStreamCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractSocketEnginePrivate::outboundStreamCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('outboundStreamCount', value, int)
    #  writes the data member int
    #      QAbstractSocketEnginePrivate::outboundStreamCount
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate19outboundStreamCount',
        value,
    )

  @receiver.SET
  def _setReceiver(self, value: QAbstractSocketEngineReceiver) -> None:
    """
    Writes Qt's data member 'QAbstractSocketEngineReceiver *
    QAbstractSocketEnginePrivate::receiver'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractSocketEngineReceiver
    if not isinstance(value, (QAbstractSocketEngineReceiver, NoneType)):
      raise TypeException(
          'receiver', value, QAbstractSocketEngineReceiver, NoneType)
    #  writes the data member QAbstractSocketEngineReceiver *
    #      QAbstractSocketEnginePrivate::receiver
    self.uglySide.call(
        'ritual_set_28QAbstractSocketEnginePrivate8receiver',
        self._addressOf(value, 'QAbstractSocketEngineReceiver'),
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
    'QAbstractSocketEnginePrivate::QAbstractSocketEnginePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengineprivate.html
    """
    #  QAbstractSocketEnginePrivate::QAbstractSocketEnginePrivate()
    self._noteCreation(
        QAbstractSocketEnginePrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN28QAbstractSocketEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractSocketEngine]:
    """
    Calls Qt's 'QAbstractSocketEngine
    *QAbstractSocketEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketengineprivate.html#q_func

    Returns
    -------

    Optional[QAbstractSocketEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSocketEngine *QAbstractSocketEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QAbstractSocketEnginePrivate6q_funcEv',
    )
    from . import QAbstractSocketEngine
    return QAbstractSocketEngine._cuteAt(address)
