"""
TestQHelpContentModel asks each function of QHelpContentModel what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelIndex, QVariant, Qt
from cutienator.QtHelp import QHelpContentModel, QHelpEngine
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpContentModel(CharonTest):
  """The functions of QHelpContentModel."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.contentModel()
    self.other = otherHolder.contentModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpContentModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHelpContentModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHelpContentModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHelpContentModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpContentModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpContentModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_content_item_at(self) -> None:
    """What 'contentItemAt' answers."""
    one, other = self.one, self.other
    #  QHelpContentItem *QHelpContentModel::contentItemAt(const QModelIndex
    #      &index) const
    self.assertIsNone(one.contentItemAt(QModelIndex()))
    self.assertIsNone(other.contentItemAt(QModelIndex()))

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QHelpContentModel::data(const QModelIndex &index, int role)
    #      const
    self.assertAnswer(
        one.data(QModelIndex(), Qt.ItemDataRole.DecorationRole), QVariant())
    self.assertAnswer(
        other.data(QModelIndex(), Qt.ItemDataRole.RemoteObjectsCacheRole),
        QVariant())
    self.assertAnswer(one.data(QModelIndex(), 2), QVariant())
    self.assertAnswer(other.data(QModelIndex(), 3), QVariant())

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QHelpContentModel::index(int row, int column, const
    #      QModelIndex &parent) const
    self.assertAnswer(one.index(2, 3, QModelIndex()), QModelIndex())
    self.assertAnswer(other.index(3, 5, QModelIndex()), QModelIndex())
    self.assertAnswer(one.index(2, 3), QModelIndex())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QHelpContentModel::parent(const QModelIndex &index) const
    self.assertAnswer(one.parent(QModelIndex()), QModelIndex())
    self.assertAnswer(other.parent(QModelIndex()), QModelIndex())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QHelpContentModel::rowCount(const QModelIndex &parent) const
    self.assertAnswer(one.rowCount(QModelIndex()), 0)
    self.assertAnswer(other.rowCount(QModelIndex()), 0)
    self.assertAnswer(one.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QHelpContentModel::columnCount(const QModelIndex &parent) const
    self.assertAnswer(one.columnCount(QModelIndex()), 1)
    self.assertAnswer(other.columnCount(QModelIndex()), 1)
    self.assertAnswer(one.columnCount(), 1)

  def test_is_creating_contents(self) -> None:
    """What 'isCreatingContents' answers."""
    one, other = self.one, self.other
    #  bool QHelpContentModel::isCreatingContents() const
    self.assertAnswer(one.isCreatingContents(), False)
    self.assertAnswer(other.isCreatingContents(), False)

  def test_create_contents_for_current_filter(self) -> None:
    """What 'createContentsForCurrentFilter' answers."""
    one, other = self.one, self.other
    #  void QHelpContentModel::createContentsForCurrentFilter()
    one.createContentsForCurrentFilter()
    self.assertAnswer(one.isCreatingContents(), True)
    other.createContentsForCurrentFilter()
    self.assertAnswer(other.isCreatingContents(), True)

  def test_create_contents(self) -> None:
    """What 'createContents' answers."""
    one, other = self.one, self.other
    #  void QHelpContentModel::createContents(const QString
    #      &customFilterName)
    one.createContents('Hello World')
    self.assertAnswer(one.isCreatingContents(), True)
    other.createContents('abcdefgh')
    self.assertAnswer(other.isCreatingContents(), True)

  def test_contents_creation_started(self) -> None:
    """What 'contentsCreationStarted' answers."""
    one, other = self.one, self.other
    #  void QHelpContentModel::contentsCreationStarted()
    self.assertEmits(one.contentsCreationStarted, (), ())
    self.assertEmits(other.contentsCreationStarted, (), ())

  def test_contents_created(self) -> None:
    """What 'contentsCreated' answers."""
    one, other = self.one, self.other
    #  void QHelpContentModel::contentsCreated()
    self.assertEmits(one.contentsCreated, (), ())
    self.assertEmits(other.contentsCreated, (), ())
