"""
TestQQmlWebChannel asks each function of QQmlWebChannel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QMap, QObject, QVariant
from cutienator.QtWebChannelQuick import QQmlWebChannel

from tests.charon_test import CharonTest


class TestQQmlWebChannel(CharonTest):
  """The functions of QQmlWebChannel."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlWebChannel()
    self.other = QQmlWebChannel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlWebChannel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlWebChannel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQmlWebChannel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlWebChannel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlWebChannel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlWebChannel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QQmlWebChannel answers."""
    #  QQmlWebChannel::QQmlWebChannel(QObject *parent)
    parent = QObject()
    made = QQmlWebChannel(parent)
    parent2 = QObject()
    made = QQmlWebChannel(parent2)
    made = QQmlWebChannel()

  def test_register_objects(self) -> None:
    """What 'registerObjects' answers."""
    one, other = self.one, self.other
    #  void QQmlWebChannel::registerObjects(const QVariantMap &objects)
    one.registerObjects(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.registerObjects(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_connect_to(self) -> None:
    """What 'connectTo' answers."""
    one, other = self.one, self.other
    #  void QQmlWebChannel::connectTo(QObject *transport)
    transport = QObject()
    one.connectTo(transport)
    transport2 = QObject()
    other.connectTo(transport2)

  def test_disconnect_from(self) -> None:
    """What 'disconnectFrom' answers."""
    one, other = self.one, self.other
    #  void QQmlWebChannel::disconnectFrom(QObject *transport)
    transport = QObject()
    one.disconnectFrom(transport)
    transport2 = QObject()
    other.disconnectFrom(transport2)

  def test_transports(self) -> None:
    """What 'transports' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QQmlWebChannel::transports()
    one.transports()
    other.transports()

  def test_registered_objects(self) -> None:
    """What 'registeredObjects' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QQmlWebChannel::registeredObjects()
    one.registeredObjects()
    other.registeredObjects()
