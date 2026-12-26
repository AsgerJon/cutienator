"""
TestQAbstractExtensionManager asks each function of QAbstractExtensionManager
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QAbstractExtensionManager
from cutienator.QtDesigner import QExtensionManager
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQAbstractExtensionManager(CharonTest):
  """The functions of QAbstractExtensionManager."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QExtensionManager()
    self.other = QExtensionManager()

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QObject *QAbstractExtensionManager::extension(QObject *object, const
    #      QString &iid) const
    object = QObject()
    self.assertIsNone(one.extension(object, 'Hello World'))
    object2 = QObject()
    self.assertIsNone(other.extension(object2, 'abcdefgh'))

class TestQAbstractExtensionManagerOfQt(TestQAbstractExtensionManager):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
