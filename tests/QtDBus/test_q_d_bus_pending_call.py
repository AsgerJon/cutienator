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
from cutienator.QtDBus import QDBusPendingReplyBase

from tests.charon_test import CharonTest


class TestQDBusPendingCall(CharonTest):
  """The functions of QDBusPendingCall."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusPendingReplyBase()
    self.other = QDBusPendingReplyBase()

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

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QDBusPendingCall::isFinished() const
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(other.isFinished(), True)

  def test_is_error(self) -> None:
    """What 'isError' answers."""
    one, other = self.one, self.other
    #  bool QDBusPendingCall::isError() const
    self.assertAnswer(one.isError(), True)
    self.assertAnswer(other.isError(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QDBusPendingCall::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QDBusError QDBusPendingCall::error() const
    given = one.error()
    self.assertIs(type(given), QDBusError)
    self.assertAnswer(given.type(), QDBusError.ErrorType.Disconnected)
    self.assertAnswer(
        given.name(), 'org.freedesktop.DBus.Error.Disconnected')
    self.assertAnswer(given.message(), 'Not connected to D-Bus server')
    self.assertAnswer(given.isValid(), True)
    given = other.error()
    self.assertIs(type(given), QDBusError)
    self.assertAnswer(given.type(), QDBusError.ErrorType.Disconnected)
    self.assertAnswer(
        given.name(), 'org.freedesktop.DBus.Error.Disconnected')
    self.assertAnswer(given.message(), 'Not connected to D-Bus server')
    self.assertAnswer(given.isValid(), True)

  def test_reply(self) -> None:
    """What 'reply' answers."""
    one, other = self.one, self.other
    #  QDBusMessage QDBusPendingCall::reply() const
    given = one.reply()
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(
        given.errorName(), 'org.freedesktop.DBus.Error.Disconnected')
    self.assertAnswer(given.errorMessage(), 'Not connected to D-Bus server')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)
    given = other.reply()
    self.assertIs(type(given), QDBusMessage)
    self.assertAnswer(
        given.errorName(), 'org.freedesktop.DBus.Error.Disconnected')
    self.assertAnswer(given.errorMessage(), 'Not connected to D-Bus server')
    self.assertAnswer(given.type(), QDBusMessage.MessageType.ErrorMessage)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusPendingCall::swap(QDBusPendingCall &other)
    one.swap(other)
    other.swap(one)

  def test_wait_for_finished(self) -> None:
    """What 'waitForFinished' answers."""
    one, other = self.one, self.other
    #  void QDBusPendingCall::waitForFinished()
    one.waitForFinished()
    other.waitForFinished()
