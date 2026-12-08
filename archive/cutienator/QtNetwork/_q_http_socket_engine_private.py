"""
QHttpSocketEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpsocketengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpSocketEnginePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QAbstractSocketEnginePrivate, QHttpSocketEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpSocketEnginePrivate(QAbstractSocketEnginePrivate):
  """
  The cute side of Qt's QHttpSocketEnginePrivate: a plain Python object
  standing in front of one C++ QHttpSocketEnginePrivate.

  It is built on the cute 'QAbstractSocketEnginePrivate', as Qt's
  QHttpSocketEnginePrivate is built on Qt's QAbstractSocketEnginePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpSocketEnginePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QHttpSocketEnginePrivate that Python can read are attributes, 14 in all:
  'proxy', 'peerName', 'socket', 'reply', 'state', 'authenticator',
  'readNotificationEnabled', 'writeNotificationEnabled',
  'exceptNotificationEnabled', 'readNotificationPending',
  'writeNotificationPending', 'connectionNotificationPending',
  'credentialsSent', 'pendingResponseData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHttpSocketEngine *QHttpSocketEnginePrivate::q_func() const':
    takes in Python what 'QHttpSocketEngine
    *QHttpSocketEnginePrivate::q_func()' takes.
  - Qt's 'QHttpSocketEnginePrivate::~QHttpSocketEnginePrivate()': the
    destructor: Python never removes a C++ QHttpSocketEnginePrivate.

  What to expect
  --------------

  - The C++ QHttpSocketEnginePrivate is created at the first use, not by
    'QHttpSocketEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpSocketEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpSocketEnginePrivate'

  #  A C++ QHttpSocketEnginePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpSocketEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpSocketEnginePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  proxy = Field()
  peerName = Field()
  socket = Field()
  reply = Field()
  state = Field()
  authenticator = Field()
  readNotificationEnabled = Field()
  writeNotificationEnabled = Field()
  exceptNotificationEnabled = Field()
  readNotificationPending = Field()
  writeNotificationPending = Field()
  connectionNotificationPending = Field()
  credentialsSent = Field()
  pendingResponseData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxy.GET
  def _getProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy QHttpSocketEnginePrivate::proxy' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpSocketEnginePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNetworkProxy QHttpSocketEnginePrivate::proxy
    address = self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate5proxy',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @peerName.GET
  def _getPeerName(self) -> str:
    """
    Reads Qt's data member 'QString QHttpSocketEnginePrivate::peerName'.
    """
    #  reads the data member QString QHttpSocketEnginePrivate::peerName
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate8peerName',
    )

  @socket.GET
  def _getSocket(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket * QHttpSocketEnginePrivate::socket'.
    """
    #  reads the data member QTcpSocket * QHttpSocketEnginePrivate::socket
    address = self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate6socket',
    )
    from . import QTcpSocket
    return QTcpSocket._cuteAt(address)

  @reply.GET
  def _getReply(self) -> Optional[QHttpNetworkReply]:
    """
    Reads Qt's data member 'QHttpNetworkReply *
    QHttpSocketEnginePrivate::reply'.
    """
    #  reads the data member QHttpNetworkReply *
    #      QHttpSocketEnginePrivate::reply
    address = self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate5reply',
    )
    from . import QHttpNetworkReply
    return QHttpNetworkReply._cuteAt(address)

  @state.GET
  def _getState(self) -> QHttpSocketEngine.HttpState:
    """
    Reads Qt's data member 'QHttpSocketEngine::HttpState
    QHttpSocketEnginePrivate::state'.
    """
    #  reads the data member QHttpSocketEngine::HttpState
    #      QHttpSocketEnginePrivate::state
    return QHttpSocketEngine.HttpState(self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate5state',
    ))

  @authenticator.GET
  def _getAuthenticator(self) -> QAuthenticator:
    """
    Reads Qt's data member 'QAuthenticator
    QHttpSocketEnginePrivate::authenticator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpSocketEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAuthenticator
    #      QHttpSocketEnginePrivate::authenticator
    address = self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate13authenticator',
    )
    from . import QAuthenticator
    return QAuthenticator._cuteInside(address, self)

  @readNotificationEnabled.GET
  def _getReadNotificationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpSocketEnginePrivate::readNotificationEnabled'.
    """
    #  reads the data member bool
    #      QHttpSocketEnginePrivate::readNotificationEnabled
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate23readNotificationEnabled',
    )

  @writeNotificationEnabled.GET
  def _getWriteNotificationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpSocketEnginePrivate::writeNotificationEnabled'.
    """
    #  reads the data member bool
    #      QHttpSocketEnginePrivate::writeNotificationEnabled
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate24writeNotificationEnabled',
    )

  @exceptNotificationEnabled.GET
  def _getExceptNotificationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpSocketEnginePrivate::exceptNotificationEnabled'.
    """
    #  reads the data member bool
    #      QHttpSocketEnginePrivate::exceptNotificationEnabled
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate25exceptNotificationEnabled',
    )

  @readNotificationPending.GET
  def _getReadNotificationPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpSocketEnginePrivate::readNotificationPending'.
    """
    #  reads the data member bool
    #      QHttpSocketEnginePrivate::readNotificationPending
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate23readNotificationPending',
    )

  @writeNotificationPending.GET
  def _getWriteNotificationPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpSocketEnginePrivate::writeNotificationPending'.
    """
    #  reads the data member bool
    #      QHttpSocketEnginePrivate::writeNotificationPending
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate24writeNotificationPending',
    )

  @connectionNotificationPending.GET
  def _getConnectionNotificationPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpSocketEnginePrivate::connectionNotificationPending'.
    """
    #  reads the data member bool
    #      QHttpSocketEnginePrivate::connectionNotificationPending
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate29connectionNotificationPendi'
        'ng',
    )

  @credentialsSent.GET
  def _getCredentialsSent(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpSocketEnginePrivate::credentialsSent'.
    """
    #  reads the data member bool QHttpSocketEnginePrivate::credentialsSent
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate15credentialsSent',
    )

  @pendingResponseData.GET
  def _getPendingResponseData(self) -> int:
    """
    Reads Qt's data member 'uint
    QHttpSocketEnginePrivate::pendingResponseData'.
    """
    #  reads the data member uint
    #      QHttpSocketEnginePrivate::pendingResponseData
    return self.uglySide.call(
        'ritual_get_24QHttpSocketEnginePrivate19pendingResponseData',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxy.SET
  def _setProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy QHttpSocketEnginePrivate::proxy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy QHttpSocketEnginePrivate::proxy
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate5proxy', self._valueOf(value),
    )

  @peerName.SET
  def _setPeerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHttpSocketEnginePrivate::peerName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('peerName', value, str)
    #  writes the data member QString QHttpSocketEnginePrivate::peerName
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate8peerName', value,
    )

  @socket.SET
  def _setSocket(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket * QHttpSocketEnginePrivate::socket'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('socket', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket * QHttpSocketEnginePrivate::socket
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate6socket',
        self._addressOf(value),
    )

  @reply.SET
  def _setReply(self, value: QHttpNetworkReply) -> None:
    """
    Writes Qt's data member 'QHttpNetworkReply *
    QHttpSocketEnginePrivate::reply'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpNetworkReply
    if not isinstance(value, (QHttpNetworkReply, NoneType)):
      raise TypeException('reply', value, QHttpNetworkReply, NoneType)
    #  writes the data member QHttpNetworkReply *
    #      QHttpSocketEnginePrivate::reply
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate5reply',
        self._addressOf(value),
    )

  @state.SET
  def _setState(self, value: QHttpSocketEngine.HttpState) -> None:
    """
    Writes Qt's data member 'QHttpSocketEngine::HttpState
    QHttpSocketEnginePrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QHttpSocketEngine.HttpState):
      raise TypeException('state', value, QHttpSocketEngine.HttpState)
    #  writes the data member QHttpSocketEngine::HttpState
    #      QHttpSocketEnginePrivate::state
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate5state', value.value,
    )

  @authenticator.SET
  def _setAuthenticator(self, value: QAuthenticator) -> None:
    """
    Writes Qt's data member 'QAuthenticator
    QHttpSocketEnginePrivate::authenticator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAuthenticator
    if not isinstance(value, QAuthenticator):
      raise TypeException('authenticator', value, QAuthenticator)
    #  writes the data member QAuthenticator
    #      QHttpSocketEnginePrivate::authenticator
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate13authenticator',
        self._valueOf(value),
    )

  @readNotificationEnabled.SET
  def _setReadNotificationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpSocketEnginePrivate::readNotificationEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readNotificationEnabled', value, bool)
    #  writes the data member bool
    #      QHttpSocketEnginePrivate::readNotificationEnabled
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate23readNotificationEnabled',
        value,
    )

  @writeNotificationEnabled.SET
  def _setWriteNotificationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpSocketEnginePrivate::writeNotificationEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('writeNotificationEnabled', value, bool)
    #  writes the data member bool
    #      QHttpSocketEnginePrivate::writeNotificationEnabled
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate24writeNotificationEnabled',
        value,
    )

  @exceptNotificationEnabled.SET
  def _setExceptNotificationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpSocketEnginePrivate::exceptNotificationEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exceptNotificationEnabled', value, bool)
    #  writes the data member bool
    #      QHttpSocketEnginePrivate::exceptNotificationEnabled
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate25exceptNotificationEnabled',
        value,
    )

  @readNotificationPending.SET
  def _setReadNotificationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpSocketEnginePrivate::readNotificationPending'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readNotificationPending', value, bool)
    #  writes the data member bool
    #      QHttpSocketEnginePrivate::readNotificationPending
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate23readNotificationPending',
        value,
    )

  @writeNotificationPending.SET
  def _setWriteNotificationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpSocketEnginePrivate::writeNotificationPending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('writeNotificationPending', value, bool)
    #  writes the data member bool
    #      QHttpSocketEnginePrivate::writeNotificationPending
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate24writeNotificationPending',
        value,
    )

  @connectionNotificationPending.SET
  def _setConnectionNotificationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpSocketEnginePrivate::connectionNotificationPending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('connectionNotificationPending', value, bool)
    #  writes the data member bool
    #      QHttpSocketEnginePrivate::connectionNotificationPending
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate29connectionNotificationPendi'
        'ng',
        value,
    )

  @credentialsSent.SET
  def _setCredentialsSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpSocketEnginePrivate::credentialsSent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('credentialsSent', value, bool)
    #  writes the data member bool QHttpSocketEnginePrivate::credentialsSent
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate15credentialsSent', value,
    )

  @pendingResponseData.SET
  def _setPendingResponseData(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QHttpSocketEnginePrivate::pendingResponseData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pendingResponseData', value, int)
    #  writes the data member uint
    #      QHttpSocketEnginePrivate::pendingResponseData
    self.uglySide.call(
        'ritual_set_24QHttpSocketEnginePrivate19pendingResponseData', value,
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
    'QHttpSocketEnginePrivate::QHttpSocketEnginePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpsocketengineprivate.html
    """
    #  QHttpSocketEnginePrivate::QHttpSocketEnginePrivate()
    self._noteCreation(QHttpSocketEnginePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QHttpSocketEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[QHttpSocketEngine]:
    """
    Calls Qt's 'QHttpSocketEngine *QHttpSocketEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpsocketengineprivate.html#q_func

    Returns
    -------

    Optional[QHttpSocketEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpSocketEngine *QHttpSocketEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QHttpSocketEnginePrivate6q_funcEv',
    )
    return QHttpSocketEngine._cuteAt(address)
