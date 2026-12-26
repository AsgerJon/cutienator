"""
TestQLocalSocket asks each function of QLocalSocket what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QLocalSocket

from tests.charon_test import CharonTest


class TestQLocalSocket(CharonTest):
  """The functions of QLocalSocket."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLocalSocket()
    self.other = QLocalSocket()

  def test_server_name(self) -> None:
    """What 'serverName' answers."""
    one, other = self.one, self.other
    #  QString QLocalSocket::serverName() const
    self.assertAnswer(one.serverName(), '')
    self.assertAnswer(other.serverName(), '')

  def test_read_buffer_size(self) -> None:
    """What 'readBufferSize' answers."""
    one, other = self.one, self.other
    #  qint64 QLocalSocket::readBufferSize() const
    self.assertAnswer(one.readBufferSize(), 0)
    self.assertAnswer(other.readBufferSize(), 0)

  def test_socket_options(self) -> None:
    """What 'socketOptions' answers."""
    one, other = self.one, self.other
    #  SocketOptions QLocalSocket::socketOptions() const
    self.assertAnswer(
        one.socketOptions(), QLocalSocket.SocketOptions.NoOptions)
    self.assertAnswer(
        other.socketOptions(), QLocalSocket.SocketOptions.NoOptions)

  def test_set_server_name(self) -> None:
    """What 'setServerName' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::setServerName(const QString &name)
    one.setServerName('Hello World')
    self.assertAnswer(one.serverName(), 'Hello World')
    other.setServerName('abcdefgh')
    self.assertAnswer(other.serverName(), 'abcdefgh')

  def test_set_read_buffer_size(self) -> None:
    """What 'setReadBufferSize' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::setReadBufferSize(qint64 size)
    one.setReadBufferSize(2)
    self.assertAnswer(one.readBufferSize(), 2)
    other.setReadBufferSize(3)
    self.assertAnswer(other.readBufferSize(), 3)

  def test_set_socket_options(self) -> None:
    """What 'setSocketOptions' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::setSocketOptions(SocketOptions option)
    one.setSocketOptions(QLocalSocket.SocketOptions.AbstractNamespaceOption)
    self.assertAnswer(
        one.socketOptions(),
        QLocalSocket.SocketOptions.AbstractNamespaceOption)
    other.setSocketOptions(
        QLocalSocket.SocketOptions.AbstractNamespaceOption)
    self.assertAnswer(
        other.socketOptions(),
        QLocalSocket.SocketOptions.AbstractNamespaceOption)

  def test_made(self) -> None:
    """What a new QLocalSocket answers."""
    #  QLocalSocket::QLocalSocket(QObject *parent)
    parent = QObject()
    made = QLocalSocket(parent)
    parent2 = QObject()
    made = QLocalSocket(parent2)
    made = QLocalSocket()

  def test_connected(self) -> None:
    """What 'connected' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::connected()
    self.assertEmits(one.connected, (), ())
    self.assertEmits(other.connected, (), ())

  def test_disconnected(self) -> None:
    """What 'disconnected' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::disconnected()
    self.assertEmits(one.disconnected, (), ())
    self.assertEmits(other.disconnected, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::errorOccurred(QLocalSocket::LocalSocketError
    #      socketError)
    self.assertEmits(
        one.errorOccurred,
        (QLocalSocket.LocalSocketError.PeerClosedError,),
        (QLocalSocket.LocalSocketError.PeerClosedError,))
    self.assertEmits(
        other.errorOccurred,
        (QLocalSocket.LocalSocketError.OperationError,),
        (QLocalSocket.LocalSocketError.OperationError,))

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QLocalSocket::stateChanged(QLocalSocket::LocalSocketState
    #      socketState)
    self.assertEmits(
        one.stateChanged,
        (QLocalSocket.LocalSocketState.ConnectingState,),
        (QLocalSocket.LocalSocketState.ConnectingState,))
    self.assertEmits(
        other.stateChanged,
        (QLocalSocket.LocalSocketState.ClosingState,),
        (QLocalSocket.LocalSocketState.ClosingState,))

class TestQLocalSocketOfQt(TestQLocalSocket):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
