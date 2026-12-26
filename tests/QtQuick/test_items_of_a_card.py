"""
TestItemsOfACard has a program draw by itself into what lies in a window of
QtQuick: QQuickRhiItem and its renderer. By hand: Qt calls them while it
draws a frame, and Charon draws none. The backend is the one of Qt that
draws nothing, and still asks for all.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QCoreApplication, QEvent, QRectF, QSize
from cutienator.QtCore import QSizeF
from cutienator.QtGui import QColor, QRhiDepthStencilClearValue
from cutienator.QtGui import QRhiTexture
from cutienator.QtQuick import QQuickRhiItem, QQuickRhiItemRenderer
from cutienator.QtQuick import QSGTexture, QSGTextureProvider

from tests.quick_scene import QuickScene

FORMAT = QQuickRhiItem.TextureFormat


class Renderer(QQuickRhiItemRenderer):
  """Clears what it draws into, and notes what Qt asks."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.seen, self.again = [], 0  # type: Any

  def initialize(self, commands: Any) -> None:
    """Notes what there is to draw into."""
    color, target = self.colorTexture(), self.renderTarget()
    self.seen.append(('initialize', color and (
        color.format(), color.pixelSize()), target is not None))

  def synchronize(self, item: Any) -> None:
    """Reads the item, while the program stands still."""
    self.seen.append(('synchronize', item))

  def render(self, commands: Any) -> None:
    """Clears it, and asks for more while it is to."""
    self.seen.append(('render', self.renderTarget() is not None))
    if self.renderTarget() is not None:
      commands.beginPass(self.renderTarget(), QColor(255, 0, 0),
                         QRhiDepthStencilClearValue(1., 0))
      commands.endPass()
    if self.again:
      self.again -= 1
      self.update()


class Item(QQuickRhiItem):
  """Has a renderer of the program, and notes what Qt asks."""

  def __init__(self) -> None:
    """It is as large as it is asked to be."""
    super().__init__()
    self.made, self.asked = [], []  # type: Any
    self.setSize(QSizeF(20., 10.))

  def createRenderer(self) -> QQuickRhiItemRenderer:
    """One of the program."""
    self.made.append(Renderer())
    return self.made[-1]

  def updatePaintNode(self, node: Any, data: Any) -> Any:
    """Hands it on."""
    made = super().updatePaintNode(node, data)
    self.asked.append(('updatePaintNode', node, made))
    return made

  def event(self, event: QEvent) -> bool:
    """Notes those that a program sends."""
    said = super().event(event)
    if event.type() == QEvent.Type.User:
      self.asked.append(('event', said))
    return said

  def geometryChange(self, new: QRectF, old: QRectF) -> None:
    """Notes where it goes."""
    self.asked.append(('geometryChange', QRectF(new), QRectF(old)))
    super().geometryChange(new, old)

  def releaseResources(self) -> None:
    """Notes that it is to let go."""
    self.asked.append(('releaseResources',))
    super().releaseResources()

  def isTextureProvider(self) -> bool:
    """Hands it on."""
    said = super().isTextureProvider()
    self.asked.append(('isTextureProvider', said))
    return said

  def textureProvider(self) -> Any:
    """Hands it on."""
    said = super().textureProvider()
    self.asked.append(('textureProvider', said))
    return said


