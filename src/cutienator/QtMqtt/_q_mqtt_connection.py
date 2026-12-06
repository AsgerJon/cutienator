"""
QMqttConnection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttconnection_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMqttConnection to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QMultiHash, QObject
from ..QtNetwork import QAbstractSocket
from . import QMqttClient, QMqttControlPacket

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QIODevice, QMetaObject, QTimerEvent
  from . import QMqttClientPrivate, QMqttSubscription, QMqttTopicFilter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMqttClientPrivate = WAIT['QMqttClientPrivate']
  QMqttSubscription = WAIT['QMqttSubscription']
  QMqttTopicFilter = WAIT['QMqttTopicFilter']
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMqttConnection(QObject):
  """
  The cute side of Qt's QMqttConnection: a plain Python object standing in
  front of one C++ QMqttConnection.

  It is built on the cute 'QObject', as Qt's QMqttConnection is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMqttConnection that has a ritual and that Python
  can call so far, 14 names in all: 'metaObject', 'transport',
  'setClientPrivate', 'unusedPacketIdentifier', 'internalState',
  'setClientDestruction', 'cleanSubscriptions', 'transportConnectionClosed',
  'transportError', 'timerEvent', 'readBuffer', 'closeConnection',
  'isPendingUnsubscribe', 'findActiveSubscription'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QMqttConnection that Python can read are
  attributes, 18 in all: 'm_transport', 'm_transportType',
  'm_transportIsSet', 'm_connectedTransport', 'm_clientPrivate',
  'm_sslConfiguration', 'm_readBuffer', 'm_readPosition', 'm_missingData',
  'm_currentPublish', 'm_currentPacket', 'm_pendingSubscriptionAck',
  'm_pendingUnsubscriptions', 'm_activeSubscriptions', 'm_internalState',
  'm_pingTimeout', 'm_receiveAliases', 'm_publishAliases'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QMqttConnection::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QMqttConnection::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QMqttConnection::~QMqttConnection()': the destructor: Python never
    removes a C++ QMqttConnection.
  - Qt's 'writes the data member std::shared_ptr<QIODevice>
    QMqttConnection::m_transport': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  47 of the 65 functions Qt declares: 17 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 11 leans on
  'QMqttControlPacket; 8 leans on 'QMqttConnection; 3 leans on 'QByteArray
  QMqttConnection; 2 not a gap; 2 forbidden; 2 leans on 'QString
  QMqttConnection; 1 a template; 1 leans on 'unsigned char QMqttConnection.

  What to expect
  --------------

  - The C++ QMqttConnection is created at the first use, not by
    'QMqttConnection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMqttConnection.
  - Qt tells when it has removed the C++ QMqttConnection. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QMqttConnection that has no cute function yet,
    '__init__', 'connectTransport', 'disconnectAndResetTransport',
    'ensureTransport', 'ensureTransportOpen', 'finalize_auth',
    'finalize_connack', 'finalize_pingresp', 'finalize_pubAckRecRelComp',
    'finalize_publish', 'finalize_suback', 'finalize_unsuback',
    'processData', 'processDataHelper', 'readAuthProperties',
    'readBufferTyped', 'readConnackProperties',
    'readMessageStatusProperties', 'readPublishProperties',
    'readSubscriptionProperties', 'readVariableByteInteger',
    'sendControlAuthenticate', 'sendControlConnect', 'sendControlDisconnect',
    'sendControlPingRequest', 'sendControlPublish',
    'sendControlPublishAcknowledge', 'sendControlPublishComp',
    'sendControlPublishReceive', 'sendControlPublishRelease',
    'sendControlSubscribe', 'sendControlUnsubscribe', 'setTransport',
    'transportConnectionEstablished', 'transportReadyRead',
    'writeAuthenticationProperties', 'writeConnectProperties',
    'writeLastWillProperties', 'writePacketToTransport',
    'writePublishProperties', 'writeSubscriptionProperties',
    'writeUnsubscriptionProperties', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QMqttConnection, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class InternalConnectionState(CuteNum):
    """
    The enum 'QMqttConnection::InternalConnectionState' of Qt, with the 5
    names Qt gives in it.
    """

    BrokerDisconnected = Kee[int](0)
    BrokerConnecting = Kee[int](1)
    BrokerWaitForConnectAck = Kee[int](2)
    BrokerConnected = Kee[int](3)
    ClientDestruction = Kee[int](4)

  #  The classes Qt writes inside QMqttConnection, each a class in here as in
  #  C++.

  class PublishData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMqttConnection::PublishData: a plain Python object
    standing in front of one C++ QMqttConnection::PublishData.

    C++ hands a QMqttConnection::PublishData around as a copy, so every C++
    QMqttConnection::PublishData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QMqttConnection::PublishData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QMqttConnection::PublishData that Python can read are attributes, 3 in
    all: 'qos', 'dup', 'retain'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMqttConnection::PublishData::~PublishData()': the destructor:
      Python removes its C++ QMqttConnection::PublishData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QMqttConnection::PublishData is created at the first use, not
      by 'QMqttConnection::PublishData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMqttConnection::PublishData back gives a copy the
      ritual made for Python, in a new cute QMqttConnection::PublishData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMqttConnection::PublishData'

    #  Qt's '~QMqttConnection::PublishData()'. Naming it makes this a value
    #  class: Python owns every C++ QMqttConnection::PublishData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QMqttConnection11PublishDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMqttConnection::PublishData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    qos = Field()
    dup = Field()
    retain = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @qos.GET
    def _getQos(self) -> int:
      """
      Reads Qt's data member 'quint8 QMqttConnection::PublishData::qos'.
      """
      #  reads the data member quint8 QMqttConnection::PublishData::qos
      return self.uglySide.call(
          'ritual_get_15QMqttConnection11PublishData3qos',
      )

    @dup.GET
    def _getDup(self) -> bool:
      """
      Reads Qt's data member 'bool QMqttConnection::PublishData::dup'.
      """
      #  reads the data member bool QMqttConnection::PublishData::dup
      return self.uglySide.call(
          'ritual_get_15QMqttConnection11PublishData3dup',
      )

    @retain.GET
    def _getRetain(self) -> bool:
      """
      Reads Qt's data member 'bool QMqttConnection::PublishData::retain'.
      """
      #  reads the data member bool QMqttConnection::PublishData::retain
      return self.uglySide.call(
          'ritual_get_15QMqttConnection11PublishData6retain',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @qos.SET
    def _setQos(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8 QMqttConnection::PublishData::qos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qos', value, int)
      #  writes the data member quint8 QMqttConnection::PublishData::qos
      self.uglySide.call(
          'ritual_set_15QMqttConnection11PublishData3qos', value,
      )

    @dup.SET
    def _setDup(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QMqttConnection::PublishData::dup'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('dup', value, bool)
      #  writes the data member bool QMqttConnection::PublishData::dup
      self.uglySide.call(
          'ritual_set_15QMqttConnection11PublishData3dup', value,
      )

    @retain.SET
    def _setRetain(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QMqttConnection::PublishData::retain'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('retain', value, bool)
      #  writes the data member bool QMqttConnection::PublishData::retain
      self.uglySide.call(
          'ritual_set_15QMqttConnection11PublishData6retain', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PublishData:
      """
      Gives a new QMqttConnection::PublishData made by Qt's copy constructor:
      a C++ QMqttConnection::PublishData of its own, which Python owns,
      holding what this one holds.
      """
      return QMqttConnection.PublishData(self)

    def __deepcopy__(self, memo: dict) -> PublishData:
      """As '__copy__': C++ copies a QMqttConnection::PublishData whole."""
      return QMqttConnection.PublishData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMqttConnection::PublishData::PublishData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmqttconnection-publishdata.html#PublishData
      """
      #  QMqttConnection::PublishData::PublishData()
      self._noteCreation(
          QMqttConnection.PublishData, lambda: Rituals.callFrom(
              'QtMqtt', 'ritual_ZN15QMqttConnection11PublishDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QMqttConnection.PublishData) -> None:
      """
      Notes what was given, for Qt's
      'QMqttConnection::PublishData::PublishData(const
      QMqttConnection::PublishData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmqttconnection-publishdata.html#PublishData

      Parameters
      ----------

      other : QMqttConnection.PublishData
        Passed on as a value: Qt reads the C++ QMqttConnection::PublishData,
        which stays Python's own.
      """
      #  QMqttConnection::PublishData::PublishData(const
      #      QMqttConnection::PublishData &other)
      self._noteCreation(
          QMqttConnection.PublishData, lambda: Rituals.callFrom(
              'QtMqtt', 'ritual_ZN15QMqttConnection11PublishDataC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttConnection'

  #  A C++ QMqttConnection Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMqttConnection'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttConnection, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_transport = Field()
  m_transportType = Field()
  m_transportIsSet = Field()
  m_connectedTransport = Field()
  m_clientPrivate = Field()
  m_sslConfiguration = Field()
  m_readBuffer = Field()
  m_readPosition = Field()
  m_missingData = Field()
  m_currentPublish = Field()
  m_currentPacket = Field()
  m_pendingSubscriptionAck = Field()
  m_pendingUnsubscriptions = Field()
  m_activeSubscriptions = Field()
  m_internalState = Field()
  m_pingTimeout = Field()
  m_receiveAliases = Field()
  m_publishAliases = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transport.GET
  def _getM_transport(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'std::shared_ptr<QIODevice>
    QMqttConnection::m_transport'.
    """
    #  reads the data member std::shared_ptr<QIODevice>
    #      QMqttConnection::m_transport
    address = self.uglySide.call('ritual_get_15QMqttConnection11m_transport')
    from ..QtCore import QIODevice
    return QIODevice._cuteShared(
        address,
        'QtMqtt',
        'QMqttConnection__ssp_QIODevice')

  @m_transportType.GET
  def _getM_transportType(self) -> QMqttClient.TransportType:
    """
    Reads Qt's data member 'QMqttClient::TransportType
    QMqttConnection::m_transportType'.
    """
    #  reads the data member QMqttClient::TransportType
    #      QMqttConnection::m_transportType
    return QMqttClient.TransportType(self.uglySide.call(
        'ritual_get_15QMqttConnection15m_transportType',
    ))

  @m_transportIsSet.GET
  def _getM_transportIsSet(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttConnection::m_transportIsSet'.
    """
    #  reads the data member bool QMqttConnection::m_transportIsSet
    return self.uglySide.call(
        'ritual_get_15QMqttConnection16m_transportIsSet',
    )

  @m_connectedTransport.GET
  def _getM_connectedTransport(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttConnection::m_connectedTransport'.
    """
    #  reads the data member bool QMqttConnection::m_connectedTransport
    return self.uglySide.call(
        'ritual_get_15QMqttConnection20m_connectedTransport',
    )

  @m_clientPrivate.GET
  def _getM_clientPrivate(self) -> Optional[QMqttClientPrivate]:
    """
    Reads Qt's data member 'QMqttClientPrivate *
    QMqttConnection::m_clientPrivate'.
    """
    #  reads the data member QMqttClientPrivate *
    #      QMqttConnection::m_clientPrivate
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection15m_clientPrivate',
    )
    from . import QMqttClientPrivate
    return QMqttClientPrivate._cuteAt(address)

  @m_sslConfiguration.GET
  def _getM_sslConfiguration(self) -> QSslConfiguration:
    """
    Reads Qt's data member 'QSslConfiguration
    QMqttConnection::m_sslConfiguration' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QMqttConnection. It keeps this object alive while it is held.
    """
    #  reads the data member QSslConfiguration
    #      QMqttConnection::m_sslConfiguration
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection18m_sslConfiguration',
    )
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteInside(address, self)

  @m_readBuffer.GET
  def _getM_readBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMqttConnection::m_readBuffer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMqttConnection. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray QMqttConnection::m_readBuffer
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection12m_readBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_readPosition.GET
  def _getM_readPosition(self) -> int:
    """
    Reads Qt's data member 'int QMqttConnection::m_readPosition'.
    """
    #  reads the data member int QMqttConnection::m_readPosition
    return self.uglySide.call('ritual_get_15QMqttConnection14m_readPosition')

  @m_missingData.GET
  def _getM_missingData(self) -> int:
    """
    Reads Qt's data member 'qint64 QMqttConnection::m_missingData'.
    """
    #  reads the data member qint64 QMqttConnection::m_missingData
    return self.uglySide.call('ritual_get_15QMqttConnection13m_missingData')

  @m_currentPublish.GET
  def _getM_currentPublish(self) -> PublishData:
    """
    Reads Qt's data member 'QMqttConnection::PublishData
    QMqttConnection::m_currentPublish' in place: what it gives stands for the
    member itself, and a change made through it changes this QMqttConnection.
    It keeps this object alive while it is held.
    """
    #  reads the data member PublishData QMqttConnection::m_currentPublish
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection16m_currentPublish',
    )
    return QMqttConnection.PublishData._cuteInside(address, self)

  @m_currentPacket.GET
  def _getM_currentPacket(self) -> QMqttControlPacket.PacketType:
    """
    Reads Qt's data member 'QMqttControlPacket::PacketType
    QMqttConnection::m_currentPacket'.
    """
    #  reads the data member QMqttControlPacket::PacketType
    #      QMqttConnection::m_currentPacket
    return QMqttControlPacket.PacketType(self.uglySide.call(
        'ritual_get_15QMqttConnection15m_currentPacket',
    ))

  @m_pendingSubscriptionAck.GET
  def _getM_pendingSubscriptionAck(
      self,
  ) -> QHash['quint16', QMqttSubscription]:
    """
    Reads Qt's data member 'QHash<quint16, QMqttSubscription *>
    QMqttConnection::m_pendingSubscriptionAck' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMqttConnection. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<quint16, QMqttSubscription *>
    #      QMqttConnection::m_pendingSubscriptionAck
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection24m_pendingSubscriptionAck',
    )
    from . import QMqttSubscription
    return QHash['quint16', QMqttSubscription]._cuteInside(address, self)

  @m_pendingUnsubscriptions.GET
  def _getM_pendingUnsubscriptions(
      self,
  ) -> QHash['quint16', QMqttSubscription]:
    """
    Reads Qt's data member 'QHash<quint16, QMqttSubscription *>
    QMqttConnection::m_pendingUnsubscriptions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMqttConnection. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<quint16, QMqttSubscription *>
    #      QMqttConnection::m_pendingUnsubscriptions
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection24m_pendingUnsubscriptions',
    )
    from . import QMqttSubscription
    return QHash['quint16', QMqttSubscription]._cuteInside(address, self)

  @m_activeSubscriptions.GET
  def _getM_activeSubscriptions(
      self,
  ) -> QMultiHash[QMqttTopicFilter, QMqttSubscription]:
    """
    Reads Qt's data member 'QMultiHash<QMqttTopicFilter, QMqttSubscription *>
    QMqttConnection::m_activeSubscriptions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMqttConnection. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<QMqttTopicFilter, QMqttSubscription
    #      *> QMqttConnection::m_activeSubscriptions
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection21m_activeSubscriptions',
    )
    from . import QMqttSubscription
    return QMultiHash[QMqttTopicFilter, QMqttSubscription]._cuteInside(address, self)

  @m_internalState.GET
  def _getM_internalState(self) -> InternalConnectionState:
    """
    Reads Qt's data member 'QMqttConnection::InternalConnectionState
    QMqttConnection::m_internalState'.
    """
    #  reads the data member InternalConnectionState
    #      QMqttConnection::m_internalState
    return QMqttConnection.InternalConnectionState(self.uglySide.call(
        'ritual_get_15QMqttConnection15m_internalState',
    ))

  @m_pingTimeout.GET
  def _getM_pingTimeout(self) -> int:
    """
    Reads Qt's data member 'int QMqttConnection::m_pingTimeout'.
    """
    #  reads the data member int QMqttConnection::m_pingTimeout
    return self.uglySide.call('ritual_get_15QMqttConnection13m_pingTimeout')

  @m_receiveAliases.GET
  def _getM_receiveAliases(self) -> QList[QMqttTopicName]:
    """
    Reads Qt's data member 'QList<QMqttTopicName>
    QMqttConnection::m_receiveAliases' in place: what it gives stands for the
    member itself, and a change made through it changes this QMqttConnection.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMqttTopicName>
    #      QMqttConnection::m_receiveAliases
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection16m_receiveAliases',
    )
    from . import QMqttTopicName
    return QList[QMqttTopicName]._cuteInside(address, self)

  @m_publishAliases.GET
  def _getM_publishAliases(self) -> QList[QMqttTopicName]:
    """
    Reads Qt's data member 'QList<QMqttTopicName>
    QMqttConnection::m_publishAliases' in place: what it gives stands for the
    member itself, and a change made through it changes this QMqttConnection.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMqttTopicName>
    #      QMqttConnection::m_publishAliases
    address = self.uglySide.call(
        'ritual_get_15QMqttConnection16m_publishAliases',
    )
    from . import QMqttTopicName
    return QList[QMqttTopicName]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMqttConnection::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttconnection.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMqttConnection::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QMqttConnection10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def transport(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QMqttConnection::transport() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttconnection.html#transport

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QMqttConnection::transport() const
    address = self.uglySide.call('ritual_ZNK15QMqttConnection9transportEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def unusedPacketIdentifier(self) -> int:
    """
    Calls Qt's 'quint16 QMqttConnection::unusedPacketIdentifier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#unusedPacketIdentifier
    """
    #  quint16 QMqttConnection::unusedPacketIdentifier() const
    return self.uglySide.call(
        'ritual_ZNK15QMqttConnection22unusedPacketIdentifierEv',
    )

  def internalState(self) -> InternalConnectionState:
    """
    Calls Qt's 'InternalConnectionState QMqttConnection::internalState()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttconnection.html#internalState

    Returns
    -------

    InternalConnectionState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'InternalConnectionState(number)' gives.
    """
    #  InternalConnectionState QMqttConnection::internalState() const
    return QMqttConnection.InternalConnectionState(self.uglySide.call(
        'ritual_ZNK15QMqttConnection13internalStateEv',
    ))

  @overload(QMqttSubscription)
  @overload(NoneType)
  def isPendingUnsubscribe(self, sub: Optional[QMqttSubscription]) -> bool:
    """
    Calls Qt's 'bool QMqttConnection::isPendingUnsubscribe(QMqttSubscription
    *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#isPendingUnsubscribe

    Parameters
    ----------

    sub : Optional[QMqttSubscription]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMqttConnection::isPendingUnsubscribe(QMqttSubscription *a0)
    #      const
    return self.uglySide.call(
        'ritual_ZNK15QMqttConnection20isPendingUnsubscribeEP17QMqttSubscrip'
        'tion',
        self._addressOf(sub),
    )

  @overload(QMqttTopicFilter)
  def findActiveSubscription(
      self,
      topic: QMqttTopicFilter,
  ) -> Optional[QMqttSubscription]:
    """
    Calls Qt's 'QMqttSubscription
    *QMqttConnection::findActiveSubscription(const QMqttTopicFilter &topic)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#findActiveSubscription

    Parameters
    ----------

    topic : QMqttTopicFilter
      Passed on as a value: Qt reads the C++ QMqttTopicFilter, which stays
      Python's own.

    Returns
    -------

    Optional[QMqttSubscription]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMqttSubscription *QMqttConnection::findActiveSubscription(const
    #      QMqttTopicFilter &topic) const
    address = self.uglySide.call(
        'ritual_ZNK15QMqttConnection22findActiveSubscriptionERK16QMqttTopic'
        'Filter',
        self._valueOf(topic),
    )
    from . import QMqttSubscription
    return QMqttSubscription._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transportType.SET
  def _setM_transportType(self, value: QMqttClient.TransportType) -> None:
    """
    Writes Qt's data member 'QMqttClient::TransportType
    QMqttConnection::m_transportType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttClient.TransportType):
      raise TypeException(
          'm_transportType', value, QMqttClient.TransportType)
    #  writes the data member QMqttClient::TransportType
    #      QMqttConnection::m_transportType
    self.uglySide.call(
        'ritual_set_15QMqttConnection15m_transportType', value.value,
    )

  @m_transportIsSet.SET
  def _setM_transportIsSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttConnection::m_transportIsSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_transportIsSet', value, bool)
    #  writes the data member bool QMqttConnection::m_transportIsSet
    self.uglySide.call(
        'ritual_set_15QMqttConnection16m_transportIsSet', value,
    )

  @m_connectedTransport.SET
  def _setM_connectedTransport(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttConnection::m_connectedTransport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_connectedTransport', value, bool)
    #  writes the data member bool QMqttConnection::m_connectedTransport
    self.uglySide.call(
        'ritual_set_15QMqttConnection20m_connectedTransport', value,
    )

  @m_clientPrivate.SET
  def _setM_clientPrivate(self, value: QMqttClientPrivate) -> None:
    """
    Writes Qt's data member 'QMqttClientPrivate *
    QMqttConnection::m_clientPrivate'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMqttClientPrivate
    if not isinstance(value, (QMqttClientPrivate, NoneType)):
      raise TypeException(
          'm_clientPrivate', value, QMqttClientPrivate, NoneType)
    #  writes the data member QMqttClientPrivate *
    #      QMqttConnection::m_clientPrivate
    self.uglySide.call(
        'ritual_set_15QMqttConnection15m_clientPrivate',
        self._addressOf(value),
    )

  @m_sslConfiguration.SET
  def _setM_sslConfiguration(self, value: QSslConfiguration) -> None:
    """
    Writes Qt's data member 'QSslConfiguration
    QMqttConnection::m_sslConfiguration'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QSslConfiguration
    if not isinstance(value, QSslConfiguration):
      raise TypeException('m_sslConfiguration', value, QSslConfiguration)
    #  writes the data member QSslConfiguration
    #      QMqttConnection::m_sslConfiguration
    self.uglySide.call(
        'ritual_set_15QMqttConnection18m_sslConfiguration',
        self._valueOf(value),
    )

  @m_readBuffer.SET
  def _setM_readBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMqttConnection::m_readBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_readBuffer', value, QByteArray)
    #  writes the data member QByteArray QMqttConnection::m_readBuffer
    self.uglySide.call(
        'ritual_set_15QMqttConnection12m_readBuffer', self._valueOf(value),
    )

  @m_readPosition.SET
  def _setM_readPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMqttConnection::m_readPosition'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_readPosition', value, int)
    #  writes the data member int QMqttConnection::m_readPosition
    self.uglySide.call('ritual_set_15QMqttConnection14m_readPosition', value)

  @m_missingData.SET
  def _setM_missingData(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QMqttConnection::m_missingData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_missingData', value, int)
    #  writes the data member qint64 QMqttConnection::m_missingData
    self.uglySide.call('ritual_set_15QMqttConnection13m_missingData', value)

  @m_currentPublish.SET
  def _setM_currentPublish(self, value: PublishData) -> None:
    """
    Writes Qt's data member 'QMqttConnection::PublishData
    QMqttConnection::m_currentPublish'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttConnection.PublishData):
      raise TypeException(
          'm_currentPublish', value, QMqttConnection.PublishData)
    #  writes the data member PublishData QMqttConnection::m_currentPublish
    self.uglySide.call(
        'ritual_set_15QMqttConnection16m_currentPublish',
        self._valueOf(value),
    )

  @m_currentPacket.SET
  def _setM_currentPacket(
      self,
      value: QMqttControlPacket.PacketType,
  ) -> None:
    """
    Writes Qt's data member 'QMqttControlPacket::PacketType
    QMqttConnection::m_currentPacket'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttControlPacket.PacketType):
      raise TypeException(
          'm_currentPacket', value, QMqttControlPacket.PacketType)
    #  writes the data member QMqttControlPacket::PacketType
    #      QMqttConnection::m_currentPacket
    self.uglySide.call(
        'ritual_set_15QMqttConnection15m_currentPacket', value.value,
    )

  @m_pendingSubscriptionAck.SET
  def _setM_pendingSubscriptionAck(
      self,
      value: QHash['quint16', QMqttSubscription],
  ) -> None:
    """
    Writes Qt's data member 'QHash<quint16, QMqttSubscription *>
    QMqttConnection::m_pendingSubscriptionAck'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttSubscription
    if isinstance(value, (list, tuple)):
      value = QHash['quint16', QMqttSubscription](value)
    if not isinstance(value, QHash['quint16', QMqttSubscription]):
      raise TypeException(
          'm_pendingSubscriptionAck', value, QHash['quint16', QMqttSubscription])
    #  writes the data member QHash<quint16, QMqttSubscription *>
    #      QMqttConnection::m_pendingSubscriptionAck
    self.uglySide.call(
        'ritual_set_15QMqttConnection24m_pendingSubscriptionAck',
        self._valueOf(value),
    )

  @m_pendingUnsubscriptions.SET
  def _setM_pendingUnsubscriptions(
      self,
      value: QHash['quint16', QMqttSubscription],
  ) -> None:
    """
    Writes Qt's data member 'QHash<quint16, QMqttSubscription *>
    QMqttConnection::m_pendingUnsubscriptions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttSubscription
    if isinstance(value, (list, tuple)):
      value = QHash['quint16', QMqttSubscription](value)
    if not isinstance(value, QHash['quint16', QMqttSubscription]):
      raise TypeException(
          'm_pendingUnsubscriptions', value, QHash['quint16', QMqttSubscription])
    #  writes the data member QHash<quint16, QMqttSubscription *>
    #      QMqttConnection::m_pendingUnsubscriptions
    self.uglySide.call(
        'ritual_set_15QMqttConnection24m_pendingUnsubscriptions',
        self._valueOf(value),
    )

  @m_activeSubscriptions.SET
  def _setM_activeSubscriptions(
      self,
      value: QMultiHash[QMqttTopicFilter, QMqttSubscription],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QMqttTopicFilter, QMqttSubscription
    *> QMqttConnection::m_activeSubscriptions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttSubscription
    if isinstance(value, (list, tuple)):
      value = QMultiHash[QMqttTopicFilter, QMqttSubscription](value)
    if not isinstance(value, QMultiHash[QMqttTopicFilter, QMqttSubscription]):
      raise TypeException(
          'm_activeSubscriptions', value, QMultiHash[QMqttTopicFilter, QMqttSubscription])
    #  writes the data member QMultiHash<QMqttTopicFilter, QMqttSubscription
    #      *> QMqttConnection::m_activeSubscriptions
    self.uglySide.call(
        'ritual_set_15QMqttConnection21m_activeSubscriptions',
        self._valueOf(value),
    )

  @m_internalState.SET
  def _setM_internalState(self, value: InternalConnectionState) -> None:
    """
    Writes Qt's data member 'QMqttConnection::InternalConnectionState
    QMqttConnection::m_internalState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttConnection.InternalConnectionState):
      raise TypeException(
          'm_internalState', value, QMqttConnection.InternalConnectionState)
    #  writes the data member InternalConnectionState
    #      QMqttConnection::m_internalState
    self.uglySide.call(
        'ritual_set_15QMqttConnection15m_internalState', value.value,
    )

  @m_pingTimeout.SET
  def _setM_pingTimeout(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMqttConnection::m_pingTimeout'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pingTimeout', value, int)
    #  writes the data member int QMqttConnection::m_pingTimeout
    self.uglySide.call('ritual_set_15QMqttConnection13m_pingTimeout', value)

  @m_receiveAliases.SET
  def _setM_receiveAliases(self, value: QList[QMqttTopicName]) -> None:
    """
    Writes Qt's data member 'QList<QMqttTopicName>
    QMqttConnection::m_receiveAliases'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMqttTopicName
    if isinstance(value, (list, tuple)):
      value = QList[QMqttTopicName](value)
    if not isinstance(value, QList[QMqttTopicName]):
      raise TypeException('m_receiveAliases', value, QList[QMqttTopicName])
    #  writes the data member QList<QMqttTopicName>
    #      QMqttConnection::m_receiveAliases
    self.uglySide.call(
        'ritual_set_15QMqttConnection16m_receiveAliases',
        self._valueOf(value),
    )

  @m_publishAliases.SET
  def _setM_publishAliases(self, value: QList[QMqttTopicName]) -> None:
    """
    Writes Qt's data member 'QList<QMqttTopicName>
    QMqttConnection::m_publishAliases'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMqttTopicName
    if isinstance(value, (list, tuple)):
      value = QList[QMqttTopicName](value)
    if not isinstance(value, QList[QMqttTopicName]):
      raise TypeException('m_publishAliases', value, QList[QMqttTopicName])
    #  writes the data member QList<QMqttTopicName>
    #      QMqttConnection::m_publishAliases
    self.uglySide.call(
        'ritual_set_15QMqttConnection16m_publishAliases',
        self._valueOf(value),
    )

  @overload(QMqttClientPrivate)
  @overload(NoneType)
  def setClientPrivate(
      self,
      clientPrivate: Optional[QMqttClientPrivate],
  ) -> None:
    """
    Calls Qt's 'void QMqttConnection::setClientPrivate(QMqttClientPrivate
    *clientPrivate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#setClientPrivate

    Parameters
    ----------

    clientPrivate : Optional[QMqttClientPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMqttConnection::setClientPrivate(QMqttClientPrivate
    #      *clientPrivate)
    self.uglySide.call(
        'ritual_ZN15QMqttConnection16setClientPrivateEP18QMqttClientPrivate',
        self._addressOf(clientPrivate),
    )

  def setClientDestruction(self) -> None:
    """
    Calls Qt's 'void QMqttConnection::setClientDestruction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#setClientDestruction
    """
    #  void QMqttConnection::setClientDestruction()
    self.uglySide.call('ritual_ZN15QMqttConnection20setClientDestructionEv')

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
    Qt's 'QMqttConnection::QMqttConnection(QObject *parent)': leans on
    'QMqttConnection::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.__init__' has no cute function yet. Qt's "
        "'QMqttConnection::QMqttConnection(QObject *parent)': leans on "
        "'QMqttConnection::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def cleanSubscriptions(self) -> None:
    """
    Calls Qt's 'void QMqttConnection::cleanSubscriptions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#cleanSubscriptions
    """
    #  void QMqttConnection::cleanSubscriptions()
    self.uglySide.call('ritual_ZN15QMqttConnection18cleanSubscriptionsEv')

  def transportConnectionClosed(self) -> None:
    """
    Calls Qt's 'void QMqttConnection::transportConnectionClosed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#transportConnectionClosed
    """
    #  void QMqttConnection::transportConnectionClosed()
    self.uglySide.call(
        'ritual_ZN15QMqttConnection25transportConnectionClosedEv',
    )

  @overload(QAbstractSocket.SocketError)
  def transportError(self, e: QAbstractSocket.SocketError) -> None:
    """
    Calls Qt's 'void
    QMqttConnection::transportError(QAbstractSocket::SocketError e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#transportError

    Parameters
    ----------

    e : QAbstractSocket.SocketError
      Passed on as its number.
    """
    #  void QMqttConnection::transportError(QAbstractSocket::SocketError e)
    self.uglySide.call(
        'ritual_ZN15QMqttConnection14transportErrorEN15QAbstractSocket11Soc'
        'ketErrorE',
        e.value,
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QMqttConnection::timerEvent(QTimerEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttconnection.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMqttConnection::timerEvent(QTimerEvent *event)
    self.uglySide.call(
        'ritual_ZN15QMqttConnection10timerEventEP11QTimerEvent',
        self._addressOf(event),
    )

  @overload(int)
  def readBuffer(self, size: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMqttConnection::readBuffer(quint64 size)'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttconnection.html#readBuffer

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMqttConnection::readBuffer(quint64 size)
    address = self.uglySide.call(
        'ritual_ZN15QMqttConnection10readBufferEy', size,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def readBuffer(self, data: object, size: int) -> bool:
    """
    Calls Qt's 'bool QMqttConnection::readBuffer(char *data, quint64 size)'.

    Qt's own words: https://doc.qt.io/qt-6/qmqttconnection.html#readBuffer

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    size : int
      Passed on as it is.
    """
    #  bool QMqttConnection::readBuffer(char *data, quint64 size)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN15QMqttConnection10readBufferEPcy', data[0], size,
    )

  @overload(QMqttClient.ClientError)
  def closeConnection(self, error: QMqttClient.ClientError) -> None:
    """
    Calls Qt's 'void
    QMqttConnection::closeConnection(QMqttClient::ClientError error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnection.html#closeConnection

    Parameters
    ----------

    error : QMqttClient.ClientError
      Passed on as its number.
    """
    #  void QMqttConnection::closeConnection(QMqttClient::ClientError error)
    self.uglySide.call(
        'ritual_ZN15QMqttConnection15closeConnectionEN11QMqttClient11Client'
        'ErrorE',
        error.value,
    )

  @staticmethod
  def connectTransport(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::connectTransport(QMqttClient::TransportType
    transport, const std::shared_ptr<QIODevice> &device)': leans on
    'QMqttControlPacket::append(unsigned short)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.connectTransport' has no cute function yet. Qt's "
        "'void QMqttConnection::connectTransport(QMqttClient::TransportType "
        "transport, const std::shared_ptr<QIODevice> &device)': leans on "
        "'QMqttControlPacket::append(unsigned short)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def disconnectAndResetTransport(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::disconnectAndResetTransport()': leans on
    'QMqttConnection::transportReadyRead()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.disconnectAndResetTransport' has no cute function "
        "yet. Qt's 'void QMqttConnection::disconnectAndResetTransport()': "
        "leans on 'QMqttConnection::transportReadyRead()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def ensureTransport(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::ensureTransport(bool createSecureIfNeeded)':
    leans on 'QMqttControlPacket::append(unsigned short)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.ensureTransport' has no cute function yet. Qt's "
        "'bool QMqttConnection::ensureTransport(bool "
        "createSecureIfNeeded)': leans on "
        "'QMqttControlPacket::append(unsigned short)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def ensureTransportOpen(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::ensureTransportOpen(const QString
    &sslPeerName)': leans on 'QMqttControlPacket::append(unsigned short)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.ensureTransportOpen' has no cute function yet. "
        "Qt's 'bool QMqttConnection::ensureTransportOpen(const QString "
        "&sslPeerName)': leans on 'QMqttControlPacket::append(unsigned "
        "short)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def finalize_auth(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_auth()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'lcMqttConnectionVerbose'; did you mean
    'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_auth' has no cute function yet. Qt's "
        "'void QMqttConnection::finalize_auth()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'lcMqttConnectionVerbose'; "
        "did you mean 'lcMqttConnection'?.")

  @staticmethod
  def finalize_connack(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_connack()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'lcMqttConnectionVerbose'; did you mean
    'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_connack' has no cute function yet. Qt's "
        "'void QMqttConnection::finalize_connack()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def finalize_pingresp(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_pingresp()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'lcMqttConnectionVerbose'; did you
    mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_pingresp' has no cute function yet. Qt's "
        "'void QMqttConnection::finalize_pingresp()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def finalize_pubAckRecRelComp(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_pubAckRecRelComp()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'lcMqttConnectionVerbose';
    did you mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_pubAckRecRelComp' has no cute function "
        "yet. Qt's 'void QMqttConnection::finalize_pubAckRecRelComp()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def finalize_publish(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_publish()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'lcMqttConnectionVerbose'; did you mean
    'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_publish' has no cute function yet. Qt's "
        "'void QMqttConnection::finalize_publish()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def finalize_suback(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_suback()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'lcMqttConnectionVerbose'; did you mean
    'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_suback' has no cute function yet. Qt's "
        "'void QMqttConnection::finalize_suback()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def finalize_unsuback(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::finalize_unsuback()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'lcMqttConnectionVerbose'; did you
    mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.finalize_unsuback' has no cute function yet. Qt's "
        "'void QMqttConnection::finalize_unsuback()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def processData(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::processData()': leans on
    'QMqttConnection::processDataHelper()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.processData' has no cute function yet. Qt's 'void "
        "QMqttConnection::processData()': leans on "
        "'QMqttConnection::processDataHelper()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def processDataHelper(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::processDataHelper()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'lcMqttConnectionVerbose'; did you
    mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.processDataHelper' has no cute function yet. Qt's "
        "'bool QMqttConnection::processDataHelper()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def readAuthProperties(*__, **_) -> Never:
    """
    Qt's 'void
    QMqttConnection::readAuthProperties(QMqttAuthenticationProperties
    &properties)': leans on 'QByteArray
    QMqttConnection::readBufferTyped<QByteArray>(long long*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.readAuthProperties' has no cute function yet. "
        "Qt's 'void "
        "QMqttConnection::readAuthProperties(QMqttAuthenticationProperties "
        "&properties)': leans on 'QByteArray "
        "QMqttConnection::readBufferTyped<QByteArray>(long long*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def readBufferTyped(*__, **_) -> Never:
    """
    Qt's 'QMqttConnection::readBufferTyped': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QMqttConnection.readBufferTyped' has no cute function yet. Qt's "
        "'QMqttConnection::readBufferTyped': a template: a pattern and no "
        "single function.")

  @staticmethod
  def readConnackProperties(*__, **_) -> Never:
    """
    Qt's 'void
    QMqttConnection::readConnackProperties(QMqttServerConnectionProperties
    &properties)': leans on 'QByteArray
    QMqttConnection::readBufferTyped<QByteArray>(long long*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.readConnackProperties' has no cute function yet. "
        "Qt's 'void "
        "QMqttConnection::readConnackProperties(QMqttServerConnectionPropert"
        "ies &properties)': leans on 'QByteArray "
        "QMqttConnection::readBufferTyped<QByteArray>(long long*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def readMessageStatusProperties(*__, **_) -> Never:
    """
    Qt's 'void
    QMqttConnection::readMessageStatusProperties(QMqttMessageStatusProperties
    &properties)': leans on 'QString
    QMqttConnection::readBufferTyped<QString>(long long*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.readMessageStatusProperties' has no cute function "
        "yet. Qt's 'void "
        "QMqttConnection::readMessageStatusProperties(QMqttMessageStatusProp"
        "erties &properties)': leans on 'QString "
        "QMqttConnection::readBufferTyped<QString>(long long*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def readPublishProperties(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::readPublishProperties(QMqttPublishProperties
    &properties)': leans on 'QByteArray
    QMqttConnection::readBufferTyped<QByteArray>(long long*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.readPublishProperties' has no cute function yet. "
        "Qt's 'void "
        "QMqttConnection::readPublishProperties(QMqttPublishProperties "
        "&properties)': leans on 'QByteArray "
        "QMqttConnection::readBufferTyped<QByteArray>(long long*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def readSubscriptionProperties(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::readSubscriptionProperties(QMqttSubscription
    *sub)': leans on 'QString QMqttConnection::readBufferTyped<QString>(long
    long*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.readSubscriptionProperties' has no cute function "
        "yet. Qt's 'void "
        "QMqttConnection::readSubscriptionProperties(QMqttSubscription "
        "*sub)': leans on 'QString "
        "QMqttConnection::readBufferTyped<QString>(long long*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def readVariableByteInteger(*__, **_) -> Never:
    """
    Qt's 'qint32 QMqttConnection::readVariableByteInteger(qint64 *dataSize)':
    leans on 'unsigned char QMqttConnection::readBufferTyped<unsigned
    char>(long long*)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.readVariableByteInteger' has no cute function "
        "yet. Qt's 'qint32 QMqttConnection::readVariableByteInteger(qint64 "
        "*dataSize)': leans on 'unsigned char "
        "QMqttConnection::readBufferTyped<unsigned char>(long long*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def sendControlAuthenticate(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlAuthenticate(const
    QMqttAuthenticationProperties &properties)': leans on
    'QMqttConnection::writePacketToTransport(QMqttControlPacket const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlAuthenticate' has no cute function "
        "yet. Qt's 'bool QMqttConnection::sendControlAuthenticate(const "
        "QMqttAuthenticationProperties &properties)': leans on "
        "'QMqttConnection::writePacketToTransport(QMqttControlPacket "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def sendControlConnect(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlConnect()': leans on
    'QMqttControlPacket::append(unsigned short)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlConnect' has no cute function yet. "
        "Qt's 'bool QMqttConnection::sendControlConnect()': leans on "
        "'QMqttControlPacket::append(unsigned short)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def sendControlDisconnect(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlDisconnect()': leans on
    'QMqttConnection::writePacketToTransport(QMqttControlPacket const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlDisconnect' has no cute function yet. "
        "Qt's 'bool QMqttConnection::sendControlDisconnect()': leans on "
        "'QMqttConnection::writePacketToTransport(QMqttControlPacket "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def sendControlPingRequest(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlPingRequest(bool isAuto)': leans
    on 'QMqttConnection::writePacketToTransport(QMqttControlPacket const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlPingRequest' has no cute function yet. "
        "Qt's 'bool QMqttConnection::sendControlPingRequest(bool isAuto)': "
        "leans on "
        "'QMqttConnection::writePacketToTransport(QMqttControlPacket "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def sendControlPublish(*__, **_) -> Never:
    """
    Qt's 'qint32 QMqttConnection::sendControlPublish(const QMqttTopicName
    &topic, const QByteArray &message, quint8 qos, bool retain, const
    QMqttPublishProperties &properties)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'lcMqttConnectionVerbose'; did you mean
    'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlPublish' has no cute function yet. "
        "Qt's 'qint32 QMqttConnection::sendControlPublish(const "
        "QMqttTopicName &topic, const QByteArray &message, quint8 qos, bool "
        "retain, const QMqttPublishProperties &properties)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def sendControlPublishAcknowledge(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlPublishAcknowledge(quint16 id)':
    leans on 'QMqttControlPacket::append(unsigned short)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlPublishAcknowledge' has no cute "
        "function yet. Qt's 'bool "
        "QMqttConnection::sendControlPublishAcknowledge(quint16 id)': leans "
        "on 'QMqttControlPacket::append(unsigned short)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def sendControlPublishComp(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlPublishComp(quint16 id)': leans on
    'QMqttControlPacket::append(unsigned short)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlPublishComp' has no cute function yet. "
        "Qt's 'bool QMqttConnection::sendControlPublishComp(quint16 id)': "
        "leans on 'QMqttControlPacket::append(unsigned short)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def sendControlPublishReceive(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlPublishReceive(quint16 id)': leans
    on 'QMqttControlPacket::append(unsigned short)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlPublishReceive' has no cute function "
        "yet. Qt's 'bool QMqttConnection::sendControlPublishReceive(quint16 "
        "id)': leans on 'QMqttControlPacket::append(unsigned short)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sendControlPublishRelease(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlPublishRelease(quint16 id)': leans
    on 'QMqttControlPacket::append(unsigned short)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlPublishRelease' has no cute function "
        "yet. Qt's 'bool QMqttConnection::sendControlPublishRelease(quint16 "
        "id)': leans on 'QMqttControlPacket::append(unsigned short)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sendControlSubscribe(*__, **_) -> Never:
    """
    Qt's 'QMqttSubscription *QMqttConnection::sendControlSubscribe(const
    QMqttTopicFilter &topic, quint8 qos, const QMqttSubscriptionProperties
    &properties)': leans on 'QMqttControlPacket::append(unsigned short)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlSubscribe' has no cute function yet. "
        "Qt's 'QMqttSubscription "
        "*QMqttConnection::sendControlSubscribe(const QMqttTopicFilter "
        "&topic, quint8 qos, const QMqttSubscriptionProperties "
        "&properties)': leans on 'QMqttControlPacket::append(unsigned "
        "short)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def sendControlUnsubscribe(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::sendControlUnsubscribe(const QMqttTopicFilter
    &topic, const QMqttUnsubscriptionProperties &properties)': leans on
    'QMqttControlPacket::append(unsigned short)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.sendControlUnsubscribe' has no cute function yet. "
        "Qt's 'bool QMqttConnection::sendControlUnsubscribe(const "
        "QMqttTopicFilter &topic, const QMqttUnsubscriptionProperties "
        "&properties)': leans on 'QMqttControlPacket::append(unsigned "
        "short)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setTransport(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::setTransport(QIODevice *device,
    QMqttClient::TransportType transport)': leans on
    'QMqttConnection::transportReadyRead()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.setTransport' has no cute function yet. Qt's "
        "'void QMqttConnection::setTransport(QIODevice *device, "
        "QMqttClient::TransportType transport)': leans on "
        "'QMqttConnection::transportReadyRead()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def transportConnectionEstablished(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::transportConnectionEstablished()': leans on
    'QMqttControlPacket::append(unsigned short)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMqttConnection.transportConnectionEstablished' has no cute "
        "function yet. Qt's 'void "
        "QMqttConnection::transportConnectionEstablished()': leans on "
        "'QMqttControlPacket::append(unsigned short)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def transportReadyRead(*__, **_) -> Never:
    """
    Qt's 'void QMqttConnection::transportReadyRead()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'lcMqttConnectionVerbose'; did you
    mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.transportReadyRead' has no cute function yet. "
        "Qt's 'void QMqttConnection::transportReadyRead()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def writeAuthenticationProperties(*__, **_) -> Never:
    """
    Qt's 'QByteArray QMqttConnection::writeAuthenticationProperties(const
    QMqttAuthenticationProperties &properties)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'lcMqttConnectionVerbose'.
    """
    raise NotImplementedError(
        "'QMqttConnection.writeAuthenticationProperties' has no cute "
        "function yet. Qt's 'QByteArray "
        "QMqttConnection::writeAuthenticationProperties(const "
        "QMqttAuthenticationProperties &properties)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'.")

  @staticmethod
  def writeConnectProperties(*__, **_) -> Never:
    """
    Qt's 'QByteArray QMqttConnection::writeConnectProperties()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'lcMqttConnectionVerbose';
    did you mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.writeConnectProperties' has no cute function yet. "
        "Qt's 'QByteArray QMqttConnection::writeConnectProperties()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.")

  @staticmethod
  def writeLastWillProperties(*__, **_) -> Never:
    """
    Qt's 'QByteArray QMqttConnection::writeLastWillProperties() const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'lcMqttConnectionVerbose'; did you mean 'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.writeLastWillProperties' has no cute function "
        "yet. Qt's 'QByteArray QMqttConnection::writeLastWillProperties() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'lcMqttConnectionVerbose'; did you mean "
        "'lcMqttConnection'?.")

  @staticmethod
  def writePacketToTransport(*__, **_) -> Never:
    """
    Qt's 'bool QMqttConnection::writePacketToTransport(const
    QMqttControlPacket &p)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'lcMqttConnectionVerbose'.
    """
    raise NotImplementedError(
        "'QMqttConnection.writePacketToTransport' has no cute function yet. "
        "Qt's 'bool QMqttConnection::writePacketToTransport(const "
        "QMqttControlPacket &p)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'lcMqttConnectionVerbose'.")

  @staticmethod
  def writePublishProperties(*__, **_) -> Never:
    """
    Qt's 'QByteArray QMqttConnection::writePublishProperties(const
    QMqttPublishProperties &properties)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'lcMqttConnectionVerbose'; did you mean
    'lcMqttConnection'?.
    """
    raise NotImplementedError(
        "'QMqttConnection.writePublishProperties' has no cute function yet. "
        "Qt's 'QByteArray QMqttConnection::writePublishProperties(const "
        "QMqttPublishProperties &properties)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'lcMqttConnectionVerbose'; did "
        "you mean 'lcMqttConnection'?.")

  @staticmethod
  def writeSubscriptionProperties(*__, **_) -> Never:
    """
    Qt's 'QByteArray QMqttConnection::writeSubscriptionProperties(const
    QMqttSubscriptionProperties &properties)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'lcMqttConnectionVerbose'.
    """
    raise NotImplementedError(
        "'QMqttConnection.writeSubscriptionProperties' has no cute function "
        "yet. Qt's 'QByteArray "
        "QMqttConnection::writeSubscriptionProperties(const "
        "QMqttSubscriptionProperties &properties)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'.")

  @staticmethod
  def writeUnsubscriptionProperties(*__, **_) -> Never:
    """
    Qt's 'QByteArray QMqttConnection::writeUnsubscriptionProperties(const
    QMqttUnsubscriptionProperties &properties)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'lcMqttConnectionVerbose'.
    """
    raise NotImplementedError(
        "'QMqttConnection.writeUnsubscriptionProperties' has no cute "
        "function yet. Qt's 'QByteArray "
        "QMqttConnection::writeUnsubscriptionProperties(const "
        "QMqttUnsubscriptionProperties &properties)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'lcMqttConnectionVerbose'.")
