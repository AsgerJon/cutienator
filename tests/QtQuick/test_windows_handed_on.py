"""
TestWindowsHandedOn has a program's window of QtQuick take every event Qt
sends it, and hand it on: what lies in it has to hear the same. By hand:
Charon sends no events to a window.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtGui import QColor, QGuiApplication, QImage

from tests.handed_on import HandedOn

CONTENT = b"""import QtQuick
Rectangle {
  id: root; width: 120; height: 80; color: "#204080"; focus: true
  property string said: ""
  Keys.onPressed: (e) => { said += "key " + e.text + ";"; }
  Keys.onReleased: (e) => { said += "up " + e.text + ";"; }
  onActiveFocusChanged: said += "focus " + activeFocus + ";"
  MouseArea {
    anchors.fill: parent
    onPressed: (e) => { root.said += "press " + e.x + ";"; }
    onReleased: (e) => { root.said += "release " + e.x + ";"; }
    onDoubleClicked: (e) => { root.said += "double " + e.x + ";"; }
    onWheel: (e) => { root.said += "wheel " + e.angleDelta.y + ";"; }
  }
}
"""
EVENTS = (
    'showEvent', 'focusInEvent', 'mousePressEvent', 'mouseMoveEvent',
    'mouseReleaseEvent', 'mouseDoubleClickEvent', 'wheelEvent',
    'keyPressEvent', 'keyReleaseEvent', 'tabletEvent', 'resizeEvent',
    'exposeEvent', 'focusOutEvent', 'hideEvent', 'closeEvent')


class TestWindowsHandedOn(HandedOn):
  """QQuickWindow and QQuickView."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and no graphics card."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def make(self, kind: type) -> Any:
    """Gives a window with the content in it."""
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    one = kind()
    one.resize(120, 80)
    one.engineOfIt = engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(QByteArray(CONTENT), QUrl('file:///Own.qml'))
    self.assertEqual(component.errorString(), '')
    one.item = component.create()
    one.item.setParentItem(one.contentItem())
    one.item.setFocus(True)
    return one

  @staticmethod
  def look(one: Any) -> Any:
    """What a window stands at, and what its content has heard."""
    return (one.isVisible(), one.width(), one.height(),
            one.item.property('said').value())

  def test_events(self) -> None:
    """Each event comes to its function, and to what lies in the window."""
    from cutienator.QtQuick import QQuickView, QQuickWindow
    for base in (QQuickWindow, QQuickView):
      self.assertHandedOn(base, EVENTS, self.make, self.look)
    one = self.make(QQuickWindow)
    held = []  # type: Any
    from cutienator.QtCore import QCoreApplication, QPointF
    events = self.events(QPointF(20.0, 15.0), held)
    for name in ('mousePressEvent', 'mouseReleaseEvent', 'wheelEvent'):
      for create in events[name]:
        QCoreApplication.sendEvent(one, create())
    self.assertEqual(self.look(one)[3], 'press 20;release 20;wheel 120;')

  def test_shown(self) -> None:
    """A window on the screen, its picture, and what it tells of itself."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    from cutienator.QtQml import QQmlIncubationController
    one, frames = self.make(QQuickWindow), []
    one.frameSwapped.connect(lambda: frames.append(1))
    one.show()
    self.until(lambda: frames)
    self.assertTrue(one.isSceneGraphInitialized())
    software = QSGRendererInterface.GraphicsApi.Software
    self.assertEqual(one.rendererInterface().graphicsApi(), software)
    self.assertEqual(QQuickWindow.sceneGraphBackend(), 'software')
    #  This one tells of the graphics cards alone.
    self.assertNotEqual(QQuickWindow.graphicsApi(), software)
    picture = one.grabWindow()
    self.assertEqual(picture.pixelColor(5, 5), QColor('#204080'))
    self.assertEqual(one.effectiveDevicePixelRatio(), 1.0)
    self.assertIsInstance(
        one.incubationController(), QQmlIncubationController)
    self.assertIsNotNone(one.focusObject())
    image = QImage(4, 4, QImage.Format.Format_RGB32)
    image.fill(QColor('green'))
    texture = one.createTextureFromImage(image)
    self.assertEqual(texture.textureSize().width(), 4)
    self.assertFalse(texture.hasAlphaChannel())
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    image.fill(QColor(0, 0, 0, 0))
    clear = one.createTextureFromImage(
        image, QQuickWindow.CreateTextureOption.TextureHasAlphaChannel)
    self.assertTrue(clear.hasAlphaChannel())
    one.releaseResources()
    one.hide()
