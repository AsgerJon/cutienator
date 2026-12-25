"""
TestQRemoteObjectPendingCall asks each function of QRemoteObjectPendingCall
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtRemoteObjects import QRemoteObjectPendingCall

from tests.charon_test import CharonTest


class TestQRemoteObjectPendingCall(CharonTest):
  """The functions of QRemoteObjectPendingCall."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRemoteObjectPendingCall()
    self.other = QRemoteObjectPendingCall()

  def test_from_completed_call(self) -> None:
    """What 'fromCompletedCall' answers."""
    #  QRemoteObjectPendingCall
    #      QRemoteObjectPendingCall::fromCompletedCall(const QVariant
    #      &returnValue)
    given = QRemoteObjectPendingCall.fromCompletedCall(QVariant(5))
    self.assertIs(type(given), QRemoteObjectPendingCall)
    self.assertAnswer(given.returnValue(), QVariant(5))
    self.assertAnswer(given.error(), QRemoteObjectPendingCall.Error.NoError)
    self.assertAnswer(given.isFinished(), True)
    given = QRemoteObjectPendingCall.fromCompletedCall(QVariant('12'))
    self.assertIs(type(given), QRemoteObjectPendingCall)
    self.assertAnswer(given.returnValue(), QVariant('12'))
    self.assertAnswer(given.error(), QRemoteObjectPendingCall.Error.NoError)
    self.assertAnswer(given.isFinished(), True)

  def test_return_value(self) -> None:
    """What 'returnValue' answers."""
    one, other = self.one, self.other
    #  QVariant QRemoteObjectPendingCall::returnValue() const
    self.assertAnswer(one.returnValue(), QVariant())
    self.assertAnswer(other.returnValue(), QVariant())

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QRemoteObjectPendingCall::Error QRemoteObjectPendingCall::error()
    #      const
    self.assertAnswer(
        one.error(), QRemoteObjectPendingCall.Error.InvalidMessage)
    self.assertAnswer(
        other.error(), QRemoteObjectPendingCall.Error.InvalidMessage)

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectPendingCall::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_made(self) -> None:
    """What a new QRemoteObjectPendingCall answers."""
    one, other = self.one, self.other
    #  QRemoteObjectPendingCall::QRemoteObjectPendingCall()
    made = QRemoteObjectPendingCall()
    #  QRemoteObjectPendingCall::QRemoteObjectPendingCall(const
    #      QRemoteObjectPendingCall &other)
    made = QRemoteObjectPendingCall(other)
    made = QRemoteObjectPendingCall(one)

  def test_wait_for_finished(self) -> None:
    """What 'waitForFinished' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectPendingCall::waitForFinished(int timeout)
    self.assertAnswer(one.waitForFinished(2), False)
    self.assertAnswer(other.waitForFinished(3), False)
    self.assertAnswer(one.waitForFinished(5), False)
    self.assertAnswer(other.waitForFinished(7), False)
    self.assertAnswer(one.waitForFinished(), False)
