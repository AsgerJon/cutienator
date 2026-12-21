"""
TestLedgerQtPdfDraw tests how a QPdfView made from Python draws, written
by hand on 2026-12-21 on his word "draw". Qt's QPdfView draws each page
it shows whole, at the zoom, and keeps the last 21 pages so drawn: an A4
page at 'setZoomFactor(4.0)' took 54 MB. The QPdfView Python makes draws
only what lies of each page on the screen, and keeps one picture of the
screen, which it moves while scrolling. What it draws is compared, dot
for dot, with whole pages drawn by 'QPdfDocument.render', as Qt's
QPdfView drew them, while it scrolls; where it places the pages is
checked against the scroll bars, which Qt's own placing of the pages
sets; and the whole program is measured as it scrolls through pages of
A4 at 'setZoomFactor(4.0)'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
import time
import unittest
from typing import Any, List, Optional, Tuple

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


def _pdfBytes(pages: List[Tuple[int, int, bytes]]) -> bytes:
  """The bytes of a PDF file of the pages given as (width, height, text),
  in points; the text is written in lines of Helvetica of 18 points from
  the top left, a '|' beginning a new line."""
  objects = [b'<< /Type /Catalog /Pages 2 0 R >>', b'',
             b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>']
  kids = []
  for width, height, text in pages:
    lines = []
    for row, words in enumerate(text.split(b'|')):
      lines.append(b'BT /F1 18 Tf 20 %d Td (%s) Tj ET' % (
          height - 40 - 30 * row, words))
    stream = b'\n'.join(lines)
    number = len(objects) + 1
    kids.append(b'%d 0 R' % number)
    objects.append(
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] /Contents %d '
        b'0 R /Resources << /Font << /F1 3 0 R >> >> >>' % (
            width, height, number + 1))
    objects.append(b'<< /Length %d >>\nstream\n%s\nendstream' % (
        len(stream), stream))
  objects[1] = b'<< /Type /Pages /Kids [%s] /Count %d >>' % (
      b' '.join(kids), len(pages))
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


def _peak() -> Optional[int]:
  """The most real memory this program has held so far, in MB, as Linux
  counts it ('VmHWM'); None where it does not."""
  try:
    with open('/proc/self/status') as file:
      for line in file:
        if line.startswith('VmHWM:'):
          return int(line.split()[1]) // 1024
  except OSError:
    return None
  return None


def _settle(app: Any) -> None:
  """Lets Qt deliver what it sent meanwhile, for 50 milliseconds: what a
  thread of Qt drew arrives so, as Qt's own QPdfView had its pages."""
  for _ in range(5):
    app.processEvents()
    time.sleep(0.01)
  app.processEvents()


_PAGE_TEXT = (b'hello cute world|second line here|third line of text',
              b'the other page|with lines of its own|and a third one')


