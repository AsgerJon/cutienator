"""
TestLedgerQtPdfGuards tests what cutienator refuses before Qt is called,
where Qt's code of QtPdf (6.12, read 2026-12-20) ends the process or
fills memory for a number or a size, and where it answers a page the
document does not have with a made-up or empty result. A picture of a
page may hold at most 654 MB, 4 bytes for each dot; a selection may ask
for at most a million characters. 'QPdfSearchModel.resultsOnPage(-1)'
and an index of another model handed to 'QPdfBookmarkModel.index',
'parent' or 'rowCount' ended the process before. The zoom of a view is
refused where its pages, one under another, would reach past 134 million
dots (2026-12-21). No test hands Qt a number that would take more than a
few MB: what is refused never reaches Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from typing import Any

from worktoy.work_test import BaseTest


def _app() -> Any:
  """The application of the tests, made once: a QApplication, which
  QPdfView wants, where none was made before."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _pdfBytes() -> bytes:
  """The bytes of a PDF file of two pages of 300 x 200 points, 'hello
  cute world' on the first, 'second page' on the second, and one
  bookmark, 'Chapter One'."""
  first = b'BT /F1 18 Tf 20 150 Td (hello cute world) Tj ET'
  second = b'BT /F1 18 Tf 20 150 Td (second page) Tj ET'
  page = (b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 200] '
          b'/Contents %d 0 R /Resources << /Font << /F1 5 0 R >> >> >>')
  objects = [
      b'<< /Type /Catalog /Pages 2 0 R /Outlines 6 0 R >>',
      b'<< /Type /Pages /Kids [3 0 R 8 0 R] /Count 2 >>',
      page % 4,
      b'<< /Length %d >>\nstream\n%s\nendstream' % (len(first), first),
      b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
      b'<< /Type /Outlines /First 7 0 R /Last 7 0 R /Count 1 >>',
      b'<< /Title (Chapter One) /Parent 6 0 R /Dest [3 0 R /XYZ 0 200 0] '
      b'>>',
      page % 9,
      b'<< /Length %d >>\nstream\n%s\nendstream' % (len(second), second),
  ]
  out = bytearray(b'%PDF-1.4\n')
  offsets = []
  for number, body in enumerate(objects, 1):
    offsets.append(len(out))
    out += b'%d 0 obj\n%s\nendobj\n' % (number, body)
  xref = len(out)
  out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objects) + 1)
  for offset in offsets:
    out += b'%010d 00000 n \n' % offset
  out += b'trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (
      len(objects) + 1, xref)
  return bytes(out)


