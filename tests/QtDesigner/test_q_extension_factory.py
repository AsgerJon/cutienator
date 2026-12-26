"""
TestQExtensionFactory asks each function of QExtensionFactory what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QExtensionFactory, QExtensionManager
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQExtensionFactory(CharonTest):
  """The functions of QExtensionFactory."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QExtensionFactory()
    self.other = QExtensionFactory()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QExtensionFactory::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QExtensionFactory.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QExtensionFactory.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QExtensionFactory.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QExtensionFactory.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QExtensionFactory::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QObject *QExtensionFactory::extension(QObject *object, const QString
    #      &iid) const
    object = QObject()
    self.assertIsNone(one.extension(object, 'Hello World'))
    object2 = QObject()
    self.assertIsNone(other.extension(object2, 'abcdefgh'))

  def test_extension_manager(self) -> None:
    """What 'extensionManager' answers."""
    one, other = self.one, self.other
    #  QExtensionManager *QExtensionFactory::extensionManager() const
    self.assertIsNone(one.extensionManager())
    self.assertIsNone(other.extensionManager())

  def test_create_extension(self) -> None:
    """What 'createExtension' answers."""
    one, other = self.one, self.other
    #  QObject *QExtensionFactory::createExtension(QObject *object, const
    #      QString &iid, QObject *parent) const
    object = QObject()
    parent = QObject()
    self.assertIsNone(one.createExtension(object, 'Hello World', parent))
    object2 = QObject()
    parent2 = QObject()
    self.assertIsNone(other.createExtension(object2, 'abcdefgh', parent2))

  def test_made(self) -> None:
    """What a new QExtensionFactory answers."""
    #  QExtensionFactory::QExtensionFactory(QExtensionManager *parent)
    parent = QExtensionManager()
    made = QExtensionFactory(parent)
    parent2 = QExtensionManager()
    made = QExtensionFactory(parent2)
    made = QExtensionFactory()

class TestQExtensionFactoryOfQt(TestQExtensionFactory):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
