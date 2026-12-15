"""
TestLedgerEldritchBackingStore tests what was written by hand on 2026-12-15
for what Qt's platform has behind a QBackingStore: the eldritch classes
QPlatformBackingStore and QPlatformGraphicsBuffer, the classes
QPlatformTextureList and QPlatformBackingStoreRhiConfig, and 'handle' of
QBackingStore, all of QtGui. It tests too that a QBackingStore whose window
is gone is refused, and one for no window, where the program ended before.
They run against the real target file, with no display. Qt's platform
'offscreen' draws by no graphics API and gives no QPlatformGraphicsBuffer:
where a test needs one, a stand-in answers, and the test says so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import gc
import json
import os
import re
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  Each class with the stem of its files, how many rituals it has, how its
#  docstring counts, and every name Qt's header offers a program.
_CLASSES = (
  ('QPlatformBackingStore', 'q_platform_backing_store', 15, '15 in all', (
    'window', 'backingStore', 'paintDevice', 'flush', 'rhiFlush', 'toImage',
    'toTexture', 'graphicsBuffer', 'resize', 'scroll', 'beginPaint',
    'endPaint', 'createRhi', 'rhi', 'graphicsDeviceReportedLost')),
  ('QPlatformTextureList', 'q_platform_texture_list', 19, '15 names in', (
    'metaObject', 'tr', 'count', 'isEmpty', 'texture', 'textureExtra',
    'geometry', 'clipRect', 'source', 'flags', 'lock', 'isLocked',
    'appendTexture', 'clear', 'locked')),
  ('QPlatformBackingStoreRhiConfig', 'q_platform_backing_store_rhi_config',
   11, '8 in', (
    'isEnabled', 'setEnabled', 'api', 'setApi', 'isDebugLayerEnabled',
    'setDebugLayer', '__eq__', '__ne__')),
  ('QPlatformGraphicsBuffer', 'q_platform_graphics_buffer', 13,
   '13 names in', (
    'metaObject', 'tr', 'isLocked', 'lock', 'unlock', 'bindToTexture',
    'data', 'bytesPerLine', 'byteCount', 'origin', 'size', 'format',
    'unlocked')),
)


class _Buffer:
  """Stands in for the Ugly of a QPlatformGraphicsBuffer, which no platform
  of Qt that runs without a display has."""

  def __init__(self) -> None:
    """Eight bytes, two lines of four, not locked."""
    self.memory = ctypes.create_string_buffer(b'abcdefgh', 8)
    self.held, self.asked = 0, []

  def call(self, name: str, *args: Any) -> Any:
    """Answers as Qt's functions do."""
    name = name.replace('ritual_cute_platform_graphics_buffer_', '')
    self.asked.append((name, args))
    if name == 'lock':
      self.held |= args[0]
      return True
    if name == 'unlock':
      self.held = 0
    return dict(
        is_locked=self.held, bytes_per_line=4, byte_count=8, origin=1,
        data=ctypes.addressof(self.memory), bind_to_texture=False,
    ).get(name, None)


