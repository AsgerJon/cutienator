"""
TestQWebSocket asks each function of QWebSocket what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtNetwork import QAbstractSocket, QNetworkProxy, QSsl
from cutienator.QtNetwork import QSslConfiguration
from cutienator.QtWebSockets import QWebSocket, QWebSocketProtocol

from tests.charon_test import CharonTest


class TestQWebSocket(CharonTest):
  """The functions of QWebSocket."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebSocket()
    self.other = QWebSocket()

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::error(QAbstractSocket::SocketError error)
    self.assertEmits(
        one.error[QAbstractSocket.SocketError],
        (QAbstractSocket.SocketError.RemoteHostClosedError,),
        (QAbstractSocket.SocketError.RemoteHostClosedError,))
    self.assertEmits(
        other.error[QAbstractSocket.SocketError],
        (QAbstractSocket.SocketError.UnknownSocketError,),
        (QAbstractSocket.SocketError.UnknownSocketError,))

  def test_pause_mode(self) -> None:
    """What 'pauseMode' answers."""
    one, other = self.one, self.other
    #  QAbstractSocket::PauseModes QWebSocket::pauseMode() const
    self.assertAnswer(one.pauseMode(), QAbstractSocket.PauseModes.PauseNever)
    self.assertAnswer(
        other.pauseMode(), QAbstractSocket.PauseModes.PauseNever)

  def test_proxy(self) -> None:
    """What 'proxy' answers."""
    one, other = self.one, self.other
    #  QNetworkProxy QWebSocket::proxy() const
    given = one.proxy()
    self.assertIs(type(given), QNetworkProxy)
    given = other.proxy()
    self.assertIs(type(given), QNetworkProxy)

  def test_read_buffer_size(self) -> None:
    """What 'readBufferSize' answers."""
    one, other = self.one, self.other
    #  qint64 QWebSocket::readBufferSize() const
    self.assertAnswer(one.readBufferSize(), 0)
    self.assertAnswer(other.readBufferSize(), 0)

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QWebSocket::sslConfiguration() const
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

  def test_max_allowed_incoming_frame_size(self) -> None:
    """What 'maxAllowedIncomingFrameSize' answers."""
    one, other = self.one, self.other
    #  quint64 QWebSocket::maxAllowedIncomingFrameSize() const
    self.assertAnswer(one.maxAllowedIncomingFrameSize(), 2147483646)
    self.assertAnswer(other.maxAllowedIncomingFrameSize(), 2147483646)

  def test_max_allowed_incoming_message_size(self) -> None:
    """What 'maxAllowedIncomingMessageSize' answers."""
    one, other = self.one, self.other
    #  quint64 QWebSocket::maxAllowedIncomingMessageSize() const
    self.assertAnswer(one.maxAllowedIncomingMessageSize(), 2147483646)
    self.assertAnswer(other.maxAllowedIncomingMessageSize(), 2147483646)

  def test_outgoing_frame_size(self) -> None:
    """What 'outgoingFrameSize' answers."""
    one, other = self.one, self.other
    #  quint64 QWebSocket::outgoingFrameSize() const
    self.assertAnswer(one.outgoingFrameSize(), 524288)
    self.assertAnswer(other.outgoingFrameSize(), 524288)

  def test_set_proxy(self) -> None:
    """What 'setProxy' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setProxy(const QNetworkProxy &networkProxy)
    one.setProxy(
        QNetworkProxy(
            QNetworkProxy.ProxyType.Socks5Proxy,
            'Hello World',
            2,
            'abcdefgh',
            'x=1; y=2'))
    other.setProxy(QNetworkProxy())

  def test_set_read_buffer_size(self) -> None:
    """What 'setReadBufferSize' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setReadBufferSize(qint64 size)
    one.setReadBufferSize(2)
    self.assertAnswer(one.readBufferSize(), 2)
    other.setReadBufferSize(3)
    self.assertAnswer(other.readBufferSize(), 3)

  def test_set_pause_mode(self) -> None:
    """What 'setPauseMode' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setPauseMode(QAbstractSocket::PauseModes pauseMode)
    one.setPauseMode(QAbstractSocket.PauseModes.PauseOnSslErrors)
    other.setPauseMode(QAbstractSocket.PauseModes.PauseOnSslErrors)

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setSslConfiguration(const QSslConfiguration
    #      &sslConfiguration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_set_max_allowed_incoming_frame_size(self) -> None:
    """What 'setMaxAllowedIncomingFrameSize' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setMaxAllowedIncomingFrameSize(quint64
    #      maxAllowedIncomingFrameSize)
    one.setMaxAllowedIncomingFrameSize(2)
    self.assertAnswer(one.maxAllowedIncomingFrameSize(), 2)
    other.setMaxAllowedIncomingFrameSize(3)
    self.assertAnswer(other.maxAllowedIncomingFrameSize(), 3)

  def test_set_max_allowed_incoming_message_size(self) -> None:
    """What 'setMaxAllowedIncomingMessageSize' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setMaxAllowedIncomingMessageSize(quint64
    #      maxAllowedIncomingMessageSize)
    one.setMaxAllowedIncomingMessageSize(2)
    self.assertAnswer(one.maxAllowedIncomingMessageSize(), 2)
    other.setMaxAllowedIncomingMessageSize(3)
    self.assertAnswer(other.maxAllowedIncomingMessageSize(), 3)

  def test_set_outgoing_frame_size(self) -> None:
    """What 'setOutgoingFrameSize' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::setOutgoingFrameSize(quint64 outgoingFrameSize)
    one.setOutgoingFrameSize(2)
    self.assertAnswer(one.outgoingFrameSize(), 2)
    other.setOutgoingFrameSize(3)
    self.assertAnswer(other.outgoingFrameSize(), 3)

  def test_made(self) -> None:
    """What a new QWebSocket answers."""
    #  QWebSocket::QWebSocket(const QString &origin,
    #      QWebSocketProtocol::Version version, QObject *parent)
    parent = QObject()
    made = QWebSocket(
        'Hello World', QWebSocketProtocol.Version.VersionUnknown, parent)
    parent2 = QObject()
    made = QWebSocket(
        'abcdefgh', QWebSocketProtocol.Version.VersionLatest, parent2)
    made = QWebSocket()
    made = QWebSocket('Hello World')
    made = QWebSocket(
        'Hello World', QWebSocketProtocol.Version.VersionUnknown)

  def test_about_to_close(self) -> None:
    """What 'aboutToClose' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::aboutToClose()
    self.assertEmits(one.aboutToClose, (), ())
    self.assertEmits(other.aboutToClose, (), ())

  def test_connected(self) -> None:
    """What 'connected' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::connected()
    self.assertEmits(one.connected, (), ())
    self.assertEmits(other.connected, (), ())

  def test_disconnected(self) -> None:
    """What 'disconnected' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::disconnected()
    self.assertEmits(one.disconnected, (), ())
    self.assertEmits(other.disconnected, (), ())

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::stateChanged(QAbstractSocket::SocketState state)
    self.assertEmits(
        one.stateChanged,
        (QAbstractSocket.SocketState.HostLookupState,),
        (QAbstractSocket.SocketState.HostLookupState,))
    self.assertEmits(
        other.stateChanged,
        (QAbstractSocket.SocketState.ClosingState,),
        (QAbstractSocket.SocketState.ClosingState,))

  def test_read_channel_finished(self) -> None:
    """What 'readChannelFinished' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::readChannelFinished()
    self.assertEmits(one.readChannelFinished, (), ())
    self.assertEmits(other.readChannelFinished, (), ())

  def test_text_frame_received(self) -> None:
    """What 'textFrameReceived' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::textFrameReceived(const QString &frame, bool
    #      isLastFrame)
    self.assertEmits(
        one.textFrameReceived, ('Hello World', True), ('Hello World', True))
    self.assertEmits(
        other.textFrameReceived, ('abcdefgh', False), ('abcdefgh', False))

  def test_binary_frame_received(self) -> None:
    """What 'binaryFrameReceived' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::binaryFrameReceived(const QByteArray &frame, bool
    #      isLastFrame)
    self.assertEmits(
        one.binaryFrameReceived,
        (QByteArray(b'Hello World'), True),
        (QByteArray(b'Hello World'), True))
    self.assertEmits(
        other.binaryFrameReceived,
        (QByteArray(b'abcdefgh'), False),
        (QByteArray(b'abcdefgh'), False))

  def test_text_message_received(self) -> None:
    """What 'textMessageReceived' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::textMessageReceived(const QString &message)
    self.assertEmits(
        one.textMessageReceived, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textMessageReceived, ('abcdefgh',), ('abcdefgh',))

  def test_binary_message_received(self) -> None:
    """What 'binaryMessageReceived' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::binaryMessageReceived(const QByteArray &message)
    self.assertEmits(
        one.binaryMessageReceived,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.binaryMessageReceived,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::errorOccurred(QAbstractSocket::SocketError error)
    self.assertEmits(
        one.errorOccurred,
        (QAbstractSocket.SocketError.RemoteHostClosedError,),
        (QAbstractSocket.SocketError.RemoteHostClosedError,))
    self.assertEmits(
        other.errorOccurred,
        (QAbstractSocket.SocketError.UnknownSocketError,),
        (QAbstractSocket.SocketError.UnknownSocketError,))

  def test_pong(self) -> None:
    """What 'pong' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::pong(quint64 elapsedTime, const QByteArray &payload)
    self.assertEmits(
        one.pong,
        (2, QByteArray(b'Hello World')),
        (2, QByteArray(b'Hello World')))
    self.assertEmits(
        other.pong,
        (3, QByteArray(b'abcdefgh')),
        (3, QByteArray(b'abcdefgh')))

  def test_bytes_written(self) -> None:
    """What 'bytesWritten' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::bytesWritten(qint64 bytes)
    self.assertEmits(one.bytesWritten, (2,), (2,))
    self.assertEmits(other.bytesWritten, (3,), (3,))

  def test_alert_sent(self) -> None:
    """What 'alertSent' answers."""
    one, other = self.one, self.other
    #  void QWebSocket::alertSent(QSsl::AlertLevel level, QSsl::AlertType
    #      type, const QString &description)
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
    #  void QWebSocket::alertReceived(QSsl::AlertLevel level, QSsl::AlertType
    #      type, const QString &description)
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
