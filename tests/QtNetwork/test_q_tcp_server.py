"""
TestQTcpServer asks each function of QTcpServer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QAbstractSocket, QNetworkProxy, QTcpServer

from tests.charon_test import CharonTest


class TestQTcpServer(CharonTest):
  """The functions of QTcpServer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTcpServer()
    self.other = QTcpServer()

  def test_max_pending_connections(self) -> None:
    """What 'maxPendingConnections' answers."""
    one, other = self.one, self.other
    #  int QTcpServer::maxPendingConnections() const
    self.assertAnswer(one.maxPendingConnections(), 30)
    self.assertAnswer(other.maxPendingConnections(), 30)

  def test_listen_backlog_size(self) -> None:
    """What 'listenBacklogSize' answers."""
    one, other = self.one, self.other
    #  int QTcpServer::listenBacklogSize() const
    self.assertAnswer(one.listenBacklogSize(), 50)
    self.assertAnswer(other.listenBacklogSize(), 50)

  def test_proxy(self) -> None:
    """What 'proxy' answers."""
    one, other = self.one, self.other
    #  QNetworkProxy QTcpServer::proxy() const
    given = one.proxy()
    self.assertIs(type(given), QNetworkProxy)
    given = other.proxy()
    self.assertIs(type(given), QNetworkProxy)

  def test_set_max_pending_connections(self) -> None:
    """What 'setMaxPendingConnections' answers."""
    one, other = self.one, self.other
    #  void QTcpServer::setMaxPendingConnections(int numConnections)
    one.setMaxPendingConnections(2)
    self.assertAnswer(one.maxPendingConnections(), 2)
    other.setMaxPendingConnections(3)
    self.assertAnswer(other.maxPendingConnections(), 3)

  def test_set_listen_backlog_size(self) -> None:
    """What 'setListenBacklogSize' answers."""
    one, other = self.one, self.other
    #  void QTcpServer::setListenBacklogSize(int size)
    one.setListenBacklogSize(2)
    self.assertAnswer(one.listenBacklogSize(), 2)
    other.setListenBacklogSize(3)
    self.assertAnswer(other.listenBacklogSize(), 3)

  def test_set_proxy(self) -> None:
    """What 'setProxy' answers."""
    one, other = self.one, self.other
    #  void QTcpServer::setProxy(const QNetworkProxy &networkProxy)
    one.setProxy(
        QNetworkProxy(
            QNetworkProxy.ProxyType.Socks5Proxy,
            'Hello World',
            2,
            'abcdefgh',
            'x=1; y=2'))
    other.setProxy(QNetworkProxy())

  def test_made(self) -> None:
    """What a new QTcpServer answers."""
    #  QTcpServer::QTcpServer(QObject *parent)
    parent = QObject()
    made = QTcpServer(parent)
    parent2 = QObject()
    made = QTcpServer(parent2)
    made = QTcpServer()

  def test_new_connection(self) -> None:
    """What 'newConnection' answers."""
    one, other = self.one, self.other
    #  void QTcpServer::newConnection()
    self.assertEmits(one.newConnection, (), ())
    self.assertEmits(other.newConnection, (), ())

  def test_accept_error(self) -> None:
    """What 'acceptError' answers."""
    one, other = self.one, self.other
    #  void QTcpServer::acceptError(QAbstractSocket::SocketError socketError)
    self.assertEmits(
        one.acceptError,
        (QAbstractSocket.SocketError.RemoteHostClosedError,),
        (QAbstractSocket.SocketError.RemoteHostClosedError,))
    self.assertEmits(
        other.acceptError,
        (QAbstractSocket.SocketError.UnknownSocketError,),
        (QAbstractSocket.SocketError.UnknownSocketError,))

class TestQTcpServerOfQt(TestQTcpServer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
