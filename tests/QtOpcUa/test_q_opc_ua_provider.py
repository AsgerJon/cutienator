"""
TestQOpcUaProvider asks each function of QOpcUaProvider what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QObject, QStringList, QVariant
from cutienator.QtOpcUa import QOpcUaProvider

from tests.charon_test import CharonTest


class TestQOpcUaProvider(CharonTest):
  """The functions of QOpcUaProvider."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaProvider()
    self.other = QOpcUaProvider()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOpcUaProvider::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOpcUaProvider.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QOpcUaProvider.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOpcUaProvider.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOpcUaProvider.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_available_backends(self) -> None:
    """What 'availableBackends' answers."""
    #  QStringList QOpcUaProvider::availableBackends()
    self.assertAnswer(
        QOpcUaProvider.availableBackends(), QStringList(['open62541']))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QOpcUaProvider::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QOpcUaProvider answers."""
    #  QOpcUaProvider::QOpcUaProvider(QObject *parent)
    parent = QObject()
    made = QOpcUaProvider(parent)
    parent2 = QObject()
    made = QOpcUaProvider(parent2)
    made = QOpcUaProvider()

  def test_create_client(self) -> None:
    """What 'createClient' answers."""
    one, other = self.one, self.other
    #  QOpcUaClient *QOpcUaProvider::createClient(const QString &backend,
    #      const QVariantMap &backendProperties)
    self.assertIsNone(
        one.createClient(
            'Hello World',
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})))
    self.assertIsNone(
        other.createClient(
            'abcdefgh',
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})))
    self.assertIsNone(one.createClient('Hello World'))
