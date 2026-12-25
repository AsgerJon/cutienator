"""
TestWebSockets has a server and a client of web sockets in this program speak
with one another, on this machine alone. By hand: Charon leaves what works on
the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import time
from typing import Any, Callable

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QCoreApplication, QEventLoop, QUrl
from cutienator.QtNetwork import QAbstractSocket, QHostAddress
from cutienator.QtNetwork import QNetworkProxy, QNetworkRequest
from cutienator.QtWebSockets import QWebSocket, QWebSocketProtocol
from cutienator.QtWebSockets import QWebSocketServer

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
STATE = QAbstractSocket.SocketState
CODE = QWebSocketProtocol.CloseCode


class TestWebSockets(BaseTest):
  """QWebSocketServer and QWebSocket."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def until(self, isDone: Callable[[], Any]) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + 30
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)

  def setUp(self) -> None:
    """A server that listens."""
    mode = QWebSocketServer.SslMode.NonSecureMode
    self.server = QWebSocketServer('Charon', mode)
    self.server.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.assertEqual(self.server.secureMode(), mode)
    self.assertEqual(self.server.serverName(), 'Charon')
    self.assertFalse(self.server.isListening())
    self.assertTrue(self.server.listen(HERE), self.server.errorString())
    self.addCleanup(self.server.close)

  def join(self, path: str = '/a?b=c') -> tuple:
    """Gives the two ends of a connection."""
    one = QWebSocket('http://here')
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    url = self.server.serverUrl()
    request = QNetworkRequest(QUrl(url.toString() + path))
    request.setRawHeader(b'X-Word', b'hay')
    one.open(request)
    self.until(lambda: self.server.hasPendingConnections()
               and one.state() == STATE.ConnectedState)
    return one, self.server.nextPendingConnection()

  def test_server(self) -> None:
    """Where it listens, and how many it lets wait."""
    self.assertTrue(self.server.isListening())
    self.assertEqual(self.server.serverAddress(), HERE)
    port = self.server.serverPort()
    self.assertEqual(self.server.serverUrl().port(), port)
    self.assertEqual(self.server.serverUrl().scheme(), 'ws')
    self.assertGreater(self.server.socketDescriptor(), 0)
    self.server.setMaxPendingConnections(3)
    self.assertEqual(self.server.maxPendingConnections(), 3)
    self.server.setServerName('Other')
    self.assertEqual(self.server.serverName(), 'Other')
    self.server.setHandshakeTimeout(5000)
    self.assertEqual(self.server.handshakeTimeoutMS(), 5000)
    self.assertIsNone(self.server.nextPendingConnection())
    other = QWebSocketServer('b', QWebSocketServer.SslMode.NonSecureMode)
    self.assertFalse(other.listen(HERE, port))
    self.assertNotEqual(other.error(), CODE.CloseCodeNormal)
    self.assertNotEqual(other.errorString(), '')

  def test_both_ways(self) -> None:
    """Text, bytes, and a question whether the other one is there."""
    one, two = self.join()
    self.assertTrue(one.isValid())
    self.assertEqual(one.origin(), 'http://here')
    self.assertEqual(two.origin(), 'http://here')
    self.assertEqual(two.requestUrl().path(), '/a')
    self.assertEqual(two.requestUrl().query(), 'b=c')
    self.assertEqual(bytes(two.request().rawHeader('X-Word')), b'hay')
    self.assertEqual(one.peerPort(), self.server.serverPort())
    self.assertEqual(one.localPort(), two.peerPort())
    self.assertEqual(two.localAddress(), HERE)
    self.assertEqual(one.version(), QWebSocketProtocol.Version.Version13)
    texts, data, pongs, written = [], [], [], []
    two.textMessageReceived.connect(texts.append)
    two.binaryMessageReceived.connect(lambda got: data.append(bytes(got)))
    one.pong.connect(lambda took, got: pongs.append((took >= 0, bytes(got))))
    one.bytesWritten.connect(written.append)
    self.assertEqual(one.sendTextMessage('h\u00e4 \u20ac'), 7)
    self.assertEqual(one.sendBinaryMessage(QByteArray(b'\x00\xff')), 2)
    one.ping(QByteArray(b'there?'))
    self.until(lambda: texts and data and pongs)
    self.assertEqual(texts, ['h\u00e4 \u20ac'])
    self.assertEqual(data, [b'\x00\xff'])
    self.assertEqual(pongs, [(True, b'there?')])
    self.assertGreater(sum(written), 9)
    back = []
    one.textMessageReceived.connect(back.append)
    two.sendTextMessage('back')
    self.until(lambda: back)
    self.assertEqual(back, ['back'])

  def test_sizes(self) -> None:
    """How long one message may be."""
    one, two = self.join()
    one.setOutgoingFrameSize(1000)
    self.assertEqual(one.outgoingFrameSize(), 1000)
    two.setMaxAllowedIncomingMessageSize(5000)
    self.assertEqual(two.maxAllowedIncomingMessageSize(), 5000)
    two.setMaxAllowedIncomingFrameSize(4000)
    self.assertEqual(two.maxAllowedIncomingFrameSize(), 4000)
    got, frames = [], []
    two.textMessageReceived.connect(got.append)
    two.textFrameReceived.connect(
        lambda text, isLast: frames.append((len(text), isLast)))
    one.sendTextMessage('x' * 2500)
    self.until(lambda: got)
    self.assertEqual(got, ['x' * 2500])
    self.assertEqual(frames, [(1000, False), (1000, False), (500, True)])
    gone = []
    two.disconnected.connect(lambda: gone.append(1))
    one.sendTextMessage('x' * 6000)
    self.until(lambda: gone)
    self.assertEqual(two.closeCode(), CODE.CloseCodeTooMuchData)

  def test_closed(self) -> None:
    """With a number and a word, which the other one hears."""
    one, two = self.join()
    states, gone = [], []
    one.stateChanged.connect(states.append)
    two.disconnected.connect(lambda: gone.append(1))
    one.close(CODE.CloseCodeGoingAway, 'enough')
    self.until(lambda: gone and one.state() == STATE.UnconnectedState)
    self.assertEqual(two.closeCode(), CODE.CloseCodeGoingAway)
    self.assertEqual(two.closeReason(), 'enough')
    self.assertEqual(states, [STATE.ClosingState, STATE.UnconnectedState])
    self.assertFalse(two.isValid())

  def test_nobody_there(self) -> None:
    """A place where nothing listens."""
    url = self.server.serverUrl()
    self.server.close()
    self.assertFalse(self.server.isListening())
    one, told = QWebSocket(), []
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one.errorOccurred.connect(told.append)
    one.open(url)
    self.until(lambda: told)
    kind = QAbstractSocket.SocketError.ConnectionRefusedError
    self.assertEqual(told, [kind])
    self.assertEqual(one.error(), kind)
    self.assertNotEqual(one.errorString(), '')

  def test_waits(self) -> None:
    """The server lets nobody in for a while."""
    self.server.pauseAccepting()
    one, seen = QWebSocket(), []
    one.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    self.server.newConnection.connect(lambda: seen.append(1))
    one.open(self.server.serverUrl())
    end = time.monotonic() + .1
    self.until(lambda: time.monotonic() > end)
    self.assertEqual(seen, [])
    self.server.resumeAccepting()
    self.until(lambda: seen)
    one.abort()
    self.assertEqual(one.state(), STATE.UnconnectedState)

  def test_function_and_signal_of_one_name(self) -> None:
    """'error' is asked, connected to and emitted (the ledger's P327)."""
    kind = QAbstractSocket.SocketError
    one, told, on = QWebSocket(), [], []
    self.assertEqual(one.error(), kind.UnknownSocketError)
    one.error.connect(told.append)
    one.error.emit(kind.HostNotFoundError)
    self.assertEqual(told, [kind.HostNotFoundError])
    one.error(kind.NetworkError)
    self.assertEqual(told[1:], [kind.NetworkError])
    one.errorOccurred.connect(one.error)
    one.error.connect(on.append)
    one.errorOccurred.emit(kind.SslInternalError)
    self.assertEqual(on, [kind.SslInternalError])
    with self.assertRaises(TypeError):
      one.connected()

  def test_function_and_signal_in_a_class_of_a_program(self) -> None:
    """A class built on the one of Qt has both as well."""

    class Mine(QWebSocket):
      """Asks for the error itself."""

      def why(self) -> QAbstractSocket.SocketError:
        """Gives what the function says."""
        return self.error()

    kind, told = QAbstractSocket.SocketError, []
    one = Mine()
    self.assertEqual(one.why(), kind.UnknownSocketError)
    one.error.connect(told.append)
    one.error.emit(kind.NetworkError)
    self.assertEqual(told, [kind.NetworkError])
