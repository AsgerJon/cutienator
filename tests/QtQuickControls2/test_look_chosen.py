"""
TestLookChosen has a program choose the look of the buttons of QtQuick. By
hand: the choice is made once for the whole program, and Charon leaves what
all of it shares to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQuickControls2 import QQuickStyle

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

BUTTON = b'import QtQuick.Controls\nButton { text: "hay" }\n'


class TestLookChosen(KeptTest, InFolder):
  """QQuickStyle."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    super().setUpClass()
    if 'QtQuickControls2' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuickControls2 is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_chosen(self) -> None:
    """The look that was named last is taken, up to the first button. One of
    the program has a label alone: the rest is of the one behind it."""
    self.write('Hay/qmldir', b'module Hay\nLabel 1.0 Label.qml\n')
    self.write('Hay/Label.qml', b'import QtQuick\nText { }\n')
    QQuickStyle.setStyle('Material')
    self.assertEqual(QQuickStyle.name(), 'Material')
    QQuickStyle.setFallbackStyle('Fusion')
    self.assertEqual(QQuickStyle.name(), 'Material')
    QQuickStyle.setStyle('Hay')
    self.assertEqual(QQuickStyle.name(), 'Hay')
    engine = QQmlEngine()
    engine.addImportPath(self.folder)
    component = QQmlComponent(engine)
    component.setData(QByteArray(BUTTON), QUrl('file:///Button.qml'))
    if '"QtQuick.Controls" is not installed' in component.errorString():
      self.skipTest(component.errorString())
    self.assertEqual(component.errorString(), '')
    one = component.create()
    self.assertEqual(one.property('text').toString(), 'hay')
    behind = one.property('background').value()
    self.assertIn('/Fusion/', QQmlEngine.contextForObject(
        behind).baseUrl().toString())
    #  Now it is too late for another.
    QQuickStyle.setStyle('Material')
    self.assertEqual(QQuickStyle.name(), 'Hay')
