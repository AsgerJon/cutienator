"""
TestOfTheDesktop uses what the desktop lends a program: the clipboard, fonts,
the files as a model, and who opens an address. By hand: Charon leaves what
works on the machine to it. No program of the machine is started.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
from typing import Any, Callable

from cutienator.cute import Slot
from cutienator.QtCore import QCoreApplication, QEventLoop, QMimeData
from cutienator.QtCore import QObject, QStringList, Qt, QUrl
from cutienator.QtGui import QClipboard, QColor, QDesktopServices
from cutienator.QtGui import QFileSystemModel, QFont, QFontDatabase
from cutienator.QtGui import QGuiApplication, QImage, QRawFont

from tests.in_folder import InFolder


class Opener(QObject):
  """Takes the addresses of one scheme."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.asked = []

  @Slot(QUrl)
  def take(self, url: QUrl) -> None:
    """Notes an address."""
    self.asked.append(url.toString())


class TestOfTheDesktop(InFolder):
  """QClipboard, QFontDatabase, QRawFont, QFileSystemModel and
  QDesktopServices."""

  @classmethod
  def setUpClass(cls) -> None:
    """All of it is asked through the application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def until(self, isDone: Callable[[], Any]) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + 30
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)

  def test_clipboard(self) -> None:
    """Text, an image, and data of several kinds."""
    if QGuiApplication.platformName() != 'offscreen':
      self.skipTest('the clipboard of a real desktop is left alone')
    one, told = QGuiApplication.clipboard(), []
    self.assertIsInstance(one, QClipboard)
    one.dataChanged.connect(lambda: told.append(1))
    self.addCleanup(one.dataChanged.disconnect)
    one.setText('h\u00e4 \u20ac')
    self.assertEqual(one.text(), 'h\u00e4 \u20ac')
    self.assertEqual(told, [1])
    #  A machine with no desktop has nobody who could own it.
    self.assertFalse(one.ownsClipboard())
    image = QImage(2, 2, QImage.Format.Format_ARGB32)
    image.fill(QColor(1, 2, 3))
    one.setImage(image)
    self.assertEqual(one.image().pixelColor(1, 1), QColor(1, 2, 3))
    data = QMimeData()
    data.setText('plain')
    data.setHtml('<b>rich</b>')
    one.setMimeData(data)
    self.assertEqual(one.mimeData().html(), '<b>rich</b>')
    self.assertEqual(one.text(), 'plain')
    one.clear()
    self.assertEqual(one.text(), '')

  def test_fonts(self) -> None:
    """Which there are, and one asked glyph by glyph."""
    families = [*QFontDatabase.families()]
    if not families:
      self.skipTest('this machine has no fonts')
    name = families[0]
    self.assertTrue(QFontDatabase.hasFamily(name))
    self.assertFalse(QFontDatabase.hasFamily('No Such Family'))
    self.assertTrue([*QFontDatabase.styles(name)])
    self.assertIn(12, [*QFontDatabase.standardSizes()])
    self.assertEqual(QFontDatabase.addApplicationFont('none.ttf'), -1)
    self.assertFalse(QFontDatabase.removeApplicationFont(12345))
    system = QFontDatabase.WritingSystem.Latin
    self.assertEqual(QFontDatabase.writingSystemName(system), 'Latin')
    raw = QRawFont.fromFont(QFont(name, 12))
    self.assertTrue(raw.isValid())
    self.assertGreater(raw.glyphCount(), 0)
    self.assertGreater(raw.ascent(), 0.0)
    if raw.supportsCharacter(ord('a')):
      glyphs = raw.glyphIndexesForString('aba')
      self.assertEqual(len(glyphs), 3)
      self.assertEqual(glyphs[0], glyphs[2])
      steps = raw.advancesForGlyphIndexes(glyphs)
      self.assertEqual(len(steps), 3)
      self.assertEqual(steps[0], steps[2])
      self.assertFalse(raw.pathForGlyph(glyphs[0]).isEmpty())
      self.assertFalse(raw.boundingRect(glyphs[0]).isEmpty())
    raw.setPixelSize(30.0)
    self.assertEqual(raw.pixelSize(), 30.0)
    self.assertFalse(QRawFont().isValid())
    self.assertFalse(QRawFont('none.ttf', 12.0).isValid())

  def test_files_as_a_model(self) -> None:
    """A folder of its own, sorted, filtered and changed."""
    self.write('a.txt', b'abc')
    self.write('b.dat', b'')
    self.write('sub/c.txt', b'')
    model, loaded, renamed = QFileSystemModel(), [], []
    model.directoryLoaded.connect(loaded.append)
    model.fileRenamed.connect(
        lambda path, old, new: renamed.append((old, new)))
    root = model.setRootPath(self.folder)
    self.assertEqual(model.rootPath(), self.folder)
    self.until(lambda: loaded and model.rowCount(root) == 3)
    self.assertEqual(model.columnCount(root), 4)
    model.sort(0, Qt.SortOrder.AscendingOrder)
    names = {model.fileName(model.index(row, 0, root)) for row in range(3)}
    self.assertEqual(names, {'a.txt', 'b.dat', 'sub'})
    one = model.index('%s/a.txt' % self.folder)
    self.assertTrue(one.isValid())
    self.assertEqual(model.filePath(one), '%s/a.txt' % self.folder)
    self.assertEqual(model.size(one), 3)
    self.assertFalse(model.isDir(one))
    self.assertTrue(model.isDir(model.index('%s/sub' % self.folder)))
    self.assertEqual(model.fileInfo(one).fileName(), 'a.txt')
    self.assertEqual(model.data(one).toString(), 'a.txt')
    self.assertTrue(model.isReadOnly())
    model.setReadOnly(False)
    self.assertFalse(model.isReadOnly())
    self.assertTrue(model.setData(one, 'z.txt', Qt.ItemDataRole.EditRole))
    self.assertEqual(renamed, [('a.txt', 'z.txt')])
    self.assertEqual(self.read('z.txt'), b'abc')
    made = model.mkdir(root, 'new')
    self.assertTrue(model.isDir(made))
    self.assertTrue(model.rmdir(made))
    model.setNameFilters(QStringList(['*.txt']))
    self.assertEqual([*model.nameFilters()], ['*.txt'])
    model.setNameFilterDisables(False)
    self.assertFalse(model.nameFilterDisables())
    self.until(lambda: model.rowCount(root) == 2)

  def test_who_opens_an_address(self) -> None:
    """A slot of this program, for a scheme of its own."""
    one = Opener()
    QDesktopServices.setUrlHandler('hay', one, 'take')
    self.addCleanup(QDesktopServices.unsetUrlHandler, 'hay')
    self.assertTrue(QDesktopServices.openUrl(QUrl('hay:stack')))
    self.assertEqual(one.asked, ['hay:stack'])
