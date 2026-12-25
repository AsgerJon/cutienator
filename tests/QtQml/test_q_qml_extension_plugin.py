"""
TestQQmlExtensionPlugin asks each function of QQmlExtensionPlugin what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QQmlExtensionPlugin

from tests.charon_test import CharonTest


class TestQQmlExtensionPlugin(CharonTest):
  """The functions of QQmlExtensionPlugin."""

  __needed_application__ = QCoreApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlExtensionPlugin::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlExtensionPlugin.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQmlExtensionPlugin.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlExtensionPlugin.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlExtensionPlugin.tr('Hello World', 'abcdefgh'), 'Hello World')