class TestItemsOfACard(QuickScene):
  """QQuickRhiItem and QQuickRhiItemRenderer."""

  def shown(self) -> Item:
    """Gives an item that has been drawn once."""
    item = Item()
    item.setParentItem(self.scene().contentItem())
    self.frame()
    return item

  def test_settings(self) -> None:
    """Each is read back, and tells of it."""
    one = Item()
    self.assertEqual(one.colorBufferFormat(), FORMAT.RGBA8)
    self.assertKept(one, 'colorBufferFormat', FORMAT.RGBA16F,
                    FORMAT.RGB10A2)
    self.assertFalse(one.isMirrorVerticallyEnabled())
    self.assertKept(one, 'mirrorVertically', True, False,
                    ask='isMirrorVerticallyEnabled')
    self.assertFalse(one.alphaBlending())
    self.assertKept(one, 'alphaBlending', True, False)
    self.assertKept(one, 'fixedColorBufferWidth', 7, 8)
    self.assertKept(one, 'fixedColorBufferHeight', 5, 9)
    self.assertEqual(one.fixedColorBufferWidth(), 8)
    self.assertKept(one, 'sampleCount', 4, 1)
    self.assertTrue(one.isAutoRenderTargetEnabled())

    class Open(Item):
      """One that says how it is drawn into; Qt keeps that to classes
      built on its own."""

    other, told = Open(), []
    other.autoRenderTargetChanged.connect(lambda: told.append(1))
    other.setAutoRenderTarget(False)
    self.assertFalse(other.isAutoRenderTargetEnabled())
    other.setAutoRenderTarget(False)
    self.assertEqual(told, [1])
    other.setAutoRenderTarget(True)
    self.assertTrue(other.isAutoRenderTargetEnabled())
    self.assertEqual(told, [1, 1])

  def test_told(self) -> None:
    """A program may tell of a change itself."""
    one = Item()
    for name in (
        'sampleCount', 'colorBufferFormat', 'autoRenderTarget',
        'mirrorVertically', 'alphaBlending', 'fixedColorBufferWidth',
        'fixedColorBufferHeight', 'effectiveColorBufferSize'):
      heard = []  # type: List[str]
      signal = getattr(one, '%sChanged' % name)
      signal.connect(lambda: heard.append(name))
      signal.emit()
      self.assertEqual(heard, [name])

  def test_drawn(self) -> None:
    """The renderer is made once, told of the item, and draws."""
    item, told = Item(), []
    item.effectiveColorBufferSizeChanged.connect(lambda: told.append(1))
    self.assertTrue(item.effectiveColorBufferSize().isEmpty())
    item.setParentItem(self.scene().contentItem())
    self.frame()
    self.assertEqual(len(item.made), 1)
    one = item.made[0]
    self.assertEqual([each[0] for each in one.seen],
                     ['initialize', 'synchronize', 'render'])
    self.assertEqual(one.seen[0][1:], (
        (QRhiTexture.Format.RGBA8, QSize(20, 10)), True))
    self.assertIs(one.seen[1][1], item)
    self.assertEqual(one.seen[2][1], True)
    self.assertEqual(item.effectiveColorBufferSize(), QSize(20, 10))
    self.assertEqual(told, [1])
    #  With nothing new there is nothing to draw.
    del one.seen[:]
    self.frame()
    self.assertEqual(one.seen, [])
    item.setFixedColorBufferWidth(8)
    item.setFixedColorBufferHeight(6)
    item.setColorBufferFormat(FORMAT.RGBA16F)
    self.frame()
    self.assertEqual(one.seen[0][1:], (
        (QRhiTexture.Format.RGBA16F, QSize(8, 6)), True))
    self.assertEqual(item.effectiveColorBufferSize(), QSize(8, 6))
    self.assertEqual(told, [1, 1])
    self.assertEqual(len(item.made), 1)

  def test_drawn_again(self) -> None:
    """A renderer that asks for it draws in the next frame too."""
    item = Item()
    window, drawn = self.scene(), []
    item.setParentItem(window.contentItem())
    self.frame()
    one = item.made[0]
    self.control.renderRequested.connect(lambda: drawn.append(1))
    one.again = 2
    item.update()
    del one.seen[:]
    for count in (1, 2, 3, 3):
      self.frame()
      self.assertEqual(
          [each[0] for each in one.seen].count('render'), count)
    #  The item itself was read anew but once.
    self.assertEqual(
        [each[0] for each in one.seen].count('synchronize'), 1)

  def test_target_of_its_own(self) -> None:
    """A renderer may be left to make its own target."""
    item = Item()
    item.setAutoRenderTarget(False)
    item.setParentItem(self.scene().contentItem())
    self.frame()
    one = item.made[0]
    self.assertEqual(one.seen[0][1:], (
        (QRhiTexture.Format.RGBA8, QSize(20, 10)), False))
    self.assertEqual(one.seen[2], ('render', False))

  def test_asked(self) -> None:
    """What Qt asks of the item comes to the program, and goes on."""
    item = self.shown()
    first = [one for one in item.asked if one[0] == 'updatePaintNode']
    self.assertEqual(len(first), 1)
    self.assertIsNone(first[0][1])
    self.assertIsNotNone(first[0][2])
    self.assertEqual(item.asked[0], (
        'geometryChange', QRectF(0., 0., 20., 10.), QRectF()))
    del item.asked[:]
    told = []  # type: List[str]
    item.widthChanged.connect(lambda: told.append('width'))
    item.heightChanged.connect(lambda: told.append('height'))
    item.setSize(QSizeF(30., 10.))
    self.assertEqual(told, ['width'])
    self.assertEqual(item.asked, [(
        'geometryChange', QRectF(0., 0., 30., 10.),
        QRectF(0., 0., 20., 10.))])
    #  Another size is drawn anew, by the same node; another place is not.
    self.frame()
    self.assertEqual(item.asked[1][0], 'updatePaintNode')
    self.assertIs(item.asked[1][1], first[0][2])
    self.assertEqual(item.effectiveColorBufferSize(), QSize(30, 10))
    count = len(item.made[0].seen)
    item.setX(5.)
    self.frame()
    self.assertEqual(len(item.made[0].seen), count)
    del item.asked[:]
    #  QObject takes each event of a program's own, and hands it on to
    #  'customEvent'.
    self.assertTrue(
        QCoreApplication.sendEvent(item, QEvent(QEvent.Type.User)))
    self.assertEqual(item.asked, [('event', True)])
    self.assertFalse(QCoreApplication.sendEvent(
        item, QEvent(QEvent.Type.EnterWhatsThisMode)))
    del item.asked[:]
    item.setParentItem(None)
    self.assertIn(('releaseResources',), item.asked)
    #  It has let go of all: back in the window it begins anew.
    self.frame()
    self.assertEqual(len(item.made), 1)
    item.setParentItem(self.window.contentItem())
    self.frame()
    self.assertEqual(len(item.made), 2)
    self.assertEqual([each[0] for each in item.made[1].seen],
                     ['initialize', 'synchronize', 'render'])

  def test_provider(self) -> None:
    """What was drawn may be handed to others."""
    item, told = self.shown(), []  # type: Any
    self.assertTrue(item.isTextureProvider())
    provider = item.textureProvider()
    self.assertIsInstance(provider, QSGTextureProvider)
    self.assertEqual([one[0] for one in item.asked[-2:]],
                     ['isTextureProvider', 'textureProvider'])
    texture = provider.texture()
    self.assertIsInstance(texture, QSGTexture)
    self.assertEqual(texture.textureSize(), QSize(20, 10))
    self.assertFalse(texture.hasAlphaChannel())
    provider.textureChanged.connect(lambda: told.append(1))
    item.setAlphaBlending(True)
    self.frame()
    self.assertEqual(told, [1])
    self.assertTrue(provider.texture().hasAlphaChannel())
