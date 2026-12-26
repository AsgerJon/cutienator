"""
TestQOpcUaApplicationIdentity asks each function of QOpcUaApplicationIdentity
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaApplicationDescription
from cutienator.QtOpcUa import QOpcUaApplicationIdentity

from tests.charon_test import CharonTest


class TestQOpcUaApplicationIdentity(CharonTest):
  """The functions of QOpcUaApplicationIdentity."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaApplicationIdentity()
    self.other = QOpcUaApplicationIdentity()

  def test_application_uri(self) -> None:
    """What 'applicationUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationIdentity::applicationUri() const
    self.assertAnswer(one.applicationUri(), '')
    self.assertAnswer(other.applicationUri(), '')

  def test_application_name(self) -> None:
    """What 'applicationName' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationIdentity::applicationName() const
    self.assertAnswer(one.applicationName(), '')
    self.assertAnswer(other.applicationName(), '')

  def test_product_uri(self) -> None:
    """What 'productUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaApplicationIdentity::productUri() const
    self.assertAnswer(one.productUri(), '')
    self.assertAnswer(other.productUri(), '')

  def test_application_type(self) -> None:
    """What 'applicationType' answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationDescription::ApplicationType
    #      QOpcUaApplicationIdentity::applicationType() const
    self.assertAnswer(
        one.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.Client)
    self.assertAnswer(
        other.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.Client)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaApplicationIdentity::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_set_application_uri(self) -> None:
    """What 'setApplicationUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationIdentity::setApplicationUri(const QString
    #      &value)
    one.setApplicationUri('Hello World')
    self.assertAnswer(one.applicationUri(), 'Hello World')
    other.setApplicationUri('abcdefgh')
    self.assertAnswer(other.applicationUri(), 'abcdefgh')

  def test_set_application_name(self) -> None:
    """What 'setApplicationName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationIdentity::setApplicationName(const QString
    #      &value)
    one.setApplicationName('Hello World')
    self.assertAnswer(one.applicationName(), 'Hello World')
    other.setApplicationName('abcdefgh')
    self.assertAnswer(other.applicationName(), 'abcdefgh')

  def test_set_product_uri(self) -> None:
    """What 'setProductUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationIdentity::setProductUri(const QString &value)
    one.setProductUri('Hello World')
    self.assertAnswer(one.productUri(), 'Hello World')
    other.setProductUri('abcdefgh')
    self.assertAnswer(other.productUri(), 'abcdefgh')

  def test_set_application_type(self) -> None:
    """What 'setApplicationType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaApplicationIdentity::setApplicationType(
    #      QOpcUaApplicationDescription::ApplicationType value)
    one.setApplicationType(
        QOpcUaApplicationDescription.ApplicationType.Client)
    other.setApplicationType(
        QOpcUaApplicationDescription.ApplicationType.DiscoveryServer)
    self.assertAnswer(
        other.applicationType(),
        QOpcUaApplicationDescription.ApplicationType.DiscoveryServer)

  def test_made(self) -> None:
    """What a new QOpcUaApplicationIdentity answers."""
    one, other = self.one, self.other
    #  QOpcUaApplicationIdentity::QOpcUaApplicationIdentity()
    made = QOpcUaApplicationIdentity()
    #  QOpcUaApplicationIdentity::QOpcUaApplicationIdentity(const
    #      QOpcUaApplicationIdentity &other)
    made = QOpcUaApplicationIdentity(other)
    made = QOpcUaApplicationIdentity(one)
