"""
TestPicturesGiven has a program give the pictures a scene asks for, at once
or later, and move what is drawn. By hand: Qt calls what the program wrote,
and Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QPointF, QSize, QUrl
from cutienator.QtGui import QColor, QGuiApplication, QImage, QMatrix4x4
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQml import QQmlImageProviderBase
from cutienator.QtQuick import QQuickAsyncImageProvider
from cutienator.QtQuick import QQuickImageProvider, QQuickImageResponse
from cutienator.QtQuick import QQuickItem, QQuickTextureFactory
from cutienator.QtQuick import QQuickTransform, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface, QSGTexture
from cutienator.QtQuick import QSGTextureProvider

from tests.kept_test import KeptTest

KIND = QQmlImageProviderBase.ImageType
SHOW = b"""import QtQuick
Image { width: 20; height: 10; cache: false; source: "image://own/%s" }
"""


def colored(color: str, size: QSize = QSize(20, 10)) -> QImage:
  """Gives an image in one color."""
  image = QImage(size, QImage.Format.Format_RGB32)
  image.fill(QColor(color))
  return image


class Factory(QQuickTextureFactory):
  """Makes a texture of a program's image when it is drawn."""

  def __init__(self, color: str) -> None:
    """Nobody has asked yet."""
    super().__init__()
    self.own, self.asked = colored(color), []  # type: Any

  def createTexture(self, window: QQuickWindow) -> QSGTexture:
    """Has the window make it."""
    self.asked.append(('createTexture', window))
    return window.createTextureFromImage(self.own)

  def textureSize(self) -> QSize:
    """As large as the image."""
    self.asked.append(('textureSize', None))
    return self.own.size()

  def textureByteCount(self) -> int:
    """Four bytes a dot."""
    self.asked.append(('textureByteCount', None))
    return self.own.sizeInBytes()

  def image(self) -> QImage:
    """Notes what Qt's own says: nothing."""
    self.asked.append(('image', super().image().isNull()))
    return self.own


class Later(QQuickImageResponse):
  """Has its picture when the program says so."""

  def __init__(self, name: str) -> None:
    """It has none yet."""
    super().__init__()
    self.name, self.asked, self.factory = name, [], None  # type: Any

  def textureFactory(self) -> QQuickTextureFactory:
    """Gives it."""
    self.asked.append('textureFactory')
    self.factory = QQuickTextureFactory.textureFactoryForImage(
        colored(self.name))
    return self.factory

  def errorString(self) -> str:
    """One name is wrong."""
    said = super().errorString()
    self.asked.append(('errorString', said))
    return 'no such picture' if self.name == 'none' else said

  def cancel(self) -> None:
    """Nobody waits for it any more."""
    self.asked.append('cancel')
    super().cancel()


class Waiting(QQuickAsyncImageProvider):
  """Gives an answer for each picture."""

  def __init__(self) -> None:
    """Nobody has asked yet."""
    super().__init__()
    self.answers, self.asked = [], []  # type: Any

  def requestImageResponse(self, name: str, size: QSize) -> Later:
    """Notes what is asked for."""
    self.asked.append((name, QSize(size)))
    self.answers.append(Later(name))
    return self.answers[-1]


class Painted(QQuickImageProvider):
  """Gives textures a program makes."""

  def __init__(self) -> None:
    """It gives textures."""
    super().__init__(KIND.Texture)
    self.made = []  # type: List[Factory]

  def requestTexture(self, name: str, size: Any, wanted: QSize) -> Factory:
    """Gives one in the color that is named."""
    self.made.append(Factory(name))
    if size is not None:
      size.setWidth(20)
      size.setHeight(10)
    return self.made[-1]


class Shift(QQuickTransform):
  """Moves an item to the right, or makes it larger."""

  def __init__(self, right: float, scale: float) -> None:
    """By so much."""
    super().__init__()
    self.right, self.scale, self.count = right, scale, 0

  def applyTo(self, matrix: QMatrix4x4) -> None:
    """Adds itself to what there is."""
    self.count += 1
    matrix.translate(self.right, 0.)
    matrix.scale(self.scale)


