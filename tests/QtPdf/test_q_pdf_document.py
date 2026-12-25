"""
TestQPdfDocument asks each function of QPdfDocument what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractListModel, QBuffer, QObject, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfDocument

from tests.charon_test import CharonTest


class TestQPdfDocument(CharonTest):
  """The functions of QPdfDocument."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfDocument()
    self.other = QPdfDocument()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfDocument::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfDocument.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPdfDocument.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfDocument.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfDocument.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfDocument::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status QPdfDocument::status() const
    self.assertAnswer(one.status(), QPdfDocument.Status.Null)
    self.assertAnswer(other.status(), QPdfDocument.Status.Null)

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QPdfDocument::password() const
    self.assertAnswer(one.password(), '')
    self.assertAnswer(other.password(), '')

  def test_meta_data(self) -> None:
    """What 'metaData' answers."""
    one, other = self.one, self.other
    #  QVariant QPdfDocument::metaData(MetaDataField field) const
    self.assertAnswer(
        one.metaData(QPdfDocument.MetaDataField.Subject), QVariant(''))
    self.assertAnswer(
        other.metaData(QPdfDocument.MetaDataField.ModificationDate),
        QVariant(''))

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QPdfDocument::error() const
    self.assertAnswer(one.error(), QPdfDocument.Error.NULL)
    self.assertAnswer(other.error(), QPdfDocument.Error.NULL)

  def test_page_count(self) -> None:
    """What 'pageCount' answers."""
    one, other = self.one, self.other
    #  int QPdfDocument::pageCount() const
    self.assertAnswer(one.pageCount(), 0)
    self.assertAnswer(other.pageCount(), 0)

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::setPassword(const QString &password)
    one.setPassword('Hello World')
    self.assertAnswer(one.password(), 'Hello World')
    other.setPassword('abcdefgh')
    self.assertAnswer(other.password(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QPdfDocument answers."""
    #  QPdfDocument::QPdfDocument()
    made = QPdfDocument()
    #  QPdfDocument::QPdfDocument(QObject *parent)
    parent3 = QObject()
    made = QPdfDocument(parent3)
    parent4 = QObject()
    made = QPdfDocument(parent4)

  def test_load(self) -> None:
    """What 'load' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::load(QIODevice *device)
    device = QBuffer()
    one.load(device)
    self.assertAnswer(one.status(), QPdfDocument.Status.Error)
    self.assertAnswer(one.error(), QPdfDocument.Error.InvalidFileFormat)
    device2 = QBuffer()
    other.load(device2)
    self.assertAnswer(other.status(), QPdfDocument.Status.Error)
    self.assertAnswer(other.error(), QPdfDocument.Error.InvalidFileFormat)

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::close()
    one.close()
    other.close()

  def test_page_index_for_label(self) -> None:
    """What 'pageIndexForLabel' answers."""
    one, other = self.one, self.other
    #  int QPdfDocument::pageIndexForLabel(const QString &label)
    self.assertAnswer(one.pageIndexForLabel('Hello World'), -1)
    self.assertAnswer(other.pageIndexForLabel('abcdefgh'), -1)

  def test_page_model(self) -> None:
    """What 'pageModel' answers."""
    one, other = self.one, self.other
    #  QAbstractListModel *QPdfDocument::pageModel()
    self.assertIs(type(one.pageModel()), QAbstractListModel)
    self.assertEqual(len(one.children()), 1)
    self.assertIs(type(other.pageModel()), QAbstractListModel)
    self.assertEqual(len(other.children()), 1)

  def test_password_changed(self) -> None:
    """What 'passwordChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::passwordChanged()
    self.assertEmits(one.passwordChanged, (), ())
    self.assertEmits(other.passwordChanged, (), ())

  def test_password_required(self) -> None:
    """What 'passwordRequired' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::passwordRequired()
    self.assertEmits(one.passwordRequired, (), ())
    self.assertEmits(other.passwordRequired, (), ())

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::statusChanged(QPdfDocument::Status status)
    self.assertEmits(
        one.statusChanged,
        (QPdfDocument.Status.Loading,),
        (QPdfDocument.Status.Loading,))
    self.assertEmits(
        other.statusChanged,
        (QPdfDocument.Status.Error,),
        (QPdfDocument.Status.Error,))

  def test_page_count_changed(self) -> None:
    """What 'pageCountChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::pageCountChanged(int pageCount)
    self.assertEmits(one.pageCountChanged, (2,), (2,))
    self.assertEmits(other.pageCountChanged, (3,), (3,))

  def test_page_model_changed(self) -> None:
    """What 'pageModelChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfDocument::pageModelChanged()
    self.assertEmits(one.pageModelChanged, (), ())
    self.assertEmits(other.pageModelChanged, (), ())
