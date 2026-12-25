"""
TestQDBusPendingCall asks each function of QDBusPendingCall what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDBus import QDBusError, QDBusMessage, QDBusPendingCall

from tests.charon_test import CharonTest


class TestQDBusPendingCall(CharonTest):
  """The functions of QDBusPendingCall."""


  def test_from_error(self) -> None:
    """What 'fromError' answers."""
    #  QDBusPendingCall QDBusPendingCall::fromError(const QDBusError &error)
    given = QDBusPendingCall.fromError(
        QDBusError(QDBusError.ErrorType.Other, 'Hello World'))
    self.assertIs(type(given), QDBusPendingCall)
    self.assertAnswer(given.isFinished(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.isValid(), False)
    given = QDBusPendingCall.fromError(QDBusError())
    self.assertIs(type(given), QDBusPendingCall)
    self.assertAnswer(given.isFinished(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.isValid(), False)

  def test_from_completed_call(self) -> None:
    """What 'fromCompletedCall' answers."""
    #  QDBusPendingCall QDBusPendingCall::fromCompletedCall(const
    #      QDBusMessage &message)
    given = QDBusPendingCall.fromCompletedCall(QDBusMessage())
    self.assertIs(type(given), QDBusPendingCall)
    self.assertAnswer(given.isFinished(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.isValid(), False)
    given = QDBusPendingCall.fromCompletedCall(QDBusMessage())
    self.assertIs(type(given), QDBusPendingCall)
    self.assertAnswer(given.isFinished(), True)
    self.assertAnswer(given.isError(), True)
    self.assertAnswer(given.isValid(), False)
