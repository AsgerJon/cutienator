"""
TestIconsOfAProgram has a program draw an icon and hand the rest on to Qt,
draws by an engine a plugin of Qt gives, makes a theme of icons in a folder
of its own, and keeps pictures in the cache. By hand: Charon makes no class
of a program, and leaves what the whole program shares to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List

from cutienator.QtCore import QBuffer, QDataStream, QFileInfo, QIODevice
from cutienator.QtCore import QLibrary, QLibraryInfo, QPluginLoader, QRect
from cutienator.QtCore import QSize, QString, QStringList
from cutienator.QtGui import QAbstractFileIconProvider, QColor
from cutienator.QtGui import QFileSystemModel
from cutienator.QtGui import QGuiApplication, QIcon, QIconEngine
from cutienator.QtGui import QIconEnginePlugin, QImage, QPainter, QPixmap
from cutienator.QtGui import QPixmapCache

from tests.in_folder import InFolder

MODE, STATE = QIcon.Mode, QIcon.State
HOOK = QIconEngine.IconEngineHook
RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)

INDEX = b"""[Icon Theme]
Name=Hay
Comment=Of a test
Directories=16x16/places

[16x16/places]
Size=16
Context=Places
Type=Fixed
"""

DRAWING = (b'<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10">'
           b'<rect width="10" height="10" fill="#0000ff"/></svg>')


class Noted(QIconEngine):
  """Notes what Qt asks, and hands it on."""

  def __init__(self, *args: Any) -> None:
    """Nothing is asked yet."""
    super().__init__(*args)
    self.taken = []  # type: List[Any]

  def paint(self, painter: QPainter, rect: QRect, mode: Any,
            state: Any) -> None:
    """Fills the whole with red."""
    self.taken.append(('paint', rect.size(), mode, state))
    painter.fillRect(rect, RED)

  def clone(self) -> QIconEngine:
    """Gives one more."""
    self.other = Noted(self)
    return self.other

  def actualSize(self, size: QSize, mode: Any, state: Any) -> QSize:
    """Hands it on."""
    self.taken.append(('actualSize', size, mode, state))
    return super().actualSize(size, mode, state)

  def pixmap(self, size: QSize, mode: Any, state: Any) -> QPixmap:
    """Hands it on."""
    self.taken.append(('pixmap', size, mode, state))
    return super().pixmap(size, mode, state)

  def addPixmap(self, pixmap: QPixmap, mode: Any, state: Any) -> None:
    """Hands it on."""
    self.taken.append(('addPixmap', pixmap.size(), mode, state))
    super().addPixmap(pixmap, mode, state)

  def addFile(self, name: str, size: QSize, mode: Any, state: Any) -> None:
    """Hands it on."""
    self.taken.append(('addFile', os.path.basename(name), mode, state))
    super().addFile(name, size, mode, state)

  def key(self) -> str:
    """Hands it on."""
    self.taken.append('key')
    return super().key()

  def read(self, stream: QDataStream) -> bool:
    """Hands it on."""
    self.taken.append('read')
    return super().read(stream)

  def write(self, stream: QDataStream) -> bool:
    """Hands it on, and writes a number."""
    self.taken.append(('write', super().write(stream)))
    stream << 77
    return True

  def availableSizes(self, mode: Any = MODE.Normal,
                     state: Any = STATE.Off) -> Any:
    """Hands it on."""
    self.taken.append(('availableSizes', mode, state))
    return super().availableSizes(mode, state)

  def iconName(self) -> str:
    """Hands it on."""
    self.taken.append('iconName')
    return super().iconName()

  def isNull(self) -> bool:
    """Hands it on."""
    self.taken.append('isNull')
    return super().isNull()

  def scaledPixmap(self, size: QSize, mode: Any, state: Any,
                   scale: float) -> QPixmap:
    """Hands it on."""
    self.taken.append(('scaledPixmap', size, mode, state, scale))
    return super().scaledPixmap(size, mode, state, scale)

  def virtual_hook(self, which: int, data: Any) -> None:
    """Hands it on."""
    self.taken.append(('hook', which))
    super().virtual_hook(which, data)


class Provider(QAbstractFileIconProvider):
  """Notes what it is asked for, and hands it on."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.taken = []  # type: List[Any]

  def icon(self, what: Any) -> QIcon:
    """Hands it on."""
    self.taken.append(what)
    return super().icon(what)


