"""
TestSealedByHand hands a server that seals a connection somebody else has
taken, by its number: from there on nobody else can read what is said. By
hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import List

from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QNetworkProxy, QSslServer, QSslSocket
from cutienator.QtNetwork import QTcpServer

from tests.charon_test import CharonTest
from tests.sealed_test import HERE, NAME, SealedTest


class Door(QTcpServer):
  """Lets connections in, and has others see to them."""

  def __init__(self) -> None:
    """Nobody came yet."""
    super().__init__()
    self.came = []  # type: List[int]

  def incomingConnection(self, descriptor: int) -> None:
    """Keeps the number."""
    self.came.append(descriptor)


class TestSealedByHand(SealedTest, CharonTest):
  """QSslServer."""

  def test_handed_in(self) -> None:
    """The server does its part of the greeting, and gives the socket once
    all is sealed."""
    door, server, begun = Door(), QSslServer(), []
    self.takeForQts(server)
    server.setSslConfiguration(self.shown())
    server.startedEncryptionHandshake.connect(begun.append)
    self.assertTrue(door.listen(HERE), door.errorString())
    self.addCleanup(door.close)
    one = QSslSocket()
    self.addCleanup(one.abort)
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one.setSslConfiguration(self.trusting())
    one.connectToHostEncrypted('127.0.0.1', door.serverPort(), NAME)
    self.until(lambda: door.came)
    self.assertEqual(begun, [])
    server.incomingConnection(door.came[0])
    self.assertFalse(server.hasPendingConnections())
    self.until(lambda: one.isEncrypted() and server.hasPendingConnections())
    two = server.nextPendingConnection()
    self.assertIs(two, begun[0])
    self.assertTrue(two.isEncrypted())
    self.assertEqual(two.socketDescriptor(), door.came[0])
    one.write(QByteArray(b'needle'))
    self.until(lambda: two.bytesAvailable() == 6)
    self.assertEqual(bytes(two.readAll()), b'needle')
