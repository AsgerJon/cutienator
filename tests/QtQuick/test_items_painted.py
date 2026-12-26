"""
TestItemsPainted has a program paint what lies in a window of QtQuick, with
no graphics card, and looks at the dots. By hand: Charon makes no class of a
program, and what draws is left to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QRect, QRectF, QSize, QSizeF, QUrl
from cutienator.QtGui import QColor, QGuiApplication, QImage, QPainter
from cutienator.QtQuick import QQuickItem, QQuickItemGrabResult
from cutienator.QtQuick import QQuickPaintedItem, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface, QSGTexture
from cutienator.QtQuick import QSGTextureProvider

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

RED, LIME, BLUE = QColor('red'), QColor('lime'), QColor('blue')
CHANGE = QQuickItem.ItemChange


class Box(QQuickPaintedItem):
  """Paints a green box, and notes what Qt asks of it."""

  def __init__(self, parent: Any = None) -> None:
    """Nothing is asked yet."""
    super().__init__(parent)
    self.sizes, self.nodes, self.changes = [], [], []  # type: Any
    self.given, self.freed = [], 0  # type: Any

  def paint(self, painter: QPainter) -> None:
    """Paints from the middle on, as large as Qt says that it is."""
    here = self.contentsBoundingRect()
    self.sizes.append((here, painter.device().width(),
                       painter.device().height(),
                       painter.testRenderHint(
                           QPainter.RenderHint.Antialiasing)))
    painter.fillRect(QRectF(5., 5., 10., 10.), LIME)

  def updatePaintNode(self, node: Any, data: Any) -> Any:
    """Hands it on, and asks for the texture while it may."""
    made = super().updatePaintNode(node, data)
    self.nodes.append((node, made))
    provider = self.textureProvider()
    self.given.append((self.isTextureProvider(), provider))
    return made

  def itemChange(self, change: Any, value: Any) -> None:
    """Notes what changes."""
    self.changes.append(change)
    super().itemChange(change, value)

  def releaseResources(self) -> None:
    """Notes that it is to let go."""
    self.freed += 1
    super().releaseResources()


class TestItemsPainted(KeptTest, InFolder):
  """QQuickPaintedItem, and pictures taken of an item."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scene is drawn by the processor."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def shown(self, *items: Any) -> Any:
    """Gives a window that has drawn the items."""
    one, frames = QQuickWindow(), []
    one.setColor(BLUE)
    one.resize(60, 40)
    for item in items:
      item.setParentItem(one.contentItem())
    one.frameSwapped.connect(lambda: frames.append(1))
    one.frames = frames
    one.show()
    self.until(lambda: frames)
    return one

  def dots(self, image: QImage, one: Any, *places: Any) -> List[str]:
    """Gives the colors at some places."""
    ratio = image.width() / one.width()
    return [image.pixelColor(int(x * ratio), int(y * ratio)).name()
            for x, y in places]

  def test_settings(self) -> None:
    """Each is read back, and most tell of it."""
    one = Box()
    one.setSize(QSizeF(30., 20.))
    for name in ('opaquePainting', 'mipmap'):
      self.assertFalse(getattr(one, name)())
      self.assertKept(one, name, True, False)
    self.assertFalse(one.antialiasing())
    self.assertKept(one, 'antialiasing', True, False)
    self.assertKept(one, 'fillColor', RED, QColor(1, 2, 3, 4))
    self.assertKept(one, 'textureSize', QSize(7, 8), QSize(9, 5))
    kinds = QQuickPaintedItem.RenderTarget
    self.assertEqual(one.renderTarget(), kinds.Image)
    self.assertKept(one, 'renderTarget', kinds.FramebufferObject,
                    kinds.InvertedYFramebufferObject)
    self.assertTrue(one.isTextureProvider())

  def test_told(self) -> None:
    """A program may tell of a change itself."""
    one = Box()
    for name in ('fillColor', 'contentsSize', 'contentsScale',
                 'renderTarget', 'textureSize'):
      heard = []  # type: List[str]
      signal = getattr(one, '%sChanged' % name)
      signal.connect(lambda: heard.append(name))
      signal.emit()
      self.assertEqual(heard, [name])

  def test_contents(self) -> None:
    """What is painted is as large as the item, or as its contents."""
    one, told = Box(), []
    one.setSize(QSizeF(30., 20.))
    self.assertEqual(one.contentsBoundingRect(), QRectF(0., 0., 30., 20.))
    self.assertKept(one, 'contentsSize', QSize(50, 10), QSize(20, 15))
    self.assertEqual(one.contentsBoundingRect(), QRectF(0., 0., 30., 20.))
    self.assertEqual(one.contentsScale(), 1.)
    self.assertKept(one, 'contentsScale', 3., 2.)
    self.assertEqual(one.contentsBoundingRect(), QRectF(0., 0., 40., 30.))
    one.contentsSizeChanged.connect(lambda: told.append(1))
    one.resetContentsSize()
    self.assertEqual(told, [1])
    self.assertEqual(one.contentsSize(), QSize())
    self.assertFalse(one.contentsSize().isValid())
    self.assertEqual(one.contentsBoundingRect(), QRectF(0., 0., 30., 20.))

  def test_hints(self) -> None:
    """A hint is set and taken back, alone and all together."""
    one, hints = Box(), QQuickPaintedItem.PerformanceHint
    fast = hints.FastFBOResizing
    self.assertFalse(one.performanceHints() & fast)
    one.setPerformanceHint(fast)
    self.assertTrue(one.performanceHints() & fast)
    one.setPerformanceHint(fast, False)
    self.assertFalse(one.performanceHints() & fast)
    one.setPerformanceHints(fast)
    self.assertTrue(one.performanceHints() & fast)
    one.setPerformanceHints(QQuickPaintedItem.PerformanceHints())
    self.assertFalse(one.performanceHints() & fast)

  def test_painted(self) -> None:
    """A program's own paints over the color it is filled with."""
    item = Box()
    item.setSize(QSizeF(20., 20.))
    item.setX(10.)
    item.setFillColor(RED)
    item.setAntialiasing(True)
    one = self.shown(item)
    self.assertEqual(item.sizes[0][0], QRectF(0., 0., 20., 20.))
    self.assertTrue(item.sizes[0][3])
    places = (3, 3), (12, 2), (20, 10), (28, 18), (40, 30)
    self.assertEqual(
        self.dots(one.grabWindow(), one, *places),
        ['#0000ff', '#ff0000', '#00ff00', '#ff0000', '#0000ff'])
    #  The first time there is no node yet; Qt keeps the one it is given.
    self.assertIsNone(item.nodes[0][0])
    made = item.nodes[0][1]
    self.assertIsNotNone(made)
    before = len(item.nodes)
    item.setFillColor(QColor(0, 0, 0, 0))
    self.until(lambda: len(item.nodes) > before)
    self.assertIs(item.nodes[before][0], made)
    self.assertEqual(
        self.dots(one.grabWindow(), one, (12, 2), (20, 10)),
        ['#0000ff', '#00ff00'])
    #  With a size of its own the texture is painted smaller, and drawn as
    #  large as before.
    count = len(item.sizes)
    item.setAntialiasing(False)
    item.setTextureSize(QSize(10, 10))
    item.update()
    self.until(lambda: len(item.sizes) > count)
    self.assertEqual(item.sizes[-1][1:], (10, 10, False))
    one.close()

  def test_part(self) -> None:
    """Only the part that is to be painted anew is."""
    item, clips = Box(), []

    def paint(painter: QPainter) -> None:
      """Notes what may be painted."""
      clips.append(painter.clipBoundingRect())
      painter.fillRect(QRectF(0., 0., 20., 20.), LIME)

    item.paint = paint
    item.setSize(QSizeF(20., 20.))
    item.setTextureSize(QSize(20, 20))
    one = self.shown(item)
    self.assertTrue(clips)
    count = len(clips)
    item.update(QRect(2, 3, 5, 6))
    self.until(lambda: len(clips) > count)
    self.assertEqual(clips[count], QRectF(2., 3., 5., 6.))
    one.close()

  def test_provider(self) -> None:
    """An item gives its texture to others, while the scene is drawn."""
    item = Box()
    item.setSize(QSizeF(20., 20.))
    self.assertIsNone(item.textureProvider())
    one = self.shown(item)
    is_, provider = item.given[0]
    self.assertTrue(is_)
    self.assertIsInstance(provider, QSGTextureProvider)
    told = []  # type: List[int]
    provider.textureChanged.connect(lambda: told.append(1))
    count = len(item.nodes)
    item.update()
    self.until(lambda: len(item.nodes) > count)
    self.assertTrue(told)
    texture = provider.texture()
    self.assertIsInstance(texture, QSGTexture)
    #  Taken out of the window it lets go of it, and has another one in
    #  the next.
    item.setParentItem(None)
    one.close()
    count = len(item.given)
    other = self.shown(item)
    self.until(lambda: len(item.given) > count)
    is_, second = item.given[count]
    self.assertTrue(is_)
    self.assertIsInstance(second, QSGTextureProvider)
    self.assertIsNot(second, provider)
    other.close()

  def test_changes(self) -> None:
    """An item hears what is done to it, and is told to let go."""
    item, other = Box(), QQuickItem()
    heard = []  # type: List[Any]
    item.windowChanged.connect(heard.append)
    one = QQuickWindow()
    item.setParentItem(one.contentItem())
    self.assertIn(CHANGE.ItemSceneChange, item.changes)
    self.assertIn(CHANGE.ItemParentHasChanged, item.changes)
    self.assertEqual(len(heard), 1)
    self.assertIs(heard[0], one)
    for do, wanted in (
        (lambda: other.setParentItem(item), CHANGE.ItemChildAddedChange),
        (lambda: other.setParentItem(None), CHANGE.ItemChildRemovedChange),
        (lambda: item.setOpacity(.5), CHANGE.ItemOpacityHasChanged),
        (lambda: item.setRotation(9.), CHANGE.ItemRotationHasChanged),
        (lambda: item.setScale(2.), CHANGE.ItemScaleHasChanged),
        (lambda: item.setVisible(False), CHANGE.ItemVisibleHasChanged),
        (lambda: item.setEnabled(False), CHANGE.ItemEnabledHasChanged)):
      with self.subTest(wanted=wanted):
        del item.changes[:]
        do()
        self.assertIn(wanted, item.changes)
    self.assertEqual(item.freed, 0)
    item.setParentItem(None)
    self.assertEqual(item.freed, 1)
    self.assertEqual(heard[1:], [None])
    item.windowChanged.emit(one)
    self.assertIs(heard[2], one)

  def test_picture(self) -> None:
    """A picture is taken of one item alone, and saved."""
    item = Box()
    item.setSize(QSizeF(20., 20.))
    item.setFillColor(RED)
    one = self.shown(item)
    ready = []  # type: List[int]
    taken = item.grabToImage()
    self.assertIsInstance(taken, QQuickItemGrabResult)
    self.assertTrue(taken.image().isNull())
    taken.ready.connect(lambda: ready.append(1))
    self.until(lambda: ready)
    image = taken.image()
    self.assertEqual(image.size(), QSize(20, 20))
    self.assertEqual(image.pixelColor(2, 2), RED)
    self.assertEqual(image.pixelColor(10, 10), LIME)
    self.assertEqual(taken.url().scheme(), 'itemgrabber')
    self.assertTrue(taken.saveToFile('%s/one.png' % self.folder))
    place = QUrl.fromLocalFile('%s/two.bmp' % self.folder)
    self.assertTrue(taken.saveToFile(place))
    self.assertFalse(taken.saveToFile('%s/none/one.png' % self.folder))
    self.assertFalse(taken.saveToFile(QUrl('http://127.0.0.1:9/a.png')))
    for name, begin in (('one.png', b'\x89PNG'), ('two.bmp', b'BM')):
      with self.subTest(name=name):
        self.assertTrue(self.read(name).startswith(begin))
        self.assertEqual(QImage(name).pixelColor(10, 10), LIME)
    small = item.grabToImage(QSize(10, 5))
    small.ready.connect(lambda: ready.append(2))
    self.until(lambda: len(ready) > 1)
    self.assertEqual(small.image().size(), QSize(10, 5))
    small.ready.emit()
    self.assertEqual(ready, [1, 2, 2])
    one.close()