class TestLedgerEldritchBackingStore(BaseTest):
  """What Qt's platform has behind a QBackingStore."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  def _needOffscreen(self) -> None:
    """Skips a test that shows a window anywhere else, or asks for what the
    platform 'offscreen' alone does."""
    from cutienator.QtGui import QGuiApplication
    if QGuiApplication.platformName() != 'offscreen':
      self.skipTest('no window is shown on a display')

  def _getStore(self) -> tuple:
    """A shown window of 50 by 40 with its QBackingStore, the left half
    painted red and the right half blue."""
    from cutienator.QtCore import QRect, QSize
    from cutienator.QtGui import QBackingStore, QColor, QPainter, QRegion
    from cutienator.QtGui import QWindow
    self._needOffscreen()
    window = QWindow()
    window.resize(50, 40)
    window.show()
    store = QBackingStore(window)
    store.resize(QSize(50, 40))
    store.beginPaint(QRegion(QRect(0, 0, 50, 40)))
    painter = QPainter(store.paintDevice())
    painter.fillRect(QRect(0, 0, 25, 40), QColor(255, 0, 0))
    painter.fillRect(QRect(25, 0, 25, 40), QColor(0, 0, 255))
    painter.end()
    store.endPaint()
    return window, store

  @staticmethod
  def _getWhole() -> Any:
    """The region of that window."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QRegion
    return QRegion(QRect(0, 0, 50, 40))

  @staticmethod
  def _getRhi() -> Any:
    """A QRhi of Qt's Null backend, which draws nothing."""
    from cutienator.QtGui import QRhi, QRhiNullInitParams
    return QRhi.create(QRhi.Implementation.Null, QRhiNullInitParams())

  @staticmethod
  def _getTexture(rhi: Any) -> Any:
    """A texture of 16 by 16 of a QRhi."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(16, 16))
    texture.create()
    return texture

  @staticmethod
  def _remove(thing: Any) -> None:
    """Has Qt remove a QObject while its cute object is still held."""
    from cutienator.QtCore import QCoreApplication, QEvent
    thing.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _colorAt(side: Any, x: int) -> str:
    """The color of the picture at a place of its sixth line."""
    return side.toImage().pixelColor(x, 5).name()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes(self) -> None:
    """The classes are in the package of QtGui and have every name Qt offers
    a program; Qt alone makes two of them."""
    from cutienator import QtGui
    from cutienator.QtCore import QObject
    from cutienator.cute import EldritchError, MetaCute
    for name, _, __, count, names in _CLASSES:
      cls = getattr(QtGui, name)
      self.assertIn(name, QtGui.__all__)
      self.assertEqual(cls.__qt_class__, name)
      for each in names:
        self.assertIn(each, vars(cls))
        self.assertIn("'%s'" % each, cls.__doc__)
      self.assertIn(count, cls.__doc__)
      eldritch = name in ('QPlatformBackingStore', 'QPlatformGraphicsBuffer')
      self.assertEqual(MetaCute.isEldritch(cls), eldritch)
      if eldritch:
        with self.assertRaises(EldritchError):
          cls()
    for name in ('QPlatformTextureList', 'QPlatformGraphicsBuffer'):
      self.assertTrue(issubclass(getattr(QtGui, name), QObject))

  def test_every_ritual_has_a_sigil_and_is_named(self) -> None:
    """Each ritual is written once, has its sigil, and is named in the
    class file; so is the one of QBackingStore."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    pattern = r'(ritual_(?:cute|take|method)_\w+)'
    for _, stem, count, __, ___ in _CLASSES:
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        written = re.findall(r'\*?%s\(' % pattern, file.read())
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        self.assertEqual(written, [*json.load(file)['sigils']])
      self.assertEqual(len(written), count)
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named = {*re.findall("'%s'" % pattern, file.read())}
      #  The method list of a class is asked for by the name of the class.
      self.assertEqual(
          {*written} - named,
          {name for name in written if name.startswith('ritual_method')})
      self.assertEqual(named - {*written}, set())
    name = 'ritual_cute_backing_store_handle'
    with open(os.path.join(folder, 'q_backing_store.cpp')) as file:
      self.assertEqual(file.read().count('%s(' % name), 1)
    with open(os.path.join(folder, 'q_backing_store.json')) as file:
      self.assertIn(name, json.load(file)['sigils'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The picture of a window  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_store_gives_what_is_behind_it(self) -> None:
    """The same cute object each time, which leads back to the QBackingStore
    and its window."""
    from cutienator.QtGui import QPlatformBackingStore
    window, store = self._getStore()
    side = store.handle()
    self.assertIs(type(side), QPlatformBackingStore)
    self.assertIs(store.handle(), side)
    self.assertIs(side.backingStore(), store)
    self.assertIs(side.window(), window)
    self.assertIsNone(side.graphicsBuffer())

  def test_the_picture(self) -> None:
    """'toImage' is the picture, and a copy: what is done to the picture
    later does not change it."""
    from cutienator.QtCore import QPoint, QRect, QSize
    from cutienator.QtGui import QRegion
    window, store = self._getStore()
    side = store.handle()
    image = side.toImage()
    self.assertEqual((image.width(), image.height()), (50, 40))
    self.assertEqual(self._colorAt(side, 5), '#ff0000')
    self.assertEqual(self._colorAt(side, 45), '#0000ff')
    self.assertTrue(side.scroll(QRegion(QRect(0, 0, 25, 40)), 25, 0))
    self.assertEqual(self._colorAt(side, 45), '#ff0000')
    self.assertEqual(image.pixelColor(45, 5).name(), '#0000ff')
    side.flush(window, self._getWhole(), QPoint())
    side.resize(QSize(10, 12), QRegion())
    self.assertEqual(side.toImage().size(), QSize(10, 12))
    self.assertEqual(image.size(), QSize(50, 40))

  def test_the_picture_is_painted(self) -> None:
    """The functions Qt calls for those of QBackingStore paint as well."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QColor, QPainter
    window, store = self._getStore()
    side = store.handle()
    side.beginPaint(self._getWhole())
    device = side.paintDevice()
    self.assertEqual((device.width(), device.height()), (50, 40))
    painter = QPainter(device)
    painter.fillRect(QRect(0, 0, 50, 40), QColor(0, 255, 0))
    painter.end()
    side.endPaint()
    self.assertEqual(self._colorAt(side, 5), '#00ff00')

  def test_it_holds_its_store(self) -> None:
    """The QBackingStore stays as long as what is behind it is held."""
    from cutienator.QtCore import QSize
    window, store = self._getStore()
    side = store.handle()
    del store
    gc.collect()
    self.assertEqual(self._colorAt(side, 5), '#ff0000')
    side.backingStore().resize(QSize(8, 9))
    self.assertEqual(side.toImage().size(), QSize(8, 9))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A window that is gone  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_store_of_a_widget_goes_with_it(self) -> None:
    """Every call raises once the widget is gone, where the program ended;
    the store of another widget at that address is another cute object."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QWidget
    self._needOffscreen()
    widget = QWidget()
    widget.resize(60, 30)
    widget.show()
    QCoreApplication.processEvents()
    store = widget.backingStore()
    side = store.handle()
    self.assertIs(widget.backingStore(), store)
    self.assertEqual(side.toImage().width(), 60)
    self._remove(widget)
    for name in ('window', 'size', 'handle', 'paintDevice', 'endPaint'):
      with self.assertRaises(RuntimeError) as caught:
        getattr(store, name)()
      self.assertIn('is gone', str(caught.exception))
    for name in ('window', 'backingStore', 'toImage', 'paintDevice',
                 'graphicsBuffer', 'endPaint'):
      with self.assertRaises(RuntimeError):
        getattr(side, name)()
    for _ in range(10):
      other = QWidget()
      other.resize(33, 22)
      other.show()
      QCoreApplication.processEvents()
      self.assertIsNot(other.backingStore(), store)
      self.assertEqual(other.backingStore().handle().toImage().width(), 33)
      self._remove(other)

  def test_a_window_removed_under_its_store(self) -> None:
    """A store the program made raises as well, and goes without harm."""
    window, store = self._getStore()
    side = store.handle()
    self._remove(window)
    for call in (store.size, store.handle, side.toImage):
      with self.assertRaises(RuntimeError):
        call()
    del store, side, call
    gc.collect()

  def test_a_store_for_no_window_is_refused(self) -> None:
    """Qt reads the window as it makes the store, which ended the
    program."""
    from cutienator.QtGui import QBackingStore
    with self.assertRaises(DispatchException):
      QBackingStore(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Drawing by a graphics API  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_no_graphics_api(self) -> None:
    """On 'offscreen' Qt makes no QRhi, and 'rhiFlush' says it failed."""
    from cutienator.QtCore import QPoint
    from cutienator.QtGui import QPlatformBackingStore
    from cutienator.QtGui import QPlatformBackingStoreRhiConfig
    from cutienator.QtGui import QPlatformTextureList
    window, store = self._getStore()
    side, whole = store.handle(), self._getWhole()
    self.assertIsNone(side.rhi(window))
    api = QPlatformBackingStoreRhiConfig.Api.OpenGL
    side.createRhi(window, QPlatformBackingStoreRhiConfig())
    side.createRhi(window, QPlatformBackingStoreRhiConfig(api))
    side.graphicsDeviceReportedLost(window)
    self.assertIsNone(side.rhi(window))
    failed = QPlatformBackingStore.FlushResult.FlushFailed
    textures = QPlatformTextureList()
    self.assertIs(side.rhiFlush(
        window, 1.0, whole, QPoint(), textures, False), failed)
    self.assertIs(side.rhiFlush(
        window, 1, whole, QPoint(), textures, True, 2.0), failed)

  def test_nothing_is_refused(self) -> None:
    """None for a window, for the list and for the batch, each of which Qt
    reads without looking."""
    from cutienator.QtCore import QPoint
    from cutienator.QtGui import QPlatformBackingStoreRhiConfig
    from cutienator.QtGui import QPlatformTextureList, QWindow
    window, store = self._getStore()
    side, whole, at = store.handle(), self._getWhole(), QPoint()
    textures = QPlatformTextureList()
    config = QPlatformBackingStoreRhiConfig()
    for call, args in (
        (side.flush, (None, whole, at)),
        (side.rhi, (None,)),
        (side.createRhi, (None, config)),
        (side.graphicsDeviceReportedLost, (None,)),
        (side.rhiFlush, (None, 1.0, whole, at, textures, False)),
        (side.rhiFlush, (window, 1.0, whole, at, None, False)),
        (side.toTexture, (None, whole)),
    ):
      with self.assertRaises(DispatchException):
        call(*args)
    with self.assertRaises(ValueError) as caught:
      side.flush(QWindow(), whole, at)
    self.assertIn('create()', str(caught.exception))

  def test_a_texture_needs_a_rhi(self) -> None:
    """'toTexture' with no QRhi raises, where the program ended."""
    window, store = self._getStore()
    rhi = self._getRhi()
    batch = rhi.nextResourceUpdateBatch()
    with self.assertRaises(RuntimeError) as caught:
      store.handle().toTexture(batch, self._getWhole())
    self.assertIn('createRhi', str(caught.exception))
    batch.release()

  def test_textures_of_another_rhi(self) -> None:
    """A texture that was removed, and one of another QRhi, are refused.
    'rhi' is a stand-in here, as 'offscreen' makes no QRhi."""
    from cutienator.QtCore import QPoint, QRect
    from cutienator.QtGui import QPlatformBackingStore, QPlatformTextureList
    window, store = self._getStore()
    side, whole = store.handle(), self._getWhole()
    own, other = self._getRhi(), self._getRhi()
    textures = QPlatformTextureList()

    def flush() -> Any:
      """Draws the picture with the list as it is."""
      return side.rhiFlush(window, 1.0, whole, QPoint(), textures, False)

    with mock.patch.object(QPlatformBackingStore, 'rhi', lambda *_: own):
      mine, theirs = self._getTexture(own), self._getTexture(other)
      textures.appendTexture(None, None, QRect())
      textures.appendTexture(None, mine, QRect())
      self.assertIs(flush(), side.FlushResult.FlushFailed)
      textures.appendTexture(None, mine, theirs, QRect())
      with self.assertRaises(ValueError):
        flush()
      textures.clear()
      textures.appendTexture(None, mine, QRect())
      mine.deleteLater()
      with self.assertRaises(RuntimeError):
        flush()
      batch = other.nextResourceUpdateBatch()
      with self.assertRaises(ValueError):
        side.toTexture(batch, whole)
      batch.release()
      theirs.deleteLater()

  def test_a_lost_card(self) -> None:
    """The QRhi of before is refused once Qt has made another. 'rhi' is a
    stand-in here, as 'offscreen' makes no QRhi."""
    from cutienator.QtGui import QPlatformBackingStore
    window, store = self._getStore()
    rhi = self._getRhi()
    self.assertEqual(rhi.backendName(), 'Null')
    with mock.patch.object(QPlatformBackingStore, 'rhi', lambda *_: rhi):
      store.handle().graphicsDeviceReportedLost(window)
    with self.assertRaises(RuntimeError) as caught:
      rhi.backendName()
    self.assertIn('graphicsDeviceReportedLost', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The list of textures # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_list_is_filled(self) -> None:
    """Each texture with its place, its source and its flags."""
    from cutienator.QtCore import QObject, QRect
    from cutienator.QtGui import QPlatformTextureList
    rhi, widget = self._getRhi(), QObject()
    one, two = self._getTexture(rhi), self._getTexture(rhi)
    textures = QPlatformTextureList()
    flag = QPlatformTextureList.Flag
    self.assertTrue(textures.isEmpty())
    place, part = QRect(1, 2, 3, 4), QRect(0, 0, 2, 2)
    textures.appendTexture(None, one, place)
    textures.appendTexture(widget, None, place, part)
    textures.appendTexture(77, one, two, place, part, flag.StacksOnTop)
    textures.appendTexture(
        None, two, place, part, flag.TextureIsSrgb | flag.MirrorVertically)
    self.assertEqual(textures.count(), 4)
    self.assertFalse(textures.isEmpty())
    address = widget.uglySide.getAddress()
    for index, (source, left, right, clip, flags) in enumerate((
        (None, one, None, QRect(), flag.NULL),
        (address, None, None, part, flag.NULL),
        (77, one, two, part, flag.StacksOnTop),
        (None, two, None, part, flag(0xa)),
    )):
      self.assertEqual(textures.source(index), source)
      self.assertIs(textures.texture(index), left)
      self.assertIs(textures.textureExtra(index), right)
      self.assertEqual(textures.geometry(index), place)
      self.assertEqual(textures.clipRect(index), clip)
      self.assertIs(textures.flags(index), flags)
    textures.clear()
    self.assertEqual(textures.count(), 0)
    one.deleteLater()
    two.deleteLater()

  def test_what_a_list_refuses(self) -> None:
    """A place it has nothing at, and a source that is no address."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QPlatformTextureList
    textures = QPlatformTextureList()
    textures.appendTexture(None, None, QRect())
    for name in ('texture', 'textureExtra', 'geometry', 'clipRect',
                 'source', 'flags'):
      for index in (-1, 1, 2 ** 40):
        with self.assertRaises(IndexError):
          getattr(textures, name)(index)
    for source in (True, 'a widget', 1.5):
      with self.assertRaises(TypeException):
        textures.appendTexture(source, None, QRect())
    for source in (-1, 2 ** 64):
      with self.assertRaises(OverflowError):
        textures.appendTexture(source, None, QRect())
    with self.assertRaises(DispatchException):
      textures.appendTexture(None, None, None)
    self.assertEqual(textures.count(), 1)

  def test_a_list_is_locked(self) -> None:
    """The signal tells of a change alone."""
    from cutienator.QtGui import QPlatformTextureList
    textures, heard = QPlatformTextureList(), []
    textures.locked.connect(heard.append)
    self.assertFalse(textures.isLocked())
    for on in (True, True, False):
      textures.lock(on)
      self.assertEqual(textures.isLocked(), on)
    textures.locked.emit(True)
    self.assertEqual(heard, [True, False, True])
    self.assertFalse(textures.isLocked())

  def test_a_list_is_an_object(self) -> None:
    """It has a parent, goes with it, and a class of a program hears what
    Qt tells it."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject
    from cutienator.QtGui import QPlatformTextureList
    heard = []

    class Textures(QPlatformTextureList):
      """A list of a program."""

      def event(self, event: QEvent) -> bool:
        """Notes what it hears."""
        heard.append(event.type())
        return super().event(event)

    root = QObject()
    textures = Textures(root)
    self.assertIs(textures.parent(), root)
    name = 'QPlatformTextureList'
    self.assertEqual(
        QPlatformTextureList().metaObject().className(), name)
    self.assertTrue(textures.inherits(name))
    self.assertEqual(QPlatformTextureList.tr('a text'), 'a text')
    QCoreApplication.sendEvent(textures, QEvent(QEvent.Type.User))
    self.assertEqual(heard[-1], QEvent.Type.User)
    self._remove(root)
    with self.assertRaises(RuntimeError):
      textures.count()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Which graphics API # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_config(self) -> None:
    """What is set is what it gives; two are equal where all of it is."""
    from cutienator.QtGui import QPlatformBackingStoreRhiConfig as Config
    plain, vulkan = Config(), Config(Config.Api.Vulkan)
    self.assertFalse(plain.isEnabled())
    self.assertIs(plain.api(), Config.Api.Null)
    self.assertTrue(vulkan.isEnabled())
    self.assertIs(vulkan.api(), Config.Api.Vulkan)
    self.assertFalse(vulkan.isDebugLayerEnabled())
    self.assertFalse(plain == vulkan)
    self.assertTrue(plain != vulkan)
    plain.setApi(Config.Api.Vulkan)
    self.assertFalse(plain == vulkan)
    plain.setEnabled(True)
    self.assertTrue(plain == vulkan)
    self.assertFalse(plain != vulkan)
    plain.setDebugLayer(True)
    self.assertTrue(plain.isDebugLayerEnabled())
    self.assertFalse(plain == vulkan)
    self.assertFalse(plain == 2)
    self.assertTrue(plain != 2)
    with self.assertRaises(DispatchException):
      plain.setApi(None)

  def test_a_config_is_copied(self) -> None:
    """Each copy is a C++ object of its own."""
    from cutienator.QtGui import QPlatformBackingStoreRhiConfig as Config
    config = Config(Config.Api.Metal)
    for other in (
        Config(config), copy.copy(config), copy.deepcopy(config)):
      self.assertTrue(other == config)
      other.setEnabled(False)
      self.assertTrue(config.isEnabled())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The memory of the picture  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getBuffer(self) -> tuple:
    """A QPlatformGraphicsBuffer with a stand-in for its C++ object."""
    from cutienator.QtGui import QPlatformGraphicsBuffer
    buffer = QPlatformGraphicsBuffer.__new__(QPlatformGraphicsBuffer)
    buffer.__ugly_side__ = _Buffer()
    return buffer, buffer.__ugly_side__

  def test_memory_is_locked_before_it_is_read(self) -> None:
    """'data' raises where nothing is locked, and is read alone where it was
    locked for reading. The C++ side is a stand-in here."""
    buffer, ugly = self._getBuffer()
    access = buffer.AccessType
    self.assertIs(buffer.isLocked(), access.NULL)
    with self.assertRaises(RuntimeError) as caught:
      buffer.data()
    self.assertIn('lock(', str(caught.exception))
    self.assertTrue(buffer.lock(access.TextureAccess))
    with self.assertRaises(RuntimeError):
      buffer.data()
    self.assertTrue(buffer.lock(access.SWReadAccess))
    view = buffer.data()
    self.assertEqual(bytes(view), b'abcdefgh')
    self.assertTrue(view.readonly)
    buffer.lock(access.SWReadAccess | access.SWWriteAccess)
    view = buffer.data()
    view[0] = 65
    self.assertEqual(ugly.memory.raw, b'Abcdefgh')
    buffer.unlock()
    self.assertIs(buffer.isLocked(), access.NULL)

  def test_what_a_buffer_says_of_itself(self) -> None:
    """Numbers and members come as Qt gives them. The C++ side is a stand-in
    here."""
    buffer, ugly = self._getBuffer()
    self.assertEqual(buffer.bytesPerLine(), 4)
    self.assertEqual(buffer.byteCount(), 8)
    self.assertIs(buffer.origin(), buffer.Origin.OriginTopLeft)
    self.assertFalse(buffer.bindToTexture())
    with self.assertRaises(DispatchException):
      buffer.lock(None)
    buffer.lock(buffer.AccessTypes(3))
    self.assertEqual([name for name, _ in ugly.asked][-1], 'lock')
    self.assertEqual(ugly.asked[-1][1][0], 3)
