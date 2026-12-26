"""
TestQMqttConnectionProperties asks each function of QMqttConnectionProperties
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtMqtt import QMqttConnectionProperties, QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttConnectionProperties(CharonTest):
  """The functions of QMqttConnectionProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttConnectionProperties()
    self.other = QMqttConnectionProperties()

  def test_session_expiry_interval(self) -> None:
    """What 'sessionExpiryInterval' answers."""
    one, other = self.one, self.other
    #  quint32 QMqttConnectionProperties::sessionExpiryInterval() const
    self.assertAnswer(one.sessionExpiryInterval(), 0)
    self.assertAnswer(other.sessionExpiryInterval(), 0)

  def test_maximum_receive(self) -> None:
    """What 'maximumReceive' answers."""
    one, other = self.one, self.other
    #  quint16 QMqttConnectionProperties::maximumReceive() const
    self.assertAnswer(one.maximumReceive(), 65535)
    self.assertAnswer(other.maximumReceive(), 65535)

  def test_maximum_packet_size(self) -> None:
    """What 'maximumPacketSize' answers."""
    one, other = self.one, self.other
    #  quint32 QMqttConnectionProperties::maximumPacketSize() const
    self.assertAnswer(one.maximumPacketSize(), 4294967295)
    self.assertAnswer(other.maximumPacketSize(), 4294967295)

  def test_maximum_topic_alias(self) -> None:
    """What 'maximumTopicAlias' answers."""
    one, other = self.one, self.other
    #  quint16 QMqttConnectionProperties::maximumTopicAlias() const
    self.assertAnswer(one.maximumTopicAlias(), 0)
    self.assertAnswer(other.maximumTopicAlias(), 0)

  def test_request_response_information(self) -> None:
    """What 'requestResponseInformation' answers."""
    one, other = self.one, self.other
    #  bool QMqttConnectionProperties::requestResponseInformation() const
    self.assertAnswer(one.requestResponseInformation(), False)
    self.assertAnswer(other.requestResponseInformation(), False)

  def test_request_problem_information(self) -> None:
    """What 'requestProblemInformation' answers."""
    one, other = self.one, self.other
    #  bool QMqttConnectionProperties::requestProblemInformation() const
    self.assertAnswer(one.requestProblemInformation(), True)
    self.assertAnswer(other.requestProblemInformation(), True)

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttConnectionProperties::userProperties() const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_authentication_method(self) -> None:
    """What 'authenticationMethod' answers."""
    one, other = self.one, self.other
    #  QString QMqttConnectionProperties::authenticationMethod() const
    self.assertAnswer(one.authenticationMethod(), '')
    self.assertAnswer(other.authenticationMethod(), '')

  def test_authentication_data(self) -> None:
    """What 'authenticationData' answers."""
    one, other = self.one, self.other
    #  QByteArray QMqttConnectionProperties::authenticationData() const
    self.assertAnswer(one.authenticationData(), QByteArray(b''))
    self.assertAnswer(other.authenticationData(), QByteArray(b''))

  def test_set_session_expiry_interval(self) -> None:
    """What 'setSessionExpiryInterval' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setSessionExpiryInterval(quint32
    #      expiry)
    one.setSessionExpiryInterval(2)
    self.assertAnswer(one.sessionExpiryInterval(), 2)
    other.setSessionExpiryInterval(3)
    self.assertAnswer(other.sessionExpiryInterval(), 3)

  def test_set_maximum_receive(self) -> None:
    """What 'setMaximumReceive' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setMaximumReceive(quint16
    #      maximumReceive)
    one.setMaximumReceive(2)
    self.assertAnswer(one.maximumReceive(), 2)
    other.setMaximumReceive(3)
    self.assertAnswer(other.maximumReceive(), 3)

  def test_set_maximum_packet_size(self) -> None:
    """What 'setMaximumPacketSize' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setMaximumPacketSize(quint32
    #      packetSize)
    one.setMaximumPacketSize(2)
    self.assertAnswer(one.maximumPacketSize(), 2)
    other.setMaximumPacketSize(3)
    self.assertAnswer(other.maximumPacketSize(), 3)

  def test_set_maximum_topic_alias(self) -> None:
    """What 'setMaximumTopicAlias' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setMaximumTopicAlias(quint16 alias)
    one.setMaximumTopicAlias(2)
    self.assertAnswer(one.maximumTopicAlias(), 2)
    other.setMaximumTopicAlias(3)
    self.assertAnswer(other.maximumTopicAlias(), 3)

  def test_set_request_response_information(self) -> None:
    """What 'setRequestResponseInformation' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setRequestResponseInformation(bool
    #      response)
    one.setRequestResponseInformation(True)
    self.assertAnswer(one.requestResponseInformation(), True)
    other.setRequestResponseInformation(False)

  def test_set_request_problem_information(self) -> None:
    """What 'setRequestProblemInformation' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setRequestProblemInformation(bool
    #      problem)
    one.setRequestProblemInformation(True)
    other.setRequestProblemInformation(False)
    self.assertAnswer(other.requestProblemInformation(), False)

  def test_set_user_properties(self) -> None:
    """What 'setUserProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setUserProperties(const
    #      QMqttUserProperties &properties)
    one.setUserProperties(QMqttUserProperties())
    other.setUserProperties(QMqttUserProperties())

  def test_set_authentication_method(self) -> None:
    """What 'setAuthenticationMethod' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setAuthenticationMethod(const QString
    #      &authMethod)
    one.setAuthenticationMethod('Hello World')
    self.assertAnswer(one.authenticationMethod(), 'Hello World')
    other.setAuthenticationMethod('abcdefgh')
    self.assertAnswer(other.authenticationMethod(), 'abcdefgh')

  def test_set_authentication_data(self) -> None:
    """What 'setAuthenticationData' answers."""
    one, other = self.one, self.other
    #  void QMqttConnectionProperties::setAuthenticationData(const QByteArray
    #      &authData)
    one.setAuthenticationData(QByteArray(b'Hello World'))
    self.assertAnswer(one.authenticationData(), QByteArray(b'Hello World'))
    other.setAuthenticationData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.authenticationData(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QMqttConnectionProperties answers."""
    one, other = self.one, self.other
    #  QMqttConnectionProperties::QMqttConnectionProperties()
    made = QMqttConnectionProperties()
    #  QMqttConnectionProperties::QMqttConnectionProperties(const
    #      QMqttConnectionProperties &a0)
    made = QMqttConnectionProperties(other)
    made = QMqttConnectionProperties(one)
