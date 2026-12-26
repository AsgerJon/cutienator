"""
TestSealedWebSockets has web sockets speak so that nobody else can read it.
By hand: Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from cutienator.QtCore import QStringList, QUrl
from cutienator.QtNetwork import QAbstractSocket, QNetworkProxy
from cutienator.QtNetwork import QNetworkRequest, QSslConfiguration
from cutienator.QtNetwork import QSslError
from cutienator.QtWebSockets import QWebSocket, QWebSocketHandshakeOptions
from cutienator.QtWebSockets import QWebSocketServer

from tests.sealed_test import HERE, SealedTest

STATE = QAbstractSocket.SocketState


class TestSealedWebSockets(SealedTest):
  """QWebSocketServer and QWebSocket, with a certificate."""

  def setUp(self) -> None:
    """A server that shows it."""
    super().setUp()
    mode = QWebSocketServer.SslMode.SecureMode
    self.server = QWebSocketServer('Charon', mode)
    self.server.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.assertEqual(self.server.secureMode(), mode)
    self.server.setSslConfiguration(self.shown())
    self.assertEqual(
        self.server.sslConfiguration().localCertificate(), self.certificate)
    self.server.setSupportedSubprotocols(QStringList(['hay', 'stack']))
    self.assertTrue(self.server.listen(HERE), self.server.errorString())
    self.addCleanup(self.server.close)
    self.url = QUrl(self.server.serverUrl())
    self.assertEqual(self.url.scheme(), 'wss')
    self.url.setPath('/a')

  def client(self) -> QWebSocket:
    """Gives one that goes straight there."""
    one = QWebSocket('https://here')
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    return one

  def other(self, one: QWebSocket) -> QWebSocket:
    """Waits until both ends are there, and gives the far one."""
    self.until(lambda: self.server.hasPendingConnections()
               and one.state() == STATE.ConnectedState)
    return self.server.nextPendingConnection()

  def test_open(self) -> None:
    """In each of the four ways, trusted."""
    options = QWebSocketHandshakeOptions()
    options.setSubprotocols(QStringList(['stack', 'other']))
    request = QNetworkRequest(self.url)
    for handed in ((self.url,), (request,), (self.url, options),
                   (request, options)):
      with self.subTest(handed=[type(each).__name__ for each in handed]):
        one = self.client()
        trusting = self.trusting()
        one.setSslConfiguration(trusting)
        self.assertEqual(
            [*one.sslConfiguration().caCertificates()], [self.certificate])
        errors = []
        one.sslErrors.connect(
            lambda found: (errors.extend(found), one.ignoreSslErrors()))
        one.open(*handed)
        two = self.other(one)
        #  The certificate is for a name, and the address is a number.
        self.assertEqual({each.error() for each in errors}, {
            QSslError.SslError.HostNameMismatch})
        self.assertEqual(one.requestUrl(), self.url)
        self.assertEqual(two.resourceName(), self.url.toString())
        self.assertEqual(two.origin(), 'https://here')
        self.assertEqual(one.peerAddress(), HERE)
        self.assertEqual(one.peerPort(), self.server.serverPort())
        self.assertEqual(one.peerName(), HERE.toString())
        self.assertEqual(
            one.subprotocol(), 'stack' if len(handed) > 1 else '')
        self.assertEqual(two.subprotocol(), one.subprotocol())
        heard = []
        two.textMessageReceived.connect(heard.append)
        two.binaryMessageReceived.connect(heard.append)
        self.assertEqual(one.sendTextMessage('nobody reads this'), 17)
        self.assertGreater(one.bytesToWrite(), 0)
        self.assertTrue(one.flush())
        self.assertEqual(one.sendBinaryMessage(b'\0\1'), 2)
        self.until(lambda: len(heard) == 2)
        self.assertEqual(heard[0], 'nobody reads this')
        self.assertEqual(bytes(heard[1]), b'\0\1')
        self.assertEqual(one.bytesToWrite(), 0)
        one.close()
        self.until(lambda: one.state() == STATE.UnconnectedState)

  def test_errors_known_before(self) -> None:
    """The program says which errors it takes, before they come."""
    one = self.client()
    one.ignoreSslErrors([
        QSslError(QSslError.SslError.SelfSignedCertificate,
                  self.certificate),
        QSslError(QSslError.SslError.HostNameMismatch, self.certificate)])
    one.open(self.url)
    self.other(one)

  def test_stopped_and_gone_on_with(self) -> None:
    """It stops at the first error, and goes on when it is told to."""
    one, errors = self.client(), []
    careful = QSslConfiguration.defaultConfiguration()
    careful.setHandshakeMustInterruptOnError(True)
    one.setSslConfiguration(careful)

    def look(error: QSslError) -> None:
      """Notes it, and goes on all the same."""
      errors.append(error.error())
      one.ignoreSslErrors()
      one.continueInterruptedHandshake()

    one.handshakeInterruptedOnError.connect(look)
    one.open(self.url)
    self.other(one)
    self.assertIn(QSslError.SslError.SelfSignedCertificate, errors)

  def test_rest(self) -> None:
    """One that rests when an error comes, and goes on."""
    one, gone = self.client(), []
    one.setPauseMode(QAbstractSocket.PauseModes.PauseOnSslErrors)
    self.assertEqual(
        one.pauseMode(), QAbstractSocket.PauseModes.PauseOnSslErrors)
    one.setReadBufferSize(4096)
    self.assertEqual(one.readBufferSize(), 4096)
    one.sslErrors.connect(lambda found: gone.append(len(found)))
    one.open(self.url)
    self.until(lambda: gone)
    self.assertNotEqual(one.state(), STATE.ConnectedState)
    one.ignoreSslErrors()
    one.resume()
    two = self.other(one)
    self.assertEqual(two.peerPort(), one.localPort())

  def test_ends_of_sizes(self) -> None:
    """How much one may say at once."""
    self.assertGreater(QWebSocket.maxIncomingFrameSize(), 1 << 20)
    self.assertGreater(QWebSocket.maxIncomingMessageSize(), 1 << 20)
    self.assertGreater(QWebSocket.maxOutgoingFrameSize(), 1 << 20)
