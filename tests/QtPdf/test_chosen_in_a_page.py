"""
TestChosenInAPage writes a PDF of two pages, and takes words out of it: by a
frame that is drawn, by a search and into the clipboard. By hand: Charon has
no file with a page in it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QModelIndex, QPointF, QSize
from cutienator.QtGui import QClipboard, QColor, QFont, QPainter
from cutienator.QtGui import QPageSize, QPdfWriter
from cutienator.QtPdf import QPdfDocument, QPdfDocumentRenderOptions
from cutienator.QtPdf import QPdfLink, QPdfLinkModel, QPdfPageNavigator
from cutienator.QtPdf import QPdfPageRenderer, QPdfSearchModel
from cutienator.QtPdf import QPdfSelection
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest


class TestChosenInAPage(InFolder, KeptTest):
  """QPdfSelection, QPdfDocument, the models and the renderer."""

  @classmethod
  def setUpClass(cls) -> None:
    """The clipboard and the fonts need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A document of two pages, the first with two lines."""
    super().setUp()
    writer = QPdfWriter('a.pdf')
    writer.setPageSize(QPageSize(QPageSize.PageSizeId.A5))
    writer.setResolution(72)
    painter = QPainter(writer)
    painter.setFont(QFont('Serif', 20))
    painter.drawText(QPointF(20.0, 60.0), 'hay')
    painter.drawText(QPointF(20.0, 260.0), 'needle')
    writer.newPage()
    painter.drawText(QPointF(20.0, 60.0), 'straw')
    painter.fillRect(100, 200, 100, 100, QColor('red'))
    painter.end()
    self.document = one = QPdfDocument()
    self.assertEqual(one.load('a.pdf'), QPdfDocument.Error.NULL)
    self.assertEqual(one.pageCount(), 2)

  def tearDown(self) -> None:
    """The file is let go of."""
    self.document.close()
    super().tearDown()

  def test_all_of_a_page(self) -> None:
    """The words of a page, and where they are."""
    one = self.document.getAllText(0)
    self.assertTrue(one.isValid())
    self.assertEqual(one.text().split(), ['hay', 'needle'])
    self.assertEqual(self.document.getAllText(1).text().split(), ['straw'])
    box, size = one.boundingRectangle(), self.document.pagePointSize(0)
    self.assertGreater(box.height(), 180.0)
    self.assertLess(box.bottom(), size.height())
    parts = [part.boundingRect() for part in one.bounds()]
    self.assertGreaterEqual(len(parts), 2)
    for part in parts:
      self.assertTrue(box.adjusted(-1.0, -1.0, 1.0, 1.0).contains(part))

  def test_in_a_frame(self) -> None:
    """From one place of a page to another."""
    page = self.document.getAllText(0)
    boxes = [part.boundingRect() for part in page.bounds()]
    #  The second line lies below 200 dots; in how many boxes a line comes
    #  depends on the font.
    low = [box for box in boxes if box.top() > 200.0]
    first, last = low[0], low[-1]
    line = last.center().y()
    one = self.document.getSelection(
        0, QPointF(first.left() + 1.0, line),
        QPointF(last.right() - 1.0, line))
    self.assertTrue(one.isValid())
    self.assertEqual(one.text().strip(), 'needle')
    self.assertAlmostEqual(
        one.boundingRectangle().center().y(), line, delta=9.0)
    #  Both lines, and what is between them.
    two = self.document.getSelection(
        0, boxes[0].topLeft() + QPointF(1.0, 1.0),
        QPointF(last.right() - 1.0, line))
    self.assertEqual(two.text().split(), ['hay', 'needle'])
    none = self.document.getSelection(
        1, QPointF(5.0, 500.0), QPointF(9.0, 510.0))
    self.assertFalse(none.isValid())
    self.assertEqual(none.text(), '')

  def test_copied_and_swapped(self) -> None:
    """A copy is the same words; two that are swapped are each other."""
    one, two = (self.document.getAllText(at) for at in range(2))
    copy = QPdfSelection(one)
    self.assertEqual(copy.text(), one.text())
    self.assertEqual(copy.boundingRectangle(), one.boundingRectangle())
    one.swap(two)
    self.assertEqual(one.text().split(), ['straw'])
    self.assertEqual(two.text(), copy.text())
    self.app.clipboard().clear()
    one.copyToClipboard()
    self.assertEqual(self.app.clipboard().text().split(), ['straw'])
    two.copyToClipboard(QClipboard.Mode.Clipboard)
    self.assertEqual(
        self.app.clipboard().text().split(), ['hay', 'needle'])
    self.app.clipboard().clear()

  def test_searched(self) -> None:
    """A word that is found, as a row of a model, and gone to."""
    one, role = QPdfSearchModel(), QPdfSearchModel.Role
    one.setDocument(self.document)
    one.setSearchString('straw')
    self.until(lambda: one.rowCount(QModelIndex()) == 1)
    index = one.index(0, 0)
    self.assertEqual(one.data(index, role.Page).toInt()[0], 1)
    self.assertEqual(one.data(index, role.IndexOnPage.value).toInt()[0], 0)
    found = one.resultAtIndex(0)
    self.assertEqual(found.page(), 1)
    way, heard = QPdfPageNavigator(), []  # type: Any
    way.jumped.connect(heard.append)
    way.jump(found)
    self.assertEqual([each.page() for each in heard], [1])
    self.assertIsInstance(heard[0], QPdfLink)
    way.jump(0, QPointF(3.0, 4.0))
    self.assertEqual(heard[-1].page(), 0)
    self.assertEqual(heard[-1].location(), QPointF(3.0, 4.0))
    way.jumped.emit(found)
    self.assertEqual(heard[-1].page(), 1)

  def test_no_links(self) -> None:
    """A page without links has no rows."""
    one = QPdfLinkModel()
    one.setDocument(self.document)
    one.setPage(1)
    self.app.processEvents()
    self.assertEqual(one.rowCount(QModelIndex()), 0)

  def test_drawn_in_another_thread(self) -> None:
    """The picture of a page comes with a signal, and says of what it is."""
    one, heard = QPdfPageRenderer(), []  # type: Any
    one.setDocument(self.document)
    one.setRenderMode(QPdfPageRenderer.RenderMode.MultiThreaded)
    one.pageRendered.connect(lambda *args: heard.append(args))
    size, options = QSize(200, 280), QPdfDocumentRenderOptions()
    names = [one.requestPage(at, size, options) for at in (1, 0)]
    self.assertEqual(len({*names}), 2)
    self.until(lambda: len(heard) == 2)
    given = {args[4]: args for args in heard}  # type: Any
    self.assertEqual({*given}, {*names})
    page, wide, picture, how, _ = given[names[0]]
    self.assertEqual((page, wide, picture.size()), (1, size, size))
    self.assertEqual(how, options)
    self.assertGreater(self.reds(picture), 500)
    self.assertEqual(self.reds(given[names[1]][2]), 0)
    one.pageRendered.emit(5, QSize(3, 4), picture, options, 77)
    self.assertEqual((heard[2][0], heard[2][1], heard[2][4]),
                     (5, QSize(3, 4), 77))
    self.assertTrue(heard[2][2] == picture)

  @staticmethod
  def reds(picture: Any) -> int:
    """Gives how many dots of a picture are red, on every second line."""
    out = []  # type: List[int]
    for y in range(0, picture.height(), 2):
      for x in range(0, picture.width(), 2):
        color = picture.pixelColor(x, y)
        if color.red() > 200 and color.blue() < 60 and color.alpha() > 200:
          out.append(1)
    return len(out)
