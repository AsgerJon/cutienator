"""
TestQQmlEngineExtensionPlugin asks each function of QQmlEngineExtensionPlugin
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtQml import QQmlEngineExtensionPlugin

from tests.charon_test import CharonTest


class TestQQmlEngineExtensionPlugin(CharonTest):
  """The functions of QQmlEngineExtensionPlugin."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlEngineExtensionPlugin()
    self.other = QQmlEngineExtensionPlugin()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlEngineExtensionPlugin::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QQmlEngineExtensionPlugin.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QQmlEngineExtensionPlugin.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QQmlEngineExtensionPlugin.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlEngineExtensionPlugin.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlEngineExtensionPlugin::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QQmlEngineExtensionPlugin answers."""
    #  QQmlEngineExtensionPlugin::QQmlEngineExtensionPlugin(QObject *parent)
    parent = QObject()
    made = QQmlEngineExtensionPlugin(parent)
    parent2 = QObject()
    made = QQmlEngineExtensionPlugin(parent2)
    made = QQmlEngineExtensionPlugin()
