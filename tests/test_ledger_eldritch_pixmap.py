"""
TestLedgerEldritchPixmap tests what was written by hand on 2026-12-15 for
what Qt's platform has behind a QPixmap: the eldritch class QPlatformPixmap
of QtGui, 'handle' of QPixmap and the QPixmap made of what it gives. It tests
too that the paint engine of a QImage, a QPixmap and a QPicture holds what it
paints on, where the program ended before. They run against the real target
file, with no display, where Qt keeps the picture in a QImage, as it does on
Windows, macOS and Wayland.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import sys
import tempfile
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  Every name Qt's header offers a program.
_NAMES = (
  'create', 'createCompatiblePlatformPixmap', 'resize', 'fromImage',
  'fromImageInPlace', 'fromImageReader', 'fromFile', 'fromData', 'copy',
  'scroll', 'metric', 'fill', 'mask', 'setMask', 'hasAlphaChannel',
  'transformed', 'toImage', 'paintEngine', 'serialNumber', 'pixelType',
  'classId', 'devicePixelRatio', 'setDevicePixelRatio', 'buffer', 'width',
  'height', 'colorCount', 'depth', 'isNull', 'cacheKey')


class TestLedgerEldritchPixmap(BaseTest):
  """What Qt's platform has behind a QPixmap."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the two names nearly every test needs."""
    from cutienator.QtCore import QCoreApplication, Qt
    from cutienator.QtGui import QPlatformPixmap
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])
    cls.auto = Qt.ImageConversionFlags.AutoColor
    cls.Type = QPlatformPixmap.PixelType

  @staticmethod
  def _getPixmap(color: str = 'red') -> Any:
    """A QPixmap of 64 by 48, all of one color."""
    from cutienator.QtGui import QColor, QPixmap
    pixmap = QPixmap(64, 48)
    pixmap.fill(QColor(color))
    return pixmap

  @staticmethod
  def _getImage(width: int, height: int, color: str) -> Any:
    """A QImage of one color."""
    from cutienator.QtGui import QColor, QImage
    image = QImage(width, height, QImage.Format.Format_RGB32)
    image.fill(QColor(color))
    return image

  def _getBytes(self) -> bytes:
    """What a PNG file of a yellow picture of 11 by 12 holds."""
    from cutienator.QtCore import QBuffer, QIODevice
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.ReadWrite)
    self.assertTrue(self._getImage(11, 12, 'yellow').save(buffer, 'PNG'))
    return buffer.data().data()

  @staticmethod
  def _colorAt(side: Any, x: int = 5, y: int = 5) -> str:
    """The color of one pixel of a QPixmap or of what is behind one."""
    return side.toImage().pixelColor(x, y).name()

  def _needRaster(self, side: Any) -> None:
    """Skips a test of what Qt does where it keeps the picture in a
    QImage."""
    from cutienator.QtGui import QPlatformPixmap
    if side.classId() is not QPlatformPixmap.ClassId.RasterClass:
      self.skipTest('the platform keeps its pixmaps in no QImage')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class(self) -> None:
    """The class is in the package of QtGui, has every name Qt offers a
    program, and Qt alone makes one."""
    from cutienator import QtGui
    from cutienator.QtGui import QPlatformPixmap
    from cutienator.cute import EldritchError, MetaCute
    self.assertIn('QPlatformPixmap', QtGui.__all__)
    self.assertEqual(QPlatformPixmap.__qt_class__, 'QPlatformPixmap')
    for name in _NAMES:
      self.assertIn(name, vars(QPlatformPixmap))
      self.assertIn("'%s'" % name, QPlatformPixmap.__doc__)
    self.assertIn('%d names in all' % len(_NAMES), QPlatformPixmap.__doc__)
    self.assertTrue(MetaCute.isEldritch(QPlatformPixmap))
    with self.assertRaises(EldritchError):
      QPlatformPixmap()

  def test_every_ritual_has_a_sigil_and_is_named(self) -> None:
    """Each ritual is written once, has its sigil, and is named in the class
    file; so are the two of QPixmap."""
    from cutienator.QtGui import QPlatformPixmap
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    with open(os.path.join(folder, 'q_platform_pixmap.cpp')) as file:
      written = re.findall(r'\*?(ritual_\w+)\(', file.read())
    with open(os.path.join(folder, 'q_platform_pixmap.json')) as file:
      self.assertEqual(written, [*json.load(file)['sigils']])
    self.assertEqual(len(written), 34)
    path = os.path.join(package, 'QtGui', '_q_platform_pixmap.py')
    with open(path) as file:
      named = {*re.findall(r"'(ritual_\w+)'", file.read())}
    #  The two of the pointer that counts are named by their tag.
    tag = QPlatformPixmap.__pointer_tag__
    self.assertEqual(
        {*written} - named, {'ritual_get_%s' % tag, 'ritual_drop_%s' % tag})
    self.assertEqual(named - {*written}, set())
    with open(os.path.join(folder, 'q_pixmap.cpp')) as file:
      text = file.read()
    with open(os.path.join(folder, 'q_pixmap.json')) as file:
      sigils = json.load(file)['sigils']
    for name in ('ritual_cute_pixmap_handle', 'ritual_cute_pixmap_new'):
      self.assertEqual(text.count('%s(' % name), 1)
      self.assertIn(name, sigils)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Who shares the picture # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_pixmap_gives_what_is_behind_it(self) -> None:
    """The same cute object each time, with the picture of the pixmap; a
    pixmap with no size has nothing behind it."""
    from cutienator.QtGui import QPaintDevice, QPixmap, QPlatformPixmap
    pixmap = self._getPixmap()
    side = pixmap.handle()
    self.assertIs(type(side), QPlatformPixmap)
    self.assertIs(pixmap.handle(), side)
    self.assertIsNone(QPixmap().handle())
    self.assertEqual((side.width(), side.height()), (64, 48))
    self.assertEqual(side.depth(), pixmap.depth())
    self.assertEqual(side.colorCount(), 0)
    self.assertFalse(side.isNull())
    self.assertFalse(side.hasAlphaChannel())
    self.assertEqual(side.devicePixelRatio(), 1.0)
    self.assertIs(side.pixelType(), self.Type.PixmapType)
    self.assertEqual(side.cacheKey(), pixmap.cacheKey())
    self.assertIsInstance(side.serialNumber(), int)
    metric = QPaintDevice.PaintDeviceMetric
    self.assertEqual(side.metric(metric.PdmWidth), 64)
    self.assertEqual(side.metric(metric.PdmHeight), 48)
    self.assertEqual(self._colorAt(side), '#ff0000')

  def test_a_change_of_the_pixmap_leaves_it_alone(self) -> None:
    """It counts as one who shares the picture, so the pixmap gets one of
    its own before it is changed, and shares no more once it is let go."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QPainter
    for paint in (True, False):
      pixmap = self._getPixmap()
      self.assertTrue(pixmap.isDetached())
      side = pixmap.handle()
      self.assertFalse(pixmap.isDetached())
      if paint:
        painter = QPainter(pixmap)
        painter.fillRect(QRect(0, 0, 64, 48), QColor('blue'))
        painter.end()
      else:
        pixmap.fill(QColor('blue'))
      self.assertEqual(self._colorAt(side), '#ff0000')
      self.assertEqual(self._colorAt(pixmap), '#0000ff')
      self.assertIsNot(pixmap.handle(), side)
      gc.collect()
      self.assertTrue(pixmap.isDetached())

  def test_a_change_here_is_one_of_every_pixmap(self) -> None:
    """Two pixmaps made of one share it, and what is done to it is done to
    both, which keep the 'cacheKey()' they had."""
    from cutienator.QtGui import QColor, QPixmap
    side = self._getPixmap().handle()
    first, second = QPixmap(side), QPixmap(side)
    self.assertIs(first.handle(), side)
    key = first.cacheKey()
    side.fill(QColor('lime'))
    self.assertEqual(self._colorAt(first), '#00ff00')
    self.assertEqual(self._colorAt(second), '#00ff00')
    self.assertEqual(first.cacheKey(), key)

  def test_it_stays_as_long_as_it_is_held(self) -> None:
    """The picture outlives the pixmap, and the pixmap the cute object."""
    from cutienator.QtGui import QPixmap
    side = self._getPixmap().handle()
    gc.collect()
    self._getPixmap('blue')
    self.assertEqual(self._colorAt(side), '#ff0000')
    pixmap = QPixmap(side)
    self.assertFalse(pixmap.isDetached())
    del side
    gc.collect()
    self.assertTrue(pixmap.isDetached())
    self.assertEqual(self._colorAt(pixmap), '#ff0000')

  def test_a_bitmap(self) -> None:
    """What is behind a QBitmap says so, and a QPixmap made of it is a
    bitmap; a QBitmap is not made of one."""
    from cutienator.QtGui import QBitmap, QPixmap
    side = QBitmap(9, 9).handle()
    self.assertIs(side.pixelType(), self.Type.BitmapType)
    self.assertEqual(side.depth(), 1)
    self.assertTrue(QPixmap(side).isQBitmap())
    with self.assertRaises(TypeError):
      QBitmap(side)
    with self.assertRaises(DispatchException):
      QPixmap(None, side)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A new one  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_new_one(self) -> None:
    """'create' gives one of the platform, and
    'createCompatiblePlatformPixmap' one with no size yet."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QPixmap, QPlatformPixmap
    side = QPlatformPixmap.create(20, 10, self.Type.PixmapType)
    self.assertEqual((side.width(), side.height()), (20, 10))
    side.fill(QColor('blue'))
    self.assertEqual(self._colorAt(QPixmap(side)), '#0000ff')
    like = side.createCompatiblePlatformPixmap()
    self.assertIsNot(like, side)
    self.assertTrue(like.isNull())
    self.assertIsNone(like.paintEngine())
    self.assertTrue(like.toImage(QRect(0, 0, 3, 3)).isNull())
    like.fill(QColor('red'))
    like.resize(5, 6)
    self.assertEqual((like.width(), like.height()), (5, 6))
    self.assertTrue(QPlatformPixmap.create(
        -1, 4, self.Type.PixmapType).isNull())
    with self.assertRaises(DispatchException):
      QPlatformPixmap.create(4, 4)

  def test_none_before_the_application(self) -> None:
    """Qt ends the program there; 'create' raises. In a program of its own,
    as this one has its application."""
    import subprocess
    words = (
        'from cutienator.QtCore import QCoreApplication\n'
        'from cutienator.QtGui import QPlatformPixmap as Side\n'
        'for app in (None, QCoreApplication([])):\n'
        '  try:\n'
        '    Side.create(4, 4, Side.PixelType.PixmapType)\n'
        '  except RuntimeError as error:\n'
        '    print("QGuiApplication" in str(error))\n')
    done = subprocess.run(
        [sys.executable, '-B', '-c', words], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, env=dict(
            os.environ, PYTHONPATH=os.pathsep.join(sys.path)))
    self.assertEqual(done.returncode, 0, done.stderr)
    self.assertEqual(done.stdout.split(), [b'True', b'True'])

  def test_the_members(self) -> None:
    """The numbers are Qt's, and a class of a platform Qt gives no name
    keeps its number."""
    from cutienator.QtGui import QPlatformPixmap
    ClassId = QPlatformPixmap.ClassId
    self.assertEqual([one.value for one in self.Type], [0, 1])
    self.assertEqual([one.value for one in ClassId], [0, 1, 2, 3, 1024])
    self.assertEqual(ClassId(1025).value, 1025)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The picture  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_picture_whole_and_in_part(self) -> None:
    """A part is cut at the edge, and has pixels of its own: it stays as the
    picture goes."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor
    side = self._getPixmap().handle()
    whole, part = side.toImage(), side.toImage(QRect(60, 40, 20, 20))
    self.assertEqual((part.width(), part.height()), (4, 8))
    self.assertEqual(side.toImage(QRect()).width(), 64)
    self.assertTrue(side.toImage(QRect(900, 900, 5, 5)).isNull())
    side.fill(QColor('blue'))
    side.resize(3, 3)
    self.assertEqual(part.pixelColor(2, 2).name(), '#ff0000')
    self.assertEqual(whole.pixelColor(2, 2).name(), '#ff0000')

  def test_the_image_inside(self) -> None:
    """'buffer' is the picture itself, to read and to paint on, and holds
    what it is inside of."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QPainter
    side = self._getPixmap().handle()
    self._needRaster(side)
    inside = side.buffer()
    self.assertEqual(inside.pixelColor(5, 5).name(), '#ff0000')
    painter = QPainter(inside)
    painter.fillRect(QRect(0, 0, 10, 10), QColor('blue'))
    self.assertTrue(painter.end())
    self.assertEqual(self._colorAt(side), '#0000ff')
    del side
    gc.collect()
    self.assertEqual(inside.pixelColor(15, 15).name(), '#ff0000')

  def test_a_picture_from_an_image(self) -> None:
    """Of the size of the image, which 'fromImage' leaves alone and
    'fromImageInPlace' empties."""
    from cutienator.QtGui import QColor, QImage
    side = self._getPixmap().handle()
    side.fromImage(self._getImage(7, 8, 'blue'), self.auto)
    self.assertEqual((side.width(), side.height()), (7, 8))
    self.assertEqual(self._colorAt(side), '#0000ff')
    image = QImage(9, 8, QImage.Format.Format_ARGB32)
    image.fill(QColor(0, 0, 255, 100))
    side.fromImage(image, self.auto)
    self.assertTrue(side.hasAlphaChannel())
    self.assertEqual(image.width(), 9)
    self._needRaster(side)
    side.fromImageInPlace(image, self.auto)
    self.assertEqual(side.width(), 9)
    self.assertTrue(image.isNull())

  def test_a_picture_from_a_file(self) -> None:
    """By a name and by a reader; where there is none to read, the old one
    stays."""
    from cutienator.QtGui import QImageReader
    side = self._getPixmap().handle()
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'yellow.png')
      with open(path, 'wb') as file:
        file.write(self._getBytes())
      for name in (None, 'PNG'):
        side.resize(2, 2)
        self.assertTrue(side.fromFile(path, name, self.auto))
        self.assertEqual((side.width(), side.height()), (11, 12))
      side.resize(2, 2)
      side.fromImageReader(QImageReader(path), self.auto)
      self.assertEqual(self._colorAt(side), '#ffff00')
      missing = os.path.join(folder, 'missing.png')
      self.assertFalse(side.fromFile(missing, None, self.auto))
    self.assertEqual(side.width(), 11)
    with self.assertRaises(DispatchException):
      side.fromImageReader(None, self.auto)

  def test_a_picture_from_bytes(self) -> None:
    """Any memory of Python is taken, and no more is read than there is."""
    from cutienator.QtCore import QByteArray
    raw = self._getBytes()
    side = self._getPixmap().handle()
    for memory in (
        raw, bytearray(raw), memoryview(raw), QByteArray(raw), [*raw]):
      side.resize(2, 2)
      self.assertTrue(side.fromData(memory, len(raw), None, self.auto))
      self.assertEqual((side.width(), side.height()), (11, 12))
    self.assertFalse(side.fromData(b'nothing', 7, 'PNG', self.auto))
    self.assertFalse(side.fromData(None, 0, None, self.auto))
    for memory, count in ((raw, len(raw) + 1), (raw, -1), (None, 40)):
      with self.assertRaises(ValueError):
        side.fromData(memory, count, None, self.auto)
    self.assertEqual(side.width(), 11)

  def test_a_picture_from_another(self) -> None:
    """A part of another one, or of itself."""
    from cutienator.QtCore import QRect
    side = self._getPixmap().handle()
    like = side.createCompatiblePlatformPixmap()
    like.copy(side, QRect(0, 0, 5, 6))
    self.assertEqual((like.width(), like.height()), (5, 6))
    self.assertEqual(self._colorAt(like, 1, 1), '#ff0000')
    like.copy(like, QRect(0, 0, 2, 3))
    self.assertEqual((like.width(), like.height()), (2, 3))
    with self.assertRaises(DispatchException):
      like.copy(None, QRect())

  def test_the_mask(self) -> None:
    """Set pixels stay, the others are see-through, and a mask of another
    size is refused, as Qt reads past its end."""
    from cutienator.QtCore import QRect, Qt
    from cutienator.QtGui import QBitmap, QPainter
    side = self._getPixmap().handle()
    self.assertTrue(side.mask().isNull())
    bits = QBitmap(64, 48)
    bits.fill(Qt.GlobalColor.color0)
    painter = QPainter(bits)
    painter.fillRect(QRect(0, 0, 10, 10), Qt.GlobalColor.color1)
    painter.end()
    side.setMask(bits)
    self.assertEqual(side.toImage().pixelColor(5, 5).alpha(), 255)
    self.assertEqual(side.toImage().pixelColor(15, 5).alpha(), 0)
    found = side.mask().toImage()
    self.assertNotEqual(found.pixelColor(5, 5), found.pixelColor(15, 5))
    with self.assertRaises(ValueError) as caught:
      side.setMask(QBitmap(8, 8))
    self.assertIn('64 by 48', str(caught.exception))
    side.setMask(QBitmap())
    self.assertFalse(side.hasAlphaChannel())

  def test_moving_the_pixels(self) -> None:
    """'scroll' moves them here, and in no QImage taken before."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QPainter
    side = self._getPixmap().handle()
    self._needRaster(side)
    painter = QPainter(side.buffer())
    painter.fillRect(QRect(0, 0, 10, 10), QColor('blue'))
    painter.end()
    before = side.toImage()
    self.assertTrue(side.scroll(20, 20, QRect(0, 0, 10, 10)))
    self.assertEqual(self._colorAt(side, 25, 25), '#0000ff')
    self.assertEqual(before.pixelColor(25, 25).name(), '#ff0000')
    self.assertTrue(side.scroll(-900, 5, QRect(0, 0, 9000, 9000)))

  def test_a_turned_picture_and_the_ratio(self) -> None:
    """'transformed' gives a new QPixmap; the ratio is one of every pixmap
    sharing it."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QTransform
    pixmap = self._getPixmap()
    side = pixmap.handle()
    turned = side.transformed(
        QTransform().rotate(90), Qt.TransformationMode.FastTransformation)
    self.assertEqual((turned.width(), turned.height()), (48, 64))
    side.setDevicePixelRatio(2)
    self.assertEqual(side.devicePixelRatio(), 2.0)
    self.assertEqual(pixmap.devicePixelRatio(), 2.0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  While a painter paints # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_nothing_is_replaced_under_a_painter(self) -> None:
    """What puts another picture in the place of the one painted on raises,
    and the rest works; the painter goes on."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QBitmap, QColor, QImageReader, QPainter
    side = self._getPixmap().handle()
    self._needRaster(side)
    image = self._getImage(3, 3, 'blue')
    painter = QPainter(side.buffer())
    gc.collect()
    for name, args in (
        ('resize', (3, 3)), ('fromImage', (image, self.auto)),
        ('fromImageInPlace', (image, self.auto)),
        ('fromImageReader', (QImageReader(), self.auto)),
        ('fromFile', ('missing.png', None, self.auto)),
        ('fromData', (b'abc', 3, None, self.auto)),
        ('copy', (side, QRect())), ('setMask', (QBitmap(),)),
        ('fill', (QColor(1, 2, 3, 4),))):
      with self.subTest(name=name):
        with self.assertRaises(RuntimeError) as caught:
          getattr(side, name)(*args)
        self.assertIn(name, str(caught.exception))
    side.fill(QColor('lime'))
    self.assertTrue(side.scroll(1, 1, QRect(0, 0, 4, 4)))
    side.setDevicePixelRatio(1)
    painter.fillRect(QRect(0, 0, 10, 10), QColor('blue'))
    self.assertTrue(painter.end())
    self.assertEqual(self._colorAt(side), '#0000ff')
    side.resize(3, 3)
    self.assertEqual(side.width(), 3)

  def test_an_image_painted_on_is_not_emptied(self) -> None:
    """'fromImageInPlace' would take it from under its painter."""
    from cutienator.QtGui import QPainter
    side = self._getPixmap().handle()
    image = self._getImage(3, 3, 'blue')
    painter = QPainter(image)
    with self.assertRaises(RuntimeError):
      side.fromImageInPlace(image, self.auto)
    self.assertTrue(painter.end())

  def test_no_handle_while_the_pixmap_is_painted_on(self) -> None:
    """The next 'fill' would part the pixmap from its painter, and the
    program ended. One taken before is no harm."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QPainter
    pixmap = self._getPixmap()
    side = pixmap.handle()
    painter = QPainter(pixmap)
    with self.assertRaises(RuntimeError):
      pixmap.handle()
    side.resize(5, 5)
    painter.fillRect(QRect(0, 0, 64, 48), QColor('blue'))
    self.assertTrue(painter.end())
    self.assertEqual(self._colorAt(pixmap), '#0000ff')
    self.assertEqual(pixmap.handle().width(), 64)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The paint engine # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_engine_goes_with_the_picture(self) -> None:
    """The engine of a picture another one took the place of is refused, and
    the engine of the new one works."""
    side = self._getPixmap().handle()
    self._needRaster(side)
    engine = side.paintEngine()
    self.assertIs(side.paintEngine(), engine)
    self.assertFalse(engine.isActive())
    side.resize(50, 50)
    with self.assertRaises(RuntimeError) as caught:
      engine.isActive()
    self.assertIn('QPlatformPixmap.resize', str(caught.exception))
    self.assertFalse(side.paintEngine().isActive())

  def test_an_engine_an_image_shares(self) -> None:
    """The QImage taken before keeps the old picture, so it gives the engine
    of that, which works."""
    side = self._getPixmap().handle()
    self._needRaster(side)
    image, engine = side.toImage(), side.paintEngine()
    side.resize(50, 50)
    with self.assertRaises(RuntimeError):
      engine.isActive()
    self.assertFalse(image.paintEngine().isActive())

  def test_an_engine_holds_what_it_paints_on(self) -> None:
    """'QPixmap(8, 8).paintEngine().type()' ended the program, as the pixmap
    was gone before 'type' was called; so did that of a QImage and of a
    QPicture."""
    from cutienator.QtGui import QPaintEngine, QPicture
    Type = QPaintEngine.Type
    for make, kind in (
        (self._getPixmap, Type.Raster), (QPicture, Type.Picture),
        (lambda: self._getImage(8, 8, 'red'), Type.Raster),
        (lambda: self._getPixmap().handle(), Type.Raster)):
      engine = make().paintEngine()
      gc.collect()
      stir = [bytearray(b'\x77' * size) for size in (100, 300, 900) * 300]
      self.assertIs(engine.type(), kind)
      self.assertFalse(engine.isActive())
      del stir
