"""
QMqttClientPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttclient_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QMqttClientPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QObjectPrivate
from . import QMqttClient

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMqttClientPrivate(QObjectPrivate):
  """
  The cute side of Qt's QMqttClientPrivate: a plain Python object standing in
  front of one C++ QMqttClientPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QMqttClientPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMqttClientPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'setStateAndError',
  'setClientId'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QMqttClientPrivate that Python can read are attributes, 19 in all:
  'm_client', 'm_hostname', 'm_port', 'm_clientId', 'm_keepAlive',
  'm_protocolVersion', 'm_state', 'm_error', 'm_willTopic', 'm_willMessage',
  'm_willQoS', 'm_willRetain', 'm_autoKeepAlive', 'm_username', 'm_password',
  'm_cleanSession', 'm_connectionProperties', 'm_lastWillProperties',
  'm_serverConnectionProperties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMqttClient *QMqttClientPrivate::q_func() const': takes in
    Python what 'QMqttClient *QMqttClientPrivate::q_func()' takes.
  - Qt's 'QMqttClientPrivate::~QMqttClientPrivate()': the destructor: Python
    never removes a C++ QMqttClientPrivate.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 leans on 'vtable for QMqttConnection',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QMqttClientPrivate is created at the first use, not by
    'QMqttClientPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMqttClientPrivate.
  - Each name of Qt's QMqttClientPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttClientPrivate'

  #  A C++ QMqttClientPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMqttClientPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttClientPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_client = Field()
  m_hostname = Field()
  m_port = Field()
  m_clientId = Field()
  m_keepAlive = Field()
  m_protocolVersion = Field()
  m_state = Field()
  m_error = Field()
  m_willTopic = Field()
  m_willMessage = Field()
  m_willQoS = Field()
  m_willRetain = Field()
  m_autoKeepAlive = Field()
  m_username = Field()
  m_password = Field()
  m_cleanSession = Field()
  m_connectionProperties = Field()
  m_lastWillProperties = Field()
  m_serverConnectionProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.GET
  def _getM_client(self) -> Optional[QMqttClient]:
    """
    Reads Qt's data member 'QMqttClient * QMqttClientPrivate::m_client'.
    """
    #  reads the data member QMqttClient * QMqttClientPrivate::m_client
    address = self.uglySide.call('ritual_get_18QMqttClientPrivate8m_client')
    return QMqttClient._cuteAt(address)

  @m_hostname.GET
  def _getM_hostname(self) -> str:
    """
    Reads Qt's data member 'QString QMqttClientPrivate::m_hostname'.
    """
    #  reads the data member QString QMqttClientPrivate::m_hostname
    return self.uglySide.call('ritual_get_18QMqttClientPrivate10m_hostname')

  @m_port.GET
  def _getM_port(self) -> int:
    """
    Reads Qt's data member 'quint16 QMqttClientPrivate::m_port'.
    """
    #  reads the data member quint16 QMqttClientPrivate::m_port
    return self.uglySide.call('ritual_get_18QMqttClientPrivate6m_port')

  @m_clientId.GET
  def _getM_clientId(self) -> str:
    """
    Reads Qt's data member 'QString QMqttClientPrivate::m_clientId'.
    """
    #  reads the data member QString QMqttClientPrivate::m_clientId
    return self.uglySide.call('ritual_get_18QMqttClientPrivate10m_clientId')

  @m_keepAlive.GET
  def _getM_keepAlive(self) -> int:
    """
    Reads Qt's data member 'quint16 QMqttClientPrivate::m_keepAlive'.
    """
    #  reads the data member quint16 QMqttClientPrivate::m_keepAlive
    return self.uglySide.call('ritual_get_18QMqttClientPrivate11m_keepAlive')

  @m_protocolVersion.GET
  def _getM_protocolVersion(self) -> QMqttClient.ProtocolVersion:
    """
    Reads Qt's data member 'QMqttClient::ProtocolVersion
    QMqttClientPrivate::m_protocolVersion'.
    """
    #  reads the data member QMqttClient::ProtocolVersion
    #      QMqttClientPrivate::m_protocolVersion
    return QMqttClient.ProtocolVersion(self.uglySide.call(
        'ritual_get_18QMqttClientPrivate17m_protocolVersion',
    ))

  @m_state.GET
  def _getM_state(self) -> QMqttClient.ClientState:
    """
    Reads Qt's data member 'QMqttClient::ClientState
    QMqttClientPrivate::m_state'.
    """
    #  reads the data member QMqttClient::ClientState
    #      QMqttClientPrivate::m_state
    return QMqttClient.ClientState(self.uglySide.call(
        'ritual_get_18QMqttClientPrivate7m_state',
    ))

  @m_error.GET
  def _getM_error(self) -> QMqttClient.ClientError:
    """
    Reads Qt's data member 'QMqttClient::ClientError
    QMqttClientPrivate::m_error'.
    """
    #  reads the data member QMqttClient::ClientError
    #      QMqttClientPrivate::m_error
    return QMqttClient.ClientError(self.uglySide.call(
        'ritual_get_18QMqttClientPrivate7m_error',
    ))

  @m_willTopic.GET
  def _getM_willTopic(self) -> str:
    """
    Reads Qt's data member 'QString QMqttClientPrivate::m_willTopic'.
    """
    #  reads the data member QString QMqttClientPrivate::m_willTopic
    return self.uglySide.call('ritual_get_18QMqttClientPrivate11m_willTopic')

  @m_willMessage.GET
  def _getM_willMessage(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMqttClientPrivate::m_willMessage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMqttClientPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QMqttClientPrivate::m_willMessage
    address = self.uglySide.call(
        'ritual_get_18QMqttClientPrivate13m_willMessage',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_willQoS.GET
  def _getM_willQoS(self) -> int:
    """
    Reads Qt's data member 'quint8 QMqttClientPrivate::m_willQoS'.
    """
    #  reads the data member quint8 QMqttClientPrivate::m_willQoS
    return self.uglySide.call('ritual_get_18QMqttClientPrivate9m_willQoS')

  @m_willRetain.GET
  def _getM_willRetain(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttClientPrivate::m_willRetain'.
    """
    #  reads the data member bool QMqttClientPrivate::m_willRetain
    return self.uglySide.call(
        'ritual_get_18QMqttClientPrivate12m_willRetain',
    )

  @m_autoKeepAlive.GET
  def _getM_autoKeepAlive(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttClientPrivate::m_autoKeepAlive'.
    """
    #  reads the data member bool QMqttClientPrivate::m_autoKeepAlive
    return self.uglySide.call(
        'ritual_get_18QMqttClientPrivate15m_autoKeepAlive',
    )

  @m_username.GET
  def _getM_username(self) -> str:
    """
    Reads Qt's data member 'QString QMqttClientPrivate::m_username'.
    """
    #  reads the data member QString QMqttClientPrivate::m_username
    return self.uglySide.call('ritual_get_18QMqttClientPrivate10m_username')

  @m_password.GET
  def _getM_password(self) -> str:
    """
    Reads Qt's data member 'QString QMqttClientPrivate::m_password'.
    """
    #  reads the data member QString QMqttClientPrivate::m_password
    return self.uglySide.call('ritual_get_18QMqttClientPrivate10m_password')

  @m_cleanSession.GET
  def _getM_cleanSession(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttClientPrivate::m_cleanSession'.
    """
    #  reads the data member bool QMqttClientPrivate::m_cleanSession
    return self.uglySide.call(
        'ritual_get_18QMqttClientPrivate14m_cleanSession',
    )

  @m_connectionProperties.GET
  def _getM_connectionProperties(self) -> QMqttConnectionProperties:
    """
    Reads Qt's data member 'QMqttConnectionProperties
    QMqttClientPrivate::m_connectionProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttConnectionProperties
    #      QMqttClientPrivate::m_connectionProperties
    address = self.uglySide.call(
        'ritual_get_18QMqttClientPrivate22m_connectionProperties',
    )
    from . import QMqttConnectionProperties
    return QMqttConnectionProperties._cuteInside(address, self)

  @m_lastWillProperties.GET
  def _getM_lastWillProperties(self) -> QMqttLastWillProperties:
    """
    Reads Qt's data member 'QMqttLastWillProperties
    QMqttClientPrivate::m_lastWillProperties' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMqttClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttLastWillProperties
    #      QMqttClientPrivate::m_lastWillProperties
    address = self.uglySide.call(
        'ritual_get_18QMqttClientPrivate20m_lastWillProperties',
    )
    from . import QMqttLastWillProperties
    return QMqttLastWillProperties._cuteInside(address, self)

  @m_serverConnectionProperties.GET
  def _getM_serverConnectionProperties(
      self,
  ) -> QMqttServerConnectionProperties:
    """
    Reads Qt's data member 'QMqttServerConnectionProperties
    QMqttClientPrivate::m_serverConnectionProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttServerConnectionProperties
    #      QMqttClientPrivate::m_serverConnectionProperties
    address = self.uglySide.call(
        'ritual_get_18QMqttClientPrivate28m_serverConnectionProperties',
    )
    from . import QMqttServerConnectionProperties
    return QMqttServerConnectionProperties._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.SET
  def _setM_client(self, value: QMqttClient) -> None:
    """
    Writes Qt's data member 'QMqttClient * QMqttClientPrivate::m_client'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMqttClient, NoneType)):
      raise TypeException('m_client', value, QMqttClient, NoneType)
    #  writes the data member QMqttClient * QMqttClientPrivate::m_client
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate8m_client', self._addressOf(value),
    )

  @m_hostname.SET
  def _setM_hostname(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMqttClientPrivate::m_hostname'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_hostname', value, str)
    #  writes the data member QString QMqttClientPrivate::m_hostname
    self.uglySide.call('ritual_set_18QMqttClientPrivate10m_hostname', value)

  @m_port.SET
  def _setM_port(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QMqttClientPrivate::m_port'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_port', value, int)
    #  writes the data member quint16 QMqttClientPrivate::m_port
    self.uglySide.call('ritual_set_18QMqttClientPrivate6m_port', value)

  @m_clientId.SET
  def _setM_clientId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMqttClientPrivate::m_clientId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_clientId', value, str)
    #  writes the data member QString QMqttClientPrivate::m_clientId
    self.uglySide.call('ritual_set_18QMqttClientPrivate10m_clientId', value)

  @m_keepAlive.SET
  def _setM_keepAlive(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QMqttClientPrivate::m_keepAlive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_keepAlive', value, int)
    #  writes the data member quint16 QMqttClientPrivate::m_keepAlive
    self.uglySide.call('ritual_set_18QMqttClientPrivate11m_keepAlive', value)

  @m_protocolVersion.SET
  def _setM_protocolVersion(
      self,
      value: QMqttClient.ProtocolVersion,
  ) -> None:
    """
    Writes Qt's data member 'QMqttClient::ProtocolVersion
    QMqttClientPrivate::m_protocolVersion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqttClient.ProtocolVersion):
      raise TypeException(
          'm_protocolVersion', value, QMqttClient.ProtocolVersion)
    #  writes the data member QMqttClient::ProtocolVersion
    #      QMqttClientPrivate::m_protocolVersion
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate17m_protocolVersion', value.value,
    )

  @m_state.SET
  def _setM_state(self, value: QMqttClient.ClientState) -> None:
    """
    Writes Qt's data member 'QMqttClient::ClientState
    QMqttClientPrivate::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttClient.ClientState):
      raise TypeException('m_state', value, QMqttClient.ClientState)
    #  writes the data member QMqttClient::ClientState
    #      QMqttClientPrivate::m_state
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate7m_state', value.value,
    )

  @m_error.SET
  def _setM_error(self, value: QMqttClient.ClientError) -> None:
    """
    Writes Qt's data member 'QMqttClient::ClientError
    QMqttClientPrivate::m_error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttClient.ClientError):
      raise TypeException('m_error', value, QMqttClient.ClientError)
    #  writes the data member QMqttClient::ClientError
    #      QMqttClientPrivate::m_error
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate7m_error', value.value,
    )

  @m_willTopic.SET
  def _setM_willTopic(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMqttClientPrivate::m_willTopic'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_willTopic', value, str)
    #  writes the data member QString QMqttClientPrivate::m_willTopic
    self.uglySide.call('ritual_set_18QMqttClientPrivate11m_willTopic', value)

  @m_willMessage.SET
  def _setM_willMessage(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMqttClientPrivate::m_willMessage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_willMessage', value, QByteArray)
    #  writes the data member QByteArray QMqttClientPrivate::m_willMessage
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate13m_willMessage',
        self._valueOf(value),
    )

  @m_willQoS.SET
  def _setM_willQoS(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QMqttClientPrivate::m_willQoS'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_willQoS', value, int)
    #  writes the data member quint8 QMqttClientPrivate::m_willQoS
    self.uglySide.call('ritual_set_18QMqttClientPrivate9m_willQoS', value)

  @m_willRetain.SET
  def _setM_willRetain(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttClientPrivate::m_willRetain'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_willRetain', value, bool)
    #  writes the data member bool QMqttClientPrivate::m_willRetain
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate12m_willRetain', value,
    )

  @m_autoKeepAlive.SET
  def _setM_autoKeepAlive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttClientPrivate::m_autoKeepAlive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoKeepAlive', value, bool)
    #  writes the data member bool QMqttClientPrivate::m_autoKeepAlive
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate15m_autoKeepAlive', value,
    )

  @m_username.SET
  def _setM_username(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMqttClientPrivate::m_username'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_username', value, str)
    #  writes the data member QString QMqttClientPrivate::m_username
    self.uglySide.call('ritual_set_18QMqttClientPrivate10m_username', value)

  @m_password.SET
  def _setM_password(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMqttClientPrivate::m_password'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_password', value, str)
    #  writes the data member QString QMqttClientPrivate::m_password
    self.uglySide.call('ritual_set_18QMqttClientPrivate10m_password', value)

  @m_cleanSession.SET
  def _setM_cleanSession(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttClientPrivate::m_cleanSession'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cleanSession', value, bool)
    #  writes the data member bool QMqttClientPrivate::m_cleanSession
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate14m_cleanSession', value,
    )

  @m_connectionProperties.SET
  def _setM_connectionProperties(
      self,
      value: QMqttConnectionProperties,
  ) -> None:
    """
    Writes Qt's data member 'QMqttConnectionProperties
    QMqttClientPrivate::m_connectionProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttConnectionProperties
    if not isinstance(value, QMqttConnectionProperties):
      raise TypeException(
          'm_connectionProperties', value, QMqttConnectionProperties)
    #  writes the data member QMqttConnectionProperties
    #      QMqttClientPrivate::m_connectionProperties
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate22m_connectionProperties',
        self._valueOf(value),
    )

  @m_lastWillProperties.SET
  def _setM_lastWillProperties(self, value: QMqttLastWillProperties) -> None:
    """
    Writes Qt's data member 'QMqttLastWillProperties
    QMqttClientPrivate::m_lastWillProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttLastWillProperties
    if not isinstance(value, QMqttLastWillProperties):
      raise TypeException(
          'm_lastWillProperties', value, QMqttLastWillProperties)
    #  writes the data member QMqttLastWillProperties
    #      QMqttClientPrivate::m_lastWillProperties
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate20m_lastWillProperties',
        self._valueOf(value),
    )

  @m_serverConnectionProperties.SET
  def _setM_serverConnectionProperties(
      self,
      value: QMqttServerConnectionProperties,
  ) -> None:
    """
    Writes Qt's data member 'QMqttServerConnectionProperties
    QMqttClientPrivate::m_serverConnectionProperties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMqttServerConnectionProperties
    if not isinstance(value, QMqttServerConnectionProperties):
      raise TypeException(
          'm_serverConnectionProperties', value, QMqttServerConnectionProperties)
    #  writes the data member QMqttServerConnectionProperties
    #      QMqttClientPrivate::m_serverConnectionProperties
    self.uglySide.call(
        'ritual_set_18QMqttClientPrivate28m_serverConnectionProperties',
        self._valueOf(value),
    )

  @overload(QMqttClient.ClientState)
  @overload(QMqttClient.ClientState, QMqttClient.ClientError)
  def setStateAndError(
      self,
      s: QMqttClient.ClientState,
      e: QMqttClient.ClientError = QMqttClient.ClientError.NoError,
  ) -> None:
    """
    Calls Qt's 'void
    QMqttClientPrivate::setStateAndError(QMqttClient::ClientState s,
    QMqttClient::ClientError e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttclientprivate.html#setStateAndError

    Parameters
    ----------

    s : QMqttClient.ClientState
      Passed on as its number.

    e : QMqttClient.ClientError
      Passed on as its number. May be left out, as in Qt: it is then
      QMqttClient.ClientError.NoError.
    """
    #  void QMqttClientPrivate::setStateAndError(QMqttClient::ClientState s,
    #      QMqttClient::ClientError e)
    self.uglySide.call(
        'ritual_ZN18QMqttClientPrivate16setStateAndErrorEN11QMqttClient11Cl'
        'ientStateENS0_11ClientErrorE',
        s.value, e.value,
    )

  @overload(str)
  def setClientId(self, id: str) -> None:
    """
    Calls Qt's 'void QMqttClientPrivate::setClientId(const QString &id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttclientprivate.html#setClientId

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMqttClientPrivate::setClientId(const QString &id)
    self.uglySide.call(
        'ritual_ZN18QMqttClientPrivate11setClientIdERK7QString', id,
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
    Qt's 'QMqttClientPrivate::QMqttClientPrivate(QMqttClient *c)': leans on
    'vtable for QMqttConnection', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttClientPrivate.__init__' has no cute function yet. Qt's "
        "'QMqttClientPrivate::QMqttClientPrivate(QMqttClient *c)': leans on "
        "'vtable for QMqttConnection', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QMqttClient]:
    """
    Calls Qt's 'QMqttClient *QMqttClientPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttclientprivate.html#q_func

    Returns
    -------

    Optional[QMqttClient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMqttClient *QMqttClientPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QMqttClientPrivate6q_funcEv')
    return QMqttClient._cuteAt(address)
