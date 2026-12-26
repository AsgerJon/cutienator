"""
TestEndsByName has a program write what Qt asks of a socket and of a server
that find one another by a name of this machine, and takes over sockets that
Python has opened. By hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import socket
import time
from typing import Any, List

from cutienator.QtCore import QCoreApplication, QIODevice
from cutienator.QtNetwork import QAbstractSocket, QLocalServer
from cutienator.QtNetwork import QLocalSocket

from tests.in_folder import InFolder
from tests.noted_test import NotedTest

BOTH = QIODevice.OpenModeFlag.ReadWrite
STATE = QLocalSocket.LocalSocketState
WAIT = 30000


class TestEndsByName(InFolder, NotedTest):
  """QLocalSocket and QLocalServer."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def server(self, kind: type = QLocalServer) -> QLocalServer:
    """Gives a server that listens, by a name nobody else has."""
    name = 'charon_ends_%d_%d' % (os.getpid(), time.monotonic_ns() % 10 ** 6)
    out = kind()
    self.assertTrue(out.listen(name), out.errorString())
    self.addCleanup(QLocalServer.removeServer, name)
    self.addCleanup(out.close)
    return out

  def join(self, *names: str) -> tuple:
    """Gives a socket of a program that notes the functions named, and the
    one Qt has made at the other end."""
    server = self.server()
    one = self.noting(QLocalSocket, 'open', *names)()
    one.setServerName(server.serverName())
    #  To open it is to go there.
    self.assertTrue(one.open(BOTH), one.errorString())
    self.assertNoted(one, 'open', BOTH, gives=True)
    self.assertTrue(one.waitForConnected(WAIT), one.errorString())
    self.until(server.hasPendingConnections)
    two = server.nextPendingConnection()
    self.addCleanup(two.abort)
    self.addCleanup(one.abort)
    self.held = server
    return one, two

  def test_words_come_through(self) -> None:
    """Each way to read and write ends in one of four functions."""
    one, two = self.join('readData', 'readLineData', 'skipData', 'writeData',
                         'waitForBytesWritten', 'isSequential', 'close')
    notes = type(one).notes
    self.assertTrue(one.isSequential())
    self.assertEqual(one.write(b'needle'), 6)
    self.assertNoted(one, 'writeData', b'needle', gives=6)
    if one.bytesToWrite():
      self.assertTrue(one.waitForBytesWritten(WAIT))
    self.assertEqual(one.bytesToWrite(), 0)
    self.assertFalse(one.waitForBytesWritten(1))
    self.until(lambda: two.bytesAvailable() == 6)
    self.assertEqual(bytes(two.readAll()), b'needle')
    two.write(b'one\ntwo\nthree')
    self.until(lambda: one.bytesAvailable() == 13)
    self.assertEqual(bytes(one.readLine()), b'one\n')
    self.assertEqual(one.skip(2), 2)
    self.assertEqual(bytes(one.readAll()), b'o\nthree')
    for name in ('readData', 'readLineData', 'skipData'):
      self.assertTrue([each for each in notes if each[0] == name], name)
    one.close()
    self.assertFalse(one.isOpen())
    self.until(lambda: two.state() == STATE.UnconnectedState)

  def test_left_to_write(self) -> None:
    """How much has not gone yet is up to the program too."""

    class Own(self.noting(QLocalSocket, 'bytesToWrite')):
      """Says one more than there is."""

      def bytesToWrite(self) -> int:
        """Says it."""
        return super().bytesToWrite() + 1

    one = Own()
    self.assertEqual(one.bytesToWrite(), 1)
    self.assertNoted(one, 'bytesToWrite', gives=0)

  def test_made_by_qt(self) -> None:
    """The socket Qt has made, asked by name for each of its functions."""
    one, two = self.join()
    self.assertTrue(two.isValid())
    self.assertTrue(two.isSequential())
    if os.name == 'posix':
      self.assertGreater(two.socketDescriptor(), 0)
    self.assertEqual(two.writeData(b'hay'), 3)
    #  Windows writes it at once, beside the program.
    if os.name == 'posix':
      self.assertEqual(two.bytesToWrite(), 3)
    if two.bytesToWrite():
      self.assertTrue(two.waitForBytesWritten(WAIT))
    self.assertEqual(two.bytesToWrite(), 0)
    self.until(lambda: one.bytesAvailable() == 3)
    self.assertEqual(bytes(one.readAll()), b'hay')
    one.write(b'needle\npin')
    self.until(lambda: two.bytesAvailable() == 10)
    room = bytearray(20)
    self.assertEqual(two.skipData(1), 1)
    self.assertEqual(two.readLineData(room, 20), 6)
    self.assertEqual(bytes(room[:6]), b'eedle\n')
    self.assertEqual(two.readData(room, 20), 3)
    self.assertEqual(bytes(room[:3]), b'pin')
    name = self.held.serverName()
    two.close()
    self.assertFalse(two.isValid())
    self.assertFalse(two.isOpen())
    two.setServerName(name)
    self.assertTrue(two.open(BOTH))
    self.assertTrue(two.waitForConnected(WAIT))
    self.until(self.held.hasPendingConnections)

  def test_socket_that_is_there(self) -> None:
    """One end of a pair Python has opened goes on as one of Qt."""
    if os.name == 'nt':
      self.skipTest('Windows has no pair of sockets of this kind')
    ours, theirs = socket.socketpair()
    self.addCleanup(ours.close)
    one, states = QLocalSocket(), []
    one.stateChanged.connect(states.append)
    self.assertFalse(one.isValid())
    self.assertEqual(one.socketDescriptor(), -1)
    number = theirs.detach()
    self.assertTrue(
        one.setSocketDescriptor(number, STATE.ConnectedState, BOTH))
    self.assertEqual(states, [STATE.ConnectedState])
    self.assertTrue(one.isValid())
    self.assertEqual(one.socketDescriptor(), number)
    ours.sendall(b'needle')
    self.until(lambda: one.bytesAvailable() == 6)
    self.assertEqual(bytes(one.readAll()), b'needle')

  def test_server_on_a_socket_that_is_there(self) -> None:
    """A socket of Python that listens goes on as a server of Qt."""
    if os.name == 'nt':
      self.skipTest('Python has no such socket on Windows')
    ours = socket.socket(socket.AF_UNIX)
    ours.bind('door')
    ours.listen(5)
    one, number = QLocalServer(), ours.detach()
    self.assertEqual(one.socketDescriptor(), -1)
    self.assertTrue(one.listen(number), one.errorString())
    self.addCleanup(one.close)
    self.assertTrue(one.isListening())
    self.assertEqual(one.socketDescriptor(), number)
    #  The name is the one it was given, from the folder it was in.
    self.assertEqual(one.fullServerName(), 'door')
    self.assertEqual(
        one.serverError(), QAbstractSocket.SocketError.UnknownSocketError)
    guest = socket.socket(socket.AF_UNIX)
    self.addCleanup(guest.close)
    guest.connect('door')
    self.until(one.hasPendingConnections)
    #  Where somebody listens already nobody else can.
    name = self.server().serverName()
    other = QLocalServer()
    self.assertFalse(other.listen(name))
    self.assertEqual(
        other.serverError(), QAbstractSocket.SocketError.AddressInUseError)

  def test_server_of_a_program(self) -> None:
    """A server that has a socket of the program take who comes."""

    class Door(self.noting(
        QLocalServer, 'incomingConnection', 'hasPendingConnections',
        'nextPendingConnection')):
      """Numbers those who come."""

      def incomingConnection(self, descriptor: int) -> None:
        """The first goes the way of Qt, the others are the program's."""
        self.come = getattr(self, 'come', [])  # type: List[Any]
        if not self.come:
          self.come.append(None)
          super().incomingConnection(descriptor)
          return
        one = QLocalSocket(self)
        one.setSocketDescriptor(descriptor)
        one.setObjectName('mine')
        self.come.append(one)
        self.addPendingConnection(one)

    server, held, found = self.server(Door), [], []
    self.assertFalse(server.hasPendingConnections())
    self.assertIsNone(server.nextPendingConnection())
    for number in range(2):
      one = QLocalSocket()
      one.connectToServer(server.serverName(), BOTH)
      held.append(one)
      self.until(server.hasPendingConnections)
      found.append(server.nextPendingConnection())
      self.assertFalse(server.hasPendingConnections())
      one.write(b'%d' % number)
      self.until(lambda: found[-1].bytesAvailable())
      self.assertEqual(bytes(found[-1].readAll()), b'%d' % number)
    self.assertEqual([each.objectName() for each in found], ['', 'mine'])
    self.assertIs(found[1], server.come[1])