class TestPicturesGiven(KeptTest):
  """QQuickImageResponse, QQuickTextureFactory and QQuickTransform."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scene is drawn by the processor."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def asking(self, name: bytes, provider: Any) -> Any:
    """Gives an item that asks the provider for a picture."""
    self.engine = QQmlEngine()
    self.engine.addImageProvider('own', provider)
    self.component = QQmlComponent(self.engine)
    self.component.setData(QByteArray(SHOW % name), QUrl('file:///a.qml'))
    self.assertEqual(self.component.errorString(), '')
    return self.component.create()

  def shown(self, item: Any) -> QImage:
    """Gives the picture of a window with the item in it."""
    one, frames = QQuickWindow(), []
    one.resize(20, 10)
    item.setParentItem(one.contentItem())
    one.frameSwapped.connect(lambda: frames.append(1))
    one.show()
    self.until(lambda: frames)
    picture = one.grabWindow()
    item.setParentItem(None)
    one.close()
    return picture

  def status(self, item: Any) -> int:
    """Gives how far an Image is: 1 ready, 2 loading, 3 wrong."""
    return item.property('status').toInt()[0]

  def test_later(self) -> None:
    """A picture is there when its answer says so."""
    provider = Waiting()
    self.assertEqual(provider.imageType(), KIND.ImageResponse)
    self.assertTrue(
        provider.flags()
        & QQmlImageProviderBase.Flag.ForceAsynchronousImageLoading)
    item = self.asking(b'lime', provider)
    self.until(lambda: provider.answers)
    one = provider.answers[0]
    self.assertEqual(provider.asked[0][0], 'lime')
    self.assertEqual(self.status(item), 2)
    self.assertNotIn('textureFactory', one.asked)
    one.finished.emit()
    self.until(lambda: self.status(item) == 1)
    self.assertIn(('errorString', ''), one.asked)
    self.assertIn('textureFactory', one.asked)
    self.assertNotIn('cancel', one.asked)
    self.assertEqual(
        self.shown(item).pixelColor(5, 5), QColor('lime'))

  def test_later_wrong(self) -> None:
    """An answer may be that there is no such picture."""
    provider = Waiting()
    item = self.asking(b'none', provider)
    self.until(lambda: provider.answers)
    one = provider.answers[0]
    one.finished.emit()
    self.until(lambda: self.status(item) == 3)
    self.assertNotIn('textureFactory', one.asked)

  def test_not_wanted(self) -> None:
    """An answer nobody waits for any more is told so."""
    provider = Waiting()
    item = self.asking(b'lime', provider)
    self.until(lambda: provider.answers)
    item.setProperty('source', QUrl())
    one = provider.answers[0]
    self.until(lambda: 'cancel' in one.asked)
    self.assertNotIn('textureFactory', one.asked)
    one.finished.emit()

  def test_textures(self) -> None:
    """A texture is made by the program in the window that draws it."""
    provider = Painted()
    self.assertEqual(provider.imageType(), KIND.Texture)
    item = self.asking(b'red', provider)
    self.until(lambda: self.status(item) == 1)
    self.assertEqual(
        self.shown(item).pixelColor(5, 5), QColor('red'))
    asked = provider.made[0].asked
    names = [name for name, _ in asked]
    self.assertIn('textureSize', names)
    windows = [one for name, one in asked if name == 'createTexture']
    self.assertEqual(len(windows), 1)
    self.assertIsInstance(windows[0], QQuickWindow)
    self.assertEqual(item.property('sourceSize').value(), QSize(20, 10))

  def test_factory_of_qt(self) -> None:
    """The factory Qt makes of an image."""
    one = QQuickTextureFactory.textureFactoryForImage(colored('red'))
    self.assertEqual(one.textureSize(), QSize(20, 10))
    self.assertEqual(one.textureByteCount(), 20 * 10 * 4)
    self.assertEqual(one.image(), colored('red'))
    window, frames = QQuickWindow(), []
    window.frameSwapped.connect(lambda: frames.append(1))
    window.show()
    self.until(lambda: frames)
    texture = one.createTexture(window)
    self.assertIsInstance(texture, QSGTexture)
    self.assertEqual(texture.textureSize(), QSize(20, 10))
    self.assertFalse(texture.hasAlphaChannel())
    window.close()
    mine = Factory('red')
    self.assertEqual(mine.image(), colored('red'))
    self.assertEqual(mine.asked, [('image', True)])
    self.assertIsNone(QQuickTextureFactory.textureFactoryForImage(QImage()))

  def test_let_go(self) -> None:
    """An engine that was told to let go of a provider has none."""
    engine, one = QQmlEngine(), Painted()
    engine.addImageProvider('own', one)
    self.assertIs(engine.imageProvider('own'), one)
    engine.removeImageProvider('other')
    self.assertIs(engine.imageProvider('own'), one)
    engine.removeImageProvider('own')
    self.assertIsNone(engine.imageProvider('own'))

  def test_moved(self) -> None:
    """A program's own way to move an item, one before another."""
    item, moved, larger = QQuickItem(), Shift(7., 1.), Shift(0., 3.)
    place = QPointF(1., 1.)
    self.assertEqual(item.mapToItem(None, place), QPointF(1., 1.))
    moved.appendToItem(item)
    self.assertEqual(item.mapToItem(None, place), QPointF(8., 1.))
    #  The first in the list is the first to be done with the place.
    larger.appendToItem(item)
    self.assertEqual(item.mapToItem(None, place), QPointF(24., 3.))
    larger.prependToItem(item)
    self.assertEqual(item.mapToItem(None, place), QPointF(10., 3.))
    self.assertEqual(moved.count > 0 and larger.count > 0, True)
    self.assertEqual(item.transform().count(), 2)

  def test_moved_anew(self) -> None:
    """What moved an item says that it does so otherwise now."""
    one, frames = QQuickWindow(), []
    item, moved = QQuickItem(), Shift(7., 1.)
    item.setFlag(QQuickItem.Flag.ItemHasContents)
    item.setParentItem(one.contentItem())
    moved.appendToItem(item)
    one.frameSwapped.connect(lambda: frames.append(1))
    one.show()
    self.until(lambda: frames)
    count, drawn = moved.count, len(frames)
    self.assertGreater(count, 0)
    moved.right = 9.
    moved.update()
    self.until(lambda: len(frames) > drawn and moved.count > count)
    self.assertEqual(
        item.mapToItem(None, QPointF(0., 0.)), QPointF(9., 0.))
    one.close()

  def test_provider_of_textures(self) -> None:
    """What gives a texture to others tells when it is another."""

    class Own(QSGTextureProvider):
      """Has none."""

      def texture(self) -> Any:
        """Gives it."""
        return None

    one, told = Own(), []
    one.textureChanged.connect(lambda: told.append(1))
    one.textureChanged.emit()
    self.assertEqual(told, [1])
    self.assertIsNone(one.texture())
