"""
TestQQmlEngineExtensionInterface asks each function of
QQmlEngineExtensionInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QQmlEngine, QQmlEngineExtensionInterface
from cutienator.QtQml import QQmlEngineExtensionPlugin

from tests.charon_test import CharonTest


class TestQQmlEngineExtensionInterface(CharonTest):
  """The functions of QQmlEngineExtensionInterface."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlEngineExtensionPlugin()
    self.other = QQmlEngineExtensionPlugin()

  def test_initialize_engine(self) -> None:
    """What 'initializeEngine' answers."""
    one, other = self.one, self.other
    #  void QQmlEngineExtensionInterface::initializeEngine(QQmlEngine
    #      *engine, const char *uri)
    engine = QQmlEngine()
    one.initializeEngine(engine, 'Hello World')
    engine2 = QQmlEngine()
    other.initializeEngine(engine2, 'abcdefgh')

class TestQQmlEngineExtensionInterfaceOfQt(TestQQmlEngineExtensionInterface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
