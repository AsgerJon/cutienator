"""
TestQOpcUaEndpointDescription asks each function of QOpcUaEndpointDescription
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtOpcUa import QOpcUaApplicationDescription
from cutienator.QtOpcUa import QOpcUaEndpointDescription
from cutienator.QtOpcUa import QOpcUaUserTokenPolicy

from tests.charon_test import CharonTest


class TestQOpcUaEndpointDescription(CharonTest):
  """The functions of QOpcUaEndpointDescription."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaEndpointDescription()
    self.other = QOpcUaEndpointDescription()

  def test_endpoint_url(self) -> None:
    """What 'endpointUrl' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaEndpointDescription::endpointUrl() const
    self.assertAnswer(one.endpointUrl(), '')
    self.assertAnswer(other.endpointUrl(), '')

  def test_server(self) -> None:
    """What 'server' answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationDescription QOpcUaEndpointDescription::server() const
    given = one.server()
    self.assertIs(type(given), QOpcUaApplicationDescription)
    given = other.server()
    self.assertIs(type(given), QOpcUaApplicationDescription)

  def test_server_certificate(self) -> None:
    """What 'serverCertificate' answers."""
    one, other = self.one, self.other
    #  QByteArray QOpcUaEndpointDescription::serverCertificate() const
    self.assertAnswer(one.serverCertificate(), QByteArray(b''))
    self.assertAnswer(other.serverCertificate(), QByteArray(b''))

  def test_security_mode(self) -> None:
    """What 'securityMode' answers."""
    one, other = self.one, self.other
    #  QOpcUaEndpointDescription::MessageSecurityMode
    #      QOpcUaEndpointDescription::securityMode() const
    self.assertAnswer(
        one.securityMode(),
        QOpcUaEndpointDescription.MessageSecurityMode.NULL)
    self.assertAnswer(
        other.securityMode(),
        QOpcUaEndpointDescription.MessageSecurityMode.NULL)

  def test_security_policy(self) -> None:
    """What 'securityPolicy' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaEndpointDescription::securityPolicy() const
    self.assertAnswer(one.securityPolicy(), '')
    self.assertAnswer(other.securityPolicy(), '')

  def test_user_identity_tokens(self) -> None:
    """What 'userIdentityTokens' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaUserTokenPolicy>
    #      QOpcUaEndpointDescription::userIdentityTokens() const
    self.assertEqual(len(one.userIdentityTokens()), 0)
    self.assertEqual(len(other.userIdentityTokens()), 0)

  def test_transport_profile_uri(self) -> None:
    """What 'transportProfileUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaEndpointDescription::transportProfileUri() const
    self.assertAnswer(one.transportProfileUri(), '')
    self.assertAnswer(other.transportProfileUri(), '')

  def test_security_level(self) -> None:
    """What 'securityLevel' answers."""
    one, other = self.one, self.other
    #  quint8 QOpcUaEndpointDescription::securityLevel() const
    self.assertAnswer(one.securityLevel(), 0)
    self.assertAnswer(other.securityLevel(), 0)

  def test_set_endpoint_url(self) -> None:
    """What 'setEndpointUrl' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setEndpointUrl(const QString
    #      &endpointUrl)
    one.setEndpointUrl('Hello World')
    self.assertAnswer(one.endpointUrl(), 'Hello World')
    other.setEndpointUrl('abcdefgh')
    self.assertAnswer(other.endpointUrl(), 'abcdefgh')

  def test_set_server(self) -> None:
    """What 'setServer' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setServer(const
    #      QOpcUaApplicationDescription &server)
    one.setServer(QOpcUaApplicationDescription())
    other.setServer(QOpcUaApplicationDescription())

  def test_set_server_certificate(self) -> None:
    """What 'setServerCertificate' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setServerCertificate(const QByteArray
    #      &serverCertificate)
    one.setServerCertificate(QByteArray(b'Hello World'))
    self.assertAnswer(one.serverCertificate(), QByteArray(b'Hello World'))
    other.setServerCertificate(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.serverCertificate(), QByteArray(b'abcdefgh'))

  def test_set_security_mode(self) -> None:
    """What 'setSecurityMode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setSecurityMode(
    #      QOpcUaEndpointDescription::MessageSecurityMode securityMode)
    one.setSecurityMode(QOpcUaEndpointDescription.MessageSecurityMode.NULL)
    other.setSecurityMode(
        QOpcUaEndpointDescription.MessageSecurityMode.SignAndEncrypt)
    self.assertAnswer(
        other.securityMode(),
        QOpcUaEndpointDescription.MessageSecurityMode.SignAndEncrypt)

  def test_set_security_policy(self) -> None:
    """What 'setSecurityPolicy' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setSecurityPolicy(const QString
    #      &securityPolicy)
    one.setSecurityPolicy('Hello World')
    self.assertAnswer(one.securityPolicy(), 'Hello World')
    other.setSecurityPolicy('abcdefgh')
    self.assertAnswer(other.securityPolicy(), 'abcdefgh')

  def test_set_user_identity_tokens(self) -> None:
    """What 'setUserIdentityTokens' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setUserIdentityTokens(const
    #      QList<QOpcUaUserTokenPolicy> &userIdentityTokens)
    one.setUserIdentityTokens(
        QList[QOpcUaUserTokenPolicy](
            [
                QOpcUaUserTokenPolicy(),
                QOpcUaUserTokenPolicy(),
                QOpcUaUserTokenPolicy()]))
    self.assertEqual(len(one.userIdentityTokens()), 3)
    other.setUserIdentityTokens(
        QList[QOpcUaUserTokenPolicy](
            [
                QOpcUaUserTokenPolicy(),
                QOpcUaUserTokenPolicy(),
                QOpcUaUserTokenPolicy()]))
    self.assertEqual(len(other.userIdentityTokens()), 3)

  def test_set_transport_profile_uri(self) -> None:
    """What 'setTransportProfileUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setTransportProfileUri(const QString
    #      &transportProfileUri)
    one.setTransportProfileUri('Hello World')
    self.assertAnswer(one.transportProfileUri(), 'Hello World')
    other.setTransportProfileUri('abcdefgh')
    self.assertAnswer(other.transportProfileUri(), 'abcdefgh')

  def test_set_security_level(self) -> None:
    """What 'setSecurityLevel' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEndpointDescription::setSecurityLevel(quint8 securityLevel)
    one.setSecurityLevel(2)
    self.assertAnswer(one.securityLevel(), 2)
    other.setSecurityLevel(3)
    self.assertAnswer(other.securityLevel(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaEndpointDescription::operator==(const
    #      QOpcUaEndpointDescription &a0) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaEndpointDescription(), True)

  def test_made(self) -> None:
    """What a new QOpcUaEndpointDescription answers."""
    one, other = self.one, self.other
    #  QOpcUaEndpointDescription::QOpcUaEndpointDescription()
    made = QOpcUaEndpointDescription()
    #  QOpcUaEndpointDescription::QOpcUaEndpointDescription(const
    #      QOpcUaEndpointDescription &a0)
    made = QOpcUaEndpointDescription(other)
    made = QOpcUaEndpointDescription(one)

  def test_server_ref(self) -> None:
    """What 'serverRef' answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationDescription &QOpcUaEndpointDescription::serverRef()
    given = one.serverRef()
    self.assertIs(type(given), QOpcUaApplicationDescription)
    given = other.serverRef()
    self.assertIs(type(given), QOpcUaApplicationDescription)

  def test_user_identity_tokens_ref(self) -> None:
    """What 'userIdentityTokensRef' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaUserTokenPolicy>
    #      &QOpcUaEndpointDescription::userIdentityTokensRef()
    self.assertEqual(len(one.userIdentityTokensRef()), 0)
    self.assertEqual(len(other.userIdentityTokensRef()), 0)
