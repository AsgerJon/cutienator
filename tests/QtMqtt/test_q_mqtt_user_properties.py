"""
TestQMqttUserProperties asks each function of QMqttUserProperties what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttUserProperties(CharonTest):
  """The functions of QMqttUserProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttUserProperties()
    self.other = QMqttUserProperties()

  def test_made(self) -> None:
    """What a new QMqttUserProperties answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties::QMqttUserProperties()
    made = QMqttUserProperties()
    #  QMqttUserProperties::QMqttUserProperties(const QMqttUserProperties
    #      &other)
    made = QMqttUserProperties(other)
    made = QMqttUserProperties(one)