class TestIconsOfAProgram(InFolder):
  """QIconEngine, QIconEnginePlugin, QIcon, QAbstractFileIconProvider and
  QPixmapCache."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def color(picture: QPixmap, x: int = 3, y: int = 3) -> QColor:
    """Gives the color of a dot."""
    return picture.toImage().pixelColor(x, y)

  @staticmethod
  def stream() -> QDataStream:
    """Gives a stream into memory of its own."""
    held = QBuffer()
    held.open(QIODevice.OpenModeFlag.ReadWrite)
    return QDataStream(held)

  def test_handed_on(self) -> None:
    """Each thing asked of the icon comes to the engine, and what the engine
    hands on is answered by Qt."""
    engine = Noted()
    icon, size = QIcon(engine), QSize(10, 12)
    way = (MODE.Active, STATE.On)
    del engine.taken[:]
    self.assertFalse(icon.isNull())
    self.assertEqual(engine.taken, ['isNull', ('hook', HOOK.IsNullHook)])
    del engine.taken[:]
    self.assertEqual(icon.actualSize(size, *way), size)
    #  The engine is asked in the dots of the screen.
    dots = self.app.devicePixelRatio()
    self.assertEqual(engine.taken, [('actualSize', QSize(
        round(10 * dots), round(12 * dots)), *way)])
    del engine.taken[:]
    #  Qt's own makes a picture and has the program paint it.
    self.assertEqual(self.color(engine.pixmap(size, *way)), RED)
    self.assertEqual(
        engine.taken, [('pixmap', size, *way), ('paint', size, *way)])
    del engine.taken[:]
    twice = QSize(20, 24)
    self.assertEqual(engine.scaledPixmap(size, *way, 2.0).size(), twice)
    self.assertEqual(engine.taken, [
        ('scaledPixmap', size, *way, 2.0), ('hook', HOOK.ScaledPixmapHook),
        ('pixmap', twice, *way), ('paint', twice, *way)])
    del engine.taken[:]
    self.assertEqual([*icon.availableSizes(*way)], [])
    self.assertEqual(icon.name(), '')
    self.assertEqual(engine.key(), '')
    self.assertFalse(engine.read(self.stream()))
    self.assertEqual(engine.taken, [
        ('availableSizes', *way), 'iconName', 'key', 'read'])
    del engine.taken[:]
    picture = QPixmap(4, 4)
    picture.fill(BLUE)
    icon.addPixmap(picture, *way)
    icon.addFile('none.png', size, *way)
    self.assertIn(('addPixmap', QSize(4, 4), *way), engine.taken)
    self.assertIn(('addFile', 'none.png', *way), engine.taken)
    #  Qt's own keeps neither: the program paints as before.
    self.assertEqual(self.color(engine.pixmap(size, *way)), RED)

  def test_written(self) -> None:
    """An icon is written as the name of its engine and what that writes."""
    engine, stream = Noted(), self.stream()
    icon = QIcon(engine)
    del engine.taken[:]
    self.assertIs(icon.__rlshift__(stream), stream)
    self.assertEqual(engine.taken, [
        'isNull', ('hook', HOOK.IsNullHook), 'key', ('write', False)])
    #  A text of no letters, as the program handed it on, and its number.
    self.assertEqual(
        bytes(stream.device().data()), b'\0\0\0\0\0\0\0\x4d')
    picture, stream = QPixmap(4, 4), self.stream()
    picture.fill(BLUE)
    stream << QIcon(picture)
    stream.device().seek(0)
    self.assertEqual(str(stream >> QString), 'QPixmapIconEngine')

  def test_another_engine(self) -> None:
    """An engine made from another is one of its own."""
    one = Noted()
    icon, picture = QIcon(one), QPixmap(3, 3)
    picture.fill(BLUE)
    other = QIcon(icon)
    #  Adding to an icon two hold has Qt ask for an engine of its own.
    other.addPixmap(picture)
    self.assertEqual(
        one.other.taken[-1], ('addPixmap', QSize(3, 3), MODE.Normal,
                              STATE.Off))
    self.assertNotIn('addPixmap', [each[0] for each in one.taken])

  def test_what_a_hook_is_handed(self) -> None:
    """The note of a picture that is wanted, and its copy."""
    one = QIconEngine.ScaledPixmapArgument()
    one.size, one.mode, one.state = QSize(3, 4), MODE.Selected, STATE.On
    one.scale = 1.5
    two = QIconEngine.ScaledPixmapArgument(one)
    one.size, one.scale = QSize(9, 9), 3.0
    self.assertEqual((two.size, two.mode, two.state, two.scale),
                     (QSize(3, 4), MODE.Selected, STATE.On, 1.5))
    self.assertTrue(two.pixmap.isNull())

  def test_engine_of_a_plugin(self) -> None:
    """What draws an SVG, asked without an icon in between."""
    base = os.path.join(QLibraryInfo.path(
        QLibraryInfo.LibraryPath.PluginsPath), 'iconengines')
    names = os.listdir(base) if os.path.isdir(base) else []
    names = [each for each in sorted(names) if QLibrary.isLibrary(each)
             and each.split('.')[0] in ('qsvgicon', 'libqsvgicon')]
    if not names:
      self.skipTest('Qt is here without its plugin for SVG')
    loader = QPluginLoader(os.path.join(base, names[0]))
    plugin = loader.instance()
    self.assertIsInstance(plugin, QIconEnginePlugin)
    self.write('a.svg', DRAWING)
    one, size, way = plugin.create(''), QSize(8, 8), (MODE.Normal, STATE.Off)
    self.assertEqual(one.key(), 'svg')
    self.assertTrue(one.isNull())
    one.addFile('a.svg', size, *way)
    self.assertFalse(one.isNull())
    self.assertEqual(one.actualSize(size, *way), size)
    self.assertEqual(self.color(one.pixmap(size, *way)), BLUE)
    self.assertEqual(
        one.scaledPixmap(size, *way, 2.0).size(), QSize(16, 16))
    #  It can be drawn in any size, and names none; nor its file.
    self.assertEqual([*one.availableSizes(*way)], [])
    self.assertEqual(one.iconName(), '')
    image = QImage(20, 20, QImage.Format.Format_RGB32)
    #  Another file for another mode and state, whose numbers are those of
    #  the first, exchanged.
    self.write('b.svg', DRAWING.replace(b'#0000ff', b'#ff0000'))
    apart = (MODE.Disabled, STATE.On)
    one.addFile('b.svg', size, *apart)
    for each, color in ((way, BLUE), (apart, RED)):
      self.assertEqual(self.color(one.pixmap(size, *each)), color)
      self.assertEqual(
          self.color(one.scaledPixmap(size, *each, 2.0)), color)
      image.fill(QColor(255, 255, 255))
      painter = QPainter(image)
      one.paint(painter, QRect(4, 5, 8, 8), *each)
      painter.end()
      self.assertEqual(image.pixelColor(8, 8), color)
    for each in (one, one.clone()):
      image.fill(RED)
      painter = QPainter(image)
      each.paint(painter, QRect(4, 5, 8, 8), *way)
      painter.end()
      self.assertEqual([image.pixelColor(at, at) for at in (2, 8, 17)],
                       [RED, BLUE, RED])
    stream = self.stream()
    self.assertTrue(one.write(stream))
    stream.device().seek(0)
    other = plugin.create('a.svg')
    self.assertTrue(other.read(stream))
    self.assertEqual(self.color(other.pixmap(size, *way)), BLUE)
    red = QPixmap(8, 8)
    red.fill(RED)
    other.addPixmap(red, MODE.Selected, STATE.On)
    self.assertEqual(
        self.color(other.pixmap(size, MODE.Selected, STATE.On)), RED)

  def theme(self) -> None:
    """Makes two themes and a picture that is in none, and has Qt look
    there."""
    for name, color in (('hay/16x16/places/folder.png', RED),
                        ('stack/16x16/places/straw.png', BLUE),
                        ('loose/needle.png', BLUE)):
      self.write(name)
      picture = QImage(16, 16, QImage.Format.Format_RGB32)
      picture.fill(color)
      self.assertTrue(picture.save(name))
    self.write('hay/index.theme', INDEX)
    self.write('stack/index.theme', INDEX)
    for ask, change in (
        (QIcon.themeSearchPaths, QIcon.setThemeSearchPaths),
        (QIcon.fallbackSearchPaths, QIcon.setFallbackSearchPaths),
        (QIcon.fallbackThemeName, QIcon.setFallbackThemeName),
        (QIcon.themeName, QIcon.setThemeName)):
      self.addCleanup(change, ask())
    QIcon.setThemeSearchPaths(QStringList([self.folder]))
    QIcon.setFallbackSearchPaths(QStringList(['%s/loose' % self.folder]))
    QIcon.setThemeName('hay')
    QIcon.setFallbackThemeName('stack')

  def test_theme(self) -> None:
    """An icon by its name: of the theme, of the one behind it, and of no
    theme at all."""
    self.theme()
    self.assertEqual([*QIcon.themeSearchPaths()], [self.folder])
    self.assertEqual(
        [*QIcon.fallbackSearchPaths()], ['%s/loose' % self.folder])
    self.assertEqual(QIcon.themeName(), 'hay')
    self.assertEqual(QIcon.fallbackThemeName(), 'stack')
    for name, color in (('folder', RED), ('straw', BLUE), ('needle', BLUE)):
      with self.subTest(name=name):
        self.assertTrue(QIcon.hasThemeIcon(name))
        self.assertEqual(
            self.color(QIcon.fromTheme(name).pixmap(16, 16)), color)
    QIcon.setFallbackThemeName('none')
    self.assertFalse(QIcon.hasThemeIcon('straw'))
    QIcon.setFallbackSearchPaths(QStringList([self.folder]))
    self.assertFalse(QIcon.hasThemeIcon('needle'))
    QIcon.setThemeName('stack')
    self.assertFalse(QIcon.hasThemeIcon('folder'))

  def test_icons_of_files(self) -> None:
    """Which icon a file has, by the theme."""
    self.theme()
    kind, one = QAbstractFileIconProvider.IconType, Provider()
    info, name = QFileInfo(self.folder), QGuiApplication.platformName()
    folder, file = one.icon(kind.Folder), one.icon(info)
    self.assertEqual(one.taken, [kind.Folder, info])
    if name == 'offscreen':
      #  Its desktop has no icons for files, and Qt asks nobody else.
      self.assertTrue(folder.isNull())
      self.assertTrue(file.isNull())
    elif name == 'xcb':
      self.assertEqual(self.color(folder.pixmap(16, 16)), RED)
      self.assertEqual(self.color(file.pixmap(16, 16)), RED)
    else:
      self.assertIsInstance(folder, QIcon)
    #  The one a model of files has made itself says the same.
    own = QFileSystemModel().iconProvider()
    self.assertIs(type(own), QAbstractFileIconProvider)
    for what, icon in ((kind.Folder, folder), (info, file)):
      found = own.icon(what)
      self.assertIs(found.isNull(), icon.isNull())
      if name == 'xcb':
        self.assertEqual(self.color(found.pixmap(16, 16)), RED)

  def test_cache(self) -> None:
    """Pictures kept by a name and by a key."""
    limit = QPixmapCache.cacheLimit()
    self.addCleanup(QPixmapCache.setCacheLimit, limit)
    self.addCleanup(QPixmapCache.clear)
    QPixmapCache.setCacheLimit(2048)
    self.assertEqual(QPixmapCache.cacheLimit(), 2048)
    red, blue, found = QPixmap(100, 100), QPixmap(9, 9), QPixmap()
    red.fill(RED)
    blue.fill(BLUE)
    self.assertTrue(QPixmapCache.insert('needle', red))
    self.assertTrue(QPixmapCache.find('needle', found))
    self.assertEqual((found.width(), self.color(found)), (100, RED))
    self.assertFalse(QPixmapCache.find('hay', found))
    key = QPixmapCache.insert(red)
    self.assertTrue(key.isValid())
    self.assertTrue(QPixmapCache.replace(key, blue))
    self.assertTrue(QPixmapCache.find(key, found))
    self.assertEqual((found.width(), self.color(found)), (9, BLUE))
    QPixmapCache.remove('needle')
    self.assertFalse(QPixmapCache.find('needle', found))
    self.assertTrue(QPixmapCache.find(key, found))
    QPixmapCache.remove(key)
    self.assertFalse(QPixmapCache.find(key, found))
    self.assertFalse(QPixmapCache.replace(key, red))
    #  A hundred by a hundred dots are 40000 bytes: more than one KiB.
    QPixmapCache.insert('needle', red)
    QPixmapCache.setCacheLimit(1)
    self.assertFalse(QPixmapCache.find('needle', found))
    QPixmapCache.setCacheLimit(2048)
    key = QPixmapCache.insert(blue)
    QPixmapCache.insert('hay', blue)
    QPixmapCache.clear()
    self.assertFalse(QPixmapCache.find('hay', found))
    self.assertFalse(QPixmapCache.find(key, found))
    self.assertFalse(key.isValid())

  def test_keys(self) -> None:
    """A key is of one picture, and its copy is of the same."""
    self.addCleanup(QPixmapCache.clear)
    picture, none = QPixmap(4, 4), QPixmapCache.Key()
    picture.fill(RED)
    self.assertFalse(none.isValid())
    self.assertTrue(none == QPixmapCache.Key())
    one, two = QPixmapCache.insert(picture), QPixmapCache.insert(picture)
    same = QPixmapCache.Key(one)
    self.assertTrue(same == one)
    self.assertFalse(same != one)
    self.assertTrue(one != two)
    self.assertFalse(one == two)
    self.assertTrue(one != none)
    same.swap(two)
    self.assertTrue(two == one)
    self.assertFalse(same == one)
    same.swap(none)
    self.assertFalse(same.isValid())
    self.assertTrue(none.isValid())
