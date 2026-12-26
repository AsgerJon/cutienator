"""
TestQMqttUnsubscriptionProperties asks each function of
QMqttUnsubscriptionProperties what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqttUnsubscriptionProperties
from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttUnsubscriptionProperties(CharonTest):
  """The functions of QMqttUnsubscriptionProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttUnsubscriptionProperties()
    self.other = QMqttUnsubscriptionProperties()

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttUnsubscriptionProperties::userProperties()
    #      const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_set_user_properties(self) -> None:
    """What 'setUserProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttUnsubscriptionProperties::setUserProperties(const
    #      QMqttUserProperties &user)
    one.setUserProperties(QMqttUserProperties())
    other.setUserProperties(QMqttUserProperties())

  def test_made(self) -> None:
    """What a new QMqttUnsubscriptionProperties answers."""
    one, other = self.one, self.other
    #  QMqttUnsubscriptionProperties::QMqttUnsubscriptionProperties()
    made = QMqttUnsubscriptionProperties()
    #  QMqttUnsubscriptionProperties::QMqttUnsubscriptionProperties(const
    #      QMqttUnsubscriptionProperties &a0)
    made = QMqttUnsubscriptionProperties(other)
    made = QMqttUnsubscriptionProperties(one)
