"""
TestQOpcUaPkiConfiguration asks each function of QOpcUaPkiConfiguration what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaApplicationIdentity
from cutienator.QtOpcUa import QOpcUaPkiConfiguration

from tests.charon_test import CharonTest


class TestQOpcUaPkiConfiguration(CharonTest):
  """The functions of QOpcUaPkiConfiguration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaPkiConfiguration()
    self.other = QOpcUaPkiConfiguration()

  def test_client_certificate_file(self) -> None:
    """What 'clientCertificateFile' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaPkiConfiguration::clientCertificateFile() const
    self.assertAnswer(one.clientCertificateFile(), '')
    self.assertAnswer(other.clientCertificateFile(), '')

  def test_private_key_file(self) -> None:
    """What 'privateKeyFile' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaPkiConfiguration::privateKeyFile() const
    self.assertAnswer(one.privateKeyFile(), '')
    self.assertAnswer(other.privateKeyFile(), '')

  def test_trust_list_directory(self) -> None:
    """What 'trustListDirectory' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaPkiConfiguration::trustListDirectory() const
    self.assertAnswer(one.trustListDirectory(), '')
    self.assertAnswer(other.trustListDirectory(), '')

  def test_revocation_list_directory(self) -> None:
    """What 'revocationListDirectory' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaPkiConfiguration::revocationListDirectory() const
    self.assertAnswer(one.revocationListDirectory(), '')
    self.assertAnswer(other.revocationListDirectory(), '')

  def test_issuer_list_directory(self) -> None:
    """What 'issuerListDirectory' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaPkiConfiguration::issuerListDirectory() const
    self.assertAnswer(one.issuerListDirectory(), '')
    self.assertAnswer(other.issuerListDirectory(), '')

  def test_issuer_revocation_list_directory(self) -> None:
    """What 'issuerRevocationListDirectory' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaPkiConfiguration::issuerRevocationListDirectory() const
    self.assertAnswer(one.issuerRevocationListDirectory(), '')
    self.assertAnswer(other.issuerRevocationListDirectory(), '')

  def test_application_identity(self) -> None:
    """What 'applicationIdentity' answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationIdentity
    #      QOpcUaPkiConfiguration::applicationIdentity() const
    given = one.applicationIdentity()
    self.assertIs(type(given), QOpcUaApplicationIdentity)
    given = other.applicationIdentity()
    self.assertIs(type(given), QOpcUaApplicationIdentity)

  def test_is_pki_valid(self) -> None:
    """What 'isPkiValid' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaPkiConfiguration::isPkiValid() const
    self.assertAnswer(one.isPkiValid(), False)
    self.assertAnswer(other.isPkiValid(), False)

  def test_is_key_and_certificate_file_set(self) -> None:
    """What 'isKeyAndCertificateFileSet' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaPkiConfiguration::isKeyAndCertificateFileSet() const
    self.assertAnswer(one.isKeyAndCertificateFileSet(), False)
    self.assertAnswer(other.isKeyAndCertificateFileSet(), False)

  def test_set_client_certificate_file(self) -> None:
    """What 'setClientCertificateFile' answers."""
    one, other = self.one, self.other
    #  void QOpcUaPkiConfiguration::setClientCertificateFile(const QString
    #      &value)
    one.setClientCertificateFile('Hello World')
    self.assertAnswer(one.clientCertificateFile(), 'Hello World')
    other.setClientCertificateFile('abcdefgh')
    self.assertAnswer(other.clientCertificateFile(), 'abcdefgh')

  def test_set_private_key_file(self) -> None:
    """What 'setPrivateKeyFile' answers."""
    one, other = self.one, self.other
    #  void QOpcUaPkiConfiguration::setPrivateKeyFile(const QString &value)
    one.setPrivateKeyFile('Hello World')
    self.assertAnswer(one.privateKeyFile(), 'Hello World')
    other.setPrivateKeyFile('abcdefgh')
    self.assertAnswer(other.privateKeyFile(), 'abcdefgh')

  def test_set_trust_list_directory(self) -> None:
    """What 'setTrustListDirectory' answers."""
    one, other = self.one, self.other
    #  void QOpcUaPkiConfiguration::setTrustListDirectory(const QString
    #      &value)
    one.setTrustListDirectory('Hello World')
    self.assertAnswer(one.trustListDirectory(), 'Hello World')
    other.setTrustListDirectory('abcdefgh')
    self.assertAnswer(other.trustListDirectory(), 'abcdefgh')

  def test_set_revocation_list_directory(self) -> None:
    """What 'setRevocationListDirectory' answers."""
    one, other = self.one, self.other
    #  void QOpcUaPkiConfiguration::setRevocationListDirectory(const QString
    #      &value)
    one.setRevocationListDirectory('Hello World')
    self.assertAnswer(one.revocationListDirectory(), 'Hello World')
    other.setRevocationListDirectory('abcdefgh')
    self.assertAnswer(other.revocationListDirectory(), 'abcdefgh')

  def test_set_issuer_list_directory(self) -> None:
    """What 'setIssuerListDirectory' answers."""
    one, other = self.one, self.other
    #  void QOpcUaPkiConfiguration::setIssuerListDirectory(const QString
    #      &value)
    one.setIssuerListDirectory('Hello World')
    self.assertAnswer(one.issuerListDirectory(), 'Hello World')
    other.setIssuerListDirectory('abcdefgh')
    self.assertAnswer(other.issuerListDirectory(), 'abcdefgh')

  def test_set_issuer_revocation_list_directory(self) -> None:
    """What 'setIssuerRevocationListDirectory' answers."""
    one, other = self.one, self.other
    #  void QOpcUaPkiConfiguration::setIssuerRevocationListDirectory(const
    #      QString &value)
    one.setIssuerRevocationListDirectory('Hello World')
    self.assertAnswer(one.issuerRevocationListDirectory(), 'Hello World')
    other.setIssuerRevocationListDirectory('abcdefgh')
    self.assertAnswer(other.issuerRevocationListDirectory(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QOpcUaPkiConfiguration answers."""
    one, other = self.one, self.other
    #  QOpcUaPkiConfiguration::QOpcUaPkiConfiguration()
    made = QOpcUaPkiConfiguration()
    #  QOpcUaPkiConfiguration::QOpcUaPkiConfiguration(const
    #      QOpcUaPkiConfiguration &other)
    made = QOpcUaPkiConfiguration(other)
    made = QOpcUaPkiConfiguration(one)
