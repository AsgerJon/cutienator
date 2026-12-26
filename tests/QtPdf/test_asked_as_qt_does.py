"""
TestAskedAsQtDoes asks the models of a PDF for what lies in their rows, the
way it goes for those Qt made itself: Python asks C++, and C++ asks the
object. By hand: Charon has no file with a link or a word in it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.QtCore import QModelIndex, QUrl, QVariant
from cutienator.QtGui import QPageSize, QPdfWriter, QTextDocument
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.called_by_name import asQts, written
from tests.in_folder import InFolder
from tests.kept_test import KeptTest

if 'QtPdf' not in Rituals.getInstalledParts():
  raise SkipTest('QtPdf is not installed here')

from cutienator.QtPdf import QPdfDocument, QPdfLinkModel, QPdfSearchModel

TEXT = """<p>hay</p>
<p><a href="https://charon.test/stack">needle and thread</a></p>"""


class TestAskedAsQtDoes(InFolder, KeptTest):
  """QPdfLinkModel and QPdfSearchModel."""

  @classmethod
  def setUpClass(cls) -> None:
    """The letters of a page need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A document of one page with one link."""
    super().setUp()
    writer = QPdfWriter('a.pdf')
    writer.setPageSize(QPageSize(QPageSize.PageSizeId.A5))
    text = QTextDocument()
    text.setHtml(TEXT)
    text.print(writer)
    del writer
    self.document = one = QPdfDocument()
    self.assertEqual(one.load('a.pdf'), QPdfDocument.Error.NULL)
    self.addCleanup(one.close)

  def test_links(self) -> None:
    """Where a link leads, and on which page it lies."""
    base, role = QPdfLinkModel, QPdfLinkModel.Role
    own = written(base, data=QVariant(77))
    for kind in (base, own):
      with self.subTest(kind=kind.__name__):
        one = kind()
        one.setDocument(self.document)
        one.setPage(0)
        self.until(lambda: one.rowCount(QModelIndex()))
        self.assertEqual(one.rowCount(QModelIndex()), 1)
        index = one.index(0, 0)
        with asQts(one):
          said = base.data(one, index, role.Url)
          page = base.data(one, index, role.Page.value)
          with self.assertRaises(IndexError):
            base.data(one, QModelIndex(), role.Url)
        if kind is own:
          self.assertEqual((said.value(), page.value()), (77, 77))
          self.assertEqual(
              [args[1] for name, args in own.heard if name == 'data'],
              [role.Url.value, role.Page.value])
        else:
          self.assertEqual(
              said.value(), QUrl('https://charon.test/stack'))
          self.assertEqual(page.value(), -1)

  def test_words(self) -> None:
    """Where a word was found, and what stands around it."""
    base, role = QPdfSearchModel, QPdfSearchModel.Role
    one = base()
    one.setDocument(self.document)
    one.setSearchString('needle')
    self.until(lambda: one.count())
    index = one.index(0, 0)
    with asQts(one):
      self.assertEqual(one.data(index, role.Page).value(), 0)
      self.assertEqual(one.data(index, role.IndexOnPage.value).value(), 0)
      place = one.data(index, role.Location).value()
      size = self.document.pagePointSize(0)
      self.assertTrue(0 < place.x() < size.width())
      self.assertTrue(0 < place.y() < size.height())
      self.assertIn(
          'and thread', one.data(index, role.ContextAfter).value())
      with self.assertRaises(IndexError):
        one.data(QModelIndex(), role.Page)
