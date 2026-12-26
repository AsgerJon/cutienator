"""
TestQWebSocketCorsAuthenticator asks each function of
QWebSocketCorsAuthenticator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWebSockets import QWebSocketCorsAuthenticator

from tests.charon_test import CharonTest


class TestQWebSocketCorsAuthenticator(CharonTest):
  """The functions of QWebSocketCorsAuthenticator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebSocketCorsAuthenticator('Hello World')
    self.other = QWebSocketCorsAuthenticator('abcdefgh')

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QString QWebSocketCorsAuthenticator::origin() const
    self.assertAnswer(one.origin(), 'Hello World')
    self.assertAnswer(other.origin(), 'abcdefgh')

  def test_allowed(self) -> None:
    """What 'allowed' answers."""
    one, other = self.one, self.other
    #  bool QWebSocketCorsAuthenticator::allowed() const
    self.assertAnswer(one.allowed(), True)
    self.assertAnswer(other.allowed(), True)

  def test_set_allowed(self) -> None:
    """What 'setAllowed' answers."""
    one, other = self.one, self.other
    #  void QWebSocketCorsAuthenticator::setAllowed(bool allowed)
    one.setAllowed(True)
    other.setAllowed(False)
    self.assertAnswer(other.allowed(), False)

  def test_made(self) -> None:
    """What a new QWebSocketCorsAuthenticator answers."""
    one, other = self.one, self.other
    #  QWebSocketCorsAuthenticator::QWebSocketCorsAuthenticator(const QString
    #      &origin)
    made = QWebSocketCorsAuthenticator('Hello World')
    made = QWebSocketCorsAuthenticator('abcdefgh')
    self.assertAnswer(made.origin(), 'abcdefgh')
    #  QWebSocketCorsAuthenticator::QWebSocketCorsAuthenticator(const
    #      QWebSocketCorsAuthenticator &other)
    made = QWebSocketCorsAuthenticator(other)
    self.assertAnswer(made.origin(), 'abcdefgh')
    made = QWebSocketCorsAuthenticator(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebSocketCorsAuthenticator::swap(QWebSocketCorsAuthenticator
    #      &other)
    one.swap(other)
    self.assertAnswer(one.origin(), 'abcdefgh')
    other.swap(one)
