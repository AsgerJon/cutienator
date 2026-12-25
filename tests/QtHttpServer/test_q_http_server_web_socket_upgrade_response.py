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
