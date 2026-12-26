"""
TestQPrinter asks each function of QPrinter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QPagedPaintDevice
from cutienator.QtPrintSupport import QPrinter
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQPrinter(CharonTest):
  """The functions of QPrinter."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPrinter()
    self.other = QPrinter()

  def test_output_format(self) -> None:
    """What 'outputFormat' answers."""
    one, other = self.one, self.other
    #  OutputFormat QPrinter::outputFormat() const
    self.assertAnswer(one.outputFormat(), QPrinter.OutputFormat.PdfFormat)
    self.assertAnswer(other.outputFormat(), QPrinter.OutputFormat.PdfFormat)

  def test_pdf_version(self) -> None:
    """What 'pdfVersion' answers."""
    one, other = self.one, self.other
    #  PdfVersion QPrinter::pdfVersion() const
    self.assertAnswer(
        one.pdfVersion(), QPagedPaintDevice.PdfVersion.PdfVersion_1_4)
    self.assertAnswer(
        other.pdfVersion(), QPagedPaintDevice.PdfVersion.PdfVersion_1_4)

  def test_printer_name(self) -> None:
    """What 'printerName' answers."""
    one, other = self.one, self.other
    #  QString QPrinter::printerName() const
    self.assertAnswer(one.printerName(), '')
    self.assertAnswer(other.printerName(), '')

  def test_output_file_name(self) -> None:
    """What 'outputFileName' answers."""
    one, other = self.one, self.other
    #  QString QPrinter::outputFileName() const
    self.assertAnswer(one.outputFileName(), '')
    self.assertAnswer(other.outputFileName(), '')

  def test_print_program(self) -> None:
    """What 'printProgram' answers."""
    one, other = self.one, self.other
    #  QString QPrinter::printProgram() const
    self.assertAnswer(one.printProgram(), '')
    self.assertAnswer(other.printProgram(), '')

  def test_doc_name(self) -> None:
    """What 'docName' answers."""
    one, other = self.one, self.other
    #  QString QPrinter::docName() const
    self.assertAnswer(one.docName(), '')
    self.assertAnswer(other.docName(), '')

  def test_creator(self) -> None:
    """What 'creator' answers."""
    one, other = self.one, self.other
    #  QString QPrinter::creator() const
    self.assertAnswer(one.creator(), '')
    self.assertAnswer(other.creator(), '')

  def test_page_order(self) -> None:
    """What 'pageOrder' answers."""
    one, other = self.one, self.other
    #  PageOrder QPrinter::pageOrder() const
    self.assertAnswer(one.pageOrder(), QPrinter.PageOrder.FirstPageFirst)
    self.assertAnswer(other.pageOrder(), QPrinter.PageOrder.FirstPageFirst)

  def test_resolution(self) -> None:
    """What 'resolution' answers."""
    one, other = self.one, self.other
    #  int QPrinter::resolution() const
    self.assertAnswer(one.resolution(), 96)
    self.assertAnswer(other.resolution(), 96)

  def test_color_mode(self) -> None:
    """What 'colorMode' answers."""
    one, other = self.one, self.other
    #  ColorMode QPrinter::colorMode() const
    self.assertAnswer(one.colorMode(), QPrinter.ColorMode.Color)
    self.assertAnswer(other.colorMode(), QPrinter.ColorMode.Color)

  def test_collate_copies(self) -> None:
    """What 'collateCopies' answers."""
    one, other = self.one, self.other
    #  bool QPrinter::collateCopies() const
    self.assertAnswer(one.collateCopies(), True)
    self.assertAnswer(other.collateCopies(), True)

  def test_full_page(self) -> None:
    """What 'fullPage' answers."""
    one, other = self.one, self.other
    #  bool QPrinter::fullPage() const
    self.assertAnswer(one.fullPage(), False)
    self.assertAnswer(other.fullPage(), False)

  def test_copy_count(self) -> None:
    """What 'copyCount' answers."""
    one, other = self.one, self.other
    #  int QPrinter::copyCount() const
    self.assertAnswer(one.copyCount(), 1)
    self.assertAnswer(other.copyCount(), 1)

  def test_paper_source(self) -> None:
    """What 'paperSource' answers."""
    one, other = self.one, self.other
    #  PaperSource QPrinter::paperSource() const
    self.assertAnswer(one.paperSource(), QPrinter.PaperSource.Auto)
    self.assertAnswer(other.paperSource(), QPrinter.PaperSource.Auto)

  def test_duplex(self) -> None:
    """What 'duplex' answers."""
    one, other = self.one, self.other
    #  DuplexMode QPrinter::duplex() const
    self.assertAnswer(one.duplex(), QPrinter.DuplexMode.DuplexNone)
    self.assertAnswer(other.duplex(), QPrinter.DuplexMode.DuplexNone)

  def test_font_embedding_enabled(self) -> None:
    """What 'fontEmbeddingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPrinter::fontEmbeddingEnabled() const
    self.assertAnswer(one.fontEmbeddingEnabled(), True)
    self.assertAnswer(other.fontEmbeddingEnabled(), True)

  def test_printer_selection_option(self) -> None:
    """What 'printerSelectionOption' answers."""
    one, other = self.one, self.other
    #  QString QPrinter::printerSelectionOption() const
    self.assertAnswer(one.printerSelectionOption(), '')
    self.assertAnswer(other.printerSelectionOption(), '')

  def test_print_range(self) -> None:
    """What 'printRange' answers."""
    one, other = self.one, self.other
    #  PrintRange QPrinter::printRange() const
    self.assertAnswer(one.printRange(), QPrinter.PrintRange.AllPages)
    self.assertAnswer(other.printRange(), QPrinter.PrintRange.AllPages)

  def test_set_output_format(self) -> None:
    """What 'setOutputFormat' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setOutputFormat(OutputFormat format)
    one.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
    other.setOutputFormat(QPrinter.OutputFormat.PdfFormat)

  def test_set_pdf_version(self) -> None:
    """What 'setPdfVersion' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPdfVersion(PdfVersion version)
    one.setPdfVersion(QPagedPaintDevice.PdfVersion.PdfVersion_A1b)
    other.setPdfVersion(QPagedPaintDevice.PdfVersion.PdfVersion_X4)

  def test_set_printer_name(self) -> None:
    """What 'setPrinterName' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPrinterName(const QString &a0)
    one.setPrinterName('Hello World')
    other.setPrinterName('abcdefgh')

  def test_set_output_file_name(self) -> None:
    """What 'setOutputFileName' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setOutputFileName(const QString &a0)
    one.setOutputFileName('Hello World')
    self.assertAnswer(one.outputFileName(), 'Hello World')
    other.setOutputFileName('abcdefgh')
    self.assertAnswer(other.outputFileName(), 'abcdefgh')

  def test_set_print_program(self) -> None:
    """What 'setPrintProgram' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPrintProgram(const QString &a0)
    one.setPrintProgram('Hello World')
    self.assertAnswer(one.printProgram(), 'Hello World')
    other.setPrintProgram('abcdefgh')
    self.assertAnswer(other.printProgram(), 'abcdefgh')

  def test_set_doc_name(self) -> None:
    """What 'setDocName' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setDocName(const QString &a0)
    one.setDocName('Hello World')
    self.assertAnswer(one.docName(), 'Hello World')
    other.setDocName('abcdefgh')
    self.assertAnswer(other.docName(), 'abcdefgh')

  def test_set_creator(self) -> None:
    """What 'setCreator' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setCreator(const QString &a0)
    one.setCreator('Hello World')
    self.assertAnswer(one.creator(), 'Hello World')
    other.setCreator('abcdefgh')
    self.assertAnswer(other.creator(), 'abcdefgh')

  def test_set_page_order(self) -> None:
    """What 'setPageOrder' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPageOrder(PageOrder a0)
    one.setPageOrder(QPrinter.PageOrder(3))
    self.assertAnswer(one.pageOrder(), QPrinter.PageOrder(3))
    other.setPageOrder(QPrinter.PageOrder(5))
    self.assertAnswer(other.pageOrder(), QPrinter.PageOrder(5))

  def test_set_resolution(self) -> None:
    """What 'setResolution' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setResolution(int a0)
    one.setResolution(2)
    self.assertAnswer(one.resolution(), 2)
    other.setResolution(3)
    self.assertAnswer(other.resolution(), 3)

  def test_set_color_mode(self) -> None:
    """What 'setColorMode' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setColorMode(ColorMode a0)
    one.setColorMode(QPrinter.ColorMode.Color)
    other.setColorMode(QPrinter.ColorMode.Color)

  def test_set_collate_copies(self) -> None:
    """What 'setCollateCopies' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setCollateCopies(bool collate)
    one.setCollateCopies(True)
    other.setCollateCopies(False)
    self.assertAnswer(other.collateCopies(), False)

  def test_set_full_page(self) -> None:
    """What 'setFullPage' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setFullPage(bool a0)
    one.setFullPage(True)
    self.assertAnswer(one.fullPage(), True)
    other.setFullPage(False)

  def test_set_copy_count(self) -> None:
    """What 'setCopyCount' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setCopyCount(int a0)
    one.setCopyCount(2)
    self.assertAnswer(one.copyCount(), 2)
    other.setCopyCount(3)
    self.assertAnswer(other.copyCount(), 3)

  def test_set_paper_source(self) -> None:
    """What 'setPaperSource' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPaperSource(PaperSource a0)
    one.setPaperSource(QPrinter.PaperSource.Lower)
    self.assertAnswer(one.paperSource(), QPrinter.PaperSource.Lower)
    other.setPaperSource(QPrinter.PaperSource.CustomSource)
    self.assertAnswer(other.paperSource(), QPrinter.PaperSource.CustomSource)

  def test_set_duplex(self) -> None:
    """What 'setDuplex' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setDuplex(DuplexMode duplex)
    one.setDuplex(QPrinter.DuplexMode.DuplexAuto)
    other.setDuplex(QPrinter.DuplexMode.DuplexShortSide)

  def test_set_font_embedding_enabled(self) -> None:
    """What 'setFontEmbeddingEnabled' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setFontEmbeddingEnabled(bool enable)
    one.setFontEmbeddingEnabled(True)
    other.setFontEmbeddingEnabled(False)
    self.assertAnswer(other.fontEmbeddingEnabled(), False)

  def test_set_printer_selection_option(self) -> None:
    """What 'setPrinterSelectionOption' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPrinterSelectionOption(const QString &a0)
    one.setPrinterSelectionOption('Hello World')
    self.assertAnswer(one.printerSelectionOption(), 'Hello World')
    other.setPrinterSelectionOption('abcdefgh')
    self.assertAnswer(other.printerSelectionOption(), 'abcdefgh')

  def test_set_print_range(self) -> None:
    """What 'setPrintRange' answers."""
    one, other = self.one, self.other
    #  void QPrinter::setPrintRange(PrintRange range)
    one.setPrintRange(QPrinter.PrintRange.Selection)
    self.assertAnswer(one.printRange(), QPrinter.PrintRange.Selection)
    other.setPrintRange(QPrinter.PrintRange.CurrentPage)
    self.assertAnswer(other.printRange(), QPrinter.PrintRange.CurrentPage)

  def test_made(self) -> None:
    """What a new QPrinter answers."""
    #  QPrinter::QPrinter(PrinterMode mode)
    made = QPrinter(QPrinter.PrinterMode.PrinterResolution)
    self.assertAnswer(made.resolution(), 72)
    made = QPrinter(QPrinter.PrinterMode.HighResolution)
    self.assertAnswer(made.resolution(), 1200)
    made = QPrinter()

class TestQPrinterOfQt(TestQPrinter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
