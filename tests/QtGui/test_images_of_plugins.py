"""
TestImagesOfPlugins asks the plugins of Qt for what reads and writes one
format, has a program write a format of its own, and asks the readers what
lies in a file. By hand: Charon leaves what works on files to it, and makes
no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import struct
import sys
from typing import Any, List, Optional

from cutienator.QtCore import QBuffer, QByteArray, QIODevice, QLibrary
from cutienator.QtCore import QLibraryInfo, QPluginLoader, QRect, QSize
from cutienator.QtCore import QVariant
from cutienator.QtGui import QColor, QGuiApplication, QImage
from cutienator.QtGui import QImageIOHandler, QImageIOPlugin, QImageReader
from cutienator.QtGui import QImageWriter, QMovie, QPixmap

from tests.QtGui.test_images_and_pages import film
from tests.in_folder import InFolder

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
OPTION = QImageIOHandler.ImageOption


def icons(*sizes: int) -> bytes:
  """Gives a file of icons, a square of each size: the first red, the second
  blue."""
  heads, bodies = b'', b''
  at = 6 + 16 * len(sizes)
  for size, dot in zip(sizes, (b'\0\0\xff\xff', b'\xff\0\0\xff')):
    body = struct.pack('<IiiHHIIiiII', 40, size, 2 * size, 1, 32, 0, 0, 0,
                       0, 0, 0)
    body += dot * (size * size) + bytes(((size + 31) // 32) * 4 * size)
    heads += struct.pack('<BBBBHHII', size, size, 0, 0, 1, 32, len(body),
                         at + len(bodies))
    bodies += body
  return struct.pack('<HHH', 0, 1, len(sizes)) + heads + bodies


class Dots(QImageIOHandler):
  """Reads and writes a format of a program: a size, and one color."""

  def __init__(self) -> None:
    """Nothing has been asked yet."""
    super().__init__()
    self.taken = []  # type: List[Any]

  def canRead(self) -> bool:
    """Whether the file begins as it should."""
    self.taken.append('canRead')
    return bytes(self.device().peek(4)) == b'DOTS'

  def read(self, image: Optional[QImage]) -> bool:
    """Reads it into the image."""
    if not self.canRead():
      return False
    data = bytes(self.device().read(9))
    made = QImage(data[4], data[5], QImage.Format.Format_RGB32)
    made.fill(QColor(*data[6:9]))
    image.swap(made)
    return True

  def write(self, image: QImage) -> bool:
    """Hands it on: Qt's own writes nothing."""
    self.taken.append(('write', image.width()))
    return super().write(image)

  def option(self, option: QImageIOHandler.ImageOption) -> QVariant:
    """Hands it on."""
    self.taken.append(('option', option))
    return super().option(option)

  def setOption(self, option: QImageIOHandler.ImageOption,
                value: QVariant) -> None:
    """Hands it on."""
    self.taken.append(('setOption', option, value.value()))
    super().setOption(option, value)

  def supportsOption(self, option: QImageIOHandler.ImageOption) -> bool:
    """Hands it on."""
    self.taken.append(('supportsOption', option))
    return super().supportsOption(option)

  def jumpToNextImage(self) -> bool:
    """Hands it on."""
    self.taken.append('jumpToNextImage')
    return super().jumpToNextImage()

  def jumpToImage(self, number: int) -> bool:
    """Hands it on."""
    self.taken.append(('jumpToImage', number))
    return super().jumpToImage(number)

  def loopCount(self) -> int:
    """Hands it on."""
    self.taken.append('loopCount')
    return super().loopCount()

  def imageCount(self) -> int:
    """Hands it on."""
    self.taken.append('imageCount')
    return super().imageCount()

  def nextImageDelay(self) -> int:
    """Hands it on."""
    self.taken.append('nextImageDelay')
    return super().nextImageDelay()

  def currentImageNumber(self) -> int:
    """Hands it on."""
    self.taken.append('currentImageNumber')
    return super().currentImageNumber()

  def currentImageRect(self) -> QRect:
    """Hands it on."""
    self.taken.append('currentImageRect')
    return super().currentImageRect()


