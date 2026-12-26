"""
TestQPdfLinkModel asks each function of QPdfLinkModel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QModelIndex, QObject
from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfDocument, QPdfLink, QPdfLinkModel

from tests.charon_test import CharonTest


class TestQPdfLinkModel(CharonTest):
  """The functions of QPdfLinkModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfLinkModel()
    self.other = QPdfLinkModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfLinkModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfLinkModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPdfLinkModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfLinkModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfLinkModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfLinkModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QPdfDocument *QPdfLinkModel::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QPdfLinkModel::roleNames() const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                256: QByteArray(b'link'),
                257: QByteArray(b'rectangle'),
                258: QByteArray(b'url'),
                259: QByteArray(b'page'),
                260: QByteArray(b'location'),
                261: QByteArray(b'zoom')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                256: QByteArray(b'link'),
                257: QByteArray(b'rectangle'),
                258: QByteArray(b'url'),
                259: QByteArray(b'page'),
                260: QByteArray(b'location'),
                261: QByteArray(b'zoom')}))

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QPdfLinkModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)

  def test_page(self) -> None:
    """What 'page' answers."""
    one, other = self.one, self.other
    #  int QPdfLinkModel::page() const
    self.assertAnswer(one.page(), 0)
    self.assertAnswer(other.page(), 0)

  def test_link_at(self) -> None:
    """What 'linkAt' answers."""
    one, other = self.one, self.other
    #  QPdfLink QPdfLinkModel::linkAt(QPointF point) const
    given = one.linkAt(QPointF(1.5, -2.0))
    self.assertIs(type(given), QPdfLink)
    given = other.linkAt(QPointF(-0.75, 3.25))
    self.assertIs(type(given), QPdfLink)

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPdfLinkModel::setDocument(QPdfDocument *document)
    document = QPdfDocument()
    one.setDocument(document)
    document2 = QPdfDocument()
    other.setDocument(document2)

  def test_set_page(self) -> None:
    """What 'setPage' answers."""
    one, other = self.one, self.other
    #  void QPdfLinkModel::setPage(int page)
    one.setPage(2)
    self.assertAnswer(one.page(), 2)
    other.setPage(3)
    self.assertAnswer(other.page(), 3)

  def test_made(self) -> None:
    """What a new QPdfLinkModel answers."""
    #  QPdfLinkModel::QPdfLinkModel(QObject *parent)
    parent = QObject()
    made = QPdfLinkModel(parent)
    parent2 = QObject()
    made = QPdfLinkModel(parent2)
    made = QPdfLinkModel()

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfLinkModel::documentChanged()
    self.assertEmits(one.documentChanged, (), ())
    self.assertEmits(other.documentChanged, (), ())

  def test_page_changed(self) -> None:
    """What 'pageChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfLinkModel::pageChanged(int page)
    self.assertEmits(one.pageChanged, (2,), (2,))
    self.assertEmits(other.pageChanged, (3,), (3,))

class TestQPdfLinkModelOfQt(TestQPdfLinkModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
