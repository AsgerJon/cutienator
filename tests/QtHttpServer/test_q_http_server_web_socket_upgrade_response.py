"""
TestQHttpServerWebSocketUpgradeResponse asks each function of
QHttpServerWebSocketUpgradeResponse what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtHttpServer import QHttpServerWebSocketUpgradeResponse

from tests.charon_test import CharonTest


class TestQHttpServerWebSocketUpgradeResponse(CharonTest):
  """The functions of QHttpServerWebSocketUpgradeResponse."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpServerWebSocketUpgradeResponse.accept()
    self.other = QHttpServerWebSocketUpgradeResponse.accept()

  def test_accept(self) -> None:
    """What 'accept' answers."""
    #  QHttpServerWebSocketUpgradeResponse
    #      QHttpServerWebSocketUpgradeResponse::accept()
    given = QHttpServerWebSocketUpgradeResponse.accept()
    self.assertIs(type(given), QHttpServerWebSocketUpgradeResponse)
    self.assertAnswer(
        given.type(),
        QHttpServerWebSocketUpgradeResponse.ResponseType.Accept)
    self.assertAnswer(given.denyStatus(), 403)
    self.assertAnswer(given.denyMessage(), QByteArray(b'Forbidden'))

  def test_deny(self) -> None:
    """What 'deny' answers."""
    #  QHttpServerWebSocketUpgradeResponse
    #      QHttpServerWebSocketUpgradeResponse::deny()
    given = QHttpServerWebSocketUpgradeResponse.deny()
    self.assertIs(type(given), QHttpServerWebSocketUpgradeResponse)
    self.assertAnswer(
        given.type(), QHttpServerWebSocketUpgradeResponse.ResponseType.Deny)
    self.assertAnswer(given.denyStatus(), 403)
    self.assertAnswer(given.denyMessage(), QByteArray(b'Forbidden'))
    #  QHttpServerWebSocketUpgradeResponse
    #      QHttpServerWebSocketUpgradeResponse::deny(int status, QByteArray
    #      message)
    given = QHttpServerWebSocketUpgradeResponse.deny(
        2, QByteArray(b'Hello World'))
    self.assertIs(type(given), QHttpServerWebSocketUpgradeResponse)
    self.assertAnswer(
        given.type(), QHttpServerWebSocketUpgradeResponse.ResponseType.Deny)
    self.assertAnswer(given.denyStatus(), 2)
    self.assertAnswer(given.denyMessage(), QByteArray(b'Hello World'))
    given = QHttpServerWebSocketUpgradeResponse.deny(
        3, QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QHttpServerWebSocketUpgradeResponse)
    self.assertAnswer(
        given.type(), QHttpServerWebSocketUpgradeResponse.ResponseType.Deny)
    self.assertAnswer(given.denyStatus(), 3)
    self.assertAnswer(given.denyMessage(), QByteArray(b'abcdefgh'))

  def test_pass_to_next(self) -> None:
    """What 'passToNext' answers."""
    #  QHttpServerWebSocketUpgradeResponse
    #      QHttpServerWebSocketUpgradeResponse::passToNext()
    given = QHttpServerWebSocketUpgradeResponse.passToNext()
    self.assertIs(type(given), QHttpServerWebSocketUpgradeResponse)
    self.assertAnswer(
        given.type(),
        QHttpServerWebSocketUpgradeResponse.ResponseType.PassToNext)
    self.assertAnswer(given.denyStatus(), 403)
    self.assertAnswer(given.denyMessage(), QByteArray(b'Forbidden'))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ResponseType QHttpServerWebSocketUpgradeResponse::type() const
    self.assertAnswer(
        one.type(), QHttpServerWebSocketUpgradeResponse.ResponseType.Accept)
    self.assertAnswer(
        other.type(),
        QHttpServerWebSocketUpgradeResponse.ResponseType.Accept)

  def test_deny_status(self) -> None:
    """What 'denyStatus' answers."""
    one, other = self.one, self.other
    #  int QHttpServerWebSocketUpgradeResponse::denyStatus() const
    self.assertAnswer(one.denyStatus(), 403)
    self.assertAnswer(other.denyStatus(), 403)

  def test_deny_message(self) -> None:
    """What 'denyMessage' answers."""
    one, other = self.one, self.other
    #  const QByteArray &QHttpServerWebSocketUpgradeResponse::denyMessage()
    #      const
    self.assertAnswer(one.denyMessage(), QByteArray(b'Forbidden'))
    self.assertAnswer(other.denyMessage(), QByteArray(b'Forbidden'))

  def test_made(self) -> None:
    """What a new QHttpServerWebSocketUpgradeResponse answers."""
    one, other = self.one, self.other
    #  QHttpServerWebSocketUpgradeResponse::QHttpServerWebSocketUpgradeRespon
    #      se(const QHttpServerWebSocketUpgradeResponse &other)
    made = QHttpServerWebSocketUpgradeResponse(other)
    made = QHttpServerWebSocketUpgradeResponse(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHttpServerWebSocketUpgradeResponse::swap(
    #      QHttpServerWebSocketUpgradeResponse &other)
    one.swap(other)
    other.swap(one)
