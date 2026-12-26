"""
TestQMqttLastWillProperties asks each function of QMqttLastWillProperties
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtMqtt import QMqtt, QMqttLastWillProperties
from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttLastWillProperties(CharonTest):
  """The functions of QMqttLastWillProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttLastWillProperties()
    self.other = QMqttLastWillProperties()

  def test_will_delay_interval(self) -> None:
    """What 'willDelayInterval' answers."""
    one, other = self.one, self.other
    #  quint32 QMqttLastWillProperties::willDelayInterval() const
    self.assertAnswer(one.willDelayInterval(), 0)
    self.assertAnswer(other.willDelayInterval(), 0)

  def test_payload_format_indicator(self) -> None:
    """What 'payloadFormatIndicator' answers."""
    one, other = self.one, self.other
    #  QMqtt::PayloadFormatIndicator
    #      QMqttLastWillProperties::payloadFormatIndicator() const
    self.assertAnswer(
        one.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.Unspecified)
    self.assertAnswer(
        other.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.Unspecified)

  def test_message_expiry_interval(self) -> None:
    """What 'messageExpiryInterval' answers."""
    one, other = self.one, self.other
    #  quint32 QMqttLastWillProperties::messageExpiryInterval() const
    self.assertAnswer(one.messageExpiryInterval(), 0)
    self.assertAnswer(other.messageExpiryInterval(), 0)

  def test_content_type(self) -> None:
    """What 'contentType' answers."""
    one, other = self.one, self.other
    #  QString QMqttLastWillProperties::contentType() const
    self.assertAnswer(one.contentType(), '')
    self.assertAnswer(other.contentType(), '')

  def test_response_topic(self) -> None:
    """What 'responseTopic' answers."""
    one, other = self.one, self.other
    #  QString QMqttLastWillProperties::responseTopic() const
    self.assertAnswer(one.responseTopic(), '')
    self.assertAnswer(other.responseTopic(), '')

  def test_correlation_data(self) -> None:
    """What 'correlationData' answers."""
    one, other = self.one, self.other
    #  QByteArray QMqttLastWillProperties::correlationData() const
    self.assertAnswer(one.correlationData(), QByteArray(b''))
    self.assertAnswer(other.correlationData(), QByteArray(b''))

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttLastWillProperties::userProperties() const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_set_will_delay_interval(self) -> None:
    """What 'setWillDelayInterval' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setWillDelayInterval(quint32 delay)
    one.setWillDelayInterval(2)
    self.assertAnswer(one.willDelayInterval(), 2)
    other.setWillDelayInterval(3)
    self.assertAnswer(other.willDelayInterval(), 3)

  def test_set_payload_format_indicator(self) -> None:
    """What 'setPayloadFormatIndicator' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setPayloadFormatIndicator(QMqtt::Payload
    #      FormatIndicator p)
    one.setPayloadFormatIndicator(QMqtt.PayloadFormatIndicator.UTF8Encoded)
    self.assertAnswer(
        one.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.UTF8Encoded)
    other.setPayloadFormatIndicator(QMqtt.PayloadFormatIndicator.UTF8Encoded)
    self.assertAnswer(
        other.payloadFormatIndicator(),
        QMqtt.PayloadFormatIndicator.UTF8Encoded)

  def test_set_message_expiry_interval(self) -> None:
    """What 'setMessageExpiryInterval' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setMessageExpiryInterval(quint32 expiry)
    one.setMessageExpiryInterval(2)
    self.assertAnswer(one.messageExpiryInterval(), 2)
    other.setMessageExpiryInterval(3)
    self.assertAnswer(other.messageExpiryInterval(), 3)

  def test_set_content_type(self) -> None:
    """What 'setContentType' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setContentType(const QString &content)
    one.setContentType('Hello World')
    self.assertAnswer(one.contentType(), 'Hello World')
    other.setContentType('abcdefgh')
    self.assertAnswer(other.contentType(), 'abcdefgh')

  def test_set_response_topic(self) -> None:
    """What 'setResponseTopic' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setResponseTopic(const QString
    #      &response)
    one.setResponseTopic('Hello World')
    self.assertAnswer(one.responseTopic(), 'Hello World')
    other.setResponseTopic('abcdefgh')
    self.assertAnswer(other.responseTopic(), 'abcdefgh')

  def test_set_correlation_data(self) -> None:
    """What 'setCorrelationData' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setCorrelationData(const QByteArray
    #      &correlation)
    one.setCorrelationData(QByteArray(b'Hello World'))
    self.assertAnswer(one.correlationData(), QByteArray(b'Hello World'))
    other.setCorrelationData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.correlationData(), QByteArray(b'abcdefgh'))

  def test_set_user_properties(self) -> None:
    """What 'setUserProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttLastWillProperties::setUserProperties(const
    #      QMqttUserProperties &properties)
    one.setUserProperties(QMqttUserProperties())
    other.setUserProperties(QMqttUserProperties())

  def test_made(self) -> None:
    """What a new QMqttLastWillProperties answers."""
    one, other = self.one, self.other
    #  QMqttLastWillProperties::QMqttLastWillProperties()
    made = QMqttLastWillProperties()
    #  QMqttLastWillProperties::QMqttLastWillProperties(const
    #      QMqttLastWillProperties &a0)
    made = QMqttLastWillProperties(other)
    made = QMqttLastWillProperties(one)
