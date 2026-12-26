"""
TestQOpcUaApplicationRecordDataType asks each function of
QOpcUaApplicationRecordDataType what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QStringList
from cutienator.QtOpcUa import QOpcUaApplicationDescription
from cutienator.QtOpcUa import QOpcUaApplicationRecordDataType
from cutienator.QtOpcUa import QOpcUaLocalizedText

from tests.charon_test import CharonTest


class TestQOpcUaApplicationRecordDataType(CharonTest):
  """The functions of QOpcUaApplicationRecordDataType."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaApplicationRecordDataType()
    self.other = QOpcUaApplicationRecordDataType()

  def test_application_id(self) -> None:
    """What 'applicationId' answers."""
    one, other = self.one, self.other
    #  const QString &QOpcUaApplicationRecordDataType::applicationId() const
    self.assertAnswer(one.applicationId(), 'ns=0;i=0')
    self.assertAnswer(other.applicationId(), 'ns=0;i=0')

  def test_application_uri(self) -> None:
    """What 'applicationUri' answers."""
    one, other = self.one, self.other
    #  const QString &QOpcUaApplicationRecordDataType::applicationUri() const
    self.assertAnswer(one.applicationUri(), '')
    self.assertAnswer(other.applicationUri(), '')

  def test_application_names(self) -> None:
    """What 'applicationNames' answers."""
    one, other = self.one, self.other
    #  const QList<QOpcUaLocalizedText>
    #      &QOpcUaApplicationRecordDataType::applicationNames() const
    self.assertEqual(len(one.applicationNames()), 0)
    self.assertEqual(len(other.applicationNames()), 0)

  def test_product_uri(self) -> None:
    """What 'productUri' answers."""
    one, other = self.one, self.other
    #  const QString &QOpcUaApplicationRecordDataType::productUri() const
    self.assertAnswer(one.productUri(), '')
    self.assertAnswer(other.productUri(), '')

  def test_discovery_urls(self) -> None:
    """What 'discoveryUrls' answers."""
    one, other = self.one, self.other
    #  const QList<QString> &QOpcUaApplicationRecordDataType::discoveryUrls()
    #      const
    self.assertAnswer(one.discoveryUrls(), QStringList([]))
    self.assertAnswer(other.discoveryUrls(), QStringList([]))

  def test_server_capability_identifiers(self) -> None:
    """What 'serverCapabilityIdentifiers' answers."""
    one, other = self.one, self.other
    #  const QList<QString>
    #      &QOpcUaApplicationRecordDataType::serverCapabilityIdentifiers()
    #      const
    self.assertAnswer(one.serverCapabilityIdentifiers(), QStringList([]))
    self.assertAnswer(other.serverCapabilityIdentifiers(), QStringList([]))

  def test_set_application_id(self) -> None:
    """What 'setApplicationId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationRecordDataType::setApplicationId(const QString
    #      &nodeId)
    one.setApplicationId('Hello World')
    self.assertAnswer(one.applicationId(), 'Hello World')
    other.setApplicationId('abcdefgh')
    self.assertAnswer(other.applicationId(), 'abcdefgh')

  def test_set_application_type(self) -> None:
    """What 'setApplicationType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationRecordDataType::setApplicationType(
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

  def test_set_application_uri(self) -> None:
    """What 'setApplicationUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationRecordDataType::setApplicationUri(const QString
    #      &applicationUri)
    one.setApplicationUri('Hello World')
    self.assertAnswer(one.applicationUri(), 'Hello World')
    other.setApplicationUri('abcdefgh')
    self.assertAnswer(other.applicationUri(), 'abcdefgh')

  def test_set_application_names(self) -> None:
    """What 'setApplicationNames' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationRecordDataType::setApplicationNames(const
    #      QList<QOpcUaLocalizedText> &applicationNames)
    one.setApplicationNames(
        QList[QOpcUaLocalizedText](
            [
                QOpcUaLocalizedText('Hello World', 'abcdefgh'),
                QOpcUaLocalizedText(),
                QOpcUaLocalizedText('Hello World', 'abcdefgh')]))
    self.assertEqual(len(one.applicationNames()), 3)
    other.setApplicationNames(
        QList[QOpcUaLocalizedText](
            [
                QOpcUaLocalizedText(),
                QOpcUaLocalizedText('Hello World', 'abcdefgh'),
                QOpcUaLocalizedText()]))
    self.assertEqual(len(other.applicationNames()), 3)

  def test_set_product_uri(self) -> None:
    """What 'setProductUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationRecordDataType::setProductUri(const QString
    #      &productUri)
    one.setProductUri('Hello World')
    self.assertAnswer(one.productUri(), 'Hello World')
    other.setProductUri('abcdefgh')
    self.assertAnswer(other.productUri(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QOpcUaApplicationRecordDataType answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationRecordDataType::QOpcUaApplicationRecordDataType()
    made = QOpcUaApplicationRecordDataType()
    #  QOpcUaApplicationRecordDataType::QOpcUaApplicationRecordDataType(const
    #      QOpcUaApplicationRecordDataType &a0)
    made = QOpcUaApplicationRecordDataType(other)
    made = QOpcUaApplicationRecordDataType(one)
