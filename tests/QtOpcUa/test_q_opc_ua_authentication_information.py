"""
TestQOpcUaAuthenticationInformation asks each function of
QOpcUaAuthenticationInformation what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtOpcUa import QOpcUaAuthenticationInformation
from cutienator.QtOpcUa import QOpcUaUserTokenPolicy

from tests.charon_test import CharonTest


class TestQOpcUaAuthenticationInformation(CharonTest):
  """The functions of QOpcUaAuthenticationInformation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaAuthenticationInformation()
    self.other = QOpcUaAuthenticationInformation()

  def test_authentication_data(self) -> None:
    """What 'authenticationData' answers."""
    one, other = self.one, self.other
    #  const QVariant &QOpcUaAuthenticationInformation::authenticationData()
    #      const
    self.assertAnswer(one.authenticationData(), QVariant())
    self.assertAnswer(other.authenticationData(), QVariant())

  def test_authentication_type(self) -> None:
    """What 'authenticationType' answers."""
    one, other = self.one, self.other
    #  QOpcUaUserTokenPolicy::TokenType
    #      QOpcUaAuthenticationInformation::authenticationType() const
    self.assertAnswer(
        one.authenticationType(), QOpcUaUserTokenPolicy.TokenType.Anonymous)
    self.assertAnswer(
        other.authenticationType(),
        QOpcUaUserTokenPolicy.TokenType.Anonymous)

  def test_set_anonymous_authentication(self) -> None:
    """What 'setAnonymousAuthentication' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAuthenticationInformation::setAnonymousAuthentication()
    one.setAnonymousAuthentication()
    other.setAnonymousAuthentication()

  def test_set_username_authentication(self) -> None:
    """What 'setUsernameAuthentication' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAuthenticationInformation::setUsernameAuthentication(const
    #      QString &username, const QString &password)
    one.setUsernameAuthentication('Hello World', 'abcdefgh')
    self.assertAnswer(
        one.authenticationType(), QOpcUaUserTokenPolicy.TokenType.Username)
    other.setUsernameAuthentication('abcdefgh', 'x=1; y=2')
    self.assertAnswer(
        other.authenticationType(), QOpcUaUserTokenPolicy.TokenType.Username)

  def test_set_certificate_authentication(self) -> None:
    """What 'setCertificateAuthentication' answers."""
    one, other = self.one, self.other
    #  void QOpcUaAuthenticationInformation::setCertificateAuthentication()
    one.setCertificateAuthentication()
    self.assertAnswer(
        one.authenticationType(),
        QOpcUaUserTokenPolicy.TokenType.Certificate)
    other.setCertificateAuthentication()
    self.assertAnswer(
        other.authenticationType(),
        QOpcUaUserTokenPolicy.TokenType.Certificate)
    #  void QOpcUaAuthenticationInformation::setCertificateAuthentication(
    #      const QString &certificatePath, const QString &privateKeyPath)
    one.setCertificateAuthentication('Hello World', 'abcdefgh')
    other.setCertificateAuthentication('abcdefgh', 'x=1; y=2')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaAuthenticationInformation::operator==(const
    #      QOpcUaAuthenticationInformation &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaAuthenticationInformation(), True)

  def test_made(self) -> None:
    """What a new QOpcUaAuthenticationInformation answers."""
    one, other = self.one, self.other
    #  QOpcUaAuthenticationInformation::QOpcUaAuthenticationInformation()
    made = QOpcUaAuthenticationInformation()
    #  QOpcUaAuthenticationInformation::QOpcUaAuthenticationInformation(const
    #      QOpcUaAuthenticationInformation &a0)
    made = QOpcUaAuthenticationInformation(other)
    made = QOpcUaAuthenticationInformation(one)
