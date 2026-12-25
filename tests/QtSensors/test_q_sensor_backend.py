"""
TestQSensorBackend asks each function of QSensorBackend what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSensors import QSensorBackend

from tests.charon_test import CharonTest


class TestQSensorBackend(CharonTest):
  """The functions of QSensorBackend."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSensorBackend::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSensorBackend.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSensorBackend.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSensorBackend.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSensorBackend.tr('Hello World', 'abcdefgh'), 'Hello World')
