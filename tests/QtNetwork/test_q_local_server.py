"""
TestQLocalServer asks each function of QLocalServer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QLocalServer

from tests.charon_test import CharonTest


class TestQLocalServer(CharonTest):
  """The functions of QLocalServer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLocalServer()
    self.other = QLocalServer()

  def test_max_pending_connections(self) -> None:
    """What 'maxPendingConnections' answers."""
    one, other = self.one, self.other
    #  int QLocalServer::maxPendingConnections() const
    self.assertAnswer(one.maxPendingConnections(), 30)
    self.assertAnswer(other.maxPendingConnections(), 30)

  def test_listen_backlog_size(self) -> None:
    """What 'listenBacklogSize' answers."""
    one, other = self.one, self.other
    #  int QLocalServer::listenBacklogSize() const
    self.assertAnswer(one.listenBacklogSize(), 50)
    self.assertAnswer(other.listenBacklogSize(), 50)

  def test_socket_options(self) -> None:
    """What 'socketOptions' answers."""
    one, other = self.one, self.other
    #  SocketOptions QLocalServer::socketOptions() const
    self.assertAnswer(
        one.socketOptions(), QLocalServer.SocketOptions.NoOptions)
    self.assertAnswer(
        other.socketOptions(), QLocalServer.SocketOptions.NoOptions)

  def test_set_max_pending_connections(self) -> None:
    """What 'setMaxPendingConnections' answers."""
    one, other = self.one, self.other
    #  void QLocalServer::setMaxPendingConnections(int numConnections)
    one.setMaxPendingConnections(2)
    self.assertAnswer(one.maxPendingConnections(), 2)
    other.setMaxPendingConnections(3)
    self.assertAnswer(other.maxPendingConnections(), 3)

  def test_set_listen_backlog_size(self) -> None:
    """What 'setListenBacklogSize' answers."""
    one, other = self.one, self.other
    #  void QLocalServer::setListenBacklogSize(int size)
    one.setListenBacklogSize(2)
    self.assertAnswer(one.listenBacklogSize(), 2)
    other.setListenBacklogSize(3)
    self.assertAnswer(other.listenBacklogSize(), 3)

  def test_set_socket_options(self) -> None:
    """What 'setSocketOptions' answers."""
    one, other = self.one, self.other
    #  void QLocalServer::setSocketOptions(SocketOptions options)
    one.setSocketOptions(QLocalServer.SocketOptions.UserAccessOption)
    self.assertAnswer(
        one.socketOptions(), QLocalServer.SocketOptions.UserAccessOption)
    other.setSocketOptions(
        QLocalServer.SocketOptions.AbstractNamespaceOption)
    self.assertAnswer(
        other.socketOptions(),
        QLocalServer.SocketOptions.AbstractNamespaceOption)

  def test_made(self) -> None:
    """What a new QLocalServer answers."""
    #  QLocalServer::QLocalServer(QObject *parent)
    parent = QObject()
    made = QLocalServer(parent)
    parent2 = QObject()
    made = QLocalServer(parent2)
    made = QLocalServer()

  def test_new_connection(self) -> None:
    """What 'newConnection' answers."""
    one, other = self.one, self.other
    #  void QLocalServer::newConnection()
    self.assertEmits(one.newConnection, (), ())
    self.assertEmits(other.newConnection, (), ())

class TestQLocalServerOfQt(TestQLocalServer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
