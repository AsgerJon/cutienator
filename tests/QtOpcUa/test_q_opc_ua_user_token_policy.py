"""
TestQOpcUaUserTokenPolicy asks each function of QOpcUaUserTokenPolicy what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaUserTokenPolicy

from tests.charon_test import CharonTest


class TestQOpcUaUserTokenPolicy(CharonTest):
  """The functions of QOpcUaUserTokenPolicy."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaUserTokenPolicy()
    self.other = QOpcUaUserTokenPolicy()

  def test_policy_id(self) -> None:
    """What 'policyId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaUserTokenPolicy::policyId() const
    self.assertAnswer(one.policyId(), '')
    self.assertAnswer(other.policyId(), '')

  def test_token_type(self) -> None:
    """What 'tokenType' answers."""
    one, other = self.one, self.other
    #  QOpcUaUserTokenPolicy::TokenType QOpcUaUserTokenPolicy::tokenType()
    #      const
    self.assertAnswer(
        one.tokenType(), QOpcUaUserTokenPolicy.TokenType.Anonymous)
    self.assertAnswer(
        other.tokenType(), QOpcUaUserTokenPolicy.TokenType.Anonymous)

  def test_issued_token_type(self) -> None:
    """What 'issuedTokenType' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaUserTokenPolicy::issuedTokenType() const
    self.assertAnswer(one.issuedTokenType(), '')
    self.assertAnswer(other.issuedTokenType(), '')

  def test_issuer_endpoint_url(self) -> None:
    """What 'issuerEndpointUrl' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaUserTokenPolicy::issuerEndpointUrl() const
    self.assertAnswer(one.issuerEndpointUrl(), '')
    self.assertAnswer(other.issuerEndpointUrl(), '')

  def test_security_policy(self) -> None:
    """What 'securityPolicy' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaUserTokenPolicy::securityPolicy() const
    self.assertAnswer(one.securityPolicy(), '')
    self.assertAnswer(other.securityPolicy(), '')

  def test_set_policy_id(self) -> None:
    """What 'setPolicyId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaUserTokenPolicy::setPolicyId(const QString &policyId)
    one.setPolicyId('Hello World')
    self.assertAnswer(one.policyId(), 'Hello World')
    other.setPolicyId('abcdefgh')
    self.assertAnswer(other.policyId(), 'abcdefgh')

  def test_set_token_type(self) -> None:
    """What 'setTokenType' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaUserTokenPolicy::setTokenType(QOpcUaUserTokenPolicy::TokenTy
    #      pe tokenType)
    one.setTokenType(QOpcUaUserTokenPolicy.TokenType.Username)
    self.assertAnswer(
        one.tokenType(), QOpcUaUserTokenPolicy.TokenType.Username)
    other.setTokenType(QOpcUaUserTokenPolicy.TokenType.IssuedToken)
    self.assertAnswer(
        other.tokenType(), QOpcUaUserTokenPolicy.TokenType.IssuedToken)

  def test_set_issued_token_type(self) -> None:
    """What 'setIssuedTokenType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaUserTokenPolicy::setIssuedTokenType(const QString
    #      &issuedTokenType)
    one.setIssuedTokenType('Hello World')
    self.assertAnswer(one.issuedTokenType(), 'Hello World')
    other.setIssuedTokenType('abcdefgh')
    self.assertAnswer(other.issuedTokenType(), 'abcdefgh')

  def test_set_issuer_endpoint_url(self) -> None:
    """What 'setIssuerEndpointUrl' answers."""
    one, other = self.one, self.other
    #  void QOpcUaUserTokenPolicy::setIssuerEndpointUrl(const QString
    #      &issuerEndpointUrl)
    one.setIssuerEndpointUrl('Hello World')
    self.assertAnswer(one.issuerEndpointUrl(), 'Hello World')
    other.setIssuerEndpointUrl('abcdefgh')
    self.assertAnswer(other.issuerEndpointUrl(), 'abcdefgh')

  def test_set_security_policy(self) -> None:
    """What 'setSecurityPolicy' answers."""
    one, other = self.one, self.other
    #  void QOpcUaUserTokenPolicy::setSecurityPolicy(const QString
    #      &securityPolicy)
    one.setSecurityPolicy('Hello World')
    self.assertAnswer(one.securityPolicy(), 'Hello World')
    other.setSecurityPolicy('abcdefgh')
    self.assertAnswer(other.securityPolicy(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaUserTokenPolicy::operator==(const QOpcUaUserTokenPolicy
    #      &a0) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaUserTokenPolicy(), True)

  def test_made(self) -> None:
    """What a new QOpcUaUserTokenPolicy answers."""
    one, other = self.one, self.other
    #  QOpcUaUserTokenPolicy::QOpcUaUserTokenPolicy()
    made = QOpcUaUserTokenPolicy()
    #  QOpcUaUserTokenPolicy::QOpcUaUserTokenPolicy(const
    #      QOpcUaUserTokenPolicy &a0)
    made = QOpcUaUserTokenPolicy(other)
    made = QOpcUaUserTokenPolicy(one)
