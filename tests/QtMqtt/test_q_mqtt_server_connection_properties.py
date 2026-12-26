"""
TestQMqttServerConnectionProperties asks each function of
QMqttServerConnectionProperties what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqtt, QMqttServerConnectionProperties

from tests.charon_test import CharonTest


class TestQMqttServerConnectionProperties(CharonTest):
  """The functions of QMqttServerConnectionProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttServerConnectionProperties()
    self.other = QMqttServerConnectionProperties()

  def test_available_properties(self) -> None:
    """What 'availableProperties' answers."""
    one, other = self.one, self.other
    #  ServerPropertyDetails
    #      QMqttServerConnectionProperties::availableProperties() const
    self.assertAnswer(
        one.availableProperties(),
        QMqttServerConnectionProperties.ServerPropertyDetails.NULL)
    self.assertAnswer(
        other.availableProperties(),
        QMqttServerConnectionProperties.ServerPropertyDetails.NULL)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMqttServerConnectionProperties::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_maximum_qo_s(self) -> None:
    """What 'maximumQoS' answers."""
    one, other = self.one, self.other
    #  quint8 QMqttServerConnectionProperties::maximumQoS() const
    self.assertAnswer(one.maximumQoS(), 2)
    self.assertAnswer(other.maximumQoS(), 2)

  def test_retain_available(self) -> None:
    """What 'retainAvailable' answers."""
    one, other = self.one, self.other
    #  bool QMqttServerConnectionProperties::retainAvailable() const
    self.assertAnswer(one.retainAvailable(), True)
    self.assertAnswer(other.retainAvailable(), True)

  def test_client_id_assigned(self) -> None:
    """What 'clientIdAssigned' answers."""
    one, other = self.one, self.other
    #  bool QMqttServerConnectionProperties::clientIdAssigned() const
    self.assertAnswer(one.clientIdAssigned(), False)
    self.assertAnswer(other.clientIdAssigned(), False)

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  QString QMqttServerConnectionProperties::reason() const
    self.assertAnswer(one.reason(), '')
    self.assertAnswer(other.reason(), '')

  def test_reason_code(self) -> None:
    """What 'reasonCode' answers."""
    one, other = self.one, self.other
    #  QMqtt::ReasonCode QMqttServerConnectionProperties::reasonCode() const
    self.assertAnswer(one.reasonCode(), QMqtt.ReasonCode.Success)
    self.assertAnswer(other.reasonCode(), QMqtt.ReasonCode.Success)

  def test_wildcard_supported(self) -> None:
    """What 'wildcardSupported' answers."""
    one, other = self.one, self.other
    #  bool QMqttServerConnectionProperties::wildcardSupported() const
    self.assertAnswer(one.wildcardSupported(), True)
    self.assertAnswer(other.wildcardSupported(), True)

  def test_subscription_identifier_supported(self) -> None:
    """What 'subscriptionIdentifierSupported' answers."""
    one, other = self.one, self.other
    #  bool
    #      QMqttServerConnectionProperties::subscriptionIdentifierSupported()
    #      const
    self.assertAnswer(one.subscriptionIdentifierSupported(), True)
    self.assertAnswer(other.subscriptionIdentifierSupported(), True)

  def test_shared_subscription_supported(self) -> None:
    """What 'sharedSubscriptionSupported' answers."""
    one, other = self.one, self.other
    #  bool QMqttServerConnectionProperties::sharedSubscriptionSupported()
    #      const
    self.assertAnswer(one.sharedSubscriptionSupported(), True)
    self.assertAnswer(other.sharedSubscriptionSupported(), True)

  def test_server_keep_alive(self) -> None:
    """What 'serverKeepAlive' answers."""
    one, other = self.one, self.other
    #  quint16 QMqttServerConnectionProperties::serverKeepAlive() const
    self.assertAnswer(one.serverKeepAlive(), 0)
    self.assertAnswer(other.serverKeepAlive(), 0)

  def test_response_information(self) -> None:
    """What 'responseInformation' answers."""
    one, other = self.one, self.other
    #  QString QMqttServerConnectionProperties::responseInformation() const
    self.assertAnswer(one.responseInformation(), '')
    self.assertAnswer(other.responseInformation(), '')

  def test_server_reference(self) -> None:
    """What 'serverReference' answers."""
    one, other = self.one, self.other
    #  QString QMqttServerConnectionProperties::serverReference() const
    self.assertAnswer(one.serverReference(), '')
    self.assertAnswer(other.serverReference(), '')

  def test_made(self) -> None:
    """What a new QMqttServerConnectionProperties answers."""
    one, other = self.one, self.other
    #  QMqttServerConnectionProperties::QMqttServerConnectionProperties()
    made = QMqttServerConnectionProperties()
    #  QMqttServerConnectionProperties::QMqttServerConnectionProperties(const
    #      QMqttServerConnectionProperties &a0)
    made = QMqttServerConnectionProperties(other)
    made = QMqttServerConnectionProperties(one)
