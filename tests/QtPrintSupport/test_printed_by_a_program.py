"""
TestPrintedByAProgram has a program write what prints, asks the printer and
the dialogs Qt makes for itself, and takes what the dialogs ask for. All goes
into files, and never to a printer. By hand: Charon leaves what works on the
printers of the machine to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import sys
import unittest
from typing import Any, Callable, Dict, List

from cutienator.QtCore import QDebug, QPointF, QString, QTimer, QVariant
from cutienator.QtGui import QPagedPaintDevice, QPageSize
from cutienator.QtGui import QPaintDevice, QPaintEngine, QPainter
from cutienator.QtPrintSupport import QPageSetupDialog, QPrintDialog
from cutienator.QtPrintSupport import QPrintEngine, QPrinter, QPrinterInfo
from cutienator.QtPrintSupport import QPrintPreviewDialog
from cutienator.QtPrintSupport import QPrintPreviewWidget
from cutienator.QtWidgets import QApplication, QDialog, QLabel, QTabWidget
from cutienator.QtWidgets import QToolButton, QWidget

from tests.handed_on import HandedOn
from tests.in_folder import InFolder

KEY = QPrintEngine.PrintEnginePropertyKey
STATE, FORMAT = QPrinter.PrinterState, QPrinter.OutputFormat


class Pages(QPrintEngine):
  """What a program prints with: it counts the pages, and keeps what it is
  told."""

  def __init__(self) -> None:
    """It knows how fine it prints."""
    super().__init__()
    self.known = {}  # type: Dict[Any, Any]
    self.calls, self.state = [], STATE.Idle  # type: Any

  def setProperty(self, key: Any, value: QVariant) -> None:
    """Keeps it."""
    self.known[key] = value

  def property(self, key: Any) -> QVariant:
    """Gives it back."""
    if key in self.known:
      return self.known[key]
    return QVariant(300) if key == KEY.PPK_Resolution else QVariant()

  def newPage(self) -> bool:
    """One more."""
    self.calls.append('newPage')
    return True

  def abort(self) -> bool:
    """No more."""
    self.calls.append('abort')
    self.state = STATE.Aborted
    return True

  def metric(self, which: QPaintDevice.PaintDeviceMetric) -> int:
    """How large a page is."""
    names = QPaintDevice.PaintDeviceMetric
    return {names.PdmWidth: 400, names.PdmHeight: 500, names.PdmDpiX: 300,
            names.PdmDpiY: 300, names.PdmDevicePixelRatio: 1}.get(which, 0)

  def printerState(self) -> QPrinter.PrinterState:
    """Whether it prints."""
    return self.state


class Ink(QPaintEngine):
  """What a program draws the pages with."""

  def __init__(self, pages: Pages) -> None:
    """It can do all there is."""
    super().__init__(QPaintEngine.PaintEngineFeature.AllFeatures)
    self.pages = pages

  def begin(self, device: QPaintDevice) -> bool:
    """Begins."""
    self.pages.state = STATE.Active
    self.pages.calls.append('begin')
    return True

  def end(self) -> bool:
    """Ends."""
    self.pages.state = STATE.Idle
    self.pages.calls.append('end')
    return True

  def type(self) -> QPaintEngine.Type:
    """One of a program."""
    return QPaintEngine.Type.User

  def updateState(self, state: Any) -> None:
    """Nothing to change."""

  def drawPath(self, path: Any) -> None:
    """Notes it."""
    self.pages.calls.append('path')

  def drawRects(self, rects: Any, count: int = -1) -> None:
    """Notes it."""
    self.pages.calls.append('rects')

  def drawPixmap(self, where: Any, picture: Any, of: Any) -> None:
    """Notes it."""
    self.pages.calls.append('picture')


class Own(QPrinter):
  """A printer that prints with what the program wrote."""

  def __init__(self) -> None:
    """It is given both."""
    super().__init__()
    self.pages = Pages()
    self.ink = Ink(self.pages)
    self.setEngines(self.pages, self.ink)


class TestPrintedByAProgram(HandedOn, InFolder):
  """QPrintEngine, QPrinter, QPrinterInfo and the dialogs."""

  @classmethod
  def setUpClass(cls) -> None:
    """Printing asks for the fonts of the application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def needsOwnDialogs(self) -> None:
    """Windows and macOS have a dialog of their own to print with, which no
    program answers."""
    if sys.platform in ('win32', 'darwin'):
      raise unittest.SkipTest('the dialog is that of the system')

  @staticmethod
  def intoFile(one: QPrinter, name: str = 'a.pdf') -> QPrinter:
    """Has a printer write a PDF."""
    one.setOutputFormat(FORMAT.PdfFormat)
    one.setOutputFileName(name)
    return one

  def answer(self, act: Callable[[Any], Any]) -> None:
    """Has a timer hand the dialog that is open then to a function."""
    QTimer.singleShot(0, lambda: act(QApplication.activeModalWidget()))

  def test_engine_of_a_program(self) -> None:
    """A printer hands on to it what it is told, and what is drawn."""
    one = Own()
    self.assertIs(one.printEngine(), one.pages)
    self.assertIs(one.paintEngine(), one.ink)
    one.setDocName('needle')
    self.assertEqual(
        one.pages.known[KEY.PPK_DocumentName].toString(), 'needle')
    self.assertEqual(one.docName(), 'needle')
    self.assertEqual((one.width(), one.height()), (400, 500))
    self.assertFalse(one.supportsMultipleCopies())
    one.pages.known[KEY.PPK_SupportsMultipleCopies] = QVariant(True)
    self.assertTrue(one.supportsMultipleCopies())
    self.assertEqual(one.printerState(), STATE.Idle)
    self.assertFalse(one.newPage())
    painter = QPainter(one)
    self.assertEqual(one.printerState(), STATE.Active)
    painter.drawRect(1, 2, 30, 40)
    self.assertTrue(one.newPage())
    painter.end()
    self.assertEqual(
        one.pages.calls, ['begin', 'rects', 'newPage', 'end'])
    self.assertTrue(one.abort())
    self.assertEqual(one.printerState(), STATE.Aborted)

  def test_engine_of_qt(self) -> None:
    """The one that writes a PDF, asked itself."""
    one = self.intoFile(QPrinter(QPrinterInfo(),
                                 QPrinter.PrinterMode.HighResolution))
    self.assertEqual(one.resolution(), 1200)
    engine = one.printEngine()
    self.assertFalse(engine.uglySide.isOurs())
    for name in ('hay', 'needle'):
      engine.setProperty(KEY.PPK_DocumentName, QVariant(name))
      self.assertEqual(engine.property(
          KEY.PPK_DocumentName).toString(), name)
      self.assertEqual(one.docName(), name)
    painter = QPainter(one)
    painter.drawText(QPointF(100.0, 100.0), 'one')
    self.assertTrue(engine.newPage())
    painter.drawText(QPointF(100.0, 100.0), 'two')
    painter.end()
    self.assertEqual(self.pages(self.read('a.pdf')), 2)
    #  A file cannot be broken off.
    self.assertFalse(engine.abort())

  @staticmethod
  def pages(data: bytes) -> int:
    """Gives how many pages a PDF has."""
    return len(re.findall(rb'/Type\s*/Page\b', data))

  def test_printer_of_qt(self) -> None:
    """The one a dialog makes for itself prints as any other."""
    dialog = QPageSetupDialog()
    one = self.intoFile(dialog.printer(), 'b.pdf')
    self.assertFalse(one.uglySide.isOurs())
    names = QPaintDevice.PaintDeviceMetric
    #  'QInternal::Printer'.
    self.assertEqual(one.devType(), 4)
    for size in (QPageSize.PageSizeId.A5, QPageSize.PageSizeId.A6):
      one.setPageSize(QPageSize(size))
      one.setFullPage(True)
      self.assertEqual(one.metric(names.PdmWidth), one.width())
      self.assertAlmostEqual(
          one.metric(names.PdmWidthMM),
          QPageSize(size).size(QPageSize.Unit.Millimeter).width(), delta=1)
    self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.Pdf)
    self.assertFalse(one.newPage())
    painter = QPainter(one)
    self.assertTrue(one.newPage())
    painter.end()
    self.assertEqual(self.pages(self.read('b.pdf')), 2)
    self.assertIsInstance(one, QPagedPaintDevice)

  def test_no_such_printer(self) -> None:
    """What is said of a printer that is not there."""
    for one in (QPrinterInfo(), QPrinterInfo.printerInfo('no such one')):
      self.assertEqual(one.state(), STATE.Error)
      self.assertFalse(one.minimumPhysicalPageSize().isValid())
      self.assertFalse(one.maximumPhysicalPageSize().isValid())
      self.assertEqual(
          one.defaultDuplexMode(), QPrinter.DuplexMode.DuplexNone)
      self.assertEqual([*one.supportedDuplexModes()], [])
      self.assertEqual(
          one.defaultColorMode(), QPrinter.ColorMode.GrayScale)
      self.assertEqual([*one.supportedColorModes()], [])
      said = QString()
      debug = QDebug(said)
      debug << one
      del debug
      self.assertIn('QPrinterInfo(', str(said))
    for one in QPrinterInfo.availablePrinters():
      self.assertIn(one.defaultColorMode(), QPrinter.ColorMode)
      self.assertIn(one.defaultDuplexMode(), QPrinter.DuplexMode)

  def test_dialogs_handed_on(self) -> None:
    """Those of a program hear that they are shown, and done."""
    self.needsOwnDialogs()
    for base, names in (
        (QPrintDialog, ('setVisible', 'accept', 'done')),
        (QPrintPreviewDialog, ('setVisible', 'done'))):
      with self.subTest(base=base.__name__):
        own, ends = self.handingOn(base, *names), []
        one = own(self.intoFile(QPrinter()))
        one.finished.connect(ends.append)
        self.answer(lambda dialog: dialog.accept())
        self.assertEqual(one.exec(), QDialog.DialogCode.Accepted.value)
        self.assertEqual(ends, [1])
        self.assertLessEqual({*names}, {*own.taken})
        self.assertFalse(one.isVisible())
        one.setVisible(True)
        self.assertTrue(one.isVisible())
        one.setVisible(False)
        self.assertFalse(one.isVisible())

  def test_what_is_called_then(self) -> None:
    """A dialog that is opened with what it calls as it is done."""
    self.needsOwnDialogs()
    for kind in (QPrintDialog, QPageSetupDialog, QPrintPreviewDialog):
      for isTaken in (True, False):
        with self.subTest(kind=kind.__name__, isTaken=isTaken):
          one, word = kind(self.intoFile(QPrinter())), QLabel('hay')
          one.open(word, '1clear()')
          self.assertTrue(one.isVisible())
          self.assertEqual(word.text(), 'hay')
          one.done(1 if isTaken else 0)
          self.assertFalse(one.isVisible())
          #  A preview calls it however it ends, the others as it is taken.
          self.assertEqual(word.text() == '', isTaken or (
              kind is QPrintPreviewDialog))

  def test_signals(self) -> None:
    """The printer that comes with each."""
    self.needsOwnDialogs()
    one = self.intoFile(QPrinter())
    heard = []  # type: List[Any]
    dialog = QPrintDialog(one)
    dialog.accepted[QPrinter].connect(heard.append)
    self.answer(lambda open: open.accept())
    dialog.exec()
    self.assertEqual(heard, [one])
    dialog.accepted[QPrinter].emit(one)
    self.assertEqual(heard, [one, one])
    del heard[:]
    preview, view = QPrintPreviewDialog(one), QPrintPreviewWidget(one)
    for each in (preview, view):
      each.paintRequested.connect(heard.append)
    view.updatePreview()
    self.assertEqual(heard, [one])
    preview.show()
    self.until(lambda: len(heard) > 1)
    self.assertEqual({*map(id, heard)}, {id(one)})
    preview.done(0)
    for each in (preview, view):
      del heard[:]
      each.paintRequested.emit(one)
      self.assertEqual(heard, [one])

  def test_preview_handed_on(self) -> None:
    """A preview of a program draws its pages as it is shown."""
    own, asked = self.handingOn(QPrintPreviewWidget, 'setVisible'), []
    one = own(self.intoFile(QPrinter()))
    one.paintRequested.connect(asked.append)
    self.assertEqual(asked, [])
    one.show()
    self.assertIn('setVisible', own.taken)
    self.assertTrue(one.isVisible())
    self.until(lambda: asked)
    one.hide()
    self.assertFalse(one.isVisible())

  def test_page_of_a_program(self) -> None:
    """A page of a program is one of those of the dialog."""
    self.needsOwnDialogs()
    one, page = QPrintDialog(self.intoFile(QPrinter())), QWidget()
    page.setWindowTitle('Needle')
    one.setOptionTabs([page])
    one.show()
    self.assertIn('Needle', [
        tabs.tabText(at) for tabs in one.findChildren(QTabWidget)
        for at in range(tabs.count())])
    one.hide()

  def test_dialogs_of_a_preview(self) -> None:
    """The two a preview makes are ended by the functions of their class.
    It makes the one that prints only where the machine has a printer: for a
    file it asks for the name of that."""
    self.needsOwnDialogs()
    printer = QPrinter()
    native = printer.outputFormat() == FORMAT.NativeFormat
    if not native:
      self.intoFile(printer)
    preview, ended = QPrintPreviewDialog(printer), []
    preview.show()

    def end(dialog: Any) -> None:
      """Ends it, and notes which it was."""
      self.assertFalse(dialog.uglySide.isOurs())
      ended.append(type(dialog))
      dialog.done(0)
      self.assertFalse(dialog.isVisible())

    words = {'Page setup': QPageSetupDialog}
    if native:
      words['Print'] = QPrintDialog
    for action in [action for button in preview.findChildren(QToolButton)
                   for action in button.actions()]:
      if action.text().replace('&', '') in words:
        self.answer(end)
        action.trigger()
    self.assertEqual({*ended}, {*words.values()})
    for kind in words.values():
      one = preview.findChildren(kind)[0]
      self.answer(lambda dialog: dialog.done(7))
      self.assertEqual(one.exec(), 7)
