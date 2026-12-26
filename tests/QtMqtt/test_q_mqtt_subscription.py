"""
TestQMqttSubscription asks each function of QMqttSubscription what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtMqtt import QMqttSubscription

from tests.charon_test import CharonTest


class TestQMqttSubscription(CharonTest):
  """The functions of QMqttSubscription."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMqttSubscription::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMqttSubscription.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMqttSubscription.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMqttSubscription.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMqttSubscription.tr('Hello World', 'abcdefgh'), 'Hello World')
