"""
TestQCoapSecurityConfiguration asks each function of
QCoapSecurityConfiguration what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapPrivateKey, QCoapSecurityConfiguration
from cutienator.QtCore import QByteArray, QList
from cutienator.QtNetwork import QSsl, QSslCertificate

from tests.charon_test import CharonTest


class TestQCoapSecurityConfiguration(CharonTest):
  """The functions of QCoapSecurityConfiguration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapSecurityConfiguration()
    self.other = QCoapSecurityConfiguration()

  def test_pre_shared_key_identity(self) -> None:
    """What 'preSharedKeyIdentity' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapSecurityConfiguration::preSharedKeyIdentity() const
    self.assertAnswer(one.preSharedKeyIdentity(), QByteArray(b''))
    self.assertAnswer(other.preSharedKeyIdentity(), QByteArray(b''))

  def test_pre_shared_key(self) -> None:
    """What 'preSharedKey' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapSecurityConfiguration::preSharedKey() const
    self.assertAnswer(one.preSharedKey(), QByteArray(b''))
    self.assertAnswer(other.preSharedKey(), QByteArray(b''))

  def test_default_cipher_string(self) -> None:
    """What 'defaultCipherString' answers."""
    one, other = self.one, self.other
    #  QString QCoapSecurityConfiguration::defaultCipherString() const
    self.assertAnswer(one.defaultCipherString(), '')
    self.assertAnswer(other.defaultCipherString(), '')

  def test_ca_certificates(self) -> None:
    """What 'caCertificates' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate> QCoapSecurityConfiguration::caCertificates()
    #      const
    self.assertEqual(len(one.caCertificates()), 0)
    self.assertEqual(len(other.caCertificates()), 0)

  def test_local_certificate_chain(self) -> None:
    """What 'localCertificateChain' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate>
    #      QCoapSecurityConfiguration::localCertificateChain() const
    self.assertEqual(len(one.localCertificateChain()), 0)
    self.assertEqual(len(other.localCertificateChain()), 0)

  def test_private_key(self) -> None:
    """What 'privateKey' answers."""
    one, other = self.one, self.other
    #  QCoapPrivateKey QCoapSecurityConfiguration::privateKey() const
    given = one.privateKey()
    self.assertIs(type(given), QCoapPrivateKey)
    given = other.privateKey()
    self.assertIs(type(given), QCoapPrivateKey)

  def test_set_pre_shared_key_identity(self) -> None:
    """What 'setPreSharedKeyIdentity' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::setPreSharedKeyIdentity(const
    #      QByteArray &preSharedKeyIdentity)
    one.setPreSharedKeyIdentity(QByteArray(b'Hello World'))
    self.assertAnswer(one.preSharedKeyIdentity(), QByteArray(b'Hello World'))
    other.setPreSharedKeyIdentity(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.preSharedKeyIdentity(), QByteArray(b'abcdefgh'))

  def test_set_pre_shared_key(self) -> None:
    """What 'setPreSharedKey' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::setPreSharedKey(const QByteArray
    #      &preSharedKey)
    one.setPreSharedKey(QByteArray(b'Hello World'))
    self.assertAnswer(one.preSharedKey(), QByteArray(b'Hello World'))
    other.setPreSharedKey(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.preSharedKey(), QByteArray(b'abcdefgh'))

  def test_set_default_cipher_string(self) -> None:
    """What 'setDefaultCipherString' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::setDefaultCipherString(const QString
    #      &cipherString)
    one.setDefaultCipherString('Hello World')
    self.assertAnswer(one.defaultCipherString(), 'Hello World')
    other.setDefaultCipherString('abcdefgh')
    self.assertAnswer(other.defaultCipherString(), 'abcdefgh')

  def test_set_ca_certificates(self) -> None:
    """What 'setCaCertificates' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::setCaCertificates(const
    #      QList<QSslCertificate> &certificates)
    one.setCaCertificates(
        QList[QSslCertificate](
            [
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der)]))
    self.assertEqual(len(one.caCertificates()), 3)
    other.setCaCertificates(
        QList[QSslCertificate](
            [
                QSslCertificate(),
                QSslCertificate(
                    QByteArray(b'Hello World'), QSsl.EncodingFormat.Der),
                QSslCertificate()]))
    self.assertEqual(len(other.caCertificates()), 3)

  def test_set_local_certificate_chain(self) -> None:
    """What 'setLocalCertificateChain' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::setLocalCertificateChain(const
    #      QList<QSslCertificate> &localChain)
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

  def test_set_private_key(self) -> None:
    """What 'setPrivateKey' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::setPrivateKey(const QCoapPrivateKey
    #      &key)
    one.setPrivateKey(QCoapPrivateKey())
    other.setPrivateKey(QCoapPrivateKey())

  def test_made(self) -> None:
    """What a new QCoapSecurityConfiguration answers."""
    one, other = self.one, self.other
    #  QCoapSecurityConfiguration::QCoapSecurityConfiguration()
    made = QCoapSecurityConfiguration()
    #  QCoapSecurityConfiguration::QCoapSecurityConfiguration(const
    #      QCoapSecurityConfiguration &other)
    made = QCoapSecurityConfiguration(other)
    made = QCoapSecurityConfiguration(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCoapSecurityConfiguration::swap(QCoapSecurityConfiguration
    #      &other)
    one.swap(other)
    other.swap(one)
