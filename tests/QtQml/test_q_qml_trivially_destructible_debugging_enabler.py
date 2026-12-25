"""
TestQQmlTriviallyDestructibleDebuggingEnabler asks each function of
QQmlTriviallyDestructibleDebuggingEnabler what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QQmlTriviallyDestructibleDebuggingEnabler

from tests.charon_test import CharonTest


class TestQQmlTriviallyDestructibleDebuggingEnabler(CharonTest):
  """The functions of QQmlTriviallyDestructibleDebuggingEnabler."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlTriviallyDestructibleDebuggingEnabler(True)
    self.other = QQmlTriviallyDestructibleDebuggingEnabler()

  def test_made(self) -> None:
    """What a new QQmlTriviallyDestructibleDebuggingEnabler answers."""
    one, other = self.one, self.other
    #  QQmlTriviallyDestructibleDebuggingEnabler::QQmlTriviallyDestructibleDe
    #      buggingEnabler(bool printWarning)
    made = QQmlTriviallyDestructibleDebuggingEnabler(True)
    made = QQmlTriviallyDestructibleDebuggingEnabler(False)
    made = QQmlTriviallyDestructibleDebuggingEnabler()
    #  QQmlTriviallyDestructibleDebuggingEnabler::QQmlTriviallyDestructibleDe
    #      buggingEnabler(const QQmlTriviallyDestructibleDebuggingEnabler
    #      &other)
    made = QQmlTriviallyDestructibleDebuggingEnabler(other)
    made = QQmlTriviallyDestructibleDebuggingEnabler(one)
