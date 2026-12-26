"""
TestQSslConfiguration asks each function of QSslConfiguration what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QMap, QVariant
from cutienator.QtNetwork import QSsl, QSslCertificate, QSslCipher
from cutienator.QtNetwork import QSslConfiguration
from cutienator.QtNetwork import QSslDiffieHellmanParameters
from cutienator.QtNetwork import QSslEllipticCurve, QSslKey
from cutienator.QtNetwork import QSslKeyingMaterial, QSslSocket

from tests.charon_test import CharonTest


class TestQSslConfiguration(CharonTest):
  """The functions of QSslConfiguration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslConfiguration()
    self.other = QSslConfiguration()

  def test_supported_ciphers(self) -> None:
    """What 'supportedCiphers' answers."""
    #  QList<QSslCipher> QSslConfiguration::supportedCiphers()
    self.assertEqual(len(QSslConfiguration.supportedCiphers()), 60)

  def test_supported_elliptic_curves(self) -> None:
    """What 'supportedEllipticCurves' answers."""
    #  QList<QSslEllipticCurve> QSslConfiguration::supportedEllipticCurves()
    self.assertEqual(len(QSslConfiguration.supportedEllipticCurves()), 82)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_protocol(self) -> None:
    """What 'protocol' answers."""
    one, other = self.one, self.other
    #  QSsl::SslProtocol QSslConfiguration::protocol() const
    self.assertAnswer(one.protocol(), QSsl.SslProtocol.SecureProtocols)
    self.assertAnswer(other.protocol(), QSsl.SslProtocol.SecureProtocols)

  def test_peer_verify_mode(self) -> None:
    """What 'peerVerifyMode' answers."""
    one, other = self.one, self.other
    #  QSslSocket::PeerVerifyMode QSslConfiguration::peerVerifyMode() const
    self.assertAnswer(
        one.peerVerifyMode(), QSslSocket.PeerVerifyMode.AutoVerifyPeer)
    self.assertAnswer(
        other.peerVerifyMode(), QSslSocket.PeerVerifyMode.AutoVerifyPeer)

  def test_peer_verify_depth(self) -> None:
    """What 'peerVerifyDepth' answers."""
    one, other = self.one, self.other
    #  int QSslConfiguration::peerVerifyDepth() const
    self.assertAnswer(one.peerVerifyDepth(), 0)
    self.assertAnswer(other.peerVerifyDepth(), 0)

  def test_local_certificate_chain(self) -> None:
    """What 'localCertificateChain' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate> QSslConfiguration::localCertificateChain()
    #      const
    self.assertEqual(len(one.localCertificateChain()), 0)
    self.assertEqual(len(other.localCertificateChain()), 0)

  def test_local_certificate(self) -> None:
    """What 'localCertificate' answers."""
    one, other = self.one, self.other
    #  QSslCertificate QSslConfiguration::localCertificate() const
    given = one.localCertificate()
    self.assertIs(type(given), QSslCertificate)
    given = other.localCertificate()
    self.assertIs(type(given), QSslCertificate)

  def test_peer_certificate(self) -> None:
    """What 'peerCertificate' answers."""
    one, other = self.one, self.other
    #  QSslCertificate QSslConfiguration::peerCertificate() const
    given = one.peerCertificate()
    self.assertIs(type(given), QSslCertificate)
    given = other.peerCertificate()
    self.assertIs(type(given), QSslCertificate)

  def test_peer_certificate_chain(self) -> None:
    """What 'peerCertificateChain' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate> QSslConfiguration::peerCertificateChain() const
    self.assertEqual(len(one.peerCertificateChain()), 0)
    self.assertEqual(len(other.peerCertificateChain()), 0)

  def test_session_cipher(self) -> None:
    """What 'sessionCipher' answers."""
    one, other = self.one, self.other
    #  QSslCipher QSslConfiguration::sessionCipher() const
    given = one.sessionCipher()
    self.assertIs(type(given), QSslCipher)
    given = other.sessionCipher()
    self.assertIs(type(given), QSslCipher)

  def test_session_protocol(self) -> None:
    """What 'sessionProtocol' answers."""
    one, other = self.one, self.other
    #  QSsl::SslProtocol QSslConfiguration::sessionProtocol() const
    self.assertAnswer(
        one.sessionProtocol(), QSsl.SslProtocol.UnknownProtocol)
    self.assertAnswer(
        other.sessionProtocol(), QSsl.SslProtocol.UnknownProtocol)

  def test_private_key(self) -> None:
    """What 'privateKey' answers."""
    one, other = self.one, self.other
    #  QSslKey QSslConfiguration::privateKey() const
    given = one.privateKey()
    self.assertIs(type(given), QSslKey)
    given = other.privateKey()
    self.assertIs(type(given), QSslKey)

  def test_ciphers(self) -> None:
    """What 'ciphers' answers."""
    one, other = self.one, self.other
    #  QList<QSslCipher> QSslConfiguration::ciphers() const
    self.assertEqual(len(one.ciphers()), 0)
    self.assertEqual(len(other.ciphers()), 0)

  def test_ca_certificates(self) -> None:
    """What 'caCertificates' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate> QSslConfiguration::caCertificates() const
    self.assertEqual(len(one.caCertificates()), 0)
    self.assertEqual(len(other.caCertificates()), 0)

  def test_test_ssl_option(self) -> None:
    """What 'testSslOption' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::testSslOption(QSsl::SslOption option) const
    self.assertAnswer(
        one.testSslOption(QSsl.SslOption.SslOptionDisableEmptyFragments),
        True)
    self.assertAnswer(
        other.testSslOption(
            QSsl.SslOption.SslOptionDisableServerCipherPreference),
        False)
    self.assertAnswer(
        one.testSslOption(
            QSsl.SslOption.SslOptionDisableLegacyRenegotiation),
        True)
    self.assertAnswer(
        other.testSslOption(QSsl.SslOption.SslOptionDisableCompression),
        True)

  def test_session_ticket(self) -> None:
    """What 'sessionTicket' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslConfiguration::sessionTicket() const
    self.assertAnswer(one.sessionTicket(), QByteArray(b''))
    self.assertAnswer(other.sessionTicket(), QByteArray(b''))

  def test_session_ticket_life_time_hint(self) -> None:
    """What 'sessionTicketLifeTimeHint' answers."""
    one, other = self.one, self.other
    #  int QSslConfiguration::sessionTicketLifeTimeHint() const
    self.assertAnswer(one.sessionTicketLifeTimeHint(), -1)
    self.assertAnswer(other.sessionTicketLifeTimeHint(), -1)

  def test_ephemeral_server_key(self) -> None:
    """What 'ephemeralServerKey' answers."""
    one, other = self.one, self.other
    #  QSslKey QSslConfiguration::ephemeralServerKey() const
    given = one.ephemeralServerKey()
    self.assertIs(type(given), QSslKey)
    given = other.ephemeralServerKey()
    self.assertIs(type(given), QSslKey)

  def test_elliptic_curves(self) -> None:
    """What 'ellipticCurves' answers."""
    one, other = self.one, self.other
    #  QList<QSslEllipticCurve> QSslConfiguration::ellipticCurves() const
    self.assertEqual(len(one.ellipticCurves()), 0)
    self.assertEqual(len(other.ellipticCurves()), 0)

  def test_pre_shared_key_identity_hint(self) -> None:
    """What 'preSharedKeyIdentityHint' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslConfiguration::preSharedKeyIdentityHint() const
    self.assertAnswer(one.preSharedKeyIdentityHint(), QByteArray(b''))
    self.assertAnswer(other.preSharedKeyIdentityHint(), QByteArray(b''))

  def test_diffie_hellman_parameters(self) -> None:
    """What 'diffieHellmanParameters' answers."""
    one, other = self.one, self.other
    #  QSslDiffieHellmanParameters
    #      QSslConfiguration::diffieHellmanParameters() const
    given = one.diffieHellmanParameters()
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)
    given = other.diffieHellmanParameters()
    self.assertIs(type(given), QSslDiffieHellmanParameters)
    self.assertAnswer(given.isEmpty(), False)

  def test_backend_configuration(self) -> None:
    """What 'backendConfiguration' answers."""
    one, other = self.one, self.other
    #  QMap<QByteArray, QVariant> QSslConfiguration::backendConfiguration()
    #      const
    self.assertAnswer(
        one.backendConfiguration(), QMap[QByteArray, QVariant]({}))
    self.assertAnswer(
        other.backendConfiguration(), QMap[QByteArray, QVariant]({}))

  def test_dtls_cookie_verification_enabled(self) -> None:
    """What 'dtlsCookieVerificationEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::dtlsCookieVerificationEnabled() const
    self.assertAnswer(one.dtlsCookieVerificationEnabled(), True)
    self.assertAnswer(other.dtlsCookieVerificationEnabled(), True)

  def test_handshake_must_interrupt_on_error(self) -> None:
    """What 'handshakeMustInterruptOnError' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::handshakeMustInterruptOnError() const
    self.assertAnswer(one.handshakeMustInterruptOnError(), False)
    self.assertAnswer(other.handshakeMustInterruptOnError(), False)

  def test_missing_certificate_is_fatal(self) -> None:
    """What 'missingCertificateIsFatal' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::missingCertificateIsFatal() const
    self.assertAnswer(one.missingCertificateIsFatal(), False)
    self.assertAnswer(other.missingCertificateIsFatal(), False)

  def test_ocsp_stapling_enabled(self) -> None:
    """What 'ocspStaplingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::ocspStaplingEnabled() const
    self.assertAnswer(one.ocspStaplingEnabled(), False)
    self.assertAnswer(other.ocspStaplingEnabled(), False)

  def test_allowed_next_protocols(self) -> None:
    """What 'allowedNextProtocols' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QSslConfiguration::allowedNextProtocols() const
    self.assertAnswer(one.allowedNextProtocols(), QList[QByteArray]([]))
    self.assertAnswer(other.allowedNextProtocols(), QList[QByteArray]([]))

  def test_next_negotiated_protocol(self) -> None:
    """What 'nextNegotiatedProtocol' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslConfiguration::nextNegotiatedProtocol() const
    self.assertAnswer(one.nextNegotiatedProtocol(), QByteArray(b''))
    self.assertAnswer(other.nextNegotiatedProtocol(), QByteArray(b''))

  def test_next_protocol_negotiation_status(self) -> None:
    """What 'nextProtocolNegotiationStatus' answers."""
    one, other = self.one, self.other
    #  NextProtocolNegotiationStatus
    #      QSslConfiguration::nextProtocolNegotiationStatus() const
    self.assertAnswer(
        one.nextProtocolNegotiationStatus(),
        QSslConfiguration.NextProtocolNegotiationStatus
        .NextProtocolNegotiationNone)
    self.assertAnswer(
        other.nextProtocolNegotiationStatus(),
        QSslConfiguration.NextProtocolNegotiationStatus
        .NextProtocolNegotiationNone)

  def test_set_protocol(self) -> None:
    """What 'setProtocol' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setProtocol(QSsl::SslProtocol protocol)
    one.setProtocol(QSsl.SslProtocol.TlsV1_1)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.protocol(), QSsl.SslProtocol.TlsV1_1)
    other.setProtocol(QSsl.SslProtocol.UnknownProtocol)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(other.protocol(), QSsl.SslProtocol.UnknownProtocol)

  def test_set_peer_verify_mode(self) -> None:
    """What 'setPeerVerifyMode' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setPeerVerifyMode(QSslSocket::PeerVerifyMode
    #      mode)
    one.setPeerVerifyMode(QSslSocket.PeerVerifyMode.QueryPeer)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(
        one.peerVerifyMode(), QSslSocket.PeerVerifyMode.QueryPeer)
    other.setPeerVerifyMode(QSslSocket.PeerVerifyMode.AutoVerifyPeer)

  def test_set_peer_verify_depth(self) -> None:
    """What 'setPeerVerifyDepth' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setPeerVerifyDepth(int depth)
    one.setPeerVerifyDepth(2)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.peerVerifyDepth(), 2)
    other.setPeerVerifyDepth(3)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(other.peerVerifyDepth(), 3)

  def test_set_local_certificate_chain(self) -> None:
    """What 'setLocalCertificateChain' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setLocalCertificateChain(const
    #      QList<QSslCertificate> &localChain)
    one.setLocalCertificateChain(
        QList[QSslCertificate](
            [
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)]))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.localCertificateChain()), 3)
    other.setLocalCertificateChain(
        QList[QSslCertificate](
            [
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate()]))
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.localCertificateChain()), 3)

  def test_set_local_certificate(self) -> None:
    """What 'setLocalCertificate' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setLocalCertificate(const QSslCertificate
    #      &certificate)
    one.setLocalCertificate(
        QSslCertificate(QByteArray(b'Hello World'), QSsl.EncodingFormat.Der))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.localCertificateChain()), 1)
    other.setLocalCertificate(QSslCertificate())
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.localCertificateChain()), 1)

  def test_set_private_key(self) -> None:
    """What 'setPrivateKey' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setPrivateKey(const QSslKey &key)
    one.setPrivateKey(
        QSslKey(
            QByteArray(b'Hello World'),
            QSsl.KeyAlgorithm.Rsa,
            QSsl.EncodingFormat.Der,
            QSsl.KeyType.PublicKey,
            QByteArray(b'abcdefgh')))
    other.setPrivateKey(QSslKey())

  def test_set_ciphers(self) -> None:
    """What 'setCiphers' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setCiphers(const QList<QSslCipher> &ciphers)
    one.setCiphers(
        QList[QSslCipher](
            [
                QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1),
                QSslCipher(),
                QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1)]))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.ciphers()), 3)
    other.setCiphers(
        QList[QSslCipher](
            [
                QSslCipher(),
                QSslCipher('Hello World', QSsl.SslProtocol.TlsV1_1),
                QSslCipher()]))
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.ciphers()), 3)
    #  void QSslConfiguration::setCiphers(const QString &ciphers)
    one.setCiphers('Hello World')
    self.assertAnswer(one.isNull(), True)
    self.assertEqual(len(one.ciphers()), 0)
    other.setCiphers('abcdefgh')
    self.assertAnswer(other.isNull(), True)
    self.assertEqual(len(other.ciphers()), 0)

  def test_set_ca_certificates(self) -> None:
    """What 'setCaCertificates' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setCaCertificates(const QList<QSslCertificate>
    #      &certificates)
    one.setCaCertificates(
        QList[QSslCertificate](
            [
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)]))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.caCertificates()), 3)
    other.setCaCertificates(
        QList[QSslCertificate](
            [
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate()]))
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.caCertificates()), 3)

  def test_set_ssl_option(self) -> None:
    """What 'setSslOption' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setSslOption(QSsl::SslOption option, bool on)
    one.setSslOption(QSsl.SslOption.SslOptionDisableEmptyFragments, True)
    other.setSslOption(
        QSsl.SslOption.SslOptionDisableServerCipherPreference, False)

  def test_set_session_ticket(self) -> None:
    """What 'setSessionTicket' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setSessionTicket(const QByteArray
    #      &sessionTicket)
    one.setSessionTicket(QByteArray(b'Hello World'))
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.sessionTicket(), QByteArray(b'Hello World'))
    other.setSessionTicket(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(other.sessionTicket(), QByteArray(b'abcdefgh'))

  def test_set_elliptic_curves(self) -> None:
    """What 'setEllipticCurves' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setEllipticCurves(const
    #      QList<QSslEllipticCurve> &curves)
    one.setEllipticCurves(
        QList[QSslEllipticCurve](
            [QSslEllipticCurve(), QSslEllipticCurve(), QSslEllipticCurve()]))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.ellipticCurves()), 3)
    other.setEllipticCurves(
        QList[QSslEllipticCurve](
            [QSslEllipticCurve(), QSslEllipticCurve(), QSslEllipticCurve()]))
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.ellipticCurves()), 3)

  def test_set_pre_shared_key_identity_hint(self) -> None:
    """What 'setPreSharedKeyIdentityHint' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setPreSharedKeyIdentityHint(const QByteArray
    #      &hint)
    one.setPreSharedKeyIdentityHint(QByteArray(b'Hello World'))
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(
        one.preSharedKeyIdentityHint(), QByteArray(b'Hello World'))
    other.setPreSharedKeyIdentityHint(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(
        other.preSharedKeyIdentityHint(), QByteArray(b'abcdefgh'))

  def test_set_diffie_hellman_parameters(self) -> None:
    """What 'setDiffieHellmanParameters' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setDiffieHellmanParameters(const
    #      QSslDiffieHellmanParameters &dhparams)
    one.setDiffieHellmanParameters(QSslDiffieHellmanParameters())
    self.assertAnswer(one.isNull(), False)
    other.setDiffieHellmanParameters(QSslDiffieHellmanParameters())
    self.assertAnswer(other.isNull(), False)

  def test_set_backend_configuration_option(self) -> None:
    """What 'setBackendConfigurationOption' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setBackendConfigurationOption(const QByteArray
    #      &name, const QVariant &value)
    one.setBackendConfigurationOption(
        QByteArray(b'Hello World'), QVariant(5))
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(
        one.backendConfiguration(),
        QMap[QByteArray, QVariant]({b'Hello World': QVariant(5)}))
    other.setBackendConfigurationOption(
        QByteArray(b'abcdefgh'), QVariant('12'))
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(
        other.backendConfiguration(),
        QMap[QByteArray, QVariant]({b'abcdefgh': QVariant('12')}))

  def test_set_backend_configuration(self) -> None:
    """What 'setBackendConfiguration' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setBackendConfiguration(const QMap<QByteArray,
    #      QVariant> &backendConfiguration)
    one.setBackendConfiguration(
        QMap[QByteArray, QVariant](
            {b'Hello World': QVariant(5), b'abcdefgh': QVariant('12')}))
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(
        one.backendConfiguration(),
        QMap[QByteArray, QVariant](
            {b'Hello World': QVariant(5), b'abcdefgh': QVariant('12')}))
    other.setBackendConfiguration(
        QMap[QByteArray, QVariant](
            {b'Hello World': QVariant('12'), b'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(
        other.backendConfiguration(),
        QMap[QByteArray, QVariant](
            {b'Hello World': QVariant('12'), b'abcdefgh': QVariant(2.5)}))
    one.setBackendConfiguration()
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(
        one.backendConfiguration(), QMap[QByteArray, QVariant]({}))

  def test_set_dtls_cookie_verification_enabled(self) -> None:
    """What 'setDtlsCookieVerificationEnabled' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setDtlsCookieVerificationEnabled(bool enable)
    one.setDtlsCookieVerificationEnabled(True)
    other.setDtlsCookieVerificationEnabled(False)
    self.assertAnswer(other.dtlsCookieVerificationEnabled(), False)

  def test_set_handshake_must_interrupt_on_error(self) -> None:
    """What 'setHandshakeMustInterruptOnError' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setHandshakeMustInterruptOnError(bool
    #      interrupt)
    one.setHandshakeMustInterruptOnError(True)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.handshakeMustInterruptOnError(), True)
    other.setHandshakeMustInterruptOnError(False)

  def test_set_missing_certificate_is_fatal(self) -> None:
    """What 'setMissingCertificateIsFatal' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setMissingCertificateIsFatal(bool
    #      cannotRecover)
    one.setMissingCertificateIsFatal(True)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.missingCertificateIsFatal(), True)
    other.setMissingCertificateIsFatal(False)

  def test_set_ocsp_stapling_enabled(self) -> None:
    """What 'setOcspStaplingEnabled' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setOcspStaplingEnabled(bool enable)
    one.setOcspStaplingEnabled(True)
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(one.ocspStaplingEnabled(), True)
    other.setOcspStaplingEnabled(False)

  def test_set_allowed_next_protocols(self) -> None:
    """What 'setAllowedNextProtocols' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setAllowedNextProtocols(const
    #      QList<QByteArray> &protocols)
    one.setAllowedNextProtocols(
        QList[QByteArray](
            [
                QByteArray(b'Hello World'),
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2')]))
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(
        one.allowedNextProtocols(),
        QList[QByteArray](
            [
                QByteArray(b'Hello World'),
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2')]))
    other.setAllowedNextProtocols(
        QList[QByteArray](
            [
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2'),
                QByteArray(b'Hello World')]))
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(
        other.allowedNextProtocols(),
        QList[QByteArray](
            [
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2'),
                QByteArray(b'Hello World')]))

  def test_set_keying_material(self) -> None:
    """What 'setKeyingMaterial' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::setKeyingMaterial(const
    #      QList<QSslKeyingMaterial> &keyMaterial)
    one.setKeyingMaterial(
        QList[QSslKeyingMaterial](
            [
                QSslKeyingMaterial(
                    QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh')),
                QSslKeyingMaterial(),
                QSslKeyingMaterial(
                    QByteArray(b'Hello World'),
                    2,
                    QByteArray(b'abcdefgh'))]))
    self.assertAnswer(one.isNull(), False)
    other.setKeyingMaterial(
        QList[QSslKeyingMaterial](
            [
                QSslKeyingMaterial(),
                QSslKeyingMaterial(
                    QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh')),
                QSslKeyingMaterial()]))
    self.assertAnswer(other.isNull(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::operator==(const QSslConfiguration &other)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSslConfiguration(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::operator!=(const QSslConfiguration &other)
    #      const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSslConfiguration(), False)

  def test_made(self) -> None:
    """What a new QSslConfiguration answers."""
    one, other = self.one, self.other
    #  QSslConfiguration::QSslConfiguration()
    made = QSslConfiguration()
    #  QSslConfiguration::QSslConfiguration(const QSslConfiguration &other)
    made = QSslConfiguration(other)
    made = QSslConfiguration(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::swap(QSslConfiguration &other)
    one.swap(other)
    other.swap(one)

  def test_add_ca_certificates(self) -> None:
    """What 'addCaCertificates' answers."""
    one, other = self.one, self.other
    #  bool QSslConfiguration::addCaCertificates(const QString &path,
    #      QSsl::EncodingFormat format, QSslCertificate::PatternSyntax
    #      syntax)
    self.assertAnswer(
        one.addCaCertificates(
            'Hello World',
            QSsl.EncodingFormat.Der,
            QSslCertificate.PatternSyntax.Wildcard),
        False)
    self.assertAnswer(
        other.addCaCertificates(
            'abcdefgh',
            QSsl.EncodingFormat.Der,
            QSslCertificate.PatternSyntax.FixedString),
        False)
    self.assertAnswer(
        one.addCaCertificates(
            'x=1; y=2',
            QSsl.EncodingFormat.Der,
            QSslCertificate.PatternSyntax.Wildcard),
        False)
    self.assertAnswer(
        other.addCaCertificates(
            'Hello World',
            QSsl.EncodingFormat.Der,
            QSslCertificate.PatternSyntax.FixedString),
        False)
    self.assertAnswer(one.addCaCertificates('Hello World'), False)
    self.assertAnswer(
        one.addCaCertificates('Hello World', QSsl.EncodingFormat.Der), False)
    #  void QSslConfiguration::addCaCertificates(const QList<QSslCertificate>
    #      &certificates)
    one.addCaCertificates(
        QList[QSslCertificate](
            [
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)]))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.caCertificates()), 3)
    other.addCaCertificates(
        QList[QSslCertificate](
            [
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate()]))
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.caCertificates()), 3)

  def test_add_ca_certificate(self) -> None:
    """What 'addCaCertificate' answers."""
    one, other = self.one, self.other
    #  void QSslConfiguration::addCaCertificate(const QSslCertificate
    #      &certificate)
    one.addCaCertificate(
        QSslCertificate(QByteArray(b'Hello World'), QSsl.EncodingFormat.Der))
    self.assertAnswer(one.isNull(), False)
    self.assertEqual(len(one.caCertificates()), 1)
    other.addCaCertificate(QSslCertificate())
    self.assertAnswer(other.isNull(), False)
    self.assertEqual(len(other.caCertificates()), 1)

  def test_take_keying_material(self) -> None:
    """What 'takeKeyingMaterial' answers."""
    one, other = self.one, self.other
    #  QList<QSslKeyingMaterial> QSslConfiguration::takeKeyingMaterial()
    self.assertEqual(len(one.takeKeyingMaterial()), 0)
    self.assertEqual(len(other.takeKeyingMaterial()), 0)
    #  std::optional<QSslKeyingMaterial>
    #      QSslConfiguration::takeKeyingMaterial(const QSslKeyingMaterial
    #      &material)
    one.takeKeyingMaterial(
        QSslKeyingMaterial(
            QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh')))
    other.takeKeyingMaterial(QSslKeyingMaterial())