class DotsPlugin(QImageIOPlugin):
  """Gives what reads the format of the program."""

  def capabilities(self, device: Optional[QIODevice],
                   form: Any) -> QImageIOPlugin.Capabilities:
    """It reads, and does not write."""
    can = QImageIOPlugin.Capability
    return can.CanRead if bytes(form) == b'dots' else can.NULL

  def create(self, device: Optional[QIODevice],
             form: Any = b'') -> QImageIOHandler:
    """Gives one, at work on the device."""
    self.made = Dots()
    self.made.setDevice(device)
    self.made.setFormat(form)
    return self.made


class TestImagesOfPlugins(InFolder):
  """QImageIOHandler, QImageIOPlugin, QImageReader, QImageWriter, QMovie and
  QPixmap."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def plugin(self, name: str) -> QImageIOPlugin:
    """Gives the plugin of Qt for a format."""
    base = os.path.join(QLibraryInfo.path(
        QLibraryInfo.LibraryPath.PluginsPath), 'imageformats')
    names = os.listdir(base) if os.path.isdir(base) else []
    for each in sorted(names):
      if each.split('.')[0] in ('q%s' % name, 'libq%s' % name):
        if QLibrary.isLibrary(each):
          self.loader = QPluginLoader(os.path.join(base, each))
          one = self.loader.instance()
          self.assertIsInstance(one, QImageIOPlugin)
          return one
    return self.skipTest('Qt is here without its plugin for %s' % name)

  @staticmethod
  def device(data: bytes = b'') -> QBuffer:
    """Gives an open device that holds the bytes."""
    one = QBuffer()
    one.open(QIODevice.OpenModeFlag.ReadWrite)
    if data:
      one.write(data)
      one.seek(0)
    return one

  def test_film_of_a_plugin(self) -> None:
    """What reads a GIF, asked without a reader in between."""
    one, can = self.plugin('gif'), QImageIOPlugin.Capability
    self.assertEqual(one.capabilities(None, QByteArray(b'gif')), can.CanRead)
    self.assertEqual(one.capabilities(None, QByteArray(b'bmp')), can.NULL)
    held = self.device(film(3))
    self.assertEqual(one.capabilities(held, QByteArray()), can.CanRead)
    hand = one.create(held, QByteArray(b'hay'))
    self.assertIs(hand.device(), held)
    self.assertEqual(bytes(hand.format()), b'hay')
    self.assertTrue(hand.canRead())
    #  It found out what it is.
    self.assertEqual(bytes(hand.format()), b'gif')
    self.assertTrue(hand.supportsOption(OPTION.Animation))
    self.assertFalse(hand.supportsOption(OPTION.Quality))
    self.assertEqual(hand.option(OPTION.Size).value(), QSize(1, 1))
    self.assertIs(hand.option(OPTION.Animation).value(), True)
    self.assertEqual((hand.imageCount(), hand.loopCount()), (2, 3))
    self.assertEqual(hand.currentImageNumber(), -1)
    for number, color in enumerate((RED, BLUE)):
      image = QImage()
      self.assertTrue(hand.read(image))
      self.assertEqual(image.pixelColor(0, 0), color)
      self.assertEqual(hand.currentImageNumber(), number)
      self.assertEqual(hand.nextImageDelay(), 100)
    self.assertFalse(hand.read(QImage()))
    self.assertFalse(hand.canRead())
    #  Each of its pictures is a whole one: it names no part.
    self.assertEqual(hand.currentImageRect(), QRect())
    self.assertFalse(hand.write(QImage(1, 1, QImage.Format.Format_RGB32)))

  def test_photograph_of_a_plugin(self) -> None:
    """What writes a JPEG, with a setting that counts."""
    one, can = self.plugin('jpeg'), QImageIOPlugin.Capability
    self.assertEqual(one.capabilities(None, QByteArray(b'jpg')),
                     can.CanRead | can.CanWrite)
    image, lengths = QImage(32, 32, QImage.Format.Format_RGB32), []
    for at in range(32 * 32):
      image.setPixelColor(at % 32, at // 32, QColor(at % 251, at % 13, 9))
    for quality in (100, 1):
      held = self.device()
      hand = one.create(held, QByteArray(b'jpeg'))
      self.assertTrue(hand.supportsOption(OPTION.Quality))
      hand.setOption(OPTION.Quality, QVariant(quality))
      self.assertEqual(hand.option(OPTION.Quality).value(), quality)
      self.assertTrue(hand.write(image))
      self.assertEqual(bytes(held.data())[:2], b'\xff\xd8')
      lengths.append(held.size())
      held.seek(0)
      back = QImage()
      self.assertTrue(one.create(held, QByteArray(b'jpeg')).read(back))
      self.assertEqual(back.size(), QSize(32, 32))
    self.assertLess(lengths[1] * 2, lengths[0])

  def test_icons_of_a_plugin(self) -> None:
    """A file of two pictures, and the way to each."""
    one = self.plugin('ico')
    hand = one.create(self.device(icons(8, 16)), QByteArray(b'ico'))
    self.assertTrue(hand.canRead())
    self.assertEqual(hand.imageCount(), 2)
    self.assertTrue(hand.jumpToImage(1))
    self.assertFalse(hand.jumpToImage(2))
    image = QImage()
    self.assertTrue(hand.read(image))
    self.assertEqual((image.width(), image.pixelColor(3, 3)), (16, BLUE))
    self.assertFalse(hand.jumpToNextImage())
    self.assertTrue(hand.jumpToImage(0))
    self.assertTrue(hand.read(image))
    self.assertEqual((image.width(), image.pixelColor(3, 3)), (8, RED))
    self.assertTrue(hand.jumpToNextImage())

  def test_format_of_a_program(self) -> None:
    """A program reads its own format, and hands on all the rest."""
    plugin = DotsPlugin()
    held = self.device(b'DOTS' + bytes((5, 4, 0, 0, 255)))
    self.assertEqual(plugin.capabilities(held, b'dots'),
                     QImageIOPlugin.Capability.CanRead)
    one = plugin.create(held, QByteArray(b'dots'))
    self.assertEqual(bytes(one.format()), b'dots')
    self.assertIs(one.device(), held)
    del one.taken[:]
    #  Qt counts one picture where the program says that there is one.
    self.assertEqual(one.imageCount(), 1)
    self.assertEqual(one.taken, ['imageCount', 'canRead'])
    del one.taken[:]
    self.assertFalse(one.supportsOption(OPTION.Size))
    self.assertFalse(one.option(OPTION.Size).isValid())
    one.setOption(OPTION.Gamma, QVariant(.5))
    self.assertFalse(one.option(OPTION.Gamma).isValid())
    self.assertFalse(one.jumpToNextImage())
    self.assertFalse(one.jumpToImage(0))
    self.assertEqual((one.loopCount(), one.nextImageDelay()), (0, 0))
    self.assertEqual(one.currentImageNumber(), 0)
    self.assertEqual(one.currentImageRect(), QRect())
    self.assertFalse(one.write(QImage(3, 2, QImage.Format.Format_RGB32)))
    self.assertEqual(one.taken, [
        ('supportsOption', OPTION.Size), ('option', OPTION.Size),
        ('setOption', OPTION.Gamma, .5), ('option', OPTION.Gamma),
        'jumpToNextImage', ('jumpToImage', 0), 'loopCount',
        'nextImageDelay', 'currentImageNumber', 'currentImageRect',
        ('write', 3)])
    image = QImage()
    self.assertTrue(one.read(image))
    self.assertEqual((image.size(), image.pixelColor(4, 3)),
                     (QSize(5, 4), BLUE))
    self.assertEqual(one.imageCount(), 0)

  def test_reader(self) -> None:
    """What a reader knows of a file before it reads it."""
    self.write('a.ppm', b'P6 2 3 255 ' + bytes(18))
    reader = QImageReader('a.ppm')
    self.assertEqual(bytes(reader.subType()), b'ppm')
    self.assertEqual(reader.imageFormat(), QImage.Format.Format_RGB32)
    self.assertTrue(reader.supportsOption(OPTION.SubType))
    self.assertFalse(reader.supportsOption(OPTION.Animation))
    self.assertEqual(reader.effectiveSize(), QSize(2, 3))
    self.assertEqual([*reader.supportedSubTypes()], [])
    self.assertEqual(reader.currentImageRect(), QRect())
    self.write('b.pgm', b'P5 2 3 255 ' + bytes(6))
    self.assertEqual(QImageReader('b.pgm').imageFormat(),
                     QImage.Format.Format_Grayscale8)
    types = [bytes(each) for each in QImageReader.supportedMimeTypes()]
    self.assertIn(b'image/png', types)
    self.assertEqual(types, sorted(types))
    self.assertEqual([bytes(each) for each in (
        QImageReader.imageFormatsForMimeType(b'image/bmp'))], [b'bmp'])
    self.assertEqual(
        [*QImageReader.imageFormatsForMimeType(b'hay/stack')], [])
    types = [bytes(each) for each in QImageWriter.supportedMimeTypes()]
    self.assertIn(b'image/bmp', types)
    self.assertNotIn(b'image/gif', types)
    #  What a file with a drawing of dots has no kinds of, a photograph has.
    self.assertEqual([*QImageWriter('c.ppm').supportedSubTypes()], [])
    self.plugin('jpeg')
    image = QImage(4, 4, QImage.Format.Format_RGB32)
    image.fill(RED)
    writer = QImageWriter('c.jpg')
    kinds = [bytes(each) for each in writer.supportedSubTypes()]
    self.assertIn(b'CMYK', kinds)
    self.assertTrue(writer.write(image))
    self.assertEqual([bytes(each) for each in (
        QImageReader('c.jpg').supportedSubTypes())], kinds)

  def test_reader_turns(self) -> None:
    """A photograph that says that it lies on its side."""
    self.plugin('jpeg')
    image = QImage(16, 8, QImage.Format.Format_RGB32)
    image.fill(RED)
    self.assertTrue(QImageWriter('a.jpg').write(image))
    data = self.read('a.jpg')
    #  One entry of a photograph's own words: number 0x112 says 6.
    words = b'Exif\0\0II*\0' + struct.pack(
        '<IHHHIHHI', 8, 1, 0x112, 3, 1, 6, 0, 0)
    self.write('b.jpg', data[:2] + b'\xff\xe1' + struct.pack(
        '>H', len(words) + 2) + words + data[2:])
    reader = QImageReader('b.jpg')
    turn = QImageIOHandler.Transformation.TransformationRotate90
    self.assertEqual(reader.transformation(), turn)
    self.assertEqual(reader.effectiveSize(), QSize(16, 8))
    reader.setAutoTransform(True)
    self.assertEqual(reader.effectiveSize(), QSize(8, 16))
    self.assertEqual(reader.size(), QSize(16, 8))
    self.assertEqual(reader.read().size(), QSize(8, 16))

  def test_reader_of_many(self) -> None:
    """A reader goes to a picture of a file, and counts them."""
    self.plugin('ico')
    self.write('a.ico', icons(8, 16))
    reader = QImageReader('a.ico')
    self.assertTrue(reader.jumpToImage(1))
    self.assertEqual(reader.read().size(), QSize(16, 16))
    self.assertFalse(reader.jumpToImage(7))
    self.assertTrue(reader.jumpToImage(0))
    self.assertTrue(reader.jumpToNextImage())
    self.assertFalse(reader.jumpToNextImage())
    self.plugin('gif')
    self.write('b.gif', film())
    reader = QImageReader('b.gif')
    seen = []
    for _ in range(2):
      reader.read()
      seen.append(reader.currentImageNumber())
    self.assertEqual(seen, [0, 1])

  def test_reader_of_a_part(self) -> None:
    """Which part of the whole the picture covers."""
    self.plugin('webp')
    image = QImage(7, 5, QImage.Format.Format_RGB32)
    image.fill(BLUE)
    self.assertTrue(QImageWriter('a.webp').write(image))
    reader = QImageReader('a.webp')
    self.assertEqual(reader.read().size(), QSize(7, 5))
    self.assertEqual(reader.currentImageRect(), QRect(0, 0, 7, 5))

  def test_film(self) -> None:
    """How a film goes on, and how it is stopped."""
    self.plugin('gif')
    self.assertIn(
        b'gif', [bytes(each) for each in QMovie.supportedFormats()])
    self.assertNotIn(
        b'png', [bytes(each) for each in QMovie.supportedFormats()])
    self.write('a.gif', film(4))
    movie = QMovie('a.gif')
    self.assertTrue(movie.scaledSize().isEmpty())
    movie.setScaledSize(QSize(6, 5))
    self.assertEqual(movie.scaledSize(), QSize(6, 5))
    movie.setSpeed(1)
    self.assertTrue(movie.jumpToNextFrame())
    self.assertEqual(movie.currentPixmap().size(), QSize(6, 5))
    self.assertEqual(movie.currentPixmap().toImage().pixelColor(2, 2), RED)
    #  Each stays a tenth of a second: a hundred times that at a hundredth
    #  of the speed. Qt takes off the time it took to read the picture.
    self.assertIn(movie.nextFrameDelay(), range(9000, 10001))
    movie.setSpeed(2)
    self.assertTrue(movie.jumpToNextFrame())
    self.assertIn(movie.nextFrameDelay(), range(4000, 5001))
    self.assertEqual(movie.loopCount(), 4)
    ended = []
    movie.finished.connect(lambda: ended.append(1))
    movie.start()
    self.assertEqual(movie.state(), QMovie.MovieState.Running)
    movie.stop()
    self.assertEqual(movie.state(), QMovie.MovieState.NotRunning)
    self.assertEqual(ended, [])
    lost = QMovie('none.gif')
    self.assertFalse(lost.isValid())
    self.assertEqual(
        lost.lastError(), QImageReader.ImageReaderError.FileNotFoundError)

  def test_pixmaps(self) -> None:
    """Saved, loaded, and read by a reader."""
    self.assertEqual(
        QPixmap.defaultDepth(), QGuiApplication.primaryScreen().depth())
    one = QPixmap(6, 4)
    one.fill(RED)
    self.assertTrue(one.save('a.png'))
    self.assertTrue(one.save('b.dat', 'BMP', 50))
    self.assertFalse(one.save('c.dat', 'HAY'))
    self.assertEqual(self.read('a.png')[1:4], b'PNG')
    self.assertEqual(self.read('b.dat')[:2], b'BM')
    for name, form in (('a.png', None), ('b.dat', 'BMP')):
      two = QPixmap()
      self.assertTrue(two.load(name, form))
      self.assertEqual((two.size(), two.toImage().pixelColor(5, 3)),
                       (QSize(6, 4), RED))
    #  The format is a hint: Qt looks at what lies in the file as well.
    self.assertTrue(two.load('a.png', 'BMP'))
    self.assertFalse(two.load('none.png'))
    self.assertTrue(two.isNull())
    data = self.read('a.png')
    self.assertTrue(two.loadFromData(data, len(data), 'PNG'))
    self.assertEqual(two.size(), QSize(6, 4))
    self.assertFalse(two.loadFromData(data, 20, 'PNG'))
    read = QPixmap.fromImageReader(QImageReader('b.dat', b'bmp'))
    self.assertEqual((read.size(), read.toImage().pixelColor(0, 0)),
                     (QSize(6, 4), RED))
    self.assertTrue(
        QPixmap.fromImageReader(QImageReader('none.png')).isNull())