class TestLedgerQtPdfGuards(BaseTest):
  """The guards of QtPdf and QtPdfWidgets, on a PDF file of two pages."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application and the document."""
    cls.app = _app()
    from cutienator.occult import Rituals
    for part in ('QtPdf', 'QtPdfWidgets'):
      try:
        Rituals.getOpened(part)
      except OSError as refusal:
        raise unittest.SkipTest(
            'the target file of %s does not open here: %s'
            % (part, str(refusal)[:160]))
    from cutienator.QtPdf import QPdfDocument
    cls.folder = tempfile.mkdtemp()
    cls.path = os.path.join(cls.folder, 'guards.pdf')
    with open(cls.path, 'wb') as file:
      file.write(_pdfBytes())
    cls.pdf = QPdfDocument()
    cls.pdf.load(cls.path)
    if cls.pdf.pageCount() != 2:
      raise RuntimeError('QPdfDocument read no two pages of %s' % cls.path)

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the PDF file and its folder."""
    cls.pdf.close()
    os.remove(cls.path)
    os.rmdir(cls.folder)

  def test_pages_of_the_document(self) -> None:
    """A page the document does not have is refused by every function
    of QPdfDocument taking a page; before, 'pageLabel(2)' gave '3' and
    the others an empty result."""
    from cutienator.QtCore import QPointF, QSize
    pdf = self.pdf
    self.assertEqual(pdf.pageLabel(1), '2')
    self.assertEqual(round(pdf.pagePointSize(1).width()), 300)
    calls = (
        lambda page: pdf.pagePointSize(page),
        lambda page: pdf.pageLabel(page),
        lambda page: pdf.render(page, QSize(30, 20)),
        lambda page: pdf.getSelection(page, QPointF(0, 0), QPointF(9, 9)),
        lambda page: pdf.getSelectionAtIndex(page, 0, 4),
        lambda page: pdf.getAllText(page),
    )
    for call in calls:
      for page in (-1, 2, 2 ** 31):
        with self.assertRaises(IndexError):
          call(page)

  def test_picture_of_a_page(self) -> None:
    """'render' draws into a picture of at most 654 MB, of a format of
    32 bits for each dot; before, Qt made and filled a picture of any
    size, and left one of another format blank."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QImage
    from cutienator.QtPdf import QPdfDocumentRenderOptions
    picture = self.pdf.render(0, QSize(300, 200))
    self.assertFalse(picture.isNull())
    self.assertEqual((picture.width(), picture.height()), (300, 200))
    drawn = self.pdf.render(0, QSize(300, 200), QPdfDocumentRenderOptions(),
                            QImage.Format.Format_RGB32)
    self.assertFalse(drawn.isNull())
    self.assertTrue(self.pdf.render(0, QSize(0, 0)).isNull())
    with self.assertRaises(ValueError):
      self.pdf.render(0, QSize(14000, 14000))
    with self.assertRaises(ValueError):
      self.pdf.render(0, QSize(300, 200), QPdfDocumentRenderOptions(),
                      QImage.Format.Format_Grayscale8)

  def test_picture_asked_of_a_renderer(self) -> None:
    """'QPdfPageRenderer.requestPage' refuses a picture of more than 654
    MB, which Qt would make and fill in a thread of its own."""
    from cutienator.QtCore import QSize
    from cutienator.QtPdf import QPdfPageRenderer
    renderer = QPdfPageRenderer()
    renderer.setDocument(self.pdf)
    with self.assertRaises(ValueError):
      renderer.requestPage(0, QSize(14000, 14000))
    self.assertGreater(renderer.requestPage(0, QSize(30, 20)), 0)

  def test_length_of_a_selection(self) -> None:
    """'getSelectionAtIndex' takes a place and a length from 0, and a
    length of at most a million characters: Qt makes room for as many,
    filled with zeros, before it reads any."""
    pdf = self.pdf
    for start, length in ((0, 10 ** 6 + 1), (-1, 4), (0, -1)):
      with self.assertRaises(ValueError):
        pdf.getSelectionAtIndex(0, start, length)
    five = pdf.getSelectionAtIndex(0, 0, 5)
    whole = pdf.getSelectionAtIndex(0, 0, 10 ** 6)
    try:
      ends = (five.startIndex(), five.endIndex(), whole.endIndex())
    except NotImplementedError as missing:
      self.skipTest('QPdfSelection is left out here: %s' % (
          str(missing)[:160],))
    self.assertEqual(ends[:2], (0, 5))
    self.assertLess(ends[2], 30)

  def test_results_on_a_page(self) -> None:
    """'QPdfSearchModel.resultsOnPage' refuses a page the document does
    not have; for page -1 Qt read before the start of its list, and the
    process ended there."""
    from cutienator.QtPdf import QPdfSearchModel
    model = QPdfSearchModel()
    with self.assertRaises(IndexError):
      model.resultsOnPage(0)
    model.setDocument(self.pdf)
    model.setSearchString('cute')
    model.resultsOnPage(0)
    model.resultsOnPage(1)
    self.assertEqual(model.count(), 1)
    for page in (-1, 2):
      with self.assertRaises(IndexError):
        model.resultsOnPage(page)

  def test_bookmarks_other_index(self) -> None:
    """'QPdfBookmarkModel.index', 'parent' and 'rowCount' refuse a valid
    index of another model, whose inner pointer Qt read as a bookmark of
    its own, and the process ended there."""
    from cutienator.QtCore import QModelIndex, QStringListModel
    from cutienator.QtPdf import QPdfBookmarkModel
    model = QPdfBookmarkModel()
    model.setDocument(self.pdf)
    self.assertEqual(model.rowCount(), 1)
    mark = model.index(0, 0)
    self.assertTrue(mark.isValid())
    self.assertFalse(model.parent(mark).isValid())
    self.assertEqual(model.rowCount(mark), 0)
    self.assertFalse(model.index(0, 0, mark).isValid())
    self.assertFalse(model.parent(QModelIndex()).isValid())
    other = QStringListModel(['a', 'b'])
    foreign = other.index(1, 0)
    self.assertTrue(foreign.isValid())
    with self.assertRaises(ValueError):
      model.index(0, 0, foreign)
    with self.assertRaises(ValueError):
      model.parent(foreign)
    with self.assertRaises(ValueError):
      model.rowCount(foreign)

  def test_zoom_of_a_view(self) -> None:
    """'QPdfView.setZoomFactor' refuses a zoom at which the pages of its
    document, one under another as Qt places them, would reach past 134
    million dots (Qt counts where each page lies in whole numbers of 32
    bits; a QPdfView of Python draws pages that far), and a number that
    is not finite; so do 'jump' and 'update' of the view's navigator,
    whose zoom Qt hands the view in C++, past Python. A zoom of 1000,
    refused before by a ceiling of 654 MB a page drawn whole, is taken
    and drawn: a QPdfView of Python draws only what lies on the
    screen."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QGuiApplication
    from cutienator.QtPdfWidgets import QPdfView
    view = QPdfView(None)
    view.setDocument(self.pdf)
    view.resize(400, 300)
    view.show()
    self.app.processEvents()
    view.setZoomFactor(1000.0)
    self.assertEqual(view.zoomFactor(), 1000.0)
    #  The left stroke of the 'h' of 'hello' (Helvetica of 18 points, its
    #  line 50 points from the top, the 'h' from 20 points from the left),
    #  from 21.2 to 23 points across and from 37 to 50 down: at zoom 1000
    #  on a screen of 96 dots an inch, 2,400 dots wide.
    screen = QGuiApplication.primaryScreen()
    scale = screen.logicalDotsPerInch() / 72 * 1000
    view.horizontalScrollBar().setValue(int(6 + 21.8 * scale))
    view.verticalScrollBar().setValue(int(6 + 43 * scale))
    self.app.processEvents()
    shown = view.viewport().grab().toImage()
    inked = [shown.pixelColor(x, y).red() < 128
             for x in range(0, shown.width(), 8)
             for y in range(0, shown.height(), 8)]
    self.assertGreater(sum(inked), 10)
    with self.assertRaises(ValueError) as caught:
      view.setZoomFactor(300000.0)
    self.assertIn('may be at most', str(caught.exception))
    self.assertEqual(view.zoomFactor(), 1000.0)
    for number in (float('nan'), float('inf')):
      with self.assertRaises(ValueError):
        view.setZoomFactor(number)
    navigator = view.pageNavigator()
    with self.assertRaises(ValueError):
      navigator.jump(1, QPointF(0, 0), 300000.0)
    with self.assertRaises(ValueError):
      navigator.update(0, QPointF(0, 0), 300000.0)
    self.assertEqual(view.zoomFactor(), 1000.0)
    navigator.jump(1, QPointF(0, 0), 2.0)
    self.assertEqual(view.zoomFactor(), 2.0)
    view.close()
