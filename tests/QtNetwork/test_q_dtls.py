"""
TestQDtls asks each function of QDtls what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QDtls, QSsl, QSslConfiguration, QSslSocket

from tests.charon_test import CharonTest


class TestQDtls(CharonTest):
  """The functions of QDtls."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDtls(QSslSocket.SslMode.SslClientMode)
    self.other = QDtls(QSslSocket.SslMode.SslServerMode)

  def test_peer_verification_name(self) -> None:
    """What 'peerVerificationName' answers."""
    one, other = self.one, self.other
    #  QString QDtls::peerVerificationName() const
    self.assertAnswer(one.peerVerificationName(), '')
    self.assertAnswer(other.peerVerificationName(), '')

  def test_mtu_hint(self) -> None:
    """What 'mtuHint' answers."""
    one, other = self.one, self.other
    #  quint16 QDtls::mtuHint() const
    self.assertAnswer(one.mtuHint(), 0)
    self.assertAnswer(other.mtuHint(), 0)

  def test_dtls_configuration(self) -> None:
    """What 'dtlsConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QDtls::dtlsConfiguration() const
    given = one.dtlsConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.protocol(), QSsl.SslProtocol.DtlsV1_2OrLater)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)
    given = other.dtlsConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.protocol(), QSsl.SslProtocol.DtlsV1_2OrLater)
    self.assertEqual(len(given.ciphers()), 60)
    self.assertEqual(len(given.caCertificates()), 226)

  def test_set_peer_verification_name(self) -> None:
    """What 'setPeerVerificationName' answers."""
    one, other = self.one, self.other
    #  bool QDtls::setPeerVerificationName(const QString &name)
    self.assertAnswer(one.setPeerVerificationName('Hello World'), True)
    self.assertAnswer(one.peerVerificationName(), 'Hello World')
    self.assertAnswer(other.setPeerVerificationName('abcdefgh'), True)
    self.assertAnswer(other.peerVerificationName(), 'abcdefgh')
    self.assertAnswer(one.setPeerVerificationName('x=1; y=2'), True)
    self.assertAnswer(one.peerVerificationName(), 'x=1; y=2')
    self.assertAnswer(other.setPeerVerificationName('Hello World'), True)
    self.assertAnswer(other.peerVerificationName(), 'Hello World')

  def test_set_mtu_hint(self) -> None:
    """What 'setMtuHint' answers."""
    one, other = self.one, self.other
    #  void QDtls::setMtuHint(quint16 mtuHint)
    one.setMtuHint(2)
    self.assertAnswer(one.mtuHint(), 2)
    other.setMtuHint(3)
    self.assertAnswer(other.mtuHint(), 3)

  def test_set_dtls_configuration(self) -> None:
    """What 'setDtlsConfiguration' answers."""
    one, other = self.one, self.other
    #  bool QDtls::setDtlsConfiguration(const QSslConfiguration
    #      &configuration)
    self.assertAnswer(one.setDtlsConfiguration(QSslConfiguration()), True)
    self.assertAnswer(other.setDtlsConfiguration(QSslConfiguration()), True)
    self.assertAnswer(one.setDtlsConfiguration(QSslConfiguration()), True)
    self.assertAnswer(other.setDtlsConfiguration(QSslConfiguration()), True)

  def test_made(self) -> None:
    """What a new QDtls answers."""
    #  QDtls::QDtls(QSslSocket::SslMode mode, QObject *parent)
    parent = QObject()
    made = QDtls(QSslSocket.SslMode.SslClientMode, parent)
    parent2 = QObject()
    made = QDtls(QSslSocket.SslMode.SslServerMode, parent2)
    made = QDtls(QSslSocket.SslMode.SslClientMode)

  def test_handshake_timeout(self) -> None:
    """What 'handshakeTimeout' answers."""
    one, other = self.one, self.other
    #  void QDtls::handshakeTimeout()
    self.assertEmits(one.handshakeTimeout, (), ())
    self.assertEmits(other.handshakeTimeout, (), ())
