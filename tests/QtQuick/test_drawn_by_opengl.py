"""
TestDrawnByOpenGL has a program draw into a window of QtQuick with OpenGL:
an item that is a framebuffer, commands between those of Qt, and textures
the program made. By hand: it needs a screen with OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QRectF, QSize, QSizeF
from cutienator.QtGui import QColor, QGuiApplication, QImage
from cutienator.QtGui import QOpenGLContext
from cutienator.QtOpenGL import QOpenGLFramebufferObject, QOpenGLTexture
from cutienator.QtQuick import QNativeInterface, QQuickFramebufferObject
from cutienator.QtQuick import QQuickGraphicsDevice, QQuickItem
from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
from cutienator.QtQuick import QSGTexture, QSGTextureProvider

from tests.kept_test import KeptTest

RED, LIME, BLUE = QColor('red'), QColor('lime'), QColor('blue')
COLORS = 0x4000


class Renderer(QQuickFramebufferObject.Renderer):
  """Fills the framebuffer with a color, and notes what Qt asks."""

  def __init__(self, color: QColor) -> None:
    """It has a color."""
    super().__init__()
    self.color, self.seen, self.again = color, [], 0  # type: Any

  def createFramebufferObject(self, size: QSize) -> Any:
    """Has Qt make it."""
    made = super().createFramebufferObject(size)
    self.seen.append(('create', QSize(size), made))
    return made

  def synchronize(self, item: QQuickFramebufferObject) -> None:
    """Reads the item, while the program stands still."""
    super().synchronize(item)
    self.seen.append(('synchronize', item, self.framebufferObject()))

  def render(self) -> None:
    """Fills the lower half, as OpenGL counts, with the color."""
    self.seen.append(('render', self.framebufferObject()))
    gl = QOpenGLContext.currentContext().functions()
    size = self.framebufferObject().size()
    gl.glDisable(0x0C11)
    gl.glClearColor(0., 0., 1., 1.)
    gl.glClear(COLORS)
    gl.glEnable(0x0C11)
    gl.glScissor(0, 0, size.width(), size.height() // 2)
    gl.glClearColor(
        self.color.redF(), self.color.greenF(), self.color.blueF(), 1.)
    gl.glClear(COLORS)
    gl.glDisable(0x0C11)
    if self.again:
      self.again -= 1
      self.update()


class Item(QQuickFramebufferObject):
  """Has a renderer of the program, and notes what Qt asks."""

  def __init__(self, color: QColor = RED) -> None:
    """It has a size."""
    super().__init__()
    self.color, self.made, self.asked = color, [], []  # type: Any
    self.setSize(QSizeF(20., 20.))

  def createRenderer(self) -> QQuickFramebufferObject.Renderer:
    """One of the program."""
    self.made.append(Renderer(self.color))
    return self.made[-1]

  def isTextureProvider(self) -> bool:
    """Hands it on."""
    self.asked.append('isTextureProvider')
    return super().isTextureProvider()

  def textureProvider(self) -> Any:
    """Hands it on."""
    self.asked.append('textureProvider')
    return super().textureProvider()

  def geometryChange(self, new: QRectF, old: QRectF) -> None:
    """Notes how large it was and is."""
    self.asked.append((new.size(), old.size()))
    super().geometryChange(new, old)

  def releaseResources(self) -> None:
    """Notes that it is to let go."""
    self.asked.append('releaseResources')
    super().releaseResources()


class TestDrawnByOpenGL(KeptTest):
  """QQuickFramebufferObject, and what QQuickWindow has for OpenGL."""

  @classmethod
  def setUpClass(cls) -> None:
    """OpenGL, and one thread for all, before the first window."""
    super().setUpClass()
    for name in ('QtQuick', 'QtOpenGL'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    os.environ.setdefault('QSG_RENDER_LOOP', 'basic')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.OpenGL)

  def shown(self, *items: Any) -> Any:
    """Gives a window that has drawn the items."""
    if self.app.platformName() == 'offscreen':
      self.skipTest('there is no screen to draw on')
    one, self.frames, wrong = QQuickWindow(), [], []
    one.setColor(QColor('white'))
    one.resize(60, 40)
    one.sceneGraphError.connect(lambda kind, said: wrong.append(said))
    for item in items:
      item.setParentItem(one.contentItem())
    one.frameSwapped.connect(lambda: self.frames.append(1))
    one.show()
    self.until(lambda: self.frames or wrong)
    if wrong:
      self.skipTest('this machine draws nothing with OpenGL: %s' % wrong[0])
    return one

  def dots(self, one: Any, *places: Any) -> List[str]:
    """Gives the colors of a window at some places."""
    image = one.grabWindow()
    ratio = image.width() / one.width()
    return [image.pixelColor(int(x * ratio), int(y * ratio)).name()
            for x, y in places]

  def test_settings(self) -> None:
    """Each is read back, and tells of it."""
    one = Item()
    self.assertTrue(one.textureFollowsItemSize())
    self.assertKept(one, 'textureFollowsItemSize', False, True)
    self.assertFalse(one.mirrorVertically())
    self.assertKept(one, 'mirrorVertically', True, False)
    self.assertTrue(one.isTextureProvider())
    self.assertIsNone(one.textureProvider())
    for name in ('textureFollowsItemSizeChanged', 'mirrorVerticallyChanged'):
      heard = []  # type: List[bool]
      getattr(one, name).connect(heard.append)
      getattr(one, name).emit(True)
      self.assertEqual(heard, [True])

  def test_drawn(self) -> None:
    """The renderer fills the framebuffer, and the window shows it."""
    item, other = Item(), Item(LIME)
    other.setX(30.)
    other.setMirrorVertically(True)
    window = self.shown(item, other)
    one = item.made[0]
    ratio = window.effectiveDevicePixelRatio()
    self.assertEqual([step[0] for step in one.seen[:3]],
                     ['synchronize', 'create', 'render'])
    self.assertIs(one.seen[0][1], item)
    self.assertIsNone(one.seen[0][2])
    size, buffer = one.seen[1][1:]
    self.assertEqual(size, QSize(int(20 * ratio), int(20 * ratio)))
    self.assertIsInstance(buffer, QOpenGLFramebufferObject)
    self.assertEqual(one.seen[2][1], buffer)
    red, lime, blue, white = (
        color.name() for color in (RED, LIME, BLUE, QColor('white')))
    #  OpenGL counts from below, and Qt Quick from above.
    self.assertEqual(
        self.dots(window, (10, 4), (10, 16), (40, 4), (40, 16), (25, 10)),
        [red, blue, blue, lime, white])
    provider = item.textureProvider()
    self.assertIsInstance(provider, QSGTextureProvider)
    self.assertEqual(provider.texture().textureSize(), size)
    window.close()

  def test_drawn_anew(self) -> None:
    """Another size takes another framebuffer, unless it is not to."""
    item = Item()
    window = self.shown(item)
    one, ratio = item.made[0], window.effectiveDevicePixelRatio()
    del one.seen[:], item.asked[:]
    told = []  # type: List[str]
    item.widthChanged.connect(lambda: told.append('width'))
    item.heightChanged.connect(lambda: told.append('height'))
    item.setSize(QSizeF(30., 20.))
    self.assertEqual(told, ['width'])
    self.assertEqual(item.asked, [(QSizeF(30., 20.), QSizeF(20., 20.))])
    self.until(lambda: 'render' in [step[0] for step in one.seen])
    self.assertEqual([step[1] for step in one.seen if step[0] == 'create'],
                     [QSize(int(30 * ratio), int(20 * ratio))])
    item.setTextureFollowsItemSize(False)
    del one.seen[:]
    item.setSize(QSizeF(40., 20.))
    item.update()
    self.until(lambda: 'render' in [step[0] for step in one.seen])
    self.assertNotIn('create', [step[0] for step in one.seen])
    #  The renderer may ask for another, whatever the size.
    one.invalidateFramebufferObject()
    item.update()
    self.until(lambda: 'create' in [step[0] for step in one.seen])
    del one.seen[:]
    one.again = 2
    item.update()
    self.until(lambda: [step[0] for step in one.seen].count('render') > 2)
    self.assertEqual(
        [step[0] for step in one.seen].count('synchronize'), 1)
    self.assertEqual(len(item.made), 1)
    del item.asked[:]
    item.setParentItem(None)
    self.assertIn('releaseResources', item.asked)
    #  It has let go of all: back in the window it begins anew.
    count = len(self.frames)
    window.update()
    self.until(lambda: len(self.frames) > count)
    self.assertEqual(len(item.made), 1)
    item.setParentItem(window.contentItem())
    self.until(lambda: len(item.made) == 2 and item.made[1].seen)
    self.until(lambda: 'render' in [
        step[0] for step in item.made[1].seen])
    window.close()

  def test_between(self) -> None:
    """A program draws with OpenGL between the commands of Qt."""
    window, count = self.shown(), []

    def fill() -> None:
      """Fills the window, before Qt has drawn an item."""
      window.beginExternalCommands()
      gl = QOpenGLContext.currentContext().functions()
      gl.glDisable(0x0C11)
      gl.glClearColor(0., 1., 0., 1.)
      gl.glClear(COLORS)
      window.endExternalCommands()
      count.append(1)

    window.beforeRenderPassRecording.connect(fill)
    self.assertEqual(self.dots(window, (30, 20)), ['#00ff00'])
    self.assertTrue(count)
    window.beforeRenderPassRecording.disconnect(fill)
    self.assertEqual(self.dots(window, (30, 20)), ['#ffffff'])
    window.close()

  def test_texture_of_a_program(self) -> None:
    """A texture of OpenGL is drawn as one of Qt Quick."""
    held, seen, failed = [], [], []  # type: Any
    native = QNativeInterface.QSGOpenGLTexture

    class Shows(QQuickItem):
      """Shows the texture."""

      def __init__(self) -> None:
        """It has something to draw."""
        super().__init__()
        self.setFlag(QQuickItem.Flag.ItemHasContents)
        self.setSize(QSizeF(20., 20.))

      def updatePaintNode(self, node: Any, data: Any) -> Any:
        """Makes both once."""
        if node is not None:
          return node
        try:
          image = QImage(4, 4, QImage.Format.Format_RGBA8888)
          image.fill(RED)
          own = QOpenGLTexture(image)
          size, window = QSize(4, 4), self.window()
          options = QQuickWindow.CreateTextureOption
          texture = native.fromNative(own.textureId(), window, size)
          clear = native.fromNative(own.textureId(), window, size,
                                    options.TextureHasAlphaChannel)
          node = window.createImageNode()
          node.setTexture(texture)
          node.setRect(QRectF(0., 0., 20., 20.))
          node.setSourceRect(QRectF(0., 0., 4., 4.))
          held.extend((own, texture, clear))
          seen.append((own.textureId(), texture.hasAlphaChannel(),
                       clear.hasAlphaChannel(), texture.textureSize(),
                       texture.nativeInterface(native).nativeTexture()))
        except Exception as exception:
          failed.append(exception)
        return node

    window = self.shown(Shows())
    self.assertEqual(failed, [])
    self.assertIsInstance(held[1], QSGTexture)
    number, first, second, size, same = seen[0]
    self.assertGreater(number, 0)
    self.assertEqual(same, number)
    self.assertEqual((first, second), (False, True))
    self.assertEqual(size, QSize(4, 4))
    self.assertEqual(
        self.dots(window, (10, 10), (30, 10)), ['#ff0000', '#ffffff'])
    window.close()

  def test_context(self) -> None:
    """A window may be told to draw with a context there is already."""
    if self.app.platformName() == 'offscreen':
      self.skipTest('there is no screen to draw on')
    context = QOpenGLContext()
    if not context.create():
      self.skipTest('this machine has no OpenGL')
    device = QQuickGraphicsDevice.fromOpenGLContext(context)
    self.assertFalse(device.isNull())
    window, frames, used = QQuickWindow(), [], []
    window.setGraphicsDevice(device)
    window.beforeRendering.connect(
        lambda: used.append(QOpenGLContext.currentContext()))
    window.frameSwapped.connect(lambda: frames.append(1))
    window.show()
    self.until(lambda: frames)
    self.assertIs(used[0], context)
    names = QSGRendererInterface.Resource
    self.assertEqual(
        window.rendererInterface().getResource(
            window, names.OpenGLContextResource),
        context.uglySide.getAddress())
    window.close()
