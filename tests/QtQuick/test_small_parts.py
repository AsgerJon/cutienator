"""
TestSmallParts has a scene drawn into an image of the program, and looks at
small parts of what is drawn: corners, and the node all hang from. By hand:
Charon draws nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QRect, QRectF, QSize, QSizeF
from cutienator.QtGui import QColor, QGuiApplication, QImage, QPainter
from cutienator.QtGui import QRegion
from cutienator.QtQuick import QQuickItem, QQuickPaintedItem
from cutienator.QtQuick import QQuickRenderControl, QQuickRenderTarget
from cutienator.QtQuick import QQuickWindow, QSGClipNode, QSGGeometry
from cutienator.QtQuick import QSGGeometryNode, QSGNode
from cutienator.QtQuick import QSGRendererInterface, QSGRenderNode
from cutienator.QtQuick import QSGRootNode

from tests.kept_test import KeptTest


class Red(QQuickPaintedItem):
  """Paints its left half red."""

  def paint(self, painter: QPainter) -> None:
    """Paints it."""
    painter.fillRect(QRectF(0., 0., 10., 10.), QColor('red'))


class ByItself(QSGRenderNode):
  """Paints with the painter Qt draws the scene with."""

  def __init__(self, window: QQuickWindow, image: QImage) -> None:
    """It has not drawn yet."""
    super().__init__()
    self.window, self.image, self.seen = window, image, []  # type: Any

  def flags(self) -> QSGRenderNode.RenderingFlags:
    """It draws within its box."""
    return QSGRenderNode.RenderingFlag.BoundedRectRendering | (
        QSGRenderNode.RenderingFlag.NoExternalRendering)

  def rect(self) -> QRectF:
    """Its box."""
    return QRectF(0., 0., 10., 10.)

  def render(self, state: QSGRenderNode.RenderState) -> None:
    """Paints, and asks the window whose painter that is."""
    place = self.window.rendererInterface().getResource(
        self.window, QSGRendererInterface.Resource.PainterResource)
    painter = self.image.paintEngine().painter()
    self.seen.append((place, painter.uglySide.getAddress(),
                      QRegion(state.clipRegion())))
    painter.fillRect(QRectF(0., 0., 10., 10.), QColor('red'))


class Bare(QQuickItem):
  """An item that is drawn by such a node."""

  def __init__(self, image: QImage) -> None:
    """It has something to draw."""
    super().__init__()
    self.image = image
    self.setFlag(QQuickItem.Flag.ItemHasContents)
    self.setSize(QSizeF(10., 10.))

  def updatePaintNode(self, node: Any, data: Any) -> Any:
    """Makes the node once."""
    if node is None:
      self.node = node = ByItself(self.window(), self.image)
    return node


class TestSmallParts(KeptTest):
  """QQuickRenderTarget, the points of QSGGeometry and small nodes."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scene is drawn by the processor."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def test_into_an_image(self) -> None:
    """A scene may be drawn into an image of the program."""
    control, item = QQuickRenderControl(), Red()
    window = QQuickWindow(control)
    window.resize(40, 20)
    window.setColor(QColor('blue'))
    item.setSize(QSizeF(20., 10.))
    item.setParentItem(window.contentItem())
    image = QImage(QSize(40, 20), QImage.Format.Format_RGB32)
    image.fill(QColor('lime'))
    self.assertTrue(QQuickRenderTarget().isNull())
    target = QQuickRenderTarget.fromPaintDevice(image)
    self.assertFalse(target.isNull())
    other = QImage(QSize(40, 20), QImage.Format.Format_RGB32)
    self.assertNotEqual(target, QQuickRenderTarget.fromPaintDevice(other))
    self.assertEqual(target, QQuickRenderTarget.fromPaintDevice(image))
    window.setRenderTarget(target)
    #  'initialize' is for a graphics card alone, and is not called here.
    control.polishItems()
    control.beginFrame()
    control.sync()
    control.render()
    control.endFrame()
    self.assertEqual(
        [image.pixelColor(x, 5).name() for x in (5, 15, 30)],
        ['#ff0000', '#0000ff', '#0000ff'])
    control.invalidate()

  def test_painted_by_a_node(self) -> None:
    """A node that draws by itself takes the painter of the scene, and is
    told which part of the window is drawn anew."""
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    window.resize(40, 20)
    window.setColor(QColor('blue'))
    image = QImage(QSize(40, 20), QImage.Format.Format_RGB32)
    image.fill(QColor('lime'))
    window.setRenderTarget(QQuickRenderTarget.fromPaintDevice(image))
    item = Bare(image)
    item.setParentItem(window.contentItem())
    control.polishItems()
    control.beginFrame()
    control.sync()
    control.render()
    control.endFrame()
    self.assertEqual(len(item.node.seen), 1)
    place, same, region = item.node.seen[0]
    self.assertIsNotNone(place)
    self.assertEqual(place, same)
    self.assertTrue(region.contains(QRect(0, 0, 10, 10)))
    self.assertEqual([image.pixelColor(x, 5).name() for x in (5, 15)],
                     ['#ff0000', '#0000ff'])
    control.invalidate()

  def test_points(self) -> None:
    """The corners of what is drawn, and copies of them."""
    one = QSGGeometry.Point2D()
    one.set(1., 2.)
    two = QSGGeometry.TexturedPoint2D()
    two.set(1., 2., .25, .5)
    three = QSGGeometry.ColoredPoint2D()
    three.set(1., 2., 3, 4, 5, 6)
    for point, names, wanted in (
        (one, 'x y', (1., 2.)), (two, 'x y tx ty', (1., 2., .25, .5)),
        (three, 'x y r g b a', (1., 2., 3, 4, 5, 6))):
      copy = type(point)(point)
      point.set(*(0 * value for value in wanted))
      with self.subTest(names=names):
        self.assertEqual(tuple(
            getattr(copy, name) for name in names.split()), wanted)
        self.assertEqual({getattr(point, name)
                          for name in names.split()}, {0})

  def test_small_nodes(self) -> None:
    """The node all hang from, and what cuts one off."""
    root = QSGRootNode()
    self.assertEqual(root.type(), QSGNode.NodeType.RootNodeType)
    one, clip = QSGGeometryNode(), QSGClipNode()
    root.appendChildNode(clip)
    clip.appendChildNode(one)
    self.assertIs(clip.parent(), root)
    self.assertIsNone(one.clipList())
    one.setRendererClipList(clip)
    self.assertIs(one.clipList(), clip)
    one.setRendererClipList(None)
    self.assertIsNone(one.clipList())
