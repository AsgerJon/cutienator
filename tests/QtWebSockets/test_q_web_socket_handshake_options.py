"""
TestQWebSocketHandshakeOptions asks each function of
QWebSocketHandshakeOptions what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtWebSockets import QWebSocketHandshakeOptions

from tests.charon_test import CharonTest


class TestQWebSocketHandshakeOptions(CharonTest):
  """The functions of QWebSocketHandshakeOptions."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebSocketHandshakeOptions()
    self.other = QWebSocketHandshakeOptions()

  def test_subprotocols(self) -> None:
    """What 'subprotocols' answers."""
    one, other = self.one, self.other
    #  QStringList QWebSocketHandshakeOptions::subprotocols() const
    self.assertAnswer(one.subprotocols(), QStringList([]))
    self.assertAnswer(other.subprotocols(), QStringList([]))

  def test_set_subprotocols(self) -> None:
    """What 'setSubprotocols' answers."""
    one, other = self.one, self.other
    #  void QWebSocketHandshakeOptions::setSubprotocols(const QStringList
    #      &protocols)
    one.setSubprotocols(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.subprotocols(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSubprotocols(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.subprotocols(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QWebSocketHandshakeOptions &lhs, const
    #      QWebSocketHandshakeOptions &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWebSocketHandshakeOptions(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QWebSocketHandshakeOptions &lhs, const
    #      QWebSocketHandshakeOptions &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWebSocketHandshakeOptions(), False)

  def test_made(self) -> None:
    """What a new QWebSocketHandshakeOptions answers."""
    one, other = self.one, self.other
    #  QWebSocketHandshakeOptions::QWebSocketHandshakeOptions()
    made = QWebSocketHandshakeOptions()
    #  QWebSocketHandshakeOptions::QWebSocketHandshakeOptions(const
    #      QWebSocketHandshakeOptions &other)
    made = QWebSocketHandshakeOptions(other)
    made = QWebSocketHandshakeOptions(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebSocketHandshakeOptions::swap(QWebSocketHandshakeOptions
    #      &other)
    one.swap(other)
    other.swap(one)
