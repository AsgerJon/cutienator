"""
TestQExtensionManager asks each function of QExtensionManager what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QExtensionManager
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQExtensionManager(CharonTest):
  """The functions of QExtensionManager."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QExtensionManager()
    self.other = QExtensionManager()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QExtensionManager::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QExtensionManager.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QExtensionManager.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QExtensionManager.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QExtensionManager.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QExtensionManager::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QObject *QExtensionManager::extension(QObject *object, const QString
    #      &iid) const
    object = QObject()
    self.assertIsNone(one.extension(object, 'Hello World'))
    object2 = QObject()
    self.assertIsNone(other.extension(object2, 'abcdefgh'))

  def test_made(self) -> None:
    """What a new QExtensionManager answers."""
    #  QExtensionManager::QExtensionManager(QObject *parent)
    parent = QObject()
    made = QExtensionManager(parent)
    parent2 = QObject()
    made = QExtensionManager(parent2)
    made = QExtensionManager()

class TestQExtensionManagerOfQt(TestQExtensionManager):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
