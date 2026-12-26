"""
TestWindowsOfQuick draws a scene of QML in a window, with no graphics card.
By hand: Charon leaves what draws to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from functools import partial

from cutienator.QtCore import QMap, QObject, QPointF, QSize, QUrl, QVariant
from cutienator.QtGui import QColor, QGuiApplication, QImage
from cutienator.QtQml import QQmlEngine
from cutienator.QtQuick import QQuickItem, QQuickView, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

SCENE = b"""
import QtQuick
Rectangle {
  width: 40; height: 30; color: "blue"
  property int number: 5
  Rectangle { objectName: "inner"; x: 10; y: 5; width: 10; height: 10
              color: "lime"; focus: true }
}
"""


class TestWindowsOfQuick(KeptTest, InFolder):
  """QQuickWindow and QQuickView."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scene is drawn by the processor."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def test_settings(self) -> None:
    """Each is read back."""
    one = QQuickWindow()
    self.assertKept(one, 'color', QColor(1, 2, 3), QColor(255, 255, 255))
    self.assertKept(one, 'persistentGraphics', False, True,
                    ask='isPersistentGraphics')
    self.assertKept(one, 'persistentSceneGraph', False, True,
                    ask='isPersistentSceneGraph')
    self.assertIsInstance(one.contentItem(), QQuickItem)
    self.assertIsNone(one.mouseGrabberItem())
    self.assertEqual(QQuickWindow.sceneGraphBackend(), 'software')
    before = QQuickWindow.textRenderType()
    kind = QQuickWindow.TextRenderType.NativeTextRendering
    QQuickWindow.setTextRenderType(kind)
    self.assertEqual(QQuickWindow.textRenderType(), kind)
    QQuickWindow.setTextRenderType(before)
    held = QQuickWindow.hasDefaultAlphaBuffer()
    QQuickWindow.setDefaultAlphaBuffer(not held)
    self.assertEqual(QQuickWindow.hasDefaultAlphaBuffer(), not held)
    QQuickWindow.setDefaultAlphaBuffer(held)

  def test_view(self) -> None:
    """A file is shown, drawn and taken as an image."""
    self.write('Scene.qml', SCENE)
    one, told, seen = QQuickView(), [], []
    url = QUrl.fromLocalFile('%s/Scene.qml' % self.folder)
    one.statusChanged.connect(told.append)
    one.setSource(url)
    self.assertEqual(one.source(), url)
    self.assertEqual(one.status(), QQuickView.Status.Ready,
                     [each.toString() for each in one.errors()])
    self.assertEqual(told[-1], QQuickView.Status.Ready)
    self.assertEqual(one.initialSize(), QSize(40, 30))
    self.assertIsInstance(one.engine(), QQmlEngine)
    self.assertIsNotNone(one.rootContext())
    root = one.rootObject()
    self.assertEqual(root.property('number').toInt()[0], 5)
    mode = QQuickView.ResizeMode.SizeRootObjectToView
    one.setResizeMode(mode)
    self.assertEqual(one.resizeMode(), mode)
    for name in ('beforeSynchronizing', 'afterSynchronizing',
                 'beforeRendering', 'afterRendering', 'frameSwapped',
                 'sceneGraphInitialized', 'afterAnimating'):
      getattr(one, name).connect(partial(seen.append, name))
    one.show()
    self.until(lambda: 'frameSwapped' in seen)
    self.assertTrue(one.isSceneGraphInitialized())
    self.assertIsNotNone(one.rendererInterface())
    image = one.grabWindow()
    self.assertIsInstance(image, QImage)
    ratio = image.width() / one.width()
    for place, wanted in ((QPointF(2.0, 2.0), QColor('blue')),
                          (QPointF(15.0, 10.0), QColor('lime'))):
      self.assertEqual(image.pixelColor(
          int(place.x() * ratio), int(place.y() * ratio)), wanted)
    inner = root.findChild(QObject, 'inner')
    self.assertIsInstance(inner, QQuickItem)
    inner.forceActiveFocus()
    if one.isActive():
      self.assertIs(one.activeFocusItem(), inner)
    for name in ('beforeSynchronizing', 'beforeRendering',
                 'afterRendering'):
      self.assertIn(name, seen)
    one.close()

  def test_wrong_file(self) -> None:
    """The errors say where."""
    self.write('Bad.qml', b'import QtQuick\nItem { none: 5 }\n')
    one = QQuickView()
    one.setSource(QUrl.fromLocalFile('%s/Bad.qml' % self.folder))
    self.assertEqual(one.status(), QQuickView.Status.Error)
    self.assertEqual(one.errors()[0].line(), 2)
    self.assertIsNone(one.rootObject())

  def test_first_values(self) -> None:
    """A scene that asks for something gets it before it is made."""
    self.write('Asks.qml', b'import QtQuick\n'
                           b'Item { required property int asked }\n')
    one = QQuickView()
    one.setInitialProperties(QMap[str, QVariant]({'asked': QVariant(9)}))
    one.setSource(QUrl.fromLocalFile('%s/Asks.qml' % self.folder))
    self.assertEqual(one.status(), QQuickView.Status.Ready)
    self.assertEqual(one.rootObject().property('asked').toInt()[0], 9)
