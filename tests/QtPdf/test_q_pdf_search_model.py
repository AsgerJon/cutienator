"""
TestQPdfSearchModel asks each function of QPdfSearchModel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QModelIndex, QObject
from cutienator.QtCore import QTimerEvent
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfDocument, QPdfLink, QPdfSearchModel

from tests.charon_test import CharonTest


class TestQPdfSearchModel(CharonTest):
  """The functions of QPdfSearchModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfSearchModel()
    self.other = QPdfSearchModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfSearchModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfSearchModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPdfSearchModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfSearchModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfSearchModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfSearchModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_result_at_index(self) -> None:
    """What 'resultAtIndex' answers."""
    one, other = self.one, self.other
    #  QPdfLink QPdfSearchModel::resultAtIndex(int index) const
    given = one.resultAtIndex(2)
    self.assertIs(type(given), QPdfLink)
    given = other.resultAtIndex(3)
    self.assertIs(type(given), QPdfLink)

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QPdfDocument *QPdfSearchModel::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_search_string(self) -> None:
    """What 'searchString' answers."""
    one, other = self.one, self.other
    #  QString QPdfSearchModel::searchString() const
    self.assertAnswer(one.searchString(), '')
    self.assertAnswer(other.searchString(), '')

  def test_role_names(self) -> None:
    """What 'roleNames' answers."""
    one, other = self.one, self.other
    #  QHash<int, QByteArray> QPdfSearchModel::roleNames() const
    self.assertAnswer(
        one.roleNames(),
        QHash[int, QByteArray](
            {
                256: QByteArray(b'page'),
                257: QByteArray(b'indexOnPage'),
                258: QByteArray(b'location'),
                259: QByteArray(b'contextBefore'),
                260: QByteArray(b'contextAfter')}))
    self.assertAnswer(
        other.roleNames(),
        QHash[int, QByteArray](
            {
                256: QByteArray(b'page'),
                257: QByteArray(b'indexOnPage'),
                258: QByteArray(b'location'),
                259: QByteArray(b'contextBefore'),
                260: QByteArray(b'contextAfter')}))

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QPdfSearchModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QPdfSearchModel::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status QPdfSearchModel::status() const
    self.assertAnswer(one.status(), QPdfSearchModel.Status.Null)
    self.assertAnswer(other.status(), QPdfSearchModel.Status.Null)

  def test_set_search_string(self) -> None:
    """What 'setSearchString' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::setSearchString(const QString &searchString)
    one.setSearchString('Hello World')
    self.assertAnswer(one.searchString(), 'Hello World')
    other.setSearchString('abcdefgh')
    self.assertAnswer(other.searchString(), 'abcdefgh')

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::setDocument(QPdfDocument *document)
    document = QPdfDocument()
    one.setDocument(document)
    document2 = QPdfDocument()
    other.setDocument(document2)

  def test_made(self) -> None:
    """What a new QPdfSearchModel answers."""
    #  QPdfSearchModel::QPdfSearchModel()
    made = QPdfSearchModel()
    #  QPdfSearchModel::QPdfSearchModel(QObject *parent)
    parent3 = QObject()
    made = QPdfSearchModel(parent3)
    parent4 = QObject()
    made = QPdfSearchModel(parent4)

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::documentChanged()
    self.assertEmits(one.documentChanged, (), ())
    self.assertEmits(other.documentChanged, (), ())

  def test_search_string_changed(self) -> None:
    """What 'searchStringChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::searchStringChanged()
    self.assertEmits(one.searchStringChanged, (), ())
    self.assertEmits(other.searchStringChanged, (), ())

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::statusChanged(QPdfSearchModel::Status status)
    self.assertEmits(
        one.statusChanged,
        (QPdfSearchModel.Status.Searching,),
        (QPdfSearchModel.Status.Searching,))
    self.assertEmits(
        other.statusChanged,
        (QPdfSearchModel.Status.Finished,),
        (QPdfSearchModel.Status.Finished,))

  def test_update_page(self) -> None:
    """What 'updatePage' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::updatePage(int page)
    one.updatePage(2)
    other.updatePage(3)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfSearchModel::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

class TestQPdfSearchModelOfQt(TestQPdfSearchModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
