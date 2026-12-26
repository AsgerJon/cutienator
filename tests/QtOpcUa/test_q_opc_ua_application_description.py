"""
TestQOpcUaApplicationDescription asks each function of
QOpcUaApplicationDescription what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtOpcUa import QOpcUaApplicationDescription
from cutienator.QtOpcUa import QOpcUaLocalizedText

from tests.charon_test import CharonTest


class TestQOpcUaApplicationDescription(CharonTest):
  """The functions of QOpcUaApplicationDescription."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaApplicationDescription()
    self.other = QOpcUaApplicationDescription()

  def test_application_uri(self) -> None:
    """What 'applicationUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationDescription::applicationUri() const
    self.assertAnswer(one.applicationUri(), '')
    self.assertAnswer(other.applicationUri(), '')

  def test_product_uri(self) -> None:
    """What 'productUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationDescription::productUri() const
    self.assertAnswer(one.productUri(), '')
    self.assertAnswer(other.productUri(), '')

  def test_application_name(self) -> None:
    """What 'applicationName' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaApplicationDescription::applicationName()
    #      const
    given = one.applicationName()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.applicationName()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_application_type(self) -> None:
    """What 'applicationType' answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationDescription::ApplicationType
    #      QOpcUaApplicationDescription::applicationType() const
    self.assertAnswer(
        one.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.Server)
    self.assertAnswer(
        other.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.Server)

  def test_gateway_server_uri(self) -> None:
    """What 'gatewayServerUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationDescription::gatewayServerUri() const
    self.assertAnswer(one.gatewayServerUri(), '')
    self.assertAnswer(other.gatewayServerUri(), '')

  def test_discovery_profile_uri(self) -> None:
    """What 'discoveryProfileUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationDescription::discoveryProfileUri() const
    self.assertAnswer(one.discoveryProfileUri(), '')
    self.assertAnswer(other.discoveryProfileUri(), '')

  def test_discovery_urls(self) -> None:
    """What 'discoveryUrls' answers."""
    one, other = self.one, self.other
    #  QList<QString> QOpcUaApplicationDescription::discoveryUrls() const
    self.assertAnswer(one.discoveryUrls(), QStringList([]))
    self.assertAnswer(other.discoveryUrls(), QStringList([]))

  def test_set_application_uri(self) -> None:
    """What 'setApplicationUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationDescription::setApplicationUri(const QString
    #      &applicationUri)
    one.setApplicationUri('Hello World')
    self.assertAnswer(one.applicationUri(), 'Hello World')
    other.setApplicationUri('abcdefgh')
    self.assertAnswer(other.applicationUri(), 'abcdefgh')

  def test_set_product_uri(self) -> None:
    """What 'setProductUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationDescription::setProductUri(const QString
    #      &productUri)
    one.setProductUri('Hello World')
    self.assertAnswer(one.productUri(), 'Hello World')
    other.setProductUri('abcdefgh')
    self.assertAnswer(other.productUri(), 'abcdefgh')

  def test_set_application_name(self) -> None:
    """What 'setApplicationName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationDescription::setApplicationName(const
    #      QOpcUaLocalizedText &applicationName)
    one.setApplicationName(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setApplicationName(QOpcUaLocalizedText())

  def test_set_application_type(self) -> None:
    """What 'setApplicationType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationDescription::setApplicationType(
    #      QOpcUaApplicationDescription::ApplicationType applicationType)
    one.setApplicationType(
        QOpcUaApplicationDescription.ApplicationType.Client)
    self.assertAnswer(
        one.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.Client)
    other.setApplicationType(
        QOpcUaApplicationDescription.ApplicationType.DiscoveryServer)
    self.assertAnswer(
        other.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.DiscoveryServer)

  def test_set_gateway_server_uri(self) -> None:
    """What 'setGatewayServerUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationDescription::setGatewayServerUri(const QString
    #      &gatewayServerUri)
    one.setGatewayServerUri('Hello World')
    self.assertAnswer(one.gatewayServerUri(), 'Hello World')
    other.setGatewayServerUri('abcdefgh')
    self.assertAnswer(other.gatewayServerUri(), 'abcdefgh')

  def test_set_discovery_profile_uri(self) -> None:
    """What 'setDiscoveryProfileUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationDescription::setDiscoveryProfileUri(const
    #      QString &discoveryProfileUri)
    one.setDiscoveryProfileUri('Hello World')
    self.assertAnswer(one.discoveryProfileUri(), 'Hello World')
    other.setDiscoveryProfileUri('abcdefgh')
    self.assertAnswer(other.discoveryProfileUri(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaApplicationDescription::operator==(const
    #      QOpcUaApplicationDescription &a0) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaApplicationDescription(), True)

  def test_made(self) -> None:
    """What a new QOpcUaApplicationDescription answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationDescription::QOpcUaApplicationDescription()
    made = QOpcUaApplicationDescription()
    #  QOpcUaApplicationDescription::QOpcUaApplicationDescription(const
    #      QOpcUaApplicationDescription &a0)
    made = QOpcUaApplicationDescription(other)
    made = QOpcUaApplicationDescription(one)

  def test_discovery_urls_ref(self) -> None:
    """What 'discoveryUrlsRef' answers."""
    one, other = self.one, self.other
    #  QList<QString> &QOpcUaApplicationDescription::discoveryUrlsRef()
    self.assertAnswer(one.discoveryUrlsRef(), QStringList([]))
    self.assertAnswer(other.discoveryUrlsRef(), QStringList([]))
