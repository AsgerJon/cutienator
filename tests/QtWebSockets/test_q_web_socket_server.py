"""
TestQWebSocketServer asks each function of QWebSocketServer what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtNetwork import QAbstractSocket, QNetworkProxy, QSsl
from cutienator.QtNetwork import QSslConfiguration
from cutienator.QtWebSockets import QWebSocketProtocol, QWebSocketServer

from tests.charon_test import CharonTest


class TestQWebSocketServer(CharonTest):
  """The functions of QWebSocketServer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebSocketServer(
        'Hello World', QWebSocketServer.SslMode.NonSecureMode)
    self.other = QWebSocketServer(
        'abcdefgh', QWebSocketServer.SslMode.NonSecureMode)

  def test_max_pending_connections(self) -> None:
    """What 'maxPendingConnections' answers."""
    one, other = self.one, self.other
    #  int QWebSocketServer::maxPendingConnections() const
    self.assertAnswer(one.maxPendingConnections(), 30)
    self.assertAnswer(other.maxPendingConnections(), 30)

  def test_handshake_timeout(self) -> None:
    """What 'handshakeTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QWebSocketServer::handshakeTimeout() const
    self.assertAnswer(one.handshakeTimeout(), 10000)
    self.assertAnswer(other.handshakeTimeout(), 10000)

  def test_native_descriptor(self) -> None:
    """What 'nativeDescriptor' answers."""
    one, other = self.one, self.other
    #  qintptr QWebSocketServer::nativeDescriptor() const
    self.assertAnswer(one.nativeDescriptor(), -1)
    self.assertAnswer(other.nativeDescriptor(), -1)

  def test_server_name(self) -> None:
    """What 'serverName' answers."""
    one, other = self.one, self.other
    #  QString QWebSocketServer::serverName() const
    self.assertAnswer(one.serverName(), 'Hello World')
    self.assertAnswer(other.serverName(), 'abcdefgh')

  def test_supported_subprotocols(self) -> None:
    """What 'supportedSubprotocols' answers."""
    one, other = self.one, self.other
    #  QStringList QWebSocketServer::supportedSubprotocols() const
    self.assertAnswer(one.supportedSubprotocols(), QStringList([]))
    self.assertAnswer(other.supportedSubprotocols(), QStringList([]))

  def test_proxy(self) -> None:
    """What 'proxy' answers."""
    one, other = self.one, self.other
    #  QNetworkProxy QWebSocketServer::proxy() const
    given = one.proxy()
    self.assertIs(type(given), QNetworkProxy)
    given = other.proxy()
    self.assertIs(type(given), QNetworkProxy)

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QWebSocketServer::sslConfiguration() const
    given = one.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)
    given = other.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)

  def test_set_max_pending_connections(self) -> None:
    """What 'setMaxPendingConnections' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::setMaxPendingConnections(int numConnections)
    one.setMaxPendingConnections(2)
    self.assertAnswer(one.maxPendingConnections(), 2)
    other.setMaxPendingConnections(3)
    self.assertAnswer(other.maxPendingConnections(), 3)

  def test_set_handshake_timeout(self) -> None:
    """What 'setHandshakeTimeout' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::setHandshakeTimeout(std::chrono::milliseconds
    #      msec)
    one.setHandshakeTimeout(2)
    self.assertAnswer(one.handshakeTimeout(), 2)
    other.setHandshakeTimeout(3)
    self.assertAnswer(other.handshakeTimeout(), 3)

  def test_set_server_name(self) -> None:
    """What 'setServerName' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::setServerName(const QString &serverName)
    one.setServerName('Hello World')
    other.setServerName('abcdefgh')

  def test_set_supported_subprotocols(self) -> None:
    """What 'setSupportedSubprotocols' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::setSupportedSubprotocols(const QStringList
    #      &protocols)
    one.setSupportedSubprotocols(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.supportedSubprotocols(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSupportedSubprotocols(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.supportedSubprotocols(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_proxy(self) -> None:
    """What 'setProxy' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::setProxy(const QNetworkProxy &networkProxy)
    one.setProxy(
        QNetworkProxy(
            QNetworkProxy.ProxyType.Socks5Proxy,
            'Hello World',
            2,
            'abcdefgh',
            'x=1; y=2'))
    other.setProxy(QNetworkProxy())

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::setSslConfiguration(const QSslConfiguration
    #      &sslConfiguration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_made(self) -> None:
    """What a new QWebSocketServer answers."""
    #  QWebSocketServer::QWebSocketServer(const QString &serverName, SslMode
    #      secureMode, QObject *parent)
    parent = QObject()
    made = QWebSocketServer(
        'Hello World', QWebSocketServer.SslMode.NonSecureMode, parent)
    parent2 = QObject()
    made = QWebSocketServer(
        'abcdefgh', QWebSocketServer.SslMode.NonSecureMode, parent2)
    self.assertAnswer(made.serverName(), 'abcdefgh')
    made = QWebSocketServer(
        'Hello World', QWebSocketServer.SslMode.NonSecureMode)

  def test_accept_error(self) -> None:
    """What 'acceptError' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::acceptError(QAbstractSocket::SocketError
    #      socketError)
    self.assertEmits(
        one.acceptError,
        (QAbstractSocket.SocketError.RemoteHostClosedError,),
        (QAbstractSocket.SocketError.RemoteHostClosedError,))
    self.assertEmits(
        other.acceptError,
        (QAbstractSocket.SocketError.UnknownSocketError,),
        (QAbstractSocket.SocketError.UnknownSocketError,))

  def test_server_error(self) -> None:
    """What 'serverError' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::serverError(QWebSocketProtocol::CloseCode
    #      closeCode)
    self.assertEmits(
        one.serverError,
        (QWebSocketProtocol.CloseCode.CloseCodeNormal,),
        (QWebSocketProtocol.CloseCode.CloseCodeNormal,))
    self.assertEmits(
        other.serverError,
        (QWebSocketProtocol.CloseCode.CloseCodeTlsHandshakeFailed,),
        (QWebSocketProtocol.CloseCode.CloseCodeTlsHandshakeFailed,))

  def test_new_connection(self) -> None:
    """What 'newConnection' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::newConnection()
    self.assertEmits(one.newConnection, (), ())
    self.assertEmits(other.newConnection, (), ())

  def test_alert_sent(self) -> None:
    """What 'alertSent' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::alertSent(QSsl::AlertLevel level,
    #      QSsl::AlertType type, const QString &description)
    self.assertEmits(
        one.alertSent,
        (
            QSsl.AlertLevel.Fatal,
            QSsl.AlertType.UnexpectedMessage,
            'Hello World'),
        (
            QSsl.AlertLevel.Fatal,
            QSsl.AlertType.UnexpectedMessage,
            'Hello World'))
    self.assertEmits(
        other.alertSent,
        (
            QSsl.AlertLevel.Unknown,
            QSsl.AlertType.UnknownAlertMessage,
            'abcdefgh'),
        (
            QSsl.AlertLevel.Unknown,
            QSsl.AlertType.UnknownAlertMessage,
            'abcdefgh'))

  def test_alert_received(self) -> None:
    """What 'alertReceived' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::alertReceived(QSsl::AlertLevel level,
    #      QSsl::AlertType type, const QString &description)
    self.assertEmits(
        one.alertReceived,
        (
            QSsl.AlertLevel.Fatal,
            QSsl.AlertType.UnexpectedMessage,
            'Hello World'),
        (
            QSsl.AlertLevel.Fatal,
            QSsl.AlertType.UnexpectedMessage,
            'Hello World'))
    self.assertEmits(
        other.alertReceived,
        (
            QSsl.AlertLevel.Unknown,
            QSsl.AlertType.UnknownAlertMessage,
            'abcdefgh'),
        (
            QSsl.AlertLevel.Unknown,
            QSsl.AlertType.UnknownAlertMessage,
            'abcdefgh'))

  def test_closed(self) -> None:
    """What 'closed' answers."""
    one, other = self.one, self.other
    #  void QWebSocketServer::closed()
    self.assertEmits(one.closed, (), ())
    self.assertEmits(other.closed, (), ())

class TestQWebSocketServerOfQt(TestQWebSocketServer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