class TestLedgerQtPdfDraw(BaseTest):
  """The drawing of a QPdfView of Python, on a PDF file of two pages of
  300 x 200 points."""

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
    from cutienator.QtGui import QGuiApplication
    from cutienator.QtPdf import QPdfDocument
    cls.folder = tempfile.mkdtemp()
    cls.path = os.path.join(cls.folder, 'draw.pdf')
    with open(cls.path, 'wb') as file:
      file.write(_pdfBytes([(300, 200, _PAGE_TEXT[0]),
                            (300, 200, _PAGE_TEXT[1])]))
    cls.pdf = QPdfDocument()
    cls.pdf.load(cls.path)
    if cls.pdf.pageCount() != 2:
      raise RuntimeError('QPdfDocument read no two pages of %s' % cls.path)
    screen = QGuiApplication.primaryScreen()
    cls.resolution = screen.logicalDotsPerInch() / 72.0

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the PDF file and its folder."""
    cls.pdf.close()
    os.remove(cls.path)
    os.rmdir(cls.folder)

  def _view(self, mode: Any, zoom: float, cls: Any = None) -> Any:
    """A QPdfView of 400 x 300 dots of the document, shown (offscreen)."""
    from cutienator.QtPdfWidgets import QPdfView
    view = (cls or QPdfView)(None)
    view.setDocument(self.pdf)
    view.setPageMode(mode)
    view.resize(400, 300)
    view.show()
    _settle(self.app)
    view.setZoomFactor(zoom)
    _settle(self.app)
    return view

  def _onWhite(self, page: int, width: int, height: int) -> Any:
    """The page drawn whole at the size given, over white, as Qt's
    QPdfView drew it: 'render' gives it on nothing, over a page filled
    white."""
    from cutienator.QtCore import QPoint, QSize
    from cutienator.QtGui import QColor, QImage, QPainter
    size = QSize(width, height)
    drawn = self.pdf.render(page, size)
    out = QImage(size, QImage.Format.Format_ARGB32_Premultiplied)
    out.fill(QColor(255, 255, 255))
    painter = QPainter(out)
    painter.drawImage(QPoint(0, 0), drawn)
    painter.end()
    return out

  @staticmethod
  def _grab(view: Any) -> Any:
    """What the view shows, as a picture of 32 bits for each dot."""
    from cutienator.QtGui import QImage
    picture = view.viewport().grab().toImage()
    return picture.convertToFormat(QImage.Format.Format_ARGB32_Premultiplied)

  @staticmethod
  def _differing(shown: Any, at: Tuple[int, int], whole: Any,
                 start: Tuple[int, int], size: Tuple[int, int]) -> int:
    """How many bytes of 'shown' from 'at' differ by more than 24 of 255
    from those of 'whole' from 'start', over a rectangle of 'size'."""
    shownBytes, shownLine = bytes(shown.bits()), shown.bytesPerLine()
    wholeBytes, wholeLine = bytes(whole.bits()), whole.bytesPerLine()
    (x, y), (u, v), (w, h) = at, start, size
    out = 0
    for row in range(h):
      a = shownBytes[(y + row) * shownLine + 4 * x:][:4 * w]
      b = wholeBytes[(v + row) * wholeLine + 4 * u:][:4 * w]
      out += sum(1 for one, two in zip(a, b) if abs(one - two) > 24)
    return out

  def _compare(self, view: Any, pages: List[Tuple[int, int, int, Any]]
               ) -> Tuple[int, int]:
    """Compares what the view shows with each page drawn whole, given as
    (page, left, top, whole picture) in dots of the document; gives the
    bytes compared and those differing by more than 24 of 255."""
    shown = self._grab(view)
    port = view.viewport()
    seenX = view.horizontalScrollBar().value()
    seenY = view.verticalScrollBar().value()
    compared = differing = 0
    for page, left, top, whole in pages:
      x0 = max(0, left - seenX)
      x1 = min(port.width(), left + whole.width() - seenX)
      y0 = max(0, top - seenY)
      y1 = min(port.height(), top + whole.height() - seenY)
      if x1 <= x0 or y1 <= y0:
        continue
      compared += 4 * (x1 - x0) * (y1 - y0)
      differing += self._differing(
          shown, (x0, y0), whole, (x0 + seenX - left, y0 + seenY - top),
          (x1 - x0, y1 - y0))
    return compared, differing

  def _natural(self) -> Tuple[int, int]:
    """A page of 300 x 200 points in dots of the screen, at zoom 1, as
    Qt rounds it ('QSizeF.toSize')."""
    return (int(300 * self.resolution + 0.5),
            int(200 * self.resolution + 0.5))

  def test_drawn_as_qt_draws_while_scrolling(self) -> None:
    """At 'setZoomFactor(3.0)', both pages shown one under the other
    ('MultiPage'): at each place the view scrolls to, by small steps
    (where the picture kept is moved and a strip drawn), by jumps and
    back, what it shows is each page drawn whole, dot for dot."""
    from cutienator.QtPdfWidgets import QPdfView
    zoom = 3.0
    view = self._view(QPdfView.PageMode.MultiPage, zoom)
    width = int(300 * self.resolution * zoom + 0.5)
    height = int(200 * self.resolution * zoom + 0.5)
    port = view.viewport()
    across = max(width + 12, port.width())
    left = (across - width) // 2
    pages = [(0, left, 6, self._onWhite(0, width, height)),
             (1, left, 6 + height + 3, self._onWhite(1, width, height))]
    hbar, vbar = view.horizontalScrollBar(), view.verticalScrollBar()
    self.assertGreater(vbar.maximum(), 2 * height - port.height())
    steps = ((0, 0), (0, 37), (0, 74), (53, 74), (106, 111), (106, 600),
             (40, 560), (0, 0), (200, 790), (200, 830), (150, 1000),
             (hbar.maximum(), vbar.maximum()))
    for x, y in steps:
      hbar.setValue(x)
      vbar.setValue(y)
      _settle(self.app)
      compared, differing = self._compare(view, pages)
      self.assertGreater(compared, 100000)
      self.assertEqual(differing, 0, 'scrolled to %d, %d' % (x, y))
    #  Scrolled to the end, the last page ends 6 dots before the right
    #  edge (the margin) and 9 before the bottom (the spacing Qt adds
    #  after every page, the last too, and the margin): Qt's own placing
    #  of the pages, which sets the scroll bars, and that of the drawing
    #  agree.
    shown = self._grab(view)
    right, bottom = port.width() - 6, port.height() - 9

    def rgb(x: int, y: int) -> Tuple[int, int, int]:
      color = shown.pixelColor(x, y)
      return color.red(), color.green(), color.blue()

    white = (255, 255, 255)
    self.assertEqual(rgb(right - 1, bottom - 1), white)
    self.assertNotEqual(rgb(right, bottom - 1), white)
    self.assertNotEqual(rgb(right - 1, bottom), white)
    view.close()

  def test_modes_place_pages_as_qt(self) -> None:
    """One page at a time ('SinglePage') shows the page the navigator
    is at; 'FitToWidth' draws the pages as wide as the view leaves
    between the margins; 'FitInView' draws the page whole within the
    view; each dot for dot as the page drawn whole at that size."""
    from cutienator.QtCore import QPointF
    from cutienator.QtPdfWidgets import QPdfView
    natural = self._natural()
    view = self._view(QPdfView.PageMode.SinglePage, 1.0)
    port = view.viewport()
    left = (max(natural[0] + 12, port.width()) - natural[0]) // 2
    first = self._onWhite(0, *natural)
    second = self._onWhite(1, *natural)
    self.assertEqual(self._compare(view, [(0, left, 6, first)])[1], 0)
    self.assertGreater(self._compare(view, [(1, left, 6, second)])[1], 100)
    view.pageNavigator().jump(1, QPointF(0, 0), view.zoomFactor())
    _settle(self.app)
    compared, differing = self._compare(view, [(1, left, 6, second)])
    self.assertGreater(compared, 100000)
    self.assertEqual(differing, 0)
    view.setPageMode(QPdfView.PageMode.MultiPage)
    view.setZoomMode(QPdfView.ZoomMode.FitToWidth)
    _settle(self.app)
    room = port.width() - 12
    scale = room / natural[0]
    wide = (int(natural[0] * scale + 0.5), int(natural[1] * scale + 0.5))
    self.assertEqual(wide[0], room)
    pages = [(0, 6, 6, self._onWhite(0, *wide)),
             (1, 6, 6 + wide[1] + 3, self._onWhite(1, *wide))]
    compared, differing = self._compare(view, pages)
    self.assertGreater(compared, 100000)
    self.assertEqual(differing, 0)
    #  Shown one under the other, the page in view is the navigator's
    #  (Qt's QPdfViewPrivate::setViewport): page 0 again.
    view.setPageMode(QPdfView.PageMode.SinglePage)
    view.setZoomMode(QPdfView.ZoomMode.FitInView)
    _settle(self.app)
    current = view.pageNavigator().currentPage()
    self.assertEqual(current, 0)
    room = (port.width() - 12, port.height() - 3)
    tall = room[1] * natural[0] // natural[1]
    if tall <= room[0]:
      fitted = (tall, room[1])
    else:
      fitted = (room[0], room[0] * natural[1] // natural[0])
    left = (max(fitted[0] + 12, port.width()) - fitted[0]) // 2
    compared, differing = self._compare(
        view, [(current, left, 6, self._onWhite(current, *fitted))])
    self.assertGreater(compared, 100000)
    self.assertEqual(differing, 0)
    view.close()

  def test_search_results_marked_as_qt(self) -> None:
    """The results of a search are filled light blue and the current one
    framed in cyan, where and as Qt's QPdfView draws them: here drawn
    by QPainter over the page drawn whole, as Qt's code draws them. That
    needs the places of the results, QPdfLink, which a machine whose
    QtPdf is of another version than its Qt leaves out: there the marks
    are only seen to be drawn, light blue."""
    from cutienator.QtCore import QRectF
    from cutienator.QtGui import QBrush, QColor, QPainter, QPen
    from cutienator.QtPdf import QPdfSearchModel
    from cutienator.QtPdfWidgets import QPdfView
    zoom = 2.0
    view = self._view(QPdfView.PageMode.MultiPage, zoom)
    model = QPdfSearchModel()
    model.setDocument(self.pdf)
    model.setSearchString('line')
    #  Qt's QPdfSearchModel searches a page each 100 milliseconds.
    for _ in range(40):
      if model.count() >= 3:
        break
      _settle(self.app)
    view.setSearchModel(model)
    view.setCurrentSearchResultIndex(0)
    _settle(self.app)
    scale = self.resolution * zoom
    width = int(300 * scale + 0.5)
    height = int(200 * scale + 0.5)
    port = view.viewport()
    left = (max(width + 12, port.width()) - width) // 2
    plain = [(page, left, 6 + page * (height + 3),
              self._onWhite(page, width, height)) for page in range(2)]
    self.assertEqual(model.count(), 3)
    shown = self._grab(view)
    blue = 0
    for x in range(0, port.width(), 2):
      for y in range(0, port.height(), 2):
        color = shown.pixelColor(x, y)
        if color.blue() > color.red() + 20:
          blue += 1
    self.assertGreater(blue, 100)
    self.assertGreater(self._compare(view, plain)[1], 100)
    try:
      [*model.resultsOnPage(0)]
    except NotImplementedError as missing:
      self.skipTest('QPdfLink is left out here: %s' % str(missing)[:160])
    expected = []
    marked = 0
    for page in range(2):
      whole = self._onWhite(page, width, height)
      painter = QPainter(whole)
      results = model.resultsOnPage(page)
      for result in results:
        for rect in result.rectangles():
          painter.fillRect(
              QRectF((rect.x() - 1) * scale, (rect.y() - 1) * scale,
                     (rect.width() + 2) * scale,
                     (rect.height() + 2) * scale),
              QColor(0xB0, 0xC4, 0xDE, 0x80))
          marked += 1
      chosen = model.resultAtIndex(0)
      if chosen.page() == page:
        painter.setPen(QPen(QBrush(QColor(0, 255, 255)), 2))
        for rect in chosen.rectangles():
          painter.drawRect(
              QRectF((rect.x() - 1) * scale, (rect.y() - 1) * scale,
                     (rect.width() + 2) * scale,
                     (rect.height() + 2) * scale))
      painter.end()
      expected.append((page, left, 6 + page * (height + 3), whole))
    self.assertEqual(marked, 3)
    #  At 0 the two results of the first page are in view, at 560 that of
    #  the second.
    for value in (0, 560):
      view.verticalScrollBar().setValue(value)
      _settle(self.app)
      compared, differing = self._compare(view, expected)
      self.assertGreater(compared, 100000)
      self.assertEqual(differing, 0, 'scrolled to 0, %d' % value)
      self.assertGreater(self._compare(view, plain)[1], 100)
    view.close()

  def test_python_drawing_over_it(self) -> None:
    """A class of a program writing 'paintEvent' and calling
    'super().paintEvent' draws as a QPdfView does, by the same drawing,
    which keeps its picture of the screen as the view scrolls."""
    from cutienator.QtPdfWidgets import QPdfView

    class Counted(QPdfView):
      """Counts its drawings."""

      def paintEvent(self, event: Any) -> None:
        """Counts, then draws as QPdfView does."""
        self.count = getattr(self, 'count', 0) + 1
        super().paintEvent(event)

    view = self._view(QPdfView.PageMode.MultiPage, 1.5, Counted)
    width = int(300 * self.resolution * 1.5 + 0.5)
    height = int(200 * self.resolution * 1.5 + 0.5)
    left = (max(width + 12, view.viewport().width()) - width) // 2
    pages = [(0, left, 6, self._onWhite(0, width, height)),
             (1, left, 6 + height + 3, self._onWhite(1, width, height))]
    for value in (0, 45, 90):
      view.verticalScrollBar().setValue(value)
      _settle(self.app)
      compared, differing = self._compare(view, pages)
      self.assertGreater(compared, 100000)
      self.assertEqual(differing, 0)
    self.assertGreater(view.count, 2)
    view.close()

  def test_memory_scrolling_at_zoom_four(self) -> None:
    """Three pages of A4 at 'setZoomFactor(4.0)', in a view of 1000 x
    800 dots, scrolled through from top to bottom: the whole program
    holds at most 40 MB more than before, where Qt's QPdfView drew each
    page whole, 54 MB a page, and kept them. Linux alone counts it."""
    from cutienator.QtPdf import QPdfDocument
    from cutienator.QtPdfWidgets import QPdfView
    if _peak() is None:
      self.skipTest('this system does not tell the most memory held')
    path = os.path.join(self.folder, 'a4.pdf')
    with open(path, 'wb') as file:
      file.write(_pdfBytes([(595, 842, _PAGE_TEXT[n % 2] * 3)
                            for n in range(3)]))
    pdf = QPdfDocument()
    pdf.load(path)
    self.assertEqual(pdf.pageCount(), 3)
    view = QPdfView(None)
    view.setDocument(pdf)
    view.setPageMode(QPdfView.PageMode.MultiPage)
    view.resize(1000, 800)
    view.show()
    _settle(self.app)
    view.viewport().grab()
    _settle(self.app)
    before = _peak()
    view.setZoomFactor(4.0)
    _settle(self.app)
    vbar = view.verticalScrollBar()
    self.assertGreater(vbar.maximum(), 3 * 4400 - 800)
    for value in range(0, vbar.maximum() + 600, 600):
      vbar.setValue(value)
      view.viewport().grab()
      _settle(self.app)
    added = _peak() - before
    view.close()
    pdf.close()
    os.remove(path)
    self.assertLess(added, 40, 'the program took %d MB more' % added)
