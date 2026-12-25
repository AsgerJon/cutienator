"""
TestQPdfPageSelector asks each function of QPdfPageSelector what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtPdf import QPdfDocument
from cutienator.QtPdfWidgets import QPdfPageSelector
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQPdfPageSelector(CharonTest):
  """The functions of QPdfPageSelector."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfPageSelector()
    self.other = QPdfPageSelector()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfPageSelector::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfPageSelector.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPdfPageSelector.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfPageSelector.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfPageSelector.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfPageSelector::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QPdfDocument *QPdfPageSelector::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_current_page(self) -> None:
    """What 'currentPage' answers."""
    one, other = self.one, self.other
    #  int QPdfPageSelector::currentPage() const
    self.assertAnswer(one.currentPage(), 0)
    self.assertAnswer(other.currentPage(), 0)

  def test_current_page_label(self) -> None:
    """What 'currentPageLabel' answers."""
    one, other = self.one, self.other
    #  QString QPdfPageSelector::currentPageLabel() const
    self.assertAnswer(one.currentPageLabel(), '')
    self.assertAnswer(other.currentPageLabel(), '')

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPdfPageSelector::setDocument(QPdfDocument *document)
    document = QPdfDocument()
    one.setDocument(document)
    document2 = QPdfDocument()
    other.setDocument(document2)

  def test_set_current_page(self) -> None:
    """What 'setCurrentPage' answers."""
    one, other = self.one, self.other
    #  void QPdfPageSelector::setCurrentPage(int index)
    one.setCurrentPage(2)
    self.assertAnswer(one.currentPage(), 2)
    other.setCurrentPage(3)
    self.assertAnswer(other.currentPage(), 3)

  def test_made(self) -> None:
    """What a new QPdfPageSelector answers."""
    #  QPdfPageSelector::QPdfPageSelector()
    made = QPdfPageSelector()
    #  QPdfPageSelector::QPdfPageSelector(QWidget *parent)
    parent3 = QWidget()
    made = QPdfPageSelector(parent3)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QPdfPageSelector(parent4)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageSelector::documentChanged(QPdfDocument *document)
    document = QPdfDocument()
    self.assertEmits(one.documentChanged, (document,), (document,))
    document2 = QPdfDocument()
    self.assertEmits(other.documentChanged, (document2,), (document2,))

  def test_current_page_changed(self) -> None:
    """What 'currentPageChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageSelector::currentPageChanged(int index)
    self.assertEmits(one.currentPageChanged, (2,), (2,))
    self.assertEmits(other.currentPageChanged, (3,), (3,))

  def test_current_page_label_changed(self) -> None:
    """What 'currentPageLabelChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageSelector::currentPageLabelChanged(const QString &label)
    self.assertEmits(
        one.currentPageLabelChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.currentPageLabelChanged, ('abcdefgh',), ('abcdefgh',))
