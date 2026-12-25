"""
TestSockets has two ends in this program speak with one another, on this
machine alone. By hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import socket
import time

from cutienator.QtCore import QCoreApplication, QIODevice, QVariant
from cutienator.QtNetwork import QAbstractSocket, QHostAddress
from cutienator.QtNetwork import QLocalServer, QLocalSocket
from cutienator.QtNetwork import QNetworkDatagram, QNetworkInterface
from cutienator.QtNetwork import QNetworkProxy, QTcpServer, QTcpSocket
from cutienator.QtNetwork import QUdpSocket

from tests.in_folder import InFolder

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
STATE = QAbstractSocket.SocketState
ERROR = QAbstractSocket.SocketError
#  Long enough for the slowest machine; none waits that long.
WAIT = 30000


class TestSockets(InFolder):
  """QTcpServer, QTcpSocket, QUdpSocket, QLocalServer, QLocalSocket and
  QNetworkInterface."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def join(self) -> tuple:
    """Gives a server, and the two ends of a connection to it."""
    server = QTcpServer()
    self.assertTrue(server.listen(HERE), server.errorString())
    one = QTcpSocket()
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one.connectToHost(HERE, server.serverPort())
    self.assertTrue(one.waitForConnected(WAIT), one.errorString())
    self.assertEqual(server.waitForNewConnection(WAIT), (True, False))
    return server, one, server.nextPendingConnection()

  def test_server(self) -> None:
    """What it is before, while and after it listens."""
    server, calls = QTcpServer(), []
    server.newConnection.connect(lambda: calls.append(1))
    self.assertFalse(server.isListening())
    self.assertEqual(server.serverPort(), 0)
    self.assertEqual(server.socketDescriptor(), -1)
    self.assertEqual(server.maxPendingConnections(), 30)
    server.setMaxPendingConnections(5)
    self.assertEqual(server.maxPendingConnections(), 5)
    server.setListenBacklogSize(7)
    self.assertEqual(server.listenBacklogSize(), 7)
    self.assertTrue(server.listen(HERE))
    self.assertTrue(server.isListening())
    self.assertEqual(server.serverAddress(), HERE)
    port = server.serverPort()
    self.assertGreater(port, 0)
    self.assertGreater(server.socketDescriptor(), 0)
    other = QTcpServer()
    self.assertFalse(other.listen(HERE, port))
    self.assertEqual(other.serverError(), ERROR.AddressInUseError)
    self.assertNotEqual(other.errorString(), '')
    self.assertFalse(server.hasPendingConnections())
    self.assertIsNone(server.nextPendingConnection())
    self.assertEqual(server.waitForNewConnection(1), (False, True))
    with socket.create_connection(('127.0.0.1', port), 30):
      self.assertEqual(server.waitForNewConnection(WAIT), (True, False))
      self.assertTrue(server.hasPendingConnections())
      self.assertEqual(calls, [1])
      self.assertIsInstance(server.nextPendingConnection(), QTcpSocket)
    server.close()
    self.assertFalse(server.isListening())

  def test_both_ways(self) -> None:
    """What one end writes the other one reads."""
    server, one, two = self.join()
    self.assertEqual(one.state(), STATE.ConnectedState)
    self.assertTrue(one.isValid())
    self.assertEqual(one.peerPort(), server.serverPort())
    self.assertEqual(one.peerAddress(), HERE)
    self.assertEqual(one.localPort(), two.peerPort())
    self.assertEqual(two.localAddress(), HERE)
    self.assertEqual(one.socketType(), QAbstractSocket.SocketType.TcpSocket)
    self.assertGreater(one.socketDescriptor(), 0)
    self.assertTrue(one.isSequential())
    self.assertEqual(one.write(b'one\ntwo\n'), 8)
    self.assertEqual(one.bytesToWrite(), 8)
    self.assertTrue(one.waitForBytesWritten(WAIT))
    self.assertEqual(one.bytesToWrite(), 0)
    self.assertTrue(two.waitForReadyRead(WAIT))
    self.assertEqual(two.bytesAvailable(), 8)
    self.assertTrue(two.canReadLine())
    self.assertEqual(bytes(two.readLine()), b'one\n')
    self.assertEqual(bytes(two.readAll()), b'two\n')
    two.write(b'back')
    self.assertTrue(two.flush())
    self.assertTrue(one.waitForReadyRead(WAIT))
    self.assertEqual(bytes(one.read(2)), b'ba')
    gone = []
    two.disconnected.connect(lambda: gone.append(1))
    one.disconnectFromHost()
    if one.state() != STATE.UnconnectedState:
      self.assertTrue(one.waitForDisconnected(WAIT))
    self.assertTrue(gone or two.waitForDisconnected(WAIT))
    self.assertEqual(gone, [1])
    self.assertEqual(two.state(), STATE.UnconnectedState)

  def test_states_and_options(self) -> None:
    """Every change is told, and options go to the system."""
    server, _, _ = self.join()
    one, states = QTcpSocket(), []
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.assertEqual(one.state(), STATE.UnconnectedState)
    one.stateChanged.connect(states.append)
    one.connectToHost('127.0.0.1', server.serverPort())
    self.assertTrue(one.waitForConnected(WAIT))
    self.assertEqual(states, [
        STATE.HostLookupState, STATE.ConnectingState, STATE.ConnectedState])
    self.assertEqual(one.peerName(), '127.0.0.1')
    option = QAbstractSocket.SocketOption.LowDelayOption
    one.setSocketOption(option, QVariant(1))
    self.assertEqual(one.socketOption(option).toInt()[0], 1)
    one.setReadBufferSize(100)
    self.assertEqual(one.readBufferSize(), 100)
    one.setProtocolTag('hay')
    self.assertEqual(one.protocolTag(), 'hay')
    mode = QAbstractSocket.PauseMode.PauseOnSslErrors
    one.setPauseMode(mode)
    self.assertEqual(one.pauseMode(), mode)
    one.abort()
    self.assertEqual(one.state(), STATE.UnconnectedState)

  def test_nobody_there(self) -> None:
    """A place where nothing listens."""
    server = QTcpServer()
    self.assertTrue(server.listen(HERE))
    port = server.serverPort()
    server.close()
    one, told = QTcpSocket(), []
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one.errorOccurred.connect(told.append)
    one.connectToHost(HERE, port)
    self.assertFalse(one.waitForConnected(WAIT))
    self.assertEqual(one.error(), ERROR.ConnectionRefusedError)
    self.assertEqual(told, [ERROR.ConnectionRefusedError])

  def test_descriptor_of_python(self) -> None:
    """A socket Python has opened goes on as one of Qt."""
    ours, theirs = socket.socketpair() if os.name != 'nt' else (None, None)
    if ours is None:
      self.skipTest('Windows has no pair of sockets of this kind')
    held = socket.create_server(('127.0.0.1', 0))
    out = socket.create_connection(held.getsockname(), 30)
    back, _ = held.accept()
    one = QTcpSocket()
    self.assertTrue(one.setSocketDescriptor(out.detach()))
    self.assertEqual(one.state(), STATE.ConnectedState)
    back.sendall(b'abc')
    self.assertTrue(one.waitForReadyRead(WAIT))
    self.assertEqual(bytes(one.readAll()), b'abc')
    for each in (held, back, ours, theirs):
      each.close()

  def test_datagrams(self) -> None:
    """One at a time, with the place each is from."""
    one, two = QUdpSocket(), QUdpSocket()
    for each in (one, two):
      each.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
      self.assertTrue(each.bind(HERE), each.errorString())
    self.assertFalse(two.hasPendingDatagrams())
    self.assertEqual(two.pendingDatagramSize(), -1)
    self.assertEqual(one.writeDatagram(b'abc', HERE, two.localPort()), 3)
    self.assertTrue(two.waitForReadyRead(WAIT))
    self.assertTrue(two.hasPendingDatagrams())
    self.assertEqual(two.pendingDatagramSize(), 3)
    got = two.receiveDatagram()
    self.assertEqual(bytes(got.data()), b'abc')
    self.assertEqual(got.senderPort(), one.localPort())
    self.assertEqual(two.writeDatagram(got.makeReply(b'back')), 4)
    self.assertTrue(one.waitForReadyRead(WAIT))
    room, host = bytearray(10), QHostAddress()
    self.assertEqual(
        one.readDatagram(room, 10, host), (4, two.localPort()))
    self.assertEqual(bytes(room[:4]), b'back')
    self.assertTrue(host.isEqual(HERE))
    self.assertEqual(one.writeDatagram(QNetworkDatagram(
        b'last', HERE, two.localPort())), 4)
    self.assertTrue(two.waitForReadyRead(WAIT))
    self.assertEqual(bytes(two.receiveDatagram(2).data()), b'la')

  def test_by_name(self) -> None:
    """Two ends by a name of this machine."""
    name = 'charon_%d_%d' % (os.getpid(), time.monotonic_ns() % 10**6)
    server = QLocalServer()
    self.assertFalse(server.isListening())
    option = QLocalServer.SocketOption.UserAccessOption
    server.setSocketOptions(option)
    self.assertEqual(server.socketOptions(), option)
    self.assertTrue(server.listen(name), server.errorString())
    self.addCleanup(QLocalServer.removeServer, name)
    self.assertTrue(server.isListening())
    self.assertEqual(server.serverName(), name)
    self.assertTrue(server.fullServerName().endswith(name))
    server.setMaxPendingConnections(3)
    self.assertEqual(server.maxPendingConnections(), 3)
    one, states = QLocalSocket(), []
    one.stateChanged.connect(states.append)
    one.setServerName(name)
    self.assertEqual(one.serverName(), name)
    one.connectToServer(QIODevice.OpenModeFlag.ReadWrite)
    self.assertTrue(one.waitForConnected(WAIT), one.errorString())
    kind = QLocalSocket.LocalSocketState
    self.assertEqual(states, [kind.ConnectingState, kind.ConnectedState])
    self.assertEqual(one.fullServerName(), server.fullServerName())
    self.assertEqual(server.waitForNewConnection(WAIT), (True, False))
    two = server.nextPendingConnection()
    self.assertIsInstance(two, QLocalSocket)
    self.assertFalse(server.hasPendingConnections())
    one.write(b'line\n')
    self.assertTrue(one.flush() or one.waitForBytesWritten(WAIT))
    self.assertTrue(two.waitForReadyRead(WAIT))
    self.assertTrue(two.canReadLine())
    self.assertEqual(two.bytesAvailable(), 5)
    self.assertEqual(bytes(two.readLine()), b'line\n')
    one.disconnectFromServer()
    self.assertTrue(two.state() == kind.UnconnectedState
                    or two.waitForDisconnected(WAIT))
    server.close()
    self.assertFalse(server.isListening())
    one.connectToServer(name)
    self.assertFalse(one.waitForConnected(1))
    self.assertEqual(
        one.error(), QLocalSocket.LocalSocketError.ServerNotFoundError)

  def test_interfaces(self) -> None:
    """The cards of the machine, as 'socket' numbers them."""
    known = dict(socket.if_nameindex())
    found = {each.index(): each.name()
             for each in QNetworkInterface.allInterfaces()}
    if os.name == 'posix':
      self.assertEqual(found, known)
    for number, name in found.items():
      one = QNetworkInterface.interfaceFromIndex(number)
      self.assertTrue(one.isValid())
      self.assertEqual(one.name(), name)
      self.assertEqual(
          QNetworkInterface.interfaceFromName(name).index(), number)
      self.assertEqual(
          QNetworkInterface.interfaceNameFromIndex(number), name)
      self.assertEqual(
          QNetworkInterface.interfaceIndexFromName(name), number)
    loops = [each for each in QNetworkInterface.allInterfaces()
             if each.flags() & QNetworkInterface.InterfaceFlag.IsLoopBack]
    self.assertTrue(loops)
    self.assertEqual(
        loops[0].type(), QNetworkInterface.InterfaceType.Loopback)
    self.assertFalse(QNetworkInterface().isValid())
