"""
TestHandedOutByQt asks objects Qt itself made and gave to the program: the
printer of a dialog and of a preview, what draws an icon out of a plugin, a
surface that is on no screen, and a plugin for keyboards. By hand, as each
has to be got from Qt first.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List

from cutienator.QtCore import QLibraryInfo, QMarginsF, QPluginLoader, QSize
from cutienator.QtCore import qInstallMessageHandler
from cutienator.QtGui import QGenericPlugin, QIcon, QIconEngine
from cutienator.QtGui import QIconEnginePlugin, QOffscreenSurface
from cutienator.QtGui import QPagedPaintDevice, QPageLayout, QPageRanges
from cutienator.QtGui import QPageSize, QPainter, QRhiGles2InitParams
from cutienator.QtGui import QSurface
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

PICTURE = b"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">
<rect width="10" height="10" fill="#0a141e"/></svg>"""


class TestHandedOutByQt(KeptTest, InFolder):
  """Objects that no program made."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the program."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def plugin(self, folder: str, name: str) -> Any:
    """Gives what a plugin of Qt makes, or skips the test where Qt has it
    not here."""
    path = os.path.join(QLibraryInfo.path(
        QLibraryInfo.LibraryPath.PluginsPath), folder, name)
    self.loader = QPluginLoader(path)
    if not os.path.isfile(self.loader.fileName()):
      self.skipTest('there is no %s here' % name)
    one = self.loader.instance()
    if one is None:
      self.skipTest(self.loader.errorString())
    return one

  def test_a_printer_of_a_dialog(self) -> None:
    """Sets the pages of the printer that a dialog made for itself."""
    if 'QtPrintSupport' not in Rituals.getInstalledParts():
      self.skipTest('QtPrintSupport is not here')
    from cutienator.QtPrintSupport import QPrintDialog, QPrinter
    dialog = QPrintDialog()
    one = dialog.printer()
    self.assertIsInstance(one, QPrinter)
    self.assertFalse(one.uglySide.isOurs())
    #  To a file, so that no printer of the machine says what it can.
    one.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
    one.setOutputFileName(self.folder + '/pages.pdf')
    way = QPageLayout.Orientation
    for each in (way.Landscape, way.Portrait):
      self.assertTrue(one.setPageOrientation(each))
      self.assertEqual(one.pageLayout().orientation(), each)
    unit = QPageLayout.Unit
    margins = QMarginsF(20, 21, 22, 23)
    self.assertTrue(one.setPageMargins(margins, unit.Millimeter))
    self.assertEqual((one.pageLayout().margins(), one.pageLayout().units()),
                     (margins, unit.Millimeter))
    layout = QPageLayout(QPageSize(QPageSize.PageSizeId.A5), way.Landscape,
                         QMarginsF(30, 31, 32, 33), unit.Point)
    self.assertTrue(one.setPageLayout(layout))
    self.assertEqual(one.pageLayout(), layout)
    one.setPageRanges(QPageRanges.fromString('2-3,7'))
    self.assertEqual(one.pageRanges().toString(), '2-3,7')
    #  A new page there is only while it is painted on.
    self.assertFalse(QPagedPaintDevice.newPage(one))
    painter = QPainter(one)
    self.assertTrue(QPagedPaintDevice.newPage(one))
    self.assertTrue(QPagedPaintDevice.newPage(one))
    painter.end()
    self.assertEqual(self.read('pages.pdf').count(b'/Type /Page\n'), 3)

  def test_a_printer_of_a_preview(self) -> None:
    """Is handed the printer of a preview, and paints two pages on it."""
    if 'QtPrintSupport' not in Rituals.getInstalledParts():
      self.skipTest('QtPrintSupport is not here')
    from cutienator.QtPrintSupport import QPrintPreviewWidget
    preview, turned = QPrintPreviewWidget(), []

    def paint(printer: Any) -> None:
      """Paints two pages."""
      painter = QPainter(printer)
      painter.drawText(100, 100, 'first')
      turned.append((printer.uglySide.isOurs(),
                     QPagedPaintDevice.newPage(printer)))
      painter.drawText(100, 100, 'second')
      painter.end()

    preview.paintRequested.connect(paint)
    preview.updatePreview()
    self.assertEqual(turned, [(False, True)])
    self.assertEqual(preview.pageCount(), 2)

  def test_an_icon_of_a_plugin(self) -> None:
    """Has what draws icons of an SVG file draw one, as Qt asks it for a
    picture for a screen with small dots."""
    plugin = self.plugin('iconengines', 'libqsvgicon.so')
    self.assertIsInstance(plugin, QIconEnginePlugin)
    self.write('a.svg', PICTURE)
    one = plugin.create('')
    self.assertIsInstance(one, QIconEngine)
    self.assertFalse(one.uglySide.isOurs())
    one.addFile('a.svg', QSize(), QIcon.Mode.Normal, QIcon.State.Off)
    asked = QIconEngine.ScaledPixmapArgument()
    asked.size, asked.scale = QSize(12, 8), 2.0
    asked.mode, asked.state = QIcon.Mode.Normal, QIcon.State.Off
    hook = QIconEngine.IconEngineHook.ScaledPixmapHook.value
    #  A number that says nothing to it leaves all as it is.
    one.virtual_hook(hook + 1000, asked.uglySide.getAddress())
    self.assertTrue(asked.pixmap.isNull())
    one.virtual_hook(hook, asked.uglySide.getAddress())
    picture = asked.pixmap.toImage()
    #  Twice as large as asked, and no wider than it is high: Qt keeps the
    #  shape of the drawing, ten by ten.
    self.assertEqual(picture.size(), QSize(16, 16))
    self.assertEqual([picture.pixelColor(*place).name() for place in (
        (0, 0), (15, 15))], ['#0a141e'] * 2)

  def test_a_surface_of_qt(self) -> None:
    """Asks a surface that Qt makes for OpenGL, where there is no window."""
    one = QRhiGles2InitParams.newFallbackSurface()
    self.assertIsInstance(one, QOffscreenSurface)
    self.assertFalse(one.uglySide.isOurs())
    self.assertEqual(one.surfaceType(), QSurface.SurfaceType.OpenGLSurface)
    self.assertEqual(one.surfaceClass(), QSurface.SurfaceClass.Offscreen)
    self.assertEqual(one.size(), QSize(1, 1))
    self.assertEqual(QOffscreenSurface().size(), QSize(1, 1))
    one.destroy()

  def told(self, call: Any, *args: Any) -> List[str]:
    """Calls a function, and gives what Qt says of it."""
    said = []
    before = qInstallMessageHandler(
        lambda kind, context, text: said.append(text))
    try:
      self.answer = call(*args)
    finally:
      qInstallMessageHandler(before)
    return said

  def test_a_plugin_for_keyboards(self) -> None:
    """Has a plugin of Qt look for a keyboard at a place there is none."""
    one = self.plugin('generic', 'libqevdevkeyboardplugin.so')
    self.assertIsInstance(one, QGenericPlugin)
    self.assertFalse(one.uglySide.isOurs())
    #  Told of no place under /dev it would try every keyboard there is.
    place = '/dev/input/none_of_cutienator'
    self.assertEqual(self.told(one.create, place, 'EvdevKeyboard'), [])
    self.assertIsNone(self.answer)
    said = self.told(one.create, 'evdevkeyboard', place)
    self.assertIsNotNone(self.answer)
    self.assertTrue(any(place in each for each in said), said)
    self.answer = None
