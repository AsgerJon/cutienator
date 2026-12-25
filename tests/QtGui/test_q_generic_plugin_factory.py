"""
TestQGenericPluginFactory asks each function of QGenericPluginFactory what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtGui import QGenericPluginFactory, QGuiApplication

from tests.charon_test import CharonTest


class TestQGenericPluginFactory(CharonTest):
  """The functions of QGenericPluginFactory."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGenericPluginFactory()
    self.other = QGenericPluginFactory()

  def test_keys(self) -> None:
    """What 'keys' answers."""
    #  QStringList QGenericPluginFactory::keys()
    self.assertAnswer(
        QGenericPluginFactory.keys(),
        QStringList(
            [
                'TuioTouch',
                'EvdevMouse',
                'EvdevTablet',
                'EvdevTouch',
                'EvdevKeyboard']))

  def test_create(self) -> None:
    """What 'create' answers."""
    #  QObject *QGenericPluginFactory::create(const QString &a0, const
    #      QString &a1)
    self.assertIsNone(
        QGenericPluginFactory.create('Hello World', 'abcdefgh'))
    self.assertIsNone(QGenericPluginFactory.create('abcdefgh', 'x=1; y=2'))

  def test_made(self) -> None:
    """What a new QGenericPluginFactory answers."""
    one, other = self.one, self.other
    #  QGenericPluginFactory::QGenericPluginFactory()
    made = QGenericPluginFactory()
    #  QGenericPluginFactory::QGenericPluginFactory(const
    #      QGenericPluginFactory &other)
    made = QGenericPluginFactory(other)
    made = QGenericPluginFactory(one)
