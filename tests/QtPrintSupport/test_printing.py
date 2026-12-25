"""
TestPrinting prints into PDF files, and never on a printer. By hand: Charon
leaves what works on the printers of the machine to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import sys

from cutienator.QtCore import QMarginsF, QPointF, QRectF, QTimer
from cutienator.QtGui import QPagedPaintDevice, QPageLayout, QPageRanges
from cutienator.QtGui import QPageSize, QPaintDevice, QPaintEngine
from cutienator.QtGui import QPainter
from cutienator.QtPrintSupport import QAbstractPrintDialog, QPageSetupDialog
from cutienator.QtPrintSupport import QPrintDialog, QPrintEngine, QPrinter
from cutienator.QtPrintSupport import QPrinterInfo, QPrintPreviewDialog
from cutienator.QtPrintSupport import QPrintPreviewWidget
from cutienator.QtWidgets import QApplication, QDialog

from tests.in_folder import InFolder

FORMAT = QPrinter.OutputFormat
A5 = QPageSize.PageSizeId.A5


class TestPrinting(InFolder):
  """QPrinter, QPrinterInfo, QPrintEngine, the preview and the dialogs."""

  @classmethod
  def setUpClass(cls) -> None:
    """Printing asks for the fonts of the application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def printer(name: str = 'a.pdf') -> QPrinter:
    """Gives one that writes a PDF, whatever printers there are."""
    one = QPrinter()
    one.setOutputFormat(FORMAT.PdfFormat)
    one.setOutputFileName(name)
    return one

  @staticmethod
  def pages(data: bytes) -> int:
    """Gives how many pages a PDF has."""
    return len(re.findall(rb'/Type\s*/Page\b', data))

  def test_pages(self) -> None:
    """Three pages, of the size that was set."""
    one = self.printer()
    self.assertEqual(one.printerState(), QPrinter.PrinterState.Idle)
    self.assertFalse(one.newPage())
    self.assertTrue(one.setPageSize(QPageSize(A5)))
    self.assertTrue(one.setPageOrientation(
        QPageLayout.Orientation.Landscape))
    one.setDocName('Three pages')
    one.setCreator('Hay')
    painter = QPainter()
    self.assertTrue(painter.begin(one))
    self.assertEqual(one.printerState(), QPrinter.PrinterState.Active)
    painter.drawLine(0, 0, 100, 100)
    for _ in range(2):
      self.assertTrue(one.newPage())
      painter.drawText(QPointF(100.0, 100.0), 'abc')
    self.assertTrue(painter.end())
    data = self.read('a.pdf')
    self.assertTrue(data.startswith(b'%PDF-'))
    self.assertEqual(self.pages(data), 3)
    box = re.search(rb'/MediaBox \[([\d. ]+)\]', data)
    size = [round(float(each)) for each in box.group(1).split()]
    self.assertEqual(size, [0, 0, 595, 420])

  def test_what_is_set(self) -> None:
    """Each is read back."""
    one = self.printer()
    self.assertEqual(one.outputFormat(), FORMAT.PdfFormat)
    self.assertEqual(one.outputFileName(), 'a.pdf')
    self.assertTrue(one.isValid())
    self.assertEqual(one.printerName(), '')
    for name, value in (
        ('docName', 'Words'), ('creator', 'Hay'), ('resolution', 300),
        ('fullPage', True), ('printProgram', 'none'),
        ('pageOrder', QPrinter.PageOrder.LastPageFirst),
        ('colorMode', QPrinter.ColorMode.GrayScale),
        ('collateCopies', False), ('fontEmbeddingEnabled', False),
        ('pdfVersion', QPagedPaintDevice.PdfVersion.PdfVersion_A1b),
        ('printRange', QPrinter.PrintRange.Selection)):
      with self.subTest(name=name):
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
        self.assertEqual(getattr(one, name)(), value)
    one.setFromTo(2, 5)
    self.assertEqual((one.fromPage(), one.toPage()), (2, 5))
    self.assertEqual(one.pageRanges(), QPageRanges.fromString('2-5'))
    one.setOutputFileName('b.pdf')
    self.assertEqual(one.outputFileName(), 'b.pdf')
    self.assertFalse(os.path.exists('b.pdf'))
    #  'QInternal::Printer'.
    self.assertEqual(one.devType(), 4)

  def test_paper(self) -> None:
    """The sheet, and what of it is printed on."""
    one = self.printer()
    unit = QPrinter.Unit
    layout = QPageLayout(
        QPageSize(A5), QPageLayout.Orientation.Portrait,
        QMarginsF(10.0, 10.0, 10.0, 10.0), QPageLayout.Unit.Millimeter)
    self.assertTrue(one.setPageLayout(layout))
    self.assertTrue(one.pageLayout().isEquivalentTo(layout))
    paper = one.paperRect(unit.Millimeter)
    self.assertAlmostEqual(paper.width(), 148.0, delta=.5)
    self.assertAlmostEqual(paper.height(), 210.0, delta=.5)
    page = one.pageRect(unit.Millimeter)
    self.assertAlmostEqual(page.x(), 10.0, delta=.5)
    self.assertAlmostEqual(page.width(), 128.0, delta=.8)
    one.setResolution(100)
    metric = QPaintDevice.PaintDeviceMetric
    self.assertEqual(one.metric(metric.PdmDpiX), 100)
    self.assertEqual(one.logicalDpiY(), 100)
    self.assertAlmostEqual(
        one.pageRect(unit.DevicePixel).width(), one.width(), delta=1)
    self.assertEqual(len(one.supportedResolutions()), 1)

  def test_engines(self) -> None:
    """The two a printer has, asked themselves."""
    one = self.printer()
    engine = one.printEngine()
    self.assertIsInstance(engine, QPrintEngine)
    key = QPrintEngine.PrintEnginePropertyKey
    self.assertEqual(
        engine.property(key.PPK_OutputFileName).toString(), 'a.pdf')
    self.assertEqual(engine.printerState(), QPrinter.PrinterState.Idle)
    self.assertEqual(
        engine.metric(QPaintDevice.PaintDeviceMetric.PdmDpiX),
        one.resolution())
    self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.Pdf)

  def test_stopped(self) -> None:
    """In the middle of it."""
    one = self.printer()
    painter = QPainter(one)
    painter.drawRect(QRectF(1.0, 2.0, 30.0, 40.0))
    self.assertIsInstance(one.abort(), bool)
    painter.end()

  def test_information(self) -> None:
    """Of the printers there are, and of none."""
    names = [*QPrinterInfo.availablePrinterNames()]
    self.assertEqual(
        [each.printerName() for each in QPrinterInfo.availablePrinters()],
        names)
    self.assertEqual(QPrinterInfo.defaultPrinter().printerName(),
                     QPrinterInfo.defaultPrinterName())
    none = QPrinterInfo()
    for one in (none, QPrinterInfo(none),
                QPrinterInfo.printerInfo('no such printer'),
                QPrinterInfo(self.printer())):
      self.assertTrue(one.isNull())
      self.assertEqual(one.printerName(), '')
      self.assertEqual(one.description(), '')
      self.assertEqual(one.location(), '')
      self.assertEqual(one.makeAndModel(), '')
      self.assertFalse(one.isDefault())
      self.assertFalse(one.isRemote())
      self.assertEqual(len(one.supportedPageSizes()), 0)
      self.assertEqual(len(one.supportedResolutions()), 0)
      self.assertFalse(one.defaultPageSize().isValid())
      self.assertFalse(one.supportsCustomPageSizes())
    for name in names:
      self.assertEqual(QPrinterInfo.printerInfo(name).printerName(), name)

  def test_preview(self) -> None:
    """It asks a function of the program for the pages."""
    one, asked = self.printer(), []

    def draw(printer: QPrinter) -> None:
      """Draws two pages."""
      asked.append(printer)
      painter = QPainter(printer)
      painter.drawText(QPointF(50.0, 50.0), 'one')
      printer.newPage()
      painter.drawText(QPointF(50.0, 50.0), 'two')
      painter.end()

    view = QPrintPreviewWidget(one)
    view.paintRequested.connect(draw)
    view.updatePreview()
    self.assertEqual(len(asked), 1)
    self.assertEqual(view.pageCount(), 2)
    self.assertEqual(view.currentPage(), 1)
    view.setCurrentPage(2)
    self.assertEqual(view.currentPage(), 2)
    mode = QPrintPreviewWidget.ViewMode
    for setter, wanted in (('setFacingPagesViewMode', mode.FacingPagesView),
                           ('setAllPagesViewMode', mode.AllPagesView),
                           ('setSinglePageViewMode', mode.SinglePageView)):
      getattr(view, setter)()
      self.assertEqual(view.viewMode(), wanted)
    view.setViewMode(mode.AllPagesView)
    self.assertEqual(view.viewMode(), mode.AllPagesView)
    zoom = QPrintPreviewWidget.ZoomMode
    view.fitToWidth()
    self.assertEqual(view.zoomMode(), zoom.FitToWidth)
    view.fitInView()
    self.assertEqual(view.zoomMode(), zoom.FitInView)
    view.setZoomFactor(1.5)
    self.assertEqual(view.zoomMode(), zoom.CustomZoom)
    self.assertAlmostEqual(view.zoomFactor(), 1.5, places=3)
    view.zoomIn(2.0)
    self.assertAlmostEqual(view.zoomFactor(), 3.0, places=3)
    view.zoomOut(3.0)
    self.assertAlmostEqual(view.zoomFactor(), 1.0, places=3)
    view.setLandscapeOrientation()
    self.assertEqual(view.orientation(), QPageLayout.Orientation.Landscape)
    view.setPortraitOrientation()
    self.assertEqual(view.orientation(), QPageLayout.Orientation.Portrait)
    self.assertFalse(os.path.exists('a.pdf'))
    view.print()
    self.assertEqual(self.pages(self.read('a.pdf')), 2)

  def test_dialogs(self) -> None:
    """Each has the printer it was made with, and is ended from here."""
    one = self.printer()
    for kind in (QPrintPreviewDialog, QPageSetupDialog, QPrintDialog):
      with self.subTest(kind=kind.__name__):
        dialog, ends = kind(one), []
        self.assertIs(dialog.printer(), one)
        dialog.finished.connect(ends.append)
        QTimer.singleShot(0, dialog.reject)
        self.assertEqual(dialog.exec(), QDialog.DialogCode.Rejected.value)
        self.assertEqual(ends, [0])
        dialog.open()
        self.assertTrue(dialog.isVisible())
        dialog.done(0)
        self.assertFalse(dialog.isVisible())
        self.assertIsNotNone(kind().printer())

  def test_choices_of_a_dialog(self) -> None:
    """What it offers, and which pages."""
    one = QPrintDialog(self.printer())
    choice = QAbstractPrintDialog.PrintDialogOption
    self.assertTrue(one.testOption(choice.PrintToFile))
    one.setOption(choice.PrintSelection)
    self.assertTrue(one.testOption(choice.PrintSelection))
    one.setOption(choice.PrintSelection, False)
    self.assertFalse(one.testOption(choice.PrintSelection))
    one.setOptions(choice.PrintPageRange | choice.PrintCurrentPage)
    self.assertEqual(
        one.options(), choice.PrintPageRange | choice.PrintCurrentPage)
    one.setMinMax(1, 9)
    self.assertEqual((one.minPage(), one.maxPage()), (1, 9))
    one.setFromTo(2, 4)
    self.assertEqual((one.fromPage(), one.toPage()), (2, 4))
    kind = QAbstractPrintDialog.PrintRange
    one.setPrintRange(kind.PageRange)
    self.assertEqual(one.printRange(), kind.PageRange)
