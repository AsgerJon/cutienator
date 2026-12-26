"""
TestQPdfBookmarkModel asks each function of QPdfBookmarkModel what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QModelIndex, QObject
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfBookmarkModel, QPdfDocument

from tests.charon_test import CharonTest


class TestQPdfBookmarkModel(CharonTest):
  """The functions of QPdfBookmarkModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfBookmarkModel()
    self.other = QPdfBookmarkModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfBookmarkModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfBookmarkModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPdfBookmarkModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfBookmarkModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfBookmarkModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfBookmarkModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QPdfDocument *QPdfBookmarkModel::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QPdfBookmarkModel::data(const QModelIndex &index, int role)
    #      const
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QPdfBookmarkModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QPdfBookmarkModel::parent(const QModelIndex &index) const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QPdfBookmarkModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QPdfBookmarkModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 1)
    self.assertAnswer(other.columnCount(QModelIndex()), 1)
    self.assertAnswer(one.columnCount(), 1)

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QPdfBookmarkModel::roleNames() const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                1: QByteArray(b'decoration'),
                256: QByteArray(b'title'),
                257: QByteArray(b'level'),
                258: QByteArray(b'page'),
                259: QByteArray(b'location'),
                260: QByteArray(b'zoom'),
                2: QByteArray(b'edit'),
                3: QByteArray(b'toolTip'),
                4: QByteArray(b'statusTip'),
                5: QByteArray(b'whatsThis')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                1: QByteArray(b'decoration'),
                256: QByteArray(b'title'),
                257: QByteArray(b'level'),
                258: QByteArray(b'page'),
                259: QByteArray(b'location'),
                260: QByteArray(b'zoom'),
                2: QByteArray(b'edit'),
                3: QByteArray(b'toolTip'),
                4: QByteArray(b'statusTip'),
                5: QByteArray(b'whatsThis')}))

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPdfBookmarkModel::setDocument(QPdfDocument *document)
    document = QPdfDocument()
    one.setDocument(document)
    document2 = QPdfDocument()
    other.setDocument(document2)

  def test_made(self) -> None:
    """What a new QPdfBookmarkModel answers."""
    #  QPdfBookmarkModel::QPdfBookmarkModel()
    made = QPdfBookmarkModel()
    #  QPdfBookmarkModel::QPdfBookmarkModel(QObject *parent)
    parent3 = QObject()
    made = QPdfBookmarkModel(parent3)
    parent4 = QObject()
    made = QPdfBookmarkModel(parent4)

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfBookmarkModel::documentChanged(QPdfDocument *document)
    document = QPdfDocument()
    self.assertEmits(one.documentChanged, (document,), (document,))
    document2 = QPdfDocument()
    self.assertEmits(other.documentChanged, (document2,), (document2,))

class TestQPdfBookmarkModelOfQt(TestQPdfBookmarkModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
