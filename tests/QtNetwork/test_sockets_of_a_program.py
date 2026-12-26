"""
TestSocketsOfAProgram has a program write what Qt asks of a socket and of a
server, note each call and hand it on, and asks the sockets Qt itself makes
for who has come. By hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import socket
from typing import Any, List

from cutienator.QtCore import QByteArray, QCoreApplication, QIODevice
from cutienator.QtCore import QVariant
from cutienator.QtNetwork import QAbstractSocket, QAuthenticator
from cutienator.QtNetwork import QHostAddress, QNetworkInterface
from cutienator.QtNetwork import QNetworkProxy, QTcpServer, QTcpSocket
from cutienator.QtNetwork import QUdpSocket

from tests.noted_test import NotedTest

LOCAL = QHostAddress.SpecialAddress.LocalHost
HERE = QHostAddress(LOCAL)
STATE, ERROR = QAbstractSocket.SocketState, QAbstractSocket.SocketError
KIND, LAYER = (QAbstractSocket.SocketType,
               QAbstractSocket.NetworkLayerProtocol)
BIND, LOW = (QAbstractSocket.BindFlag,
             QAbstractSocket.SocketOption.LowDelayOption)
BOTH = QIODevice.OpenModeFlag.ReadWrite
NONE = QNetworkProxy(QNetworkProxy.ProxyType.NoProxy)
WAIT = 30000


class TestSocketsOfAProgram(NotedTest):
  """QAbstractSocket, QTcpSocket, QUdpSocket and QTcpServer."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def server(self, kind: type = QTcpServer) -> QTcpServer:
    """Gives a server that listens on this machine."""
    out = kind()
    out.setProxy(NONE)
    self.assertTrue(out.listen(HERE), out.errorString())
    self.addCleanup(out.close)
    return out

  def join(self, *names: str, isBare: bool = False) -> tuple:
    """Gives a server, a socket of a program that notes the functions named
    and has gone there, and the socket Qt has made at the other end. A bare
    one is built on the class of all sockets, and keeps nothing back."""
    server = self.server()
    if isBare:
      one = self.noting(QAbstractSocket, *names)(KIND.TcpSocket, None)
    else:
      one = self.noting(QTcpSocket, *names)()
    one.setProxy(NONE)
    one.connectToHost(HERE, server.serverPort())
    self.assertTrue(one.waitForConnected(WAIT), one.errorString())
    self.assertEqual(server.waitForNewConnection(WAIT), (True, False))
    two = server.nextPendingConnection()
    self.addCleanup(two.abort)
    self.addCleanup(one.abort)
    return server, one, two

  def test_words_come_through(self) -> None:
    """Each way to read and write ends in one of four functions."""
    _, one, two = self.join(
        'readData', 'readLineData', 'skipData', 'writeData', isBare=True)
    self.assertEqual(one.write(b'hay'), 3)
    #  It keeps nothing back to write it later.
    self.assertEqual(one.bytesToWrite(), 0)
    self.until(lambda: two.bytesAvailable() == 3)
    self.assertEqual(bytes(two.readAll()), b'hay')
    notes = type(one).notes
    self.assertEqual(one.write(b'needle'), 6)
    self.assertNoted(one, 'writeData', b'needle', gives=6)
    self.until(lambda: two.bytesAvailable() == 6)
    self.assertEqual(bytes(two.readAll()), b'needle')
    two.write(b'one\ntwo\nthree')
    self.until(lambda: one.bytesAvailable() == 13)
    self.assertEqual(bytes(one.readLine()), b'one\n')
    self.assertEqual(one.skip(2), 2)
    self.assertEqual(bytes(one.read(4)), b'o\nth')
    #  What Qt has read ahead it gives itself, and then asks for more.
    del notes[:]
    self.assertEqual(bytes(one.readAll()), b'ree')
    self.assertEqual(bytes(one.read(4)), b'')
    self.assertNoted(one, 'readData', 'memoryview', 4, gives=0)
    self.assertEqual(one.skip(3), 0)
    self.assertNoted(one, 'skipData', 3, gives=0)
    self.assertEqual(bytes(one.readLine(10)), b'')
    self.assertTrue([each for each in notes if each[0] == 'readLineData'])

  def test_as_one_that_does_not_wait(self) -> None:
    """Straight from the machine, with nothing read ahead."""
    server, one = self.server(), self.noting(
        QTcpSocket, 'readData', 'writeData', 'skipData')()
    one.setProxy(NONE)
    one.connectToHost(
        HERE, server.serverPort(), BOTH | QIODevice.OpenModeFlag.Unbuffered)
    self.until(server.hasPendingConnections)
    two = server.nextPendingConnection()
    two.write(b'needle')
    self.assertTrue(two.waitForBytesWritten(WAIT))
    self.assertTrue(one.waitForReadyRead(WAIT))
    self.assertEqual(bytes(one.read(3)), b'nee')
    self.assertEqual([note[2] for note in type(one).notes
                      if note[0] == 'readData'], [3])
    one.abort()

  def test_goes_there_and_leaves(self) -> None:
    """Qt goes by the one function that takes a name, and closes by the one
    that parts."""
    server, one, two = self.join(
        'connectToHost', 'disconnectFromHost', 'close', 'isSequential',
        'bytesToWrite', 'waitForConnected', 'waitForBytesWritten',
        'socketDescriptor', 'setReadBufferSize', 'setSocketOption',
        'socketOption')
    self.assertNoted(one, 'connectToHost', '127.0.0.1', server.serverPort(),
                     BOTH, LAYER.AnyIPProtocol)
    self.assertGreater(one.socketDescriptor(), 0)
    if os.name == 'posix':
      with socket.socket(fileno=os.dup(one.socketDescriptor())) as same:
        self.assertEqual(same.getsockname()[1], one.localPort())
    self.assertTrue(one.isSequential())
    one.setReadBufferSize(3)
    self.assertEqual(one.readBufferSize(), 3)
    one.setSocketOption(LOW, QVariant(1))
    self.assertNoted(one, 'setSocketOption', LOW, 1)
    self.assertEqual(one.socketOption(LOW).value(), 1)
    one.write(b'needle')
    self.assertEqual(one.bytesToWrite(), 6)
    self.assertTrue(one.waitForBytesWritten(WAIT))
    self.assertFalse(one.waitForBytesWritten(1))
    self.assertEqual(one.bytesToWrite(), 0)
    del type(one).notes[:]
    one.abort()
    self.assertEqual(
        [note[0] for note in type(one).notes if note[0] in (
            'close', 'disconnectFromHost')], ['disconnectFromHost', 'close'])
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.until(lambda: two.state() == STATE.UnconnectedState)

  def test_that_never_stopped(self) -> None:
    """Only a sealed socket ever stops, and is told to go on by 'resume';
    see 'test_sealed_made_by_qt'. Any other goes on as it did."""
    _, one, two = self.join('resume')
    told = []
    one.readyRead.connect(lambda: told.append(1))
    one.resume()
    self.assertNoted(one, 'resume')
    two.write(b'hay')
    self.until(lambda: told)
    self.assertEqual(bytes(one.readAll()), b'hay')

  def test_place_of_its_own(self) -> None:
    """Every way to take a place ends in the one that takes an address."""
    one = self.noting(QAbstractSocket, 'bind')(KIND.UdpSocket, None)
    one.setProxy(NONE)
    self.assertTrue(one.bind(0, BIND.ShareAddress))
    self.assertNoted(
        one, 'bind', 'QHostAddress', 0, BIND.ShareAddress, gives=True)
    self.assertEqual(one.state(), STATE.BoundState)
    self.assertGreater(one.localPort(), 0)
    self.assertTrue(one.localAddress().isEqual(
        QHostAddress(QHostAddress.SpecialAddress.Any)))
    one.abort()
    for kind in (QTcpSocket, QUdpSocket):
      with self.subTest(kind=kind.__name__):
        other = kind()
        other.setProxy(NONE)
        self.assertTrue(
            other.bind(LOCAL, 0, BIND.DefaultForPlatform))
        self.assertEqual(other.localAddress(), HERE)
        self.assertGreater(other.localPort(), 0)
        other.abort()

  def test_what_a_class_says_of_itself(self) -> None:
    """A socket of a program that is none of the machine: all it has is
    what the program says."""
    one, states, wrong = QAbstractSocket(KIND.UnknownSocketType, None), (
        []), []
    one.stateChanged.connect(states.append)
    one.errorOccurred.connect(wrong.append)
    for name, value in (
        ('LocalPort', 11), ('LocalAddress', HERE), ('PeerPort', 22),
        ('PeerAddress', QHostAddress('10.0.0.5')), ('PeerName', 'hay')):
      getattr(one, 'set' + name)(value)
    self.assertEqual(
        (one.localPort(), one.localAddress(), one.peerPort(),
         one.peerAddress(), one.peerName()),
        (11, HERE, 22, QHostAddress('10.0.0.5'), 'hay'))
    one.setSocketState(STATE.ConnectedState)
    self.assertEqual(one.state(), STATE.ConnectedState)
    one.setSocketError(ERROR.RemoteHostClosedError)
    self.assertEqual(one.error(), ERROR.RemoteHostClosedError)
    #  Neither tells anybody: that too is left to the program.
    self.assertEqual((states, wrong), ([], []))
    one.setSocketState(STATE.UnconnectedState)
    way = QNetworkProxy(QNetworkProxy.ProxyType.Socks5Proxy, '127.0.0.1', 9)
    one.setProxy(way)
    self.assertEqual((one.proxy().type(), one.proxy().port()),
                     (QNetworkProxy.ProxyType.Socks5Proxy, 9))

  def test_told(self) -> None:
    """A signal comes to who listens with just what was told."""
    one, key = QTcpSocket(), QAuthenticator()
    for name, args in (
        ('hostFound', ()), ('connected', ()), ('disconnected', ()),
        ('stateChanged', (STATE.ClosingState,)),
        ('errorOccurred', (ERROR.NetworkError,)),
        ('proxyAuthenticationRequired', (NONE, key))):
      with self.subTest(name=name):
        self.assertTold(one, name, *args)

  def made_by_qt(self) -> tuple:
    """Gives the socket Qt has made for one that has come, and that one, a
    socket of Python."""
    server = self.server()
    out = socket.create_connection(('127.0.0.1', server.serverPort()), 30)
    self.addCleanup(out.close)
    self.until(server.hasPendingConnections)
    one = server.nextPendingConnection()
    self.addCleanup(one.abort)
    self.assertEqual(type(one).__name__, 'QTcpSocket')
    return server, one, out

  def test_made_by_qt(self) -> None:
    """The socket Qt has made, asked by name for each of its functions."""
    _, one, out = self.made_by_qt()
    self.assertTrue(one.isSequential())
    self.assertGreater(one.socketDescriptor(), 0)
    if os.name == 'posix':
      with socket.socket(fileno=os.dup(one.socketDescriptor())) as same:
        self.assertEqual(same.getpeername(), out.getsockname())
    one.setSocketOption(LOW, QVariant(1))
    self.assertEqual(one.socketOption(LOW).value(), 1)
    one.setReadBufferSize(4)
    self.assertEqual(one.readBufferSize(), 4)
    out.sendall(b'needle')
    self.until(lambda: one.bytesAvailable() == 4)
    self.assertEqual(bytes(one.readAll()), b'need')
    one.setReadBufferSize(0)
    self.until(lambda: one.bytesAvailable() == 2)
    self.assertEqual(bytes(one.readAll()), b'le')
    self.assertEqual(one.writeData(b'hay'), 3)
    self.assertEqual(one.bytesToWrite(), 3)
    self.assertTrue(one.waitForBytesWritten(WAIT))
    self.assertEqual(one.bytesToWrite(), 0)
    self.assertEqual(out.recv(10), b'hay')
    room = bytearray(5)
    self.assertEqual(one.readData(room, 5), 0)
    self.assertEqual(one.readLineData(room, 5), 0)
    self.assertEqual(one.skipData(5), 0)
    one.resume()
    self.assertTrue(one.waitForConnected(1))
    one.disconnectFromHost()
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.assertEqual(out.recv(10), b'')
    #  While it was joined there was nothing: now there never will be.
    self.assertEqual(one.readData(room, 5), -1)
    self.assertEqual(one.readLineData(room, 5), -1)
    self.assertEqual(one.skipData(5), -1)
    self.assertFalse(one.waitForConnected(1))
    one.close()
    self.assertFalse(one.isOpen())

  def test_made_by_qt_used_anew(self) -> None:
    """The same socket, closed, goes somewhere else."""
    _, one, _ = self.made_by_qt()
    one.close()
    server = self.server()
    self.assertTrue(one.bind(HERE, 0, BIND.DefaultForPlatform))
    port = one.localPort()
    one.connectToHost('127.0.0.1', server.serverPort(), BOTH,
                      LAYER.IPv4Protocol)
    self.assertTrue(one.waitForConnected(WAIT), one.errorString())
    self.until(server.hasPendingConnections)
    self.assertEqual(server.nextPendingConnection().peerPort(), port)
    one.abort()
    ours = socket.create_connection(('127.0.0.1', server.serverPort()), 30)
    name = ours.getsockname()[1]
    self.assertTrue(one.setSocketDescriptor(ours.detach()))
    self.assertEqual((one.state(), one.localPort()),
                     (STATE.ConnectedState, name))

  def test_server_of_a_program(self) -> None:
    """A server that has a socket of the program take who comes."""

    class Door(self.noting(
        QTcpServer, 'incomingConnection', 'hasPendingConnections',
        'nextPendingConnection')):
      """Numbers those who come."""

      def incomingConnection(self, descriptor: int) -> None:
        """The first goes the way of Qt, the others are the program's."""
        self.come = getattr(self, 'come', [])  # type: List[Any]
        if not self.come:
          self.come.append(None)
          super().incomingConnection(descriptor)
          return
        one = QTcpSocket(self)
        self.isTaken = one.setSocketDescriptor(descriptor)
        one.setObjectName('mine')
        self.come.append(one)
        self.addPendingConnection(one)

    server, held, found = self.server(Door), [], []
    self.assertFalse(server.hasPendingConnections())
    self.assertIsNone(server.nextPendingConnection())
    for number in range(2):
      held.append(socket.create_connection(
          ('127.0.0.1', server.serverPort()), 30))
      self.addCleanup(held[-1].close)
      self.until(server.hasPendingConnections)
      found.append(server.nextPendingConnection())
      self.assertFalse(server.hasPendingConnections())
      self.assertEqual(
          found[-1].peerPort(), held[-1].getsockname()[1])
    self.assertEqual([each.objectName() for each in found], ['', 'mine'])
    self.assertIs(found[1], server.come[1])
    self.assertIs(server.isTaken, True)
    self.assertNoted(server, 'hasPendingConnections', gives=True)

  def test_server_on_a_socket_that_is_there(self) -> None:
    """A socket of Python that listens goes on as a server of Qt."""
    ours = socket.socket()
    ours.bind(('127.0.0.1', 0))
    ours.listen(5)
    port = ours.getsockname()[1]
    one = QTcpServer()
    self.assertTrue(one.setSocketDescriptor(ours.detach()))
    self.addCleanup(one.close)
    self.assertTrue(one.isListening())
    self.assertEqual((one.serverPort(), one.serverAddress()), (port, HERE))
    #  It listens already.
    self.assertFalse(one.setSocketDescriptor(one.socketDescriptor()))
    with socket.create_connection(('127.0.0.1', port), 30):
      self.until(one.hasPendingConnections)

  def test_to_many_at_once(self) -> None:
    """What is sent to a group comes to all who have joined it, here on the
    card of this machine alone."""
    loops = [each for each in QNetworkInterface.allInterfaces()
             if each.flags() & QNetworkInterface.InterfaceFlag.IsLoopBack
             and each.flags() & QNetworkInterface.InterfaceFlag.IsUp]
    self.assertTrue(loops)
    loop, group = loops[0], QHostAddress('239.255.77.7')
    one, two = QUdpSocket(), QUdpSocket()
    for each in (one, two):
      each.setProxy(NONE)
    self.assertTrue(two.bind(
        QHostAddress(QHostAddress.SpecialAddress.AnyIPv4), 0,
        BIND.ShareAddress))
    self.assertTrue(one.bind(LOCAL, 0, BIND.DefaultForPlatform))
    self.assertTrue(two.joinMulticastGroup(group, loop), two.errorString())
    one.setMulticastInterface(loop)
    self.assertEqual(one.multicastInterface().index(), loop.index())
    self.assertEqual(one.writeDatagram(b'needle', group, two.localPort()), 6)
    self.until(two.hasPendingDatagrams)
    self.assertEqual(bytes(two.receiveDatagram().data()), b'needle')
    self.assertEqual(
        one.writeDatagram(QByteArray(b'hay'), group, two.localPort()), 3)
    self.until(two.hasPendingDatagrams)
    self.assertEqual(bytes(two.receiveDatagram().data()), b'hay')
    self.assertTrue(two.leaveMulticastGroup(group, loop))
    #  It has left, and cannot leave once more.
    self.assertFalse(two.leaveMulticastGroup(group, loop))
    self.assertFalse(two.joinMulticastGroup(HERE))
    self.assertFalse(two.leaveMulticastGroup(group))
    #  With no card named the machine takes one, if it has a way out.
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as other:
      try:
        other.setsockopt(
            socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP,
            socket.inet_aton('239.255.77.7') + socket.inet_aton('0.0.0.0'))
        isOut = True
      except OSError:
        isOut = False
    self.assertIs(two.joinMulticastGroup(group), isOut)
    self.assertIs(two.leaveMulticastGroup(group), isOut)
