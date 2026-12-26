"""
TestSocketsHandedOver has a server of web sockets take over sockets somebody
else has opened, turn a guest away, and send words under masks of a program.
By hand: Charon leaves what works on the network to it, and has no socket
and no generator to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import socket
from typing import Any

from cutienator.QtCore import QCoreApplication, QUrl
from cutienator.QtNetwork import QAbstractSocket, QAuthenticator
from cutienator.QtNetwork import QHostAddress, QNetworkProxy, QSslError
from cutienator.QtNetwork import QSslPreSharedKeyAuthenticator, QSslSocket
from cutienator.QtNetwork import QTcpServer, QTcpSocket
from cutienator.QtWebSockets import QMaskGenerator, QWebSocket
from cutienator.QtWebSockets import QWebSocketCorsAuthenticator
from cutienator.QtWebSockets import QWebSocketServer

from tests.noted_test import NotedTest

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
STATE = QAbstractSocket.SocketState
NONE = QNetworkProxy(QNetworkProxy.ProxyType.NoProxy)
SELF, OTHER = (QSslError.SslError.SelfSignedCertificate,
               QSslError.SslError.HostNameMismatch)


class Masks(QMaskGenerator):
  """Gives masks one after another."""

  def __init__(self) -> None:
    """None is given yet."""
    super().__init__()
    self.given = 0

  def seed(self) -> bool:
    """It needs no seed."""
    return True

  def nextMask(self) -> int:
    """Gives one."""
    self.given += 1
    return 0x01020304 * self.given


class TestSocketsHandedOver(NotedTest):
  """QWebSocketServer, QWebSocket and QMaskGenerator."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def server(self) -> QWebSocketServer:
    """Gives a server that does not listen yet."""
    out = QWebSocketServer(
        'Charon', QWebSocketServer.SslMode.NonSecureMode)
    out.setProxy(NONE)
    self.addCleanup(out.close)
    return out

  def client(self, port: int) -> QWebSocket:
    """Gives a socket that is on its way to a port of this machine."""
    out = QWebSocket('http://here')
    out.setProxy(NONE)
    out.open(QUrl('ws://127.0.0.1:%d/a' % port))
    self.addCleanup(out.abort)
    return out

  def assertHears(self, server: QWebSocketServer, one: QWebSocket) -> None:
    """Asserts that what one says comes to the server's socket for it."""
    self.until(lambda: server.hasPendingConnections()
               and one.state() == STATE.ConnectedState)
    two, heard = server.nextPendingConnection(), []
    two.textMessageReceived.connect(heard.append)
    one.sendTextMessage('needle')
    self.until(lambda: heard)
    self.assertEqual(heard, ['needle'])

  def test_listening_socket_that_is_there(self) -> None:
    """A socket of Python that listens goes on as a server of Qt."""
    for name in ('setSocketDescriptor', 'setNativeDescriptor'):
      with self.subTest(name=name):
        ours = socket.socket()
        ours.bind(('127.0.0.1', 0))
        ours.listen(5)
        port, number = ours.getsockname()[1], ours.detach()
        server = self.server()
        self.assertFalse(server.isListening())
        self.assertTrue(getattr(server, name)(number))
        self.assertTrue(server.isListening())
        self.assertEqual(
            (server.serverPort(), server.nativeDescriptor()), (port, number))
        self.assertHears(server, self.client(port))

  def test_guest_of_somebody_else(self) -> None:
    """Another server lets the guest in, and hands him over."""
    door, server = QTcpServer(), self.server()
    self.assertTrue(door.listen(HERE))
    self.addCleanup(door.close)
    one = self.client(door.serverPort())
    self.until(door.hasPendingConnections)
    server.handleConnection(door.nextPendingConnection())
    self.assertHears(server, one)
    self.assertFalse(server.isListening())

  def test_turned_away(self) -> None:
    """The server asks the program whether it lets one in from there."""
    server, asked, wrong = self.server(), [], []
    self.assertTrue(server.listen(HERE))

    def look(who: QWebSocketCorsAuthenticator) -> None:
      """Lets in the second one."""
      asked.append((who.origin(), who.allowed()))
      who.setAllowed(len(asked) == 2)

    server.originAuthenticationRequired.connect(look)
    one = self.client(server.serverPort())
    one.errorOccurred.connect(wrong.append)
    self.until(lambda: wrong)
    self.assertEqual(asked, [('http://here', True)])
    self.assertFalse(server.hasPendingConnections())
    self.assertHears(server, self.client(server.serverPort()))
    self.assertEqual(len(asked), 2)

  def test_masked(self) -> None:
    """What a client sends goes under a mask of the program, and comes out
    as it was."""
    server, masks = self.server(), Masks()
    self.assertTrue(server.listen(HERE))
    one = QWebSocket()
    one.setProxy(NONE)
    one.setMaskGenerator(masks)
    self.assertIs(one.maskGenerator(), masks)
    one.open(QUrl(server.serverUrl()))
    self.addCleanup(one.abort)
    before = masks.given
    self.assertHears(server, one)
    self.assertGreater(masks.given, before)

  def test_masks_of_qt(self) -> None:
    """The generator Qt has made for a socket gives another one each
    time."""
    one = QWebSocket()
    masks = one.maskGenerator()
    self.assertNotIsInstance(masks, Masks)
    self.assertIs(masks.seed(), True)
    found = [masks.nextMask() for _ in range(8)]
    self.assertGreater(len({*found}), 1)
    self.assertNotIn(0, found)

  def test_server_beneath(self) -> None:
    """The server Qt has made beneath, asked for each of its functions."""
    server = self.server()
    found = [each for each in server.children()
             if isinstance(each, QTcpServer)]
    self.assertEqual(len(found), 1)
    self.assertFalse(found[0].hasPendingConnections())
    self.assertIsNone(found[0].nextPendingConnection())
    door, come = socket.socket(), []
    self.addCleanup(door.close)
    door.bind(('127.0.0.1', 0))
    door.listen(5)
    door.setblocking(False)
    one = self.client(door.getsockname()[1])

    def look() -> bool:
      """Says whether the guest has come to the door."""
      try:
        come.append(door.accept()[0])
      except BlockingIOError:
        return False
      return True

    self.until(look)
    #  Let in below, the guest comes to the server of web sockets above.
    found[0].incomingConnection(come[0].detach())
    self.assertFalse(found[0].hasPendingConnections())
    self.assertHears(server, one)
    #  Where the one above does not hear of it, the guest waits below.
    other = self.client(door.getsockname()[1])
    self.until(look)
    found[0].blockSignals(True)
    found[0].incomingConnection(come[1].detach())
    self.assertTrue(found[0].hasPendingConnections())
    guest = found[0].nextPendingConnection()
    self.assertIsInstance(guest, QTcpSocket)
    self.assertFalse(found[0].hasPendingConnections())
    found[0].blockSignals(False)
    server.handleConnection(guest)
    self.assertHears(server, other)

  def assertErrorsTold(self, one: Any, name: str, *before: Any) -> None:
    """Asserts that a list of errors comes to who listens."""
    told = []

    def hear(*args: Any) -> None:
      """Notes the errors, and what came before them."""
      told.append(args[:-1] + tuple(each.error() for each in args[-1]))

    signal = getattr(one, name)
    signal.connect(hear)
    signal.emit(*before, [QSslError(SELF), QSslError(OTHER)])
    self.assertEqual(told, [before + (SELF, OTHER)])

  def test_told(self) -> None:
    """A signal comes to who listens with just what was told."""
    error, key = QSslError(SELF), QSslPreSharedKeyAuthenticator()
    for one in (QWebSocket(), self.server()):
      with self.subTest(one=type(one).__name__):
        self.assertTold(one, 'peerVerifyError', error)
        self.assertTold(one, 'handshakeInterruptedOnError', error)
        self.assertTold(one, 'preSharedKeyAuthenticationRequired', key)
        self.assertErrorsTold(one, 'sslErrors')
    one, who = QWebSocket(), QAuthenticator()
    self.assertTold(one, 'authenticationRequired', who)
    self.assertTold(one, 'proxyAuthenticationRequired', NONE, who)
    self.assertErrorsTold(
        self.server(), 'sslErrorsOccurred', QSslSocket())
    origin, told = QWebSocketCorsAuthenticator('http://hay'), []
    server = self.server()
    server.originAuthenticationRequired.connect(
        lambda each: told.append(each.origin()))
    server.originAuthenticationRequired.emit(origin)
    self.assertEqual(told, ['http://hay'])
