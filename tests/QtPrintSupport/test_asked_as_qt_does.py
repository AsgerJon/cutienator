"""
TestAskedAsQtDoes calls what Qt calls of the dialogs that print, the way it
goes for those Qt made itself: Python asks C++, and C++ asks the object. By
hand: Charon leaves the printers of the machine alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QDebug
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts
from tests.charon_test import CharonTest

if 'QtPrintSupport' not in Rituals.getInstalledParts():
  raise SkipTest('QtPrintSupport is not installed here')

from cutienator.QtPrintSupport import QPrintDialog, QPrinter
from cutienator.QtPrintSupport import QPrinterInfo, QPrintPreviewDialog
from cutienator.QtPrintSupport import QPrintPreviewWidget


class TestAskedAsQtDoes(AskedThroughCpp):
  """QPrintDialog, QPrintPreviewDialog, QPrintPreviewWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A printer that writes a file, and never does."""
    self.printer = QPrinter()
    self.printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)

  def test_dialog(self) -> None:
    """It is opened, and ends."""
    make = (self.printer,)
    self.asked(QPrintDialog, 'exec', answer=7, make=make)
    self.asked(QPrintDialog, 'accept', make=make)
    self.asked(QPrintDialog, 'done', 5, make=make)
    for isOpen in (True, False):
      self.asked(QPrintDialog, 'setVisible', isOpen, make=make)

  def test_preview(self) -> None:
    """The preview is shown, and ends."""
    make = (self.printer,)
    self.asked(QPrintPreviewDialog, 'done', 5, make=make)
    for base in (QPrintPreviewDialog, QPrintPreviewWidget):
      for isOpen in (True, False):
        self.asked(base, 'setVisible', isOpen, make=make)

  def test_preview_of_qt(self) -> None:
    """Qt's own does it, and says how it ended."""
    one, told = QPrintPreviewDialog(self.printer), []
    one.finished.connect(told.append)
    with asQts(one):
      one.setVisible(True)
      self.assertTrue(one.isVisible())
      one.done(5)
      self.assertFalse(one.isVisible())
      self.assertEqual((one.result(), told), (5, [5]))
    one = QPrintPreviewWidget(self.printer)
    with asQts(one):
      one.setVisible(True)
      self.assertTrue(one.isVisible())
      one.setVisible(False)
      self.assertFalse(one.isVisible())

  def test_printer_of_none(self) -> None:
    """What is written of a printer that is not there."""
    self.assertEqual(
        CharonTest.debugged(QPrinterInfo()).strip(), 'QPrinterInfo(null)')
    #  A QDebug has a way of its own for all values; this is the class's.
    out = QByteArray()
    debug = QDebug(out)
    QPrinterInfo().__rlshift__(debug)
    del debug
    gc.collect()
    self.assertEqual(bytes(out).strip(), b'QPrinterInfo(null)')
