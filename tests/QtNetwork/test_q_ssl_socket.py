"""
TestQSslSocket asks each function of QSslSocket what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject
from cutienator.QtNetwork import QSsl, QSslCertificate, QSslConfiguration
from cutienator.QtNetwork import QSslKey, QSslSocket

from tests.charon_test import CharonTest


class TestQSslSocket(CharonTest):
  """The functions of QSslSocket."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslSocket()
    self.other = QSslSocket()

  def test_protocol(self) -> None:
    """What 'protocol' answers."""
    one, other = self.one, self.other
    #  QSsl::SslProtocol QSslSocket::protocol() const
    self.assertAnswer(one.protocol(), QSsl.SslProtocol.SecureProtocols)
    self.assertAnswer(other.protocol(), QSsl.SslProtocol.SecureProtocols)

  def test_peer_verify_mode(self) -> None:
    """What 'peerVerifyMode' answers."""
    one, other = self.one, self.other
    #  QSslSocket::PeerVerifyMode QSslSocket::peerVerifyMode() const
    self.assertAnswer(
        one.peerVerifyMode(), QSslSocket.PeerVerifyMode.AutoVerifyPeer)
    self.assertAnswer(
        other.peerVerifyMode(), QSslSocket.PeerVerifyMode.AutoVerifyPeer)

  def test_peer_verify_depth(self) -> None:
    """What 'peerVerifyDepth' answers."""
    one, other = self.one, self.other
    #  int QSslSocket::peerVerifyDepth() const
    self.assertAnswer(one.peerVerifyDepth(), 0)
    self.assertAnswer(other.peerVerifyDepth(), 0)

  def test_peer_verify_name(self) -> None:
    """What 'peerVerifyName' answers."""
    one, other = self.one, self.other
    #  QString QSslSocket::peerVerifyName() const
    self.assertAnswer(one.peerVerifyName(), '')
    self.assertAnswer(other.peerVerifyName(), '')

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QSslSocket::sslConfiguration() const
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

  def test_local_certificate_chain(self) -> None:
    """What 'localCertificateChain' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate> QSslSocket::localCertificateChain() const
    self.assertEqual(len(one.localCertificateChain()), 0)
    self.assertEqual(len(other.localCertificateChain()), 0)

  def test_local_certificate(self) -> None:
    """What 'localCertificate' answers."""
    one, other = self.one, self.other
    #  QSslCertificate QSslSocket::localCertificate() const
    given = one.localCertificate()
    self.assertIs(type(given), QSslCertificate)
    given = other.localCertificate()
    self.assertIs(type(given), QSslCertificate)

  def test_private_key(self) -> None:
    """What 'privateKey' answers."""
    one, other = self.one, self.other
    #  QSslKey QSslSocket::privateKey() const
    given = one.privateKey()
    self.assertIs(type(given), QSslKey)
    given = other.privateKey()
    self.assertIs(type(given), QSslKey)

  def test_set_protocol(self) -> None:
    """What 'setProtocol' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setProtocol(QSsl::SslProtocol protocol)
    one.setProtocol(QSsl.SslProtocol.TlsV1_1)
    self.assertAnswer(one.protocol(), QSsl.SslProtocol.TlsV1_1)
    other.setProtocol(QSsl.SslProtocol.UnknownProtocol)
    self.assertAnswer(other.protocol(), QSsl.SslProtocol.UnknownProtocol)

  def test_set_peer_verify_mode(self) -> None:
    """What 'setPeerVerifyMode' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setPeerVerifyMode(QSslSocket::PeerVerifyMode mode)
    one.setPeerVerifyMode(QSslSocket.PeerVerifyMode.QueryPeer)
    self.assertAnswer(
        one.peerVerifyMode(), QSslSocket.PeerVerifyMode.QueryPeer)
    other.setPeerVerifyMode(QSslSocket.PeerVerifyMode.AutoVerifyPeer)

  def test_set_peer_verify_depth(self) -> None:
    """What 'setPeerVerifyDepth' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setPeerVerifyDepth(int depth)
    one.setPeerVerifyDepth(2)
    self.assertAnswer(one.peerVerifyDepth(), 2)
    other.setPeerVerifyDepth(3)
    self.assertAnswer(other.peerVerifyDepth(), 3)

  def test_set_peer_verify_name(self) -> None:
    """What 'setPeerVerifyName' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setPeerVerifyName(const QString &hostName)
    one.setPeerVerifyName('Hello World')
    self.assertAnswer(one.peerVerifyName(), 'Hello World')
    other.setPeerVerifyName('abcdefgh')
    self.assertAnswer(other.peerVerifyName(), 'abcdefgh')

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setSslConfiguration(const QSslConfiguration &config)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_set_local_certificate_chain(self) -> None:
    """What 'setLocalCertificateChain' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setLocalCertificateChain(const QList<QSslCertificate>
    #      &localChain)
    one.setLocalCertificateChain(
        QList[QSslCertificate](
            [
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)]))
    self.assertEqual(len(one.localCertificateChain()), 3)
    other.setLocalCertificateChain(
        QList[QSslCertificate](
            [
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate()]))
    self.assertEqual(len(other.localCertificateChain()), 3)

  def test_set_local_certificate(self) -> None:
    """What 'setLocalCertificate' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setLocalCertificate(const QSslCertificate
    #      &certificate)
    one.setLocalCertificate(
        QSslCertificate(QByteArray(b'Hello World'), QSsl.EncodingFormat.Der))
    self.assertEqual(len(one.localCertificateChain()), 1)
    other.setLocalCertificate(QSslCertificate())
    self.assertEqual(len(other.localCertificateChain()), 1)
    #  void QSslSocket::setLocalCertificate(const QString &fileName,
    #      QSsl::EncodingFormat format)
    one.setLocalCertificate('Hello World', QSsl.EncodingFormat.Der)
    other.setLocalCertificate('abcdefgh', QSsl.EncodingFormat.Der)
    one.setLocalCertificate('Hello World')

  def test_set_private_key(self) -> None:
    """What 'setPrivateKey' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::setPrivateKey(const QSslKey &key)
    one.setPrivateKey(
        QSslKey(
            QByteArray(b'Hello World'),
            QSsl.KeyAlgorithm.Rsa,
            QSsl.EncodingFormat.Der,
            QSsl.KeyType.PublicKey,
            QByteArray(b'abcdefgh')))
    other.setPrivateKey(QSslKey())
    #  void QSslSocket::setPrivateKey(const QString &fileName,
    #      QSsl::KeyAlgorithm algorithm, QSsl::EncodingFormat format, const
    #      QByteArray &passPhrase)
    one.setPrivateKey(
        'Hello World',
        QSsl.KeyAlgorithm.Rsa,
        QSsl.EncodingFormat.Der,
        QByteArray(b'Hello World'))
    other.setPrivateKey(
        'abcdefgh',
        QSsl.KeyAlgorithm.MlDsa,
        QSsl.EncodingFormat.Der,
        QByteArray(b'abcdefgh'))
    one.setPrivateKey('Hello World')
    one.setPrivateKey('Hello World', QSsl.KeyAlgorithm.Rsa)
    one.setPrivateKey(
        'Hello World', QSsl.KeyAlgorithm.Rsa, QSsl.EncodingFormat.Der)

  def test_made(self) -> None:
    """What a new QSslSocket answers."""
    #  QSslSocket::QSslSocket(QObject *parent)
    parent = QObject()
    made = QSslSocket(parent)
    parent2 = QObject()
    made = QSslSocket(parent2)
    made = QSslSocket()

  def test_encrypted(self) -> None:
    """What 'encrypted' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::encrypted()
    self.assertEmits(one.encrypted, (), ())
    self.assertEmits(other.encrypted, (), ())

  def test_mode_changed(self) -> None:
    """What 'modeChanged' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::modeChanged(QSslSocket::SslMode newMode)
    self.assertEmits(
        one.modeChanged,
        (QSslSocket.SslMode.SslClientMode,),
        (QSslSocket.SslMode.SslClientMode,))
    self.assertEmits(
        other.modeChanged,
        (QSslSocket.SslMode.SslServerMode,),
        (QSslSocket.SslMode.SslServerMode,))

  def test_encrypted_bytes_written(self) -> None:
    """What 'encryptedBytesWritten' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::encryptedBytesWritten(qint64 totalBytes)
    self.assertEmits(one.encryptedBytesWritten, (2,), (2,))
    self.assertEmits(other.encryptedBytesWritten, (3,), (3,))

  def test_new_session_ticket_received(self) -> None:
    """What 'newSessionTicketReceived' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::newSessionTicketReceived()
    self.assertEmits(one.newSessionTicketReceived, (), ())
    self.assertEmits(other.newSessionTicketReceived, (), ())

  def test_alert_sent(self) -> None:
    """What 'alertSent' answers."""
    one, other = self.one, self.other
    #  void QSslSocket::alertSent(QSsl::AlertLevel level, QSsl::AlertType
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
    #  void QSslSocket::alertReceived(QSsl::AlertLevel level, QSsl::AlertType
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

class TestQSslSocketOfQt(TestQSslSocket):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
