"""
TestQMqttSubscriptionProperties asks each function of
QMqttSubscriptionProperties what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqttSubscriptionProperties
from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttSubscriptionProperties(CharonTest):
  """The functions of QMqttSubscriptionProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttSubscriptionProperties()
    self.other = QMqttSubscriptionProperties()

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttSubscriptionProperties::userProperties()
    #      const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_subscription_identifier(self) -> None:
    """What 'subscriptionIdentifier' answers."""
    one, other = self.one, self.other
    #  quint32 QMqttSubscriptionProperties::subscriptionIdentifier() const
    self.assertAnswer(one.subscriptionIdentifier(), 0)
    self.assertAnswer(other.subscriptionIdentifier(), 0)

  def test_no_local(self) -> None:
    """What 'noLocal' answers."""
    one, other = self.one, self.other
    #  bool QMqttSubscriptionProperties::noLocal() const
    self.assertAnswer(one.noLocal(), False)
    self.assertAnswer(other.noLocal(), False)

  def test_set_user_properties(self) -> None:
    """What 'setUserProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttSubscriptionProperties::setUserProperties(const
    #      QMqttUserProperties &user)
    one.setUserProperties(QMqttUserProperties())
    other.setUserProperties(QMqttUserProperties())

  def test_set_subscription_identifier(self) -> None:
    """What 'setSubscriptionIdentifier' answers."""
    one, other = self.one, self.other
    #  void QMqttSubscriptionProperties::setSubscriptionIdentifier(quint32
    #      id)
    one.setSubscriptionIdentifier(2)
    self.assertAnswer(one.subscriptionIdentifier(), 2)
    other.setSubscriptionIdentifier(3)
    self.assertAnswer(other.subscriptionIdentifier(), 3)

  def test_set_no_local(self) -> None:
    """What 'setNoLocal' answers."""
    one, other = self.one, self.other
    #  void QMqttSubscriptionProperties::setNoLocal(bool noloc)
    one.setNoLocal(True)
    self.assertAnswer(one.noLocal(), True)
    other.setNoLocal(False)

  def test_made(self) -> None:
    """What a new QMqttSubscriptionProperties answers."""
    one, other = self.one, self.other
    #  QMqttSubscriptionProperties::QMqttSubscriptionProperties()
    made = QMqttSubscriptionProperties()
    #  QMqttSubscriptionProperties::QMqttSubscriptionProperties(const
    #      QMqttSubscriptionProperties &a0)
    made = QMqttSubscriptionProperties(other)
    made = QMqttSubscriptionProperties(one)
