"""
TestQMqttMessageStatusProperties asks each function of
QMqttMessageStatusProperties what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqtt, QMqttMessageStatusProperties
from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttMessageStatusProperties(CharonTest):
  """The functions of QMqttMessageStatusProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttMessageStatusProperties()
    self.other = QMqttMessageStatusProperties()

  def test_reason_code(self) -> None:
    """What 'reasonCode' answers."""
    one, other = self.one, self.other
    #  QMqtt::ReasonCode QMqttMessageStatusProperties::reasonCode() const
    self.assertAnswer(one.reasonCode(), QMqtt.ReasonCode.Success)
    self.assertAnswer(other.reasonCode(), QMqtt.ReasonCode.Success)

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  QString QMqttMessageStatusProperties::reason() const
    self.assertAnswer(one.reason(), '')
    self.assertAnswer(other.reason(), '')

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttMessageStatusProperties::userProperties()
    #      const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_made(self) -> None:
    """What a new QMqttMessageStatusProperties answers."""
    one, other = self.one, self.other
    #  QMqttMessageStatusProperties::QMqttMessageStatusProperties()
    made = QMqttMessageStatusProperties()
    #  QMqttMessageStatusProperties::QMqttMessageStatusProperties(const
    #      QMqttMessageStatusProperties &a0)
    made = QMqttMessageStatusProperties(other)
    made = QMqttMessageStatusProperties(one)
