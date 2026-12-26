"""
TestQMqttClient asks each function of QMqttClient what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QObject
from cutienator.QtMqtt import QMqttAuthenticationProperties, QMqttClient
from cutienator.QtMqtt import QMqttConnectionProperties
from cutienator.QtMqtt import QMqttLastWillProperties, QMqttPublishProperties
from cutienator.QtMqtt import QMqttServerConnectionProperties
from cutienator.QtMqtt import QMqttSubscriptionProperties, QMqttTopicFilter
from cutienator.QtMqtt import QMqttTopicName, QMqttUnsubscriptionProperties
from cutienator.QtNetwork import QSslConfiguration

from tests.charon_test import CharonTest


class TestQMqttClient(CharonTest):
  """The functions of QMqttClient."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttClient()
    self.other = QMqttClient()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMqttClient::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMqttClient.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMqttClient.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMqttClient.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMqttClient.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMqttClient::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_transport(self) -> None:
    """What 'transport' answers."""
    one, other = self.one, self.other
    #  QIODevice *QMqttClient::transport() const
    self.assertIsNone(one.transport())
    self.assertIsNone(other.transport())

  def test_hostname(self) -> None:
    """What 'hostname' answers."""
    one, other = self.one, self.other
    #  QString QMqttClient::hostname() const
    self.assertAnswer(one.hostname(), '')
    self.assertAnswer(other.hostname(), '')

  def test_port(self) -> None:
    """What 'port' answers."""
    one, other = self.one, self.other
    #  quint16 QMqttClient::port() const
    self.assertAnswer(one.port(), 0)
    self.assertAnswer(other.port(), 0)

  def test_keep_alive(self) -> None:
    """What 'keepAlive' answers."""
    one, other = self.one, self.other
    #  quint16 QMqttClient::keepAlive() const
    self.assertAnswer(one.keepAlive(), 60)
    self.assertAnswer(other.keepAlive(), 60)

  def test_protocol_version(self) -> None:
    """What 'protocolVersion' answers."""
    one, other = self.one, self.other
    #  ProtocolVersion QMqttClient::protocolVersion() const
    self.assertAnswer(
        one.protocolVersion(), QMqttClient.ProtocolVersion.MQTT_3_1_1)
    self.assertAnswer(
        other.protocolVersion(), QMqttClient.ProtocolVersion.MQTT_3_1_1)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  ClientState QMqttClient::state() const
    self.assertAnswer(one.state(), QMqttClient.ClientState.Disconnected)
    self.assertAnswer(other.state(), QMqttClient.ClientState.Disconnected)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  ClientError QMqttClient::error() const
    self.assertAnswer(one.error(), QMqttClient.ClientError.NoError)
    self.assertAnswer(other.error(), QMqttClient.ClientError.NoError)

  def test_username(self) -> None:
    """What 'username' answers."""
    one, other = self.one, self.other
    #  QString QMqttClient::username() const
    self.assertAnswer(one.username(), '')
    self.assertAnswer(other.username(), '')

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QMqttClient::password() const
    self.assertAnswer(one.password(), '')
    self.assertAnswer(other.password(), '')

  def test_clean_session(self) -> None:
    """What 'cleanSession' answers."""
    one, other = self.one, self.other
    #  bool QMqttClient::cleanSession() const
    self.assertAnswer(one.cleanSession(), True)
    self.assertAnswer(other.cleanSession(), True)

  def test_will_topic(self) -> None:
    """What 'willTopic' answers."""
    one, other = self.one, self.other
    #  QString QMqttClient::willTopic() const
    self.assertAnswer(one.willTopic(), '')
    self.assertAnswer(other.willTopic(), '')

  def test_will_qo_s(self) -> None:
    """What 'willQoS' answers."""
    one, other = self.one, self.other
    #  quint8 QMqttClient::willQoS() const
    self.assertAnswer(one.willQoS(), 0)
    self.assertAnswer(other.willQoS(), 0)

  def test_will_message(self) -> None:
    """What 'willMessage' answers."""
    one, other = self.one, self.other
    #  QByteArray QMqttClient::willMessage() const
    self.assertAnswer(one.willMessage(), QByteArray(b''))
    self.assertAnswer(other.willMessage(), QByteArray(b''))

  def test_will_retain(self) -> None:
    """What 'willRetain' answers."""
    one, other = self.one, self.other
    #  bool QMqttClient::willRetain() const
    self.assertAnswer(one.willRetain(), False)
    self.assertAnswer(other.willRetain(), False)

  def test_auto_keep_alive(self) -> None:
    """What 'autoKeepAlive' answers."""
    one, other = self.one, self.other
    #  bool QMqttClient::autoKeepAlive() const
    self.assertAnswer(one.autoKeepAlive(), True)
    self.assertAnswer(other.autoKeepAlive(), True)

  def test_connection_properties(self) -> None:
    """What 'connectionProperties' answers."""
    one, other = self.one, self.other
    #  QMqttConnectionProperties QMqttClient::connectionProperties() const
    given = one.connectionProperties()
    self.assertIs(type(given), QMqttConnectionProperties)
    given = other.connectionProperties()
    self.assertIs(type(given), QMqttConnectionProperties)

  def test_last_will_properties(self) -> None:
    """What 'lastWillProperties' answers."""
    one, other = self.one, self.other
    #  QMqttLastWillProperties QMqttClient::lastWillProperties() const
    given = one.lastWillProperties()
    self.assertIs(type(given), QMqttLastWillProperties)
    given = other.lastWillProperties()
    self.assertIs(type(given), QMqttLastWillProperties)

  def test_server_connection_properties(self) -> None:
    """What 'serverConnectionProperties' answers."""
    one, other = self.one, self.other
    #  QMqttServerConnectionProperties
    #      QMqttClient::serverConnectionProperties() const
    given = one.serverConnectionProperties()
    self.assertIs(type(given), QMqttServerConnectionProperties)
    given = other.serverConnectionProperties()
    self.assertIs(type(given), QMqttServerConnectionProperties)

  def test_set_transport(self) -> None:
    """What 'setTransport' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setTransport(QIODevice *device, TransportType
    #      transport)
    device = QBuffer()
    one.setTransport(device, QMqttClient.TransportType.AbstractSocket)
    device2 = QBuffer()
    other.setTransport(device2, QMqttClient.TransportType.SecureWebSocket)

  def test_set_connection_properties(self) -> None:
    """What 'setConnectionProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setConnectionProperties(const
    #      QMqttConnectionProperties &prop)
    one.setConnectionProperties(QMqttConnectionProperties())
    other.setConnectionProperties(QMqttConnectionProperties())

  def test_set_last_will_properties(self) -> None:
    """What 'setLastWillProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setLastWillProperties(const QMqttLastWillProperties
    #      &prop)
    one.setLastWillProperties(QMqttLastWillProperties())
    other.setLastWillProperties(QMqttLastWillProperties())

  def test_set_hostname(self) -> None:
    """What 'setHostname' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setHostname(const QString &hostname)
    one.setHostname('Hello World')
    self.assertAnswer(one.hostname(), 'Hello World')
    other.setHostname('abcdefgh')
    self.assertAnswer(other.hostname(), 'abcdefgh')

  def test_set_port(self) -> None:
    """What 'setPort' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setPort(quint16 port)
    one.setPort(2)
    self.assertAnswer(one.port(), 2)
    other.setPort(3)
    self.assertAnswer(other.port(), 3)

  def test_set_client_id(self) -> None:
    """What 'setClientId' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setClientId(const QString &clientId)
    one.setClientId('Hello World')
    self.assertAnswer(one.clientId(), 'Hello World')
    other.setClientId('abcdefgh')
    self.assertAnswer(other.clientId(), 'abcdefgh')

  def test_set_keep_alive(self) -> None:
    """What 'setKeepAlive' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setKeepAlive(quint16 keepAlive)
    one.setKeepAlive(2)
    self.assertAnswer(one.keepAlive(), 2)
    other.setKeepAlive(3)
    self.assertAnswer(other.keepAlive(), 3)

  def test_set_protocol_version(self) -> None:
    """What 'setProtocolVersion' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setProtocolVersion(ProtocolVersion protocolVersion)
    one.setProtocolVersion(QMqttClient.ProtocolVersion.MQTT_3_1)
    self.assertAnswer(
        one.protocolVersion(), QMqttClient.ProtocolVersion.MQTT_3_1)
    other.setProtocolVersion(QMqttClient.ProtocolVersion.MQTT_5_0)
    self.assertAnswer(
        other.protocolVersion(), QMqttClient.ProtocolVersion.MQTT_5_0)

  def test_set_state(self) -> None:
    """What 'setState' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setState(ClientState state)
    one.setState(QMqttClient.ClientState.Connecting)
    self.assertAnswer(one.state(), QMqttClient.ClientState.Connecting)
    other.setState(QMqttClient.ClientState.Connected)
    self.assertAnswer(other.state(), QMqttClient.ClientState.Connected)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setError(ClientError error)
    one.setError(QMqttClient.ClientError.InvalidProtocolVersion)
    self.assertAnswer(
        one.error(), QMqttClient.ClientError.InvalidProtocolVersion)
    other.setError(QMqttClient.ClientError.Mqtt5SpecificError)
    self.assertAnswer(
        other.error(), QMqttClient.ClientError.Mqtt5SpecificError)

  def test_set_username(self) -> None:
    """What 'setUsername' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setUsername(const QString &username)
    one.setUsername('Hello World')
    self.assertAnswer(one.username(), 'Hello World')
    other.setUsername('abcdefgh')
    self.assertAnswer(other.username(), 'abcdefgh')

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setPassword(const QString &password)
    one.setPassword('Hello World')
    self.assertAnswer(one.password(), 'Hello World')
    other.setPassword('abcdefgh')
    self.assertAnswer(other.password(), 'abcdefgh')

  def test_set_clean_session(self) -> None:
    """What 'setCleanSession' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setCleanSession(bool cleanSession)
    one.setCleanSession(True)
    other.setCleanSession(False)
    self.assertAnswer(other.cleanSession(), False)

  def test_set_will_topic(self) -> None:
    """What 'setWillTopic' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setWillTopic(const QString &willTopic)
    one.setWillTopic('Hello World')
    self.assertAnswer(one.willTopic(), 'Hello World')
    other.setWillTopic('abcdefgh')
    self.assertAnswer(other.willTopic(), 'abcdefgh')

  def test_set_will_qo_s(self) -> None:
    """What 'setWillQoS' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setWillQoS(quint8 willQoS)
    one.setWillQoS(2)
    self.assertAnswer(one.willQoS(), 2)
    other.setWillQoS(3)
    self.assertAnswer(other.willQoS(), 3)

  def test_set_will_message(self) -> None:
    """What 'setWillMessage' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setWillMessage(const QByteArray &willMessage)
    one.setWillMessage(QByteArray(b'Hello World'))
    self.assertAnswer(one.willMessage(), QByteArray(b'Hello World'))
    other.setWillMessage(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.willMessage(), QByteArray(b'abcdefgh'))

  def test_set_will_retain(self) -> None:
    """What 'setWillRetain' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setWillRetain(bool willRetain)
    one.setWillRetain(True)
    self.assertAnswer(one.willRetain(), True)
    other.setWillRetain(False)

  def test_set_auto_keep_alive(self) -> None:
    """What 'setAutoKeepAlive' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::setAutoKeepAlive(bool autoKeepAlive)
    one.setAutoKeepAlive(True)
    other.setAutoKeepAlive(False)
    self.assertAnswer(other.autoKeepAlive(), False)

  def test_made(self) -> None:
    """What a new QMqttClient answers."""
    #  QMqttClient::QMqttClient(QObject *parent)
    parent = QObject()
    made = QMqttClient(parent)
    parent2 = QObject()
    made = QMqttClient(parent2)
    made = QMqttClient()

  def test_subscribe(self) -> None:
    """What 'subscribe' answers."""
    one, other = self.one, self.other
    #  QMqttSubscription *QMqttClient::subscribe(const QMqttTopicFilter
    #      &topic, quint8 qos)
    self.assertIsNone(one.subscribe(QMqttTopicFilter('Hello World'), 2))
    self.assertIsNone(other.subscribe(QMqttTopicFilter(), 3))
    self.assertIsNone(one.subscribe(QMqttTopicFilter('Hello World')))
    #  QMqttSubscription *QMqttClient::subscribe(const QMqttTopicFilter
    #      &topic, const QMqttSubscriptionProperties &properties, quint8 qos)
    self.assertIsNone(
        one.subscribe(
            QMqttTopicFilter('Hello World'),
            QMqttSubscriptionProperties(),
            2))
    self.assertIsNone(
        other.subscribe(
            QMqttTopicFilter(), QMqttSubscriptionProperties(), 3))
    self.assertIsNone(
        one.subscribe(
            QMqttTopicFilter('Hello World'), QMqttSubscriptionProperties()))

  def test_unsubscribe(self) -> None:
    """What 'unsubscribe' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::unsubscribe(const QMqttTopicFilter &topic)
    one.unsubscribe(QMqttTopicFilter('Hello World'))
    other.unsubscribe(QMqttTopicFilter())
    #  void QMqttClient::unsubscribe(const QMqttTopicFilter &topic, const
    #      QMqttUnsubscriptionProperties &properties)
    one.unsubscribe(
        QMqttTopicFilter('Hello World'), QMqttUnsubscriptionProperties())
    other.unsubscribe(QMqttTopicFilter(), QMqttUnsubscriptionProperties())

  def test_publish(self) -> None:
    """What 'publish' answers."""
    one, other = self.one, self.other
    #  qint32 QMqttClient::publish(const QMqttTopicName &topic, const
    #      QByteArray &message, quint8 qos, bool retain)
    self.assertAnswer(
        one.publish(
            QMqttTopicName('Hello World'),
            QByteArray(b'Hello World'),
            2,
            True),
        -1)
    self.assertAnswer(
        other.publish(QMqttTopicName(), QByteArray(b'abcdefgh'), 3, False),
        -1)
    self.assertAnswer(one.publish(QMqttTopicName('Hello World')), -1)
    self.assertAnswer(
        one.publish(
            QMqttTopicName('Hello World'), QByteArray(b'Hello World')),
        -1)
    self.assertAnswer(
        one.publish(
            QMqttTopicName('Hello World'), QByteArray(b'Hello World'), 2),
        -1)
    #  qint32 QMqttClient::publish(const QMqttTopicName &topic, const
    #      QMqttPublishProperties &properties, const QByteArray &message,
    #      quint8 qos, bool retain)
    self.assertAnswer(
        one.publish(
            QMqttTopicName('Hello World'),
            QMqttPublishProperties(),
            QByteArray(b'Hello World'),
            2,
            True),
        -1)
    self.assertAnswer(
        other.publish(
            QMqttTopicName(),
            QMqttPublishProperties(),
            QByteArray(b'abcdefgh'),
            3,
            False),
        -1)
    self.assertAnswer(
        one.publish(QMqttTopicName('Hello World'), QMqttPublishProperties()),
        -1)
    self.assertAnswer(
        one.publish(
            QMqttTopicName('Hello World'),
            QMqttPublishProperties(),
            QByteArray(b'Hello World')),
        -1)
    self.assertAnswer(
        one.publish(
            QMqttTopicName('Hello World'),
            QMqttPublishProperties(),
            QByteArray(b'Hello World'),
            2),
        -1)

  def test_request_ping(self) -> None:
    """What 'requestPing' answers."""
    one, other = self.one, self.other
    #  bool QMqttClient::requestPing()
    self.assertAnswer(one.requestPing(), False)
    self.assertAnswer(other.requestPing(), False)

  def test_connect_to_host(self) -> None:
    """What 'connectToHost' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::connectToHost()
    one.connectToHost()
    self.assertAnswer(one.error(), QMqttClient.ClientError.TransportInvalid)
    other.connectToHost()
    self.assertAnswer(
        other.error(), QMqttClient.ClientError.TransportInvalid)

  def test_connect_to_host_encrypted(self) -> None:
    """What 'connectToHostEncrypted' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::connectToHostEncrypted(const QSslConfiguration
    #      &conf)
    one.connectToHostEncrypted(QSslConfiguration())
    self.assertAnswer(one.error(), QMqttClient.ClientError.TransportInvalid)
    other.connectToHostEncrypted(QSslConfiguration())
    self.assertAnswer(
        other.error(), QMqttClient.ClientError.TransportInvalid)

  def test_disconnect_from_host(self) -> None:
    """What 'disconnectFromHost' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::disconnectFromHost()
    one.disconnectFromHost()
    other.disconnectFromHost()

  def test_authenticate(self) -> None:
    """What 'authenticate' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::authenticate(const QMqttAuthenticationProperties
    #      &prop)
    one.authenticate(QMqttAuthenticationProperties())
    other.authenticate(QMqttAuthenticationProperties())

  def test_connected(self) -> None:
    """What 'connected' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::connected()
    self.assertEmits(one.connected, (), ())
    self.assertEmits(other.connected, (), ())

  def test_disconnected(self) -> None:
    """What 'disconnected' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::disconnected()
    self.assertEmits(one.disconnected, (), ())
    self.assertEmits(other.disconnected, (), ())

  def test_message_sent(self) -> None:
    """What 'messageSent' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::messageSent(qint32 id)
    self.assertEmits(one.messageSent, (2,), (2,))
    self.assertEmits(other.messageSent, (3,), (3,))

  def test_ping_response_received(self) -> None:
    """What 'pingResponseReceived' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::pingResponseReceived()
    self.assertEmits(one.pingResponseReceived, (), ())
    self.assertEmits(other.pingResponseReceived, (), ())

  def test_broker_session_restored(self) -> None:
    """What 'brokerSessionRestored' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::brokerSessionRestored()
    self.assertEmits(one.brokerSessionRestored, (), ())
    self.assertEmits(other.brokerSessionRestored, (), ())

  def test_hostname_changed(self) -> None:
    """What 'hostnameChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::hostnameChanged(QString hostname)
    self.assertEmits(one.hostnameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.hostnameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_port_changed(self) -> None:
    """What 'portChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::portChanged(quint16 port)
    self.assertEmits(one.portChanged, (2,), (2,))
    self.assertEmits(other.portChanged, (3,), (3,))

  def test_client_id_changed(self) -> None:
    """What 'clientIdChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::clientIdChanged(QString clientId)
    self.assertEmits(one.clientIdChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.clientIdChanged, ('abcdefgh',), ('abcdefgh',))

  def test_keep_alive_changed(self) -> None:
    """What 'keepAliveChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::keepAliveChanged(quint16 keepAlive)
    self.assertEmits(one.keepAliveChanged, (2,), (2,))
    self.assertEmits(other.keepAliveChanged, (3,), (3,))

  def test_protocol_version_changed(self) -> None:
    """What 'protocolVersionChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::protocolVersionChanged(ProtocolVersion
    #      protocolVersion)
    self.assertEmits(
        one.protocolVersionChanged,
        (QMqttClient.ProtocolVersion.MQTT_3_1,),
        (QMqttClient.ProtocolVersion.MQTT_3_1,))
    self.assertEmits(
        other.protocolVersionChanged,
        (QMqttClient.ProtocolVersion.MQTT_5_0,),
        (QMqttClient.ProtocolVersion.MQTT_5_0,))

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::stateChanged(ClientState state)
    self.assertEmits(
        one.stateChanged,
        (QMqttClient.ClientState.Connecting,),
        (QMqttClient.ClientState.Connecting,))
    self.assertEmits(
        other.stateChanged,
        (QMqttClient.ClientState.Connected,),
        (QMqttClient.ClientState.Connected,))

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::errorChanged(ClientError error)
    self.assertEmits(
        one.errorChanged,
        (QMqttClient.ClientError.InvalidProtocolVersion,),
        (QMqttClient.ClientError.InvalidProtocolVersion,))
    self.assertEmits(
        other.errorChanged,
        (QMqttClient.ClientError.Mqtt5SpecificError,),
        (QMqttClient.ClientError.Mqtt5SpecificError,))

  def test_username_changed(self) -> None:
    """What 'usernameChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::usernameChanged(QString username)
    self.assertEmits(one.usernameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.usernameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_password_changed(self) -> None:
    """What 'passwordChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::passwordChanged(QString password)
    self.assertEmits(one.passwordChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.passwordChanged, ('abcdefgh',), ('abcdefgh',))

  def test_clean_session_changed(self) -> None:
    """What 'cleanSessionChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::cleanSessionChanged(bool cleanSession)
    self.assertEmits(one.cleanSessionChanged, (True,), (True,))
    self.assertEmits(other.cleanSessionChanged, (False,), (False,))

  def test_will_topic_changed(self) -> None:
    """What 'willTopicChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::willTopicChanged(QString willTopic)
    self.assertEmits(
        one.willTopicChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.willTopicChanged, ('abcdefgh',), ('abcdefgh',))

  def test_will_qo_schanged(self) -> None:
    """What 'willQoSChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::willQoSChanged(quint8 willQoS)
    self.assertEmits(one.willQoSChanged, (2,), (2,))
    self.assertEmits(other.willQoSChanged, (3,), (3,))

  def test_will_message_changed(self) -> None:
    """What 'willMessageChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::willMessageChanged(QByteArray willMessage)
    self.assertEmits(
        one.willMessageChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.willMessageChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_will_retain_changed(self) -> None:
    """What 'willRetainChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::willRetainChanged(bool willRetain)
    self.assertEmits(one.willRetainChanged, (True,), (True,))
    self.assertEmits(other.willRetainChanged, (False,), (False,))

  def test_auto_keep_alive_changed(self) -> None:
    """What 'autoKeepAliveChanged' answers."""
    one, other = self.one, self.other
    #  void QMqttClient::autoKeepAliveChanged(bool autoKeepAlive)
    self.assertEmits(one.autoKeepAliveChanged, (True,), (True,))
    self.assertEmits(other.autoKeepAliveChanged, (False,), (False,))
