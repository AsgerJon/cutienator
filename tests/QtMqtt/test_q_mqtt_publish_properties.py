"""
TestQMqttPublishProperties asks each function of QMqttPublishProperties what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtMqtt import QMqtt, QMqttPublishProperties
from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttPublishProperties(CharonTest):
  """The functions of QMqttPublishProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttPublishProperties()
    self.other = QMqttPublishProperties()

  def test_available_properties(self) -> None:
    """What 'availableProperties' answers."""
    one, other = self.one, self.other
    #  PublishPropertyDetails QMqttPublishProperties::availableProperties()
    #      const
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.NULL)
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.NULL)

  def test_payload_format_indicator(self) -> None:
    """What 'payloadFormatIndicator' answers."""
    one, other = self.one, self.other
    #  QMqtt::PayloadFormatIndicator
    #      QMqttPublishProperties::payloadFormatIndicator() const
    self.assertAnswer(
        one.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.Unspecified)
    self.assertAnswer(
        other.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.Unspecified)

  def test_message_expiry_interval(self) -> None:
    """What 'messageExpiryInterval' answers."""
    one, other = self.one, self.other
    #  quint32 QMqttPublishProperties::messageExpiryInterval() const
    self.assertAnswer(one.messageExpiryInterval(), 0)
    self.assertAnswer(other.messageExpiryInterval(), 0)

  def test_topic_alias(self) -> None:
    """What 'topicAlias' answers."""
    one, other = self.one, self.other
    #  quint16 QMqttPublishProperties::topicAlias() const
    self.assertAnswer(one.topicAlias(), 0)
    self.assertAnswer(other.topicAlias(), 0)

  def test_response_topic(self) -> None:
    """What 'responseTopic' answers."""
    one, other = self.one, self.other
    #  QString QMqttPublishProperties::responseTopic() const
    self.assertAnswer(one.responseTopic(), '')
    self.assertAnswer(other.responseTopic(), '')

  def test_correlation_data(self) -> None:
    """What 'correlationData' answers."""
    one, other = self.one, self.other
    #  QByteArray QMqttPublishProperties::correlationData() const
    self.assertAnswer(one.correlationData(), QByteArray(b''))
    self.assertAnswer(other.correlationData(), QByteArray(b''))

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttPublishProperties::userProperties() const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_subscription_identifiers(self) -> None:
    """What 'subscriptionIdentifiers' answers."""
    one, other = self.one, self.other
    #  QList<quint32> QMqttPublishProperties::subscriptionIdentifiers() const
    self.assertAnswer(one.subscriptionIdentifiers(), QList['quint32']([]))
    self.assertAnswer(other.subscriptionIdentifiers(), QList['quint32']([]))

  def test_content_type(self) -> None:
    """What 'contentType' answers."""
    one, other = self.one, self.other
    #  QString QMqttPublishProperties::contentType() const
    self.assertAnswer(one.contentType(), '')
    self.assertAnswer(other.contentType(), '')

  def test_set_payload_format_indicator(self) -> None:
    """What 'setPayloadFormatIndicator' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setPayloadFormatIndicator(QMqtt::PayloadF
    #      ormatIndicator indicator)
    one.setPayloadFormatIndicator(QMqtt.PayloadFormatIndicator.UTF8Encoded)
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.PayloadFormatIndicator)
    self.assertAnswer(
        one.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.UTF8Encoded)
    other.setPayloadFormatIndicator(QMqtt.PayloadFormatIndicator.UTF8Encoded)
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.PayloadFormatIndicator)
    self.assertAnswer(
        other.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.UTF8Encoded)

  def test_set_message_expiry_interval(self) -> None:
    """What 'setMessageExpiryInterval' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setMessageExpiryInterval(quint32
    #      interval)
    one.setMessageExpiryInterval(2)
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.MessageExpiryInterval)
    self.assertAnswer(one.messageExpiryInterval(), 2)
    other.setMessageExpiryInterval(3)
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.MessageExpiryInterval)
    self.assertAnswer(other.messageExpiryInterval(), 3)

  def test_set_topic_alias(self) -> None:
    """What 'setTopicAlias' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setTopicAlias(quint16 alias)
    one.setTopicAlias(2)
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.TopicAlias)
    self.assertAnswer(one.topicAlias(), 2)
    other.setTopicAlias(3)
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.TopicAlias)
    self.assertAnswer(other.topicAlias(), 3)

  def test_set_response_topic(self) -> None:
    """What 'setResponseTopic' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setResponseTopic(const QString &topic)
    one.setResponseTopic('Hello World')
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.ResponseTopic)
    self.assertAnswer(one.responseTopic(), 'Hello World')
    other.setResponseTopic('abcdefgh')
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.ResponseTopic)
    self.assertAnswer(other.responseTopic(), 'abcdefgh')

  def test_set_correlation_data(self) -> None:
    """What 'setCorrelationData' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setCorrelationData(const QByteArray
    #      &correlation)
    one.setCorrelationData(QByteArray(b'Hello World'))
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.CorrelationData)
    self.assertAnswer(one.correlationData(), QByteArray(b'Hello World'))
    other.setCorrelationData(QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.CorrelationData)
    self.assertAnswer(other.correlationData(), QByteArray(b'abcdefgh'))

  def test_set_user_properties(self) -> None:
    """What 'setUserProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setUserProperties(const
    #      QMqttUserProperties &properties)
    one.setUserProperties(QMqttUserProperties())
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.UserProperty)
    other.setUserProperties(QMqttUserProperties())
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.UserProperty)

  def test_set_subscription_identifiers(self) -> None:
    """What 'setSubscriptionIdentifiers' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setSubscriptionIdentifiers(const
    #      QList<quint32> &ids)
    one.setSubscriptionIdentifiers(
        QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.SubscriptionIdentifier)
    self.assertAnswer(
        one.subscriptionIdentifiers(),
        QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setSubscriptionIdentifiers(
        QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.SubscriptionIdentifier)
    self.assertAnswer(
        other.subscriptionIdentifiers(),
        QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_content_type(self) -> None:
    """What 'setContentType' answers."""
    one, other = self.one, self.other
    #  void QMqttPublishProperties::setContentType(const QString &type)
    one.setContentType('Hello World')
    self.assertAnswer(
        one.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.ContentType)
    self.assertAnswer(one.contentType(), 'Hello World')
    other.setContentType('abcdefgh')
    self.assertAnswer(
        other.availableProperties(),
        QMqttPublishProperties.PublishPropertyDetails.ContentType)
    self.assertAnswer(other.contentType(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QMqttPublishProperties answers."""
    one, other = self.one, self.other
    #  QMqttPublishProperties::QMqttPublishProperties()
    made = QMqttPublishProperties()
    #  QMqttPublishProperties::QMqttPublishProperties(const
    #      QMqttPublishProperties &a0)
    made = QMqttPublishProperties(other)
    made = QMqttPublishProperties(one)
